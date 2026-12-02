---
title: 在 PHP 中向演示文稿添加线形状
linktitle: 线
type: docs
weight: 50
url: /zh/php-java/line/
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
- PHP
- Aspose.Slides
description: "使用 Aspose.Slides for PHP via Java 在 PHP 中向 PowerPoint 幻灯片添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for PHP via Java 让您可以在 PowerPoint 幻灯片上绘制线条并在 PHP 中进行格式化。下面的示例使用相同的水平线来展示如何设置其位置和长度，以及其描边和箭头如何改变外观。

## **创建普通线条**

使用[addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) 与 [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) 在第一张幻灯片上绘制一条线。该线条左侧距边缘 50 磅，顶部距 150 磅。宽度为 300 磅且高度为零，使其水平向右延伸。

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **创建带箭头的线条**

使用[getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) 对线条进行样式设置并独立设置其端点。在本例中，左端有一个短椭圆标记，右端有一个指向右侧的长三角形箭头。暗红色描边宽度为 10 磅，两条细条之间有一条粗条，并且使用重复的虚线‑点线模式。

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **比较箭头宽度**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) 设置线条的粗细（以磅为单位）。在每个端点，箭头样式决定形状，长度设置沿线方向的尺寸，宽度设置横跨线条的尺寸。[setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) 和 [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) 均从 [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/) 中获取预定义的相对大小：`Narrow`、`Medium` 或 `Wide`。在每个端点选择要设置的可见箭头样式。若为 `None`，宽度设置在该端点没有可见效果。

本示例绘制了四条 6 磅的线段，使用中等长度的三角形箭头。仅更改了箭头的宽度。最后一条线将窄的起始箭头与宽的结束箭头相结合。

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

从上到下，PowerPoint 显示两个窄箭头、两个中等箭头、两个宽箭头，以及一个左侧窄箭头与右侧宽箭头组合。

![四条等厚度的水平线，起始和结束箭头宽度不同](arrowhead-widths.png)

## **常见问题**

**当形状移动时，如何让线条保持附着在形状上？**

使用[Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) 并[将其端点附加到形状](/slides/zh/php-java/connector/)。普通线在形状移动时保持不变。

**当线条继承主题设置时，如何读取 PowerPoint 显示的线条格式？**

阅读[effective properties](/slides/zh/php-java/shape-effective-properties/)。对线条格式调用[getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) 以读取已解析的描边设置，然后读取其填充格式以获取已解析的填充设置。

**我可以阻止用户移动或调整线条大小吗？**

可以。使用[getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) 来[锁定移动、调整大小或两者](/slides/zh/php-java/applying-protection-to-presentation/).