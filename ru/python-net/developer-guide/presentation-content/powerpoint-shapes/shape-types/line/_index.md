---
title: Добавить линейные формы в презентации на Python
linktitle: Линия
type: docs
weight: 50
url: /ru/python-net/line/
keywords:
- линия
- создать линию
- добавить линию
- простая линия
- настроить линию
- кастомизировать линию
- стиль штрихов
- наконечник стрелки
- PowerPoint
- презентация
- Python
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки в слайды PowerPoint на Python с помощью Aspose.Slides for Python via .NET. Настройте ширину линии, шаблоны пунктиров, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for Python via .NET позволяет рисовать линии на слайдах PowerPoint и форматировать их на Python. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её положение и длина, а также как её штрих и концы‑стрелки меняют внешний вид.

## **Создать простую линию**

Используйте [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) с [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) для рисования линии на первом слайде. Линия начинается на 50 пунктов от левого края и на 150 пунктов от вершины. Ширина 300 пунктов и высота, равная нулю, заставляют её протягиваться горизонтально вправо.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Создать линию со стрелкой**

Используйте [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) для стилизации линии и независимой установки её конечных точек. В этом примере короткая оваловая метка обозначает левый конец, а длинный треугольный наконечник‑стрелка указывает вправо. Бордовый контур имеет ширину 10 пунктов, с толстой полосой между двумя тонкими и повторяющимся шаблоном точка‑тире.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Сравнить ширины наконечников стрелки**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) задаёт толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт его размер вдоль линии, а ширина — размер поперёк линии. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) и [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) принимают предопределённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` или `WIDE`. Выберите видимый стиль наконечника для каждого конца, который хотите отформатировать. При `NONE` настройка ширины не оказывает видимого эффекта на этом конце.

В этом примере рисуются четыре линии толщиной 6 пунктов со средними треугольными наконечниками. Меняются только ширины наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным наконечником.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Сверху вниз PowerPoint показывает два узких наконечника, два средних наконечника, два широких наконечника и узкий левый наконечник в паре с широким правым.

![Четыре горизонтальные линии одинаковой толщины с разными ширинами начальных и конечных наконечников](arrowhead-widths.png)

## **Часто задаваемые вопросы**

**Как сделать так, чтобы линия оставалась привязанной к фигурам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) и [attach its endpoints to the shapes](/slides/ru/python-net/connector/). Обычная линия остаётся на месте, когда фигуры перемещаются.

**Как я могу прочитать форматирование линии, которое отображает PowerPoint, когда линия наследует настройки темы?**

Прочитайте [эффективные свойства](/slides/ru/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) предоставляет разрешённые настройки контура, а [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) предоставляет разрешённые настройки заливки.

**Могу ли я запретить пользователям перемещать или изменять размер линии?**

Да. Используйте [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) чтобы [заблокировать перемещение, изменение размера или и то, и другое](/slides/ru/python-net/applying-protection-to-presentation/).