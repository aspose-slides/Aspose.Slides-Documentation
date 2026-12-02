---
title: 在 Java 中向演示文稿添加线形状
linktitle: 线
type: docs
weight: 50
url: /zh/java/line/
keywords:
- 线
- 创建线条
- 添加线条
- 普通线条
- 配置线条
- 自定义线条
- 虚线样式
- 箭头
- PowerPoint
- 演示文稿
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Java 在 Java 中向 PowerPoint 幻灯片添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for Java 允许您在 PowerPoint 幻灯片上绘制直线并在 Java 中对其进行格式设置。下面的示例使用相同的水平线演示如何设置其位置和长度，以及如何通过笔画和箭头形状改变外观。

## **创建普通直线**

使用 [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) 与 [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) 在第一张幻灯片上绘制一条直线。该直线距左边缘 50 点，距顶部 150 点。宽度为 300 点且高度为零，使其水平向右延伸。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **创建带箭头的直线**

使用 [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) 为直线设置样式，并分别设置其端点。在本示例中，左端以短椭圆标记，右端以长三角形箭头指向右侧。棕红色笔画宽度为 10 点，包含两条细条之间的一条粗条，并使用重复的点划线模式。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **比较箭头宽度**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) 设置线条的粗细（单位为点）。每个端点的箭头样式决定形状，长度决定沿线的尺寸，宽度决定横向的尺寸。[setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) 和 [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) 均接受来自 [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) 的预定义相对大小：`Narrow`、`Medium` 或 `Wide`。在每个需要格式化的端点选择可见的箭头样式。使用 `None` 时，宽度设置在该端点没有可见效果。

此示例绘制了四条 6 点粗的直线，均使用中等长度的三角形箭头。仅改变箭头宽度。最后一条直线将窄的起始箭头与宽的结束箭头组合。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

从上到下，PowerPoint 显示两个窄箭头、两个中等箭头、两个宽箭头，以及一个左侧窄箭头搭配右侧宽箭头的组合。

![四条等粗细的水平线，起点和终点箭头宽度不同](arrowhead-widths.png)

## **常见问题**

**如何在形状移动时保持直线仍然附着在形状上？**

使用 [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) 并 [将其端点附加到形状](/slides/zh/java/connector/)。普通直线在形状移动时仍保持位置不变。

**当直线继承主题设置时，如何读取 PowerPoint 显示的直线格式信息？**

读取 [effective properties](/slides/zh/java/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) 提供解析后的笔画设置，[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) 提供解析后的填充设置。

**我可以阻止用户移动或调整直线的大小吗？**

可以。使用 [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) 来 [锁定移动、大小调整或两者](/slides/zh/java/applying-protection-to-presentation/)。