---
title: Добавление линейных фигур в презентации на Python через Java
linktitle: Линия
type: docs
weight: 50
url: /ru/python-java/line/
keywords:
- линия
- создать линию
- добавить линию
- простая линия
- настроить линию
- кастомизировать линию
- стиль пунктирной линии
- стрелка
- PowerPoint
- презентация
- Python
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint в Python с помощью Aspose.Slides for Python via Java. Настраивайте толщину линии, стили пунктиров, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for Python via Java позволяет рисовать линии на слайдах PowerPoint и форматировать их в Python. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы продемонстрировать, как задаются её позиция и длина, а также как её обводка и стрелки изменяют внешний вид.

## **Создать простую линию**

Используйте [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) с [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) для создания линии на первом слайде. Линия начинается на 50 пунктов от левого края и на 150 пунктов от верха. Ширина 300 пунктов и высота ноль заставляют её простираться горизонтально вправо.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Создать линию со стрелкой**

Используйте [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) для стилизации линии и независимого задания её конечных точек. В этом примере короткое овальное обозначение отмечает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Обводка марунового цвета толщиной 10 пунктов, с толстой полосой между двумя тонкими полосами и повторяющимся шаблоном тире-точка.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Сравнение ширины наконечников стрелок**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) устанавливает толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт его размер вдоль линии, а ширина — его размер поперёк линии. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) и [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) принимают предопределённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника на каждом конце, который хотите отформатировать. При `None` настройка ширины не оказывает видимого эффекта на этом конце.

В этом примере рисуются четыре линии толщиной 6 пунктов с треугольными наконечниками средней длины. Меняется только ширина наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным наконечником.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Сверху вниз PowerPoint отображает два узких наконечника, два средних наконечника, два широких наконечника и узкий левый наконечник, сочетаемый с широким правым наконечником.

![Четыре горизонтальные линии одинаковой толщины с разными начальными и конечными ширинами наконечников](arrowhead-widths.png)

## **Вопросы и ответы**

**Как сделать, чтобы линия оставалась прикреплённой к фигурам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) и [привязать её конечные точки к фигурам](/slides/ru/python-java/connector/). Простая линия остаётся на месте, когда фигуры перемещаются.

**Как прочитать форматирование линии, которое отображает PowerPoint, когда линия наследует параметры темы?**

Изучите [эффективные свойства](/slides/ru/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) возвращает разрешённые настройки обводки, включая эффективные настройки заливки.

**Могу ли я запретить пользователям перемещать или изменять размер линии?**

Да. Используйте [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) чтобы [заблокировать перемещение, изменение размера или оба действия](/slides/ru/python-java/applying-protection-to-presentation/).