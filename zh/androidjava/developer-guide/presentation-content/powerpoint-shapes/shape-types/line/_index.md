---
title: 在 Android 上向演示文稿添加线形状
linktitle: 线
type: docs
weight: 50
url: /zh/androidjava/line/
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
- Android
- Java
- Aspose.Slides
description: "在 Android 上使用 Aspose.Slides for Android via Java 向 PowerPoint 幻灯片添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for Android via Java 允许您在 PowerPoint 幻灯片上绘制线条并在 Java 中对其进行格式化。下面的示例使用相同的水平线来展示如何设置其位置和长度以及如何通过笔画和箭头改变其外观。

## **创建普通线条**

使用 [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) 与 [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) 在第一张幻灯片上绘制一条线。该线从左边缘起 50 点、从顶部起 150 点。宽度为 300 点，高度为零，使其水平向右延伸。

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

## **创建箭头形线条**

使用 [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) 对线条进行样式设置并独立设置其端点。在本例中，左端有一个短椭圆，右端有一个长三角形箭头指向右侧。栗色笔画宽度为 10 点，在线条中有两条细纹之间的一条粗纹，并采用重复的点划线模式。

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

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) 设置线条的粗细（单位为点）。在每一端，箭头样式决定形状，长度决定沿线的尺寸，宽度决定横跨线的尺寸。[setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) 和 [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) 均从 [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/) 获取预定义的相对尺寸：`Narrow`、`Medium` 或 `Wide`。在每一端选择要格式化的可见箭头样式。使用 `None` 时，宽度设置在该端没有可见效果。

此示例绘制了四条 6 点粗的线段，箭头为中等长度的三角形。仅更改箭头宽度。最后一条线将窄的起始箭头与宽的结束箭头组合在一起。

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

从上到下，PowerPoint 显示了两个窄箭头、两个中等箭头、两个宽箭头，以及一个窄左箭头与宽右箭头的组合。

![四条等厚度的水平线，起始和结束箭头宽度不同](arrowhead-widths.png)

## **常见问题**

**如何在形状移动时保持线条附着？**

使用 [连接器](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) 和 [将其端点附着到形状](/slides/zh/androidjava/connector/)。当形状移动时，普通线条保持在原位。

**当线条继承主题设置时，如何读取 PowerPoint 显示的线条格式？**

阅读 [有效属性](/slides/zh/androidjava/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) 为您提供解析后的笔画设置，且 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) 为您提供解析后的填充设置。

**我可以阻止用户移动或调整线条大小吗？**

是的。使用 [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) 来 [锁定移动、大小调整或两者](/slides/zh/androidjava/applying-protection-to-presentation/)。