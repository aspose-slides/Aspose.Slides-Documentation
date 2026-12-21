---
title: Export PowerPoint Shapes to SVG in PHP
linktitle: Shape Export to SVG
type: docs
weight: 20
url: /php-java/export-shape-to-svg/
keywords:
- export shape
- shape to SVG
- SVG image
- vector graphics
- PowerPoint
- OpenDocument
- PHP
- Aspose.Slides
description: "Export a single PowerPoint shape to an SVG file or stream with Aspose.Slides for PHP via Java."
---

## **Overview**

To reuse a PowerPoint diagram or icon on a web page, you can export it as a separate SVG image with Aspose.Slides for PHP via Java. Vector elements stay sharp as the image scales. If you need a fixed-size PNG or JPEG preview, [create a shape thumbnail](/slides/php-java/create-shape-thumbnails/) instead.

## **Export a Shape to SVG**

[writeAsSvg](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#writeAsSvg) writes one shape's rendered content to a stream. The result contains the shape, not the entire slide background or neighboring shapes.

The example opens `input.pptx`, selects the first shape in the collection returned by [getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getShapes) on slide 1, and calls [Shape::writeAsSvg](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#writeAsSvg) to save it to `shape.svg`. If slide 1 has no shapes, the example prints a message and skips file creation.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    if (java_values($slide->getShapes()->size()) === 0) {
        echo "Slide 1 does not contain a shape to export." . PHP_EOL;
    } else {
        $shape = $slide->getShapes()->get_Item(0);
        $svgStream = null;
        try {
            $svgStream = new Java("java.io.FileOutputStream", "shape.svg");
            $shape->writeAsSvg($svgStream);
        } catch (JavaException $exception) {
            echo "The SVG file could not be written: " . $exception->getMessage() . PHP_EOL;
        } finally {
            if ($svgStream !== null && !java_is_null($svgStream)) {
                $svgStream->close();
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Keep the presentation open while rendering. The output depends on the shape's formatting and on resources such as fonts and images. If you need the whole composition, [export the whole slide to SVG](/slides/php-java/render-a-slide-as-an-svg-image/). The caller owns the stream and must close it.

## **FAQ**

**How do I choose which shape to export?**

Index `0` selects the backmost shape on the slide. If the stacking order can change, [find the shape by name](/slides/php-java/shape-management/#identify-and-find-shapes) before exporting it.

**Can I use the SVG without creating a file?**

Yes. Use the PHP/Java Bridge to pass a Java [ByteArrayOutputStream](https://docs.oracle.com/javase/8/docs/api/java/io/ByteArrayOutputStream.html) to the same method. After export, call [toByteArray](https://docs.oracle.com/javase/8/docs/api/java/io/ByteArrayOutputStream.html#toByteArray--) to get the SVG data.
