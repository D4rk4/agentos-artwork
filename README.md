# AgeNTOS Artwork

![AgeNTOS над городом с пальмами и полосатым солнцем](brand/examples/cover.png)

**Одна система для человека и агента.** Здесь собраны оригинальная графика AgeNTOS, её исходники и правила оформления.

| Что нужно | Куда перейти |
| --- | --- |
| Выбрать логотип, фон и размер | [Руководство по стилю](brand/) · [Все версии знака](brand/assets/) |
| Написать текст интерфейса или описание проекта | [Примеры на русском и английском](brand/voice.md) |
| Подготовить материал с помощью модели | [Инструкции и примеры заданий](AGENTS.md) · [Параметры JSON](brand/brand.json) |
| Оформить запуск | [Текстовый выбор ядра, F8 и бутскрин](boot/retrowave/) |
| Оформить системный сбой в духе OS/2 | [TRAP и STOP](trap/) |
| Подобрать значок рабочего стола | [Atlas 16](icons/) · [Малые размеры](icons/preview/small.png) · [Крупные размеры](icons/preview/large.png) |

Для проверки фирменной графики выполните `python3 brand/build.py --check` в корне репозитория. Нужен Python 3.10+ без сторонних пакетов. Сборка значков описана [отдельно](icons/README.md).

## Сравнение значков Atlas 16

![Atlas 16 at 128 pixels](icons/preview/large.png)

![Small icon comparison](icons/preview/small.png)

[Startup artwork](boot/) contains the AgeNTOS boot screen, animated activity strip and diagnostic font.
[System artwork](system/) contains the Win16 stock cursors and icons, their generators and hotspot table.
