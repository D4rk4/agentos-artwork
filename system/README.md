# Системные курсоры и значки AgeNTOS

![Курсоры на бирюзовом, белом и тёмном фоне](cursors.png)

Верхние две строки показывают курсоры в масштабе 3×, нижняя — в натуральную величину. В системной ячейке 32×32 стрелка занимает 10×16 пикселей. Часы обозначают ожидание, четыре стрелки — перемещение. Для текста и перекрестия инвертируем пиксели фона.

## Источник и условия использования

Основа — [X.Org font-cursor-misc](https://gitlab.freedesktop.org/xorg/font/cursor-misc), [cursor.bdf из NetBSD xsrc](https://github.com/NetBSD/xsrc/blob/trunk/external/mit/font-cursor-misc/dist/cursor.bdf), Git blob `d78af3f8b380d118f9517b112aa7ef66af797d97`. В [COPYING.x11](COPYING.x11) сохранено оригинальное уведомление для глифов. Автор набора обозначил их как unencumbered. [Adélie Linux](https://pkg.adelielinux.org/current/font-cursor-misc) указывает Public Domain. Уведомление относится к исходным рисункам X11.

[Пиксельные исходники](x11.txt) собраны из пар рисунок/маска. Для NORMAL и UP изменена полярность. Для IBEAM и CROSS сохранена инверсия, в центре CROSS добавлена точка. ICON объединяет пиктограмму и стрелку. Диагонали составлены из угловой стрелки и её копии с общей осью. Для SIZEWE транспонирована вертикальная стрелка.

## Сборка и проверка

Из корня репозитория запустите `python3 -B system/build.py`, затем `python3 -B system/preview.py`. Для проверки без записи выполните `python3 -B system/build.py --check`. Нужен Python 3.10+ без пакетов.

В начале блока [x11.txt](x11.txt) указаны имя, координаты горячей точки и смещение рисунка в ячейке по X и Y. Точка означает прозрачность, B — чёрный, W — белый, X — инверсию. Сборка проверяет горячую точку и обе 128-байтные маски AND/XOR обратным декодированием всех пикселей. Порядок CUR и их контрольные суммы записываются в [cursors.rs](cursors.rs) для включения в `tools/system_art.rs` AgeNTOS.

| ID | Файл | Точка | Основа X11 |
| --- | --- | --- | --- |
| 32512 | NORMAL.CUR | 0, 0 | left_ptr |
| 32513 | IBEAM.CUR | 15, 16 | xterm |
| 32514 | WAIT.CUR | 16, 16 | watch |
| 32515 | CROSS.CUR | 15, 16 | crosshair |
| 32516 | UP.CUR | 7, 0 | center_ptr |
| 32640 | SIZE.CUR | 14, 16 | fleur |
| 32641 | ICON.CUR | 8, 8 | icon + left_ptr |
| 32642 | SIZENWSE.CUR | 7, 6 | top_left_corner |
| 32643 | SIZENESW.CUR | 24, 6 | зеркальная версия SIZENWSE |
| 32644 | SIZEWE.CUR | 17, 8 | double_arrow |
| 32645 | SIZENS.CUR | 14, 10 | double_arrow |

## Значки Atlas 16

| ID значка | Файл | Роль Atlas 16 |
|---|---|---|
| 32512 | SAMPLE.ICO | window |
| 32513 | HAND.ICO | cross |
| 32514 | QUES.ICO | help |
| 32515 | BANG.ICO | warning |
| 32516 | NOTE.ICO | info |

Имена и контрольные суммы значков для сборки LiveCD хранятся
в `tools/system_art.rs` основного репозитория AgeNTOS.
