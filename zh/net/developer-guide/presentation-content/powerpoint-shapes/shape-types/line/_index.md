---
title: 在 .NET 中向演示文稿添加线形状
linktitle: 线
type: docs
weight: 50
url: /zh/net/line/
keywords:
- 线条
- 创建线条
- 添加线条
- 普通线条
- 配置线条
- 自定义线条
- 虚线样式
- 箭头
- PowerPoint
- 演示文稿
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 在 C# 中向 PowerPoint 幻灯片添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for .NET 使您能够在 PowerPoint 幻灯片上绘制线条并在 C# 中对其进行格式化。下面的示例使用相同的水平线来展示如何设置其位置和长度，以及其笔画和箭头如何改变外观。

## **创建普通线**

使用 [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) 与 [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) 在第一页上绘制一条线。该线距左边缘 50 点，距顶部 150 点。宽度为 300 点且高度为零，使其水平向右延伸。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **创建带箭头的线**

使用 [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) 对线条进行样式设置，并独立设置其端点。在本例中，左端有一个短椭圆标记，右端有一个指向右侧的长三角形箭头。暗红色笔画宽度为 10 点，采用两条细条之间夹一条粗条的结构，并使用重复的点划线模式。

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

## **比较箭头宽度**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) 设置线条的粗细（以点为单位）。在每一端，箭头样式决定形状，长度决定沿线的尺寸，宽度决定横跨线的尺寸。[BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) 和 [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) 分别从 [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/) 中获取预定义的相对大小：`Narrow`、`Medium` 或 `Wide`。在每端选择要格式化的可见箭头样式。使用 `None` 时，该端的宽度设置没有可见效果。

此示例绘制了四条 6 点粗的线条，使用中等长度的三角形箭头。仅更改箭头宽度。最后一条线将窄起始箭头与宽结束箭头相结合。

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

从上到下，PowerPoint 显示了两个窄箭头、两个中等箭头、两个宽箭头，以及一个左侧窄箭头配合右侧宽箭头。

![四条等粗水平线，起始和结束箭头宽度不同](arrowhead-widths.png)

## **常见问题**

**如何在形状移动时保持线条附着？**

使用 [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) 并 [将其端点附加到形状](/slides/zh/net/connector/)。当形状移动时，普通线条保持在原位。

**如何读取 PowerPoint 在线条继承主题设置时显示的线条格式？**

读取 [有效属性](/slides/zh/net/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) 为您提供解析后的笔画设置，而 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) 为您提供解析后的填充设置。

**我能阻止用户移动或调整线条大小吗？**

可以。使用 [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) 来 [锁定移动、调整大小或两者](/slides/zh/net/applying-protection-to-presentation/)。