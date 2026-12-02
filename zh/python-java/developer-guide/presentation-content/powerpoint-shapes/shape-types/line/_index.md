---
title: 在 Python via Java 中向演示文稿添加线形状
linktitle: 线条
type: docs
weight: 50
url: /zh/python-java/line/
keywords:
- 线
- 创建线
- 添加线
- 普通线
- 配置线
- 自定义线
- 虚线样式
- 箭头
- PowerPoint
- 演示文稿
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python via Java 在 Python 中向 PowerPoint 幻灯片添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for Python via Java 允许您在 PowerPoint 幻灯片上绘制线条并在 Python 中进行格式设置。下面的示例使用相同的水平线来展示如何设置其位置和长度，以及其笔画和箭头如何改变外观。

## **创建普通线条**

使用[addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape)和[ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line)在第一张幻灯片上绘制一条线。该线从左边缘起 50 点、从顶部起 150 点。宽度为 300 点且高度为零，使其水平向右延伸。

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

## **创建带箭头的线条**

使用[getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat)来设置线条样式并独立设置其端点。在本例中，左端用一个短椭圆标记，右端则是一个指向右侧的长三角形箭头。紫褐色笔画宽度为 10 点，两个细条之间有一条粗条，并采用重复的点划线模式。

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

## **比较箭头宽度**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) 设置线条的粗细（单位为点）。在每一端，箭头样式决定形状，长度决定沿线的大小，宽度决定横跨线的大小。[setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) 和 [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) 均从 [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/) 中取得预定义的相对大小：`Narrow`、`Medium` 或 `Wide`。在每一端选择要格式化的可见箭头样式。使用 `None` 时，宽度设置在该端没有可见效果。

此示例绘制了四条 6 点粗的线，使用中等长度的三角形箭头。仅改变箭头宽度。最后一条线将窄的起始箭头与宽的结束箭头组合在一起。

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

从上到下，PowerPoint 显示了两个窄箭头、两个中等箭头、两个宽箭头，以及一个左侧窄箭头与右侧宽箭头的组合。

![四条等厚度的水平线，起始和结束箭头宽度不同](arrowhead-widths.png)

## **常见问题**

**如何在形状移动时保持线条附着？**

使用[Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/)并[将其端点附加到形状](/slides/zh/python-java/connector/)。普通线在形状移动时会保持在原位。

**如何读取 PowerPoint 在线条继承主题设置时显示的线条格式？**

读取[effective properties](/slides/zh/python-java/shape-effective-properties/)。[LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) 返回解析后的笔画设置，包括有效的填充设置。

**我能阻止用户移动或调整线条大小吗？**

可以。使用[getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock)来[锁定移动、调整大小或两者](/slides/zh/python-java/applying-protection-to-presentation/)。