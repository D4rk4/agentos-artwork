"""Resource IDs, NOT shell icon indices. A plus sign means an optical overlay."""
from collections import OrderedDict
age_names='group notepad calculator clock computer control programs cabinet calendar contacts charmap clipboard paint write sysedit warning recorder printer terminal package pif solitaire mine'.split()
age=OrderedDict(enumerate([age_names[0]]+age_names))
xp={}
def put(start,s,target=xp):
 for k,name in enumerate(s.split(),start):
  assert k not in target
  target[k]=name
put(1,'file richtext window folder open floppy5 floppy removable disk disk+net disk+cross optical chip globe globe+plug computer printer computer+globe network folder+grid file+clock control search help run sleep unplug shutdown share shortcut wait bin full folder+phone desktop folder+tools folder+window folder+printer folder+font taskbar cd+music tree folder+computer star key explorer update lock computer+cross blank blank blank blank disk+question')
put(133,'files file+search computer+search')
put(137,'control folder+printer printer+add printer+net printer+save bin+file bin+folder full+file files+move open+move folder+pen folder+gear')
put(151,'config text window+gear file+gear font truetype type1')
put(160,'run folder+warning')
put(165,'disk+save disk+check blocks printer+check netprint+check printfile+check chart open+net star properties globe+link network+chart window+tools globe+chart computer+sync computer+window desktop tasks classic samewindow windows single double')
put(191,'bin full globe+folder keys')
put(196,'fax fax+check netfax+check fax+net ban')
put(210,'folder+check')
put(220,'user+key power dvd pages film music photo multimedia cd+score mouse zipdrive down smalldown removable removable+cross documents pictures tunes movies browser cross file+right rename files globe+up printer play globe+music camera slideshow computer+pen globe+photo printer+photo file+check bin undo open+right network+link folder+spark home+net cd+pen cd+erase cd+bin help folder+down mail+right cd+down folder+share access users computer+palette window+cd printer+mouse computer+net gear pie globe+calendar speaker window+tools users')
put(281,'window+search computer+text computer+keyboard display')
put(289,'file+help right optical+dvd cd+add cd+question cdrom cdr cdrw dvdram dvdr player server tower cd cf dvdrom removable memory sd smartmedia camera phone printer+globe jaz zipdrive pda scanner scanner+camera camcorder dvdrw folder+spark cd+clock control star search help key folder+grid file+clock run shutdown control eject')
put(337,'open+search ban')
put(512,'browser')
put(1001,'info printer+check server+check file+help file+right printer+file file+check printer+pause printer+play printer+share fax')
put(8240,'computer+power')
for k in [16710,16715,16717,16718,16721]:xp[k]='folder+warning'
win=xp.copy()
def replace(start,s):
 for k,name in enumerate(s.split(),start):
  assert k in win
  win[k]=name
replace(15,'computer+globe')
replace(29,'share shortcut package')
replace(46,'folder+up sync')
replace(139,'printer+net')
replace(145,'file+warning folder+warning folder+pen file+right')
replace(165,'optical+right disk')
replace(172,'folder+net folder check computer+net network')
replace(193,'computer+globe')
replace(226,'camera multimedia cd+music disk floppy down smalldown disk floppy+cross')
replace(251,'scanner+photo scanner+print check')
replace(256,'folder+warning computer+net disk+net')
replace(261,'list+cross cd+cross help folder mail cd+down folder+users access user')
replace(272,'printer+camera computer+net check shield globe+clock speaker gear user')
replace(299,'player disk+server disk+drive cd cf dvdrom disk case sd smartmedia camera mobile')
replace(312,'disk+cd disk+save pda scanner camcorder video')
replace(319,'folder')
replace(327,'file+clock')
replace(337,'open+search')
replace(1002,'scanner+check server+check file+help printer+right scanner+search scanner+pen scanner+pause scanner+play scanner+users')
for k in [16710,16717,16718,16721]:win[k]='warning'
win[16715]='folder+cross'
put(16739,'sync',win)
put(16741,'clock+check sideleft network+globe browser',win)
put(16746,'wireless shield+warning select caretup caretdown filter clock files layout sideleft details sideright sideright bottom preview save scissors clipboard',win)
put(16767,'window+play cd+pen shortcut share package folder more search list+pen search+link file+cross computer+check disk+net printer+cross folder+net network info folder+file',win)
put(16787,'contacts list grid text book history star tiles tag file cd users dotblack dotdark flow check undo folder+add right folder+folder multimedia',win)
put(16810,'check users+check users+check bottom details',win)
put(16817,'up upsoft outlinefolder whitesheet whiteban text file+photo file+music file+film gear upwhite',win)
put(37219,'folder+clock',win)
put(51380,'home',win)
put(51586,'photos',win)
put(51680,'lines linesgray lineslight linesdark border borderbold rounded roundedbold',win)
put(62998,'listlines smalllist columns below',win)
put(63008,'belowbold belowshort squares rows',win)
extras=['network','folder+user','user','home','bin','folder','open','documents','pictures','tunes','movies','computer','desktop','network+globe','control','folder+tools','folder+search','trash','archive','folder+lock','folder+star','folder+camera','folder+cd','folder+save','folder+music','folder+photo','folder+film','folder+mail','folder+download','folder+globe','drive','usb','mail','web','pencil','palette','tools','settings','refresh','left','add','minus','close','pause','cut','paste','copy','edit','save','power','pin','link','download','upload','wifi','volume','mute','battery','security','keyboard','tasklist','command','cursor']
roles=list(dict.fromkeys(age_names+list(xp.values())+list(win.values())+extras))
