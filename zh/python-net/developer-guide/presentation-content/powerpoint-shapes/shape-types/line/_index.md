---
title: 在 Python 中向演示文稿添加线形状
linktitle: 线条
type: docs
weight: 50
url: /zh/python-net/line/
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
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python via .NET 在 Python 中向 PowerPoint 幻灯片添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for Python via .NET 允许您在 PowerPoint 幻灯片上绘制线条并在 Python 中对其进行格式化。下面的示例使用相同的水平线来展示如何设置其位置和长度，以及其线条和箭头如何改变外观。

## **创建普通线条**

使用 [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) 与 [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) 在第一张幻灯片上绘制一条线。该线条从左边缘起始 50 点，距顶部 150 点。宽度为 300 点且高度为零，使其水平向右延伸。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **创建带箭头的线条**

使用 [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) 为线条设置样式并独立设置其端点。在本例中，左端用一个短椭圆标记，右端有一个长三角形箭头指向右侧。深红色线条宽度为 10 点，在线条两侧的细线之间有一条粗线，并且使用循环的点划线模式。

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

## **比较箭头宽度**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) 设置线条的粗细（单位为点）。在每个端点，箭头样式决定形状，length 设置沿线的大小，width 设置横跨线条的大小。[begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) 和 [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) 均从 [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/) 获取预定义的相对尺寸：`NARROW`、`MEDIUM` 或 `WIDE`。在每个需要格式化的端点选择可见的箭头样式。使用 `NONE` 时，该端的宽度设置不会产生可见效果。

此示例绘制了四条 6 点的线条，使用中等长度的三角形箭头。仅更改箭头宽度。最后一条线使用窄起始箭头和宽结束箭头的组合。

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

从上到下，PowerPoint 显示了两个窄箭头、两个中等箭头、两个宽箭头，以及一个左侧窄箭头与右侧宽箭头的组合。

![等粗细水平四线，各自不同的起始和结束箭头宽度](arrowhead-widths.png)

## **常见问题**

**如何让线条在形状移动时保持连接？**

使用 [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) 并 [将其端点附加到形状](/slides/zh/python-net/connector/)。普通线条在形状移动时保持原位。

**如何读取 PowerPoint 在线条继承主题设置时显示的线条格式？**

读取 [有效属性](/slides/zh/python-net/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) 为您提供解析后的线条设置，[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) 为您提供解析后的填充设置。

**我可以阻止用户移动或调整线条大小吗？**

可以。使用 [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) 来 [锁定移动、调整大小或两者](/slides/zh/python-net/applying-protection-to-presentation/)。