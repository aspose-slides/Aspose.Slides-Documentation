---
title: Picture
type: docs
weight: 50
url: /php-java/examples/elements/picture/
keywords:
- picture
- picture frame
- add picture
- access picture
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with pictures in PHP using Aspose.Slides: insert, replace, crop, compress, adjust transparency and effects, fill shapes, and export for PPT, PPTX and ODP."
---

Shows how to insert and access pictures using **Aspose.Slides for PHP via Java**. The examples below place an image on a slide, and then retrieve it.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Picture**

This code and inserts an image as a picture frame on the first slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

function addPicture() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $stream = new Java("java.io.FileInputStream", __DIR__ . '/image.png');
        try {
            $ppImage = $presentation->getImages()->addImage($stream);
        } finally {
            $stream->close();
        }

        // Insert a picture frame showing the image on the first slide.
        $slide->getShapes()->addPictureFrame(
            ShapeType::Rectangle, 50, 50, $ppImage->getWidth(), $ppImage->getHeight(), $ppImage);

        $presentation->save(__DIR__ . '/picture.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addPicture();
```

## **Access a Picture**

This example ensures a slide contains a picture frame and then accesses the first one it finds.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessPicture() {
    $presentation = new Presentation(__DIR__ . '/fixtures/picture.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first PictureFrame on the slide.
        $firstPictureFrame = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.PictureFrame"))) {
                $firstPictureFrame = $shape;
                break;
            }
        }
        $value = java_values($firstPictureFrame->getPictureFormat()->getPicture()->getImage()->getWidth());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessPicture.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessPicture();
```
