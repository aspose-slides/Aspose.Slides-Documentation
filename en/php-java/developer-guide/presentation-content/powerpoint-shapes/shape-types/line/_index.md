---
title: Add Line Shapes to Presentations in PHP
linktitle: Line
type: docs
weight: 50
url: /php-java/line/
keywords:
- line
- create line
- add line
- plain line
- configure line
- customize line
- dash style
- arrowhead
- PowerPoint
- presentation
- PHP
- Aspose.Slides
description: "Add horizontal lines and arrows to PowerPoint slides in PHP with Aspose.Slides for PHP via Java. Customize line width, dash patterns, colors, and arrowheads."
---

## **Overview**

Aspose.Slides for PHP via Java lets you draw lines on PowerPoint slides and format them in PHP. The examples below use the same horizontal line to show how its position and length are set and how its stroke and arrowheads change its appearance.

## **Create a Plain Line**

Use [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) with [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) to draw a line on the first slide. The line starts 50 points from the left edge and 150 points from the top. A width of 300 points and a height of zero make it extend horizontally to the right.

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

## **Create an Arrow-Shaped Line**

Use [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) to style the line and set its endpoints independently. In this example, a short oval marks the left end and a long triangular arrowhead points to the right. The maroon stroke is 10 points wide, with a thick stripe between two thin stripes and a repeating dash-dot pattern.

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

## **Compare Arrowhead Widths**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) sets the thickness of the line in points. At each end, the arrowhead style determines the shape, the length sets its size along the line, and the width sets its size across the line. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) and [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) each take a predefined relative size from [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, or `Wide`. Select a visible arrowhead style at each end you want to format. With `None`, the width setting has no visible effect at that end.

This example draws four 6-point lines with medium-length triangular arrowheads. Only the arrowhead widths change. The last line combines a narrow starting arrowhead with a wide ending arrowhead.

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

From top to bottom, PowerPoint shows two narrow arrowheads, two medium arrowheads, two wide arrowheads, and a narrow left arrowhead paired with a wide right arrowhead.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**How can I make a line stay attached to shapes when they move?**

Use a [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) and [attach its endpoints to the shapes](/slides/php-java/connector/). A plain line stays in place when the shapes move.

**How can I read the line formatting that PowerPoint displays when a line inherits theme settings?**

Read the [effective properties](/slides/php-java/shape-effective-properties/). Call [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) on the line format to read the resolved stroke settings, then read its fill format for the resolved fill settings.

**Can I prevent users from moving or resizing a line?**

Yes. Use [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) to [lock movement, resizing, or both](/slides/php-java/applying-protection-to-presentation/).
