---
title: Добавить линейные фигуры в презентации на .NET
linktitle: Линия
type: docs
weight: 50
url: /ru/net/line/
keywords:
- линия
- создать линию
- добавить линию
- обычная линия
- настроить линию
- кастомизировать линию
- стиль штриха
- наконечник стрелки
- PowerPoint
- презентация
- .NET
- C#
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint в C# с помощью Aspose.Slides for .NET. Настройте ширину линии, шаблоны штрихов, цвета и кончики стрелок."
---
## **Обзор**

Aspose.Slides for .NET позволяет рисовать линии на слайдах PowerPoint и форматировать их на C#. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её положение и длина, а также как её обводка и стрелки изменяют внешний вид.

## **Создать простую линию**

Используйте [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) с [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) для рисования линии на первом слайде. Линия начинается на 50 пунктов от левого края и на 150 пунктов от верхнего. Ширина 300 пунктов и высота 0 делают её горизонтальной вправо.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Создать линию со стрелкой**

Используйте [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) для стилизации линии и независимой установки её конечных точек. В этом примере короткое овальное обозначение отмечает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Бордовая обводка шириной 10 пунктов, с толстой полосой между двумя тонкими и повторяющимся пунктирно-точечным шаблоном.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Сравнить ширины наконечников стрелок**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) задаёт толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт его размер вдоль линии, а ширина — размер поперек линии. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) и [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) принимают предопределённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника для каждого конца, который хотите отформатировать. При `None` настройка ширины не оказывает видимого эффекта на этом конце.

В этом примере рисуются четыре линии по 6 пунктов с треугольными наконечниками средней длины. Меняются только ширины наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

Сверху вниз PowerPoint отображает два узких наконечника, два средних, два широких и узкий левый наконечник, сочетающийся с широким правым.

![Четыре горизонтальные линии одинаковой толщины с разными ширинами начальных и конечных наконечников стрелок](arrowhead-widths.png)

## **Часто задаваемые вопросы**

**Как заставить линию оставаться привязанной к фигурам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) и [привяжите его конечные точки к фигурам](/slides/ru/net/connector/). Простая линия остаётся на месте, когда фигуры перемещаются.

**Как прочитать форматирование линии, которое PowerPoint отображает, когда линия наследует параметры темы?**

Прочитайте [effective properties](/slides/ru/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) предоставляет полученные настройки обводки, а [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) — полученные настройки заливки.

**Можно ли запретить пользователям перемещать или менять размер линии?**

Да. Используйте [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) для [блокировки перемещения, изменения размеров или и того, и другого](/slides/ru/net/applying-protection-to-presentation/).