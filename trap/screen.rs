//! ASCII rows for an 80x25 white-on-black fatal console. No allocation or I/O.
use core::fmt::{self, Write};

pub const COLS: usize = 80;
pub const ROWS: usize = 25;
pub type Screen = [[u8; COLS]; ROWS];

/// Only supply this when the caller has the complete interrupted context.
pub struct Trap {
    pub vector: u8,
    pub error: Option<u32>,
    pub cr2: Option<u64>,
    pub rip: u64,
    pub rsp: u64,
    pub flags: u64,
    /// RAX RBX RCX | RDX RSI RDI | RBP R8 R9 | R10 R11 R12 | R13 R14 R15
    pub gpr: [u64; 15],
}

pub enum Fault {
    Stop(u32),
    Trap(Trap),
}

struct Row<'a>(&'a mut [u8]);

impl Write for Row<'_> {
    fn write_str(&mut self, s: &str) -> fmt::Result {
        let n = s.len();
        if n > self.0.len() {
            return Err(fmt::Error);
        }
        let (head, tail) = core::mem::take(&mut self.0).split_at_mut(n);
        head.copy_from_slice(s.as_bytes());
        self.0 = tail;
        Ok(())
    }
}

/// Pass in caller-owned scratch space. A failed format means a layout defect.
/// No memory dereference is performed using values from a trap frame.
pub fn render(out: &mut Screen, fault: &Fault, message: &[u8]) -> fmt::Result {
    out.fill([b' '; COLS]);
    let row = match fault {
        Fault::Stop(code) => {
            write!(Row(&mut out[0]), "STOP {code:08X}")?;
            write!(
                Row(&mut out[2]),
                "The system detected an internal processing error."
            )?;
            4
        }
        Fault::Trap(t) => {
            let mut first = Row(&mut out[0]);
            write!(first, "TRAP {:04X}", t.vector)?;
            if let Some(err) = t.error {
                write!(first, "  ERRCD={err:08X}")?;
            }
            if let (14, Some(addr)) = (t.vector, t.cr2) {
                write!(first, "  CR2={addr:016X}")?;
            }
            write!(
                Row(&mut out[1]),
                "RIP={:016X}  RSP={:016X}  RFLAGS={:016X}",
                t.rip,
                t.rsp,
                t.flags
            )?;
            let names = [
                "RAX", "RBX", "RCX", "RDX", "RSI", "RDI", "RBP", " R8", " R9", "R10", "R11", "R12",
                "R13", "R14", "R15",
            ];
            for (i, value) in t.gpr.iter().enumerate() {
                write!(
                    Row(&mut out[2 + i / 3][22 * (i % 3)..]),
                    "{}={value:016X}",
                    names[i]
                )?;
            }
            write!(
                Row(&mut out[8]),
                "The system detected an internal processing error at"
            )?;
            write!(Row(&mut out[9]), "location {:016X}.", t.rip)?;
            11
        }
    };
    write!(Row(&mut out[row]), "AgeNTOS")?;
    for (dst, &src) in out[row + 1].iter_mut().zip(message) {
        if src == 0 {
            break;
        }
        *dst = if (32..=126).contains(&src) { src } else { b'?' };
    }
    write!(Row(&mut out[row + 3]), "The system is stopped.")
}

#[cfg(test)]
mod tests {
    use super::*;
    fn check(fault: Fault, message: &[u8], expected: &str) {
        let mut screen = [[0; COLS]; ROWS];
        render(&mut screen, &fault, message).unwrap();
        let mut lines = expected.lines();
        for row in screen {
            assert_eq!(
                core::str::from_utf8(&row).unwrap().trim_end(),
                lines.next().unwrap_or("")
            );
        }
        assert!(lines.next().is_none());
    }
    #[test]
    fn stop() {
        check(
            Fault::Stop(0x7b),
            b"Unable to load the boot device driver.",
            include_str!("stop.txt"),
        );
    }
    #[test]
    fn page_fault() {
        let t = Trap {
            vector: 14,
            error: Some(2),
            cr2: Some(0x18),
            rip: 0xffff800000103d42,
            rsp: 0xffff80000027feb0,
            flags: 0x10202,
            gpr: [
                0,
                0xffff800000305000,
                64,
                1,
                0xffff800000301018,
                24,
                0xffff80000027ff00,
                8,
                512,
                0,
                0x246,
                0xffff800000305020,
                0xffff800000203000,
                0x1000,
                0xffff800000203010,
            ],
        };
        check(Fault::Trap(t), b"Page fault", include_str!("trap.txt"));
    }
    #[test]
    fn no_stale_data_or_overflow() {
        let mut screen = [[0; COLS]; ROWS];
        render(&mut screen, &Fault::Stop(u32::MAX), &[b'A'; 500]).unwrap();
        assert_eq!(screen[5], [b'A'; COLS]);
        render(&mut screen, &Fault::Stop(0), b"a\n\xff\0hidden").unwrap();
        assert_eq!(&screen[5][..4], b"a?? ");
        assert_eq!(screen[24], [b' '; COLS]);
    }
}
