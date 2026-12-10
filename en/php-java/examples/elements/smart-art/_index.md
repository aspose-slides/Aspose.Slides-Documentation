---
title: SmartArt
type: docs
weight: 140
url: /php-java/examples/elements/smartart/
keywords:
- SmartArt
- add SmartArt
- access SmartArt
- remove SmartArt
- SmartArt layout
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Build and edit SmartArt in PHP with Aspose.Slides: add nodes, change layouts and styles, convert to shapes with precision, and export for PPT, PPTX and ODP."
---

Shows how to add SmartArt graphics, access them, remove them, and change layouts using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add SmartArt**

Insert a SmartArt graphic using one of the built-in layouts.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SmartArtLayoutType;

function addSmartArt() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $smart = $slide->getShapes()->addSmartArt(50, 50, 400, 300, SmartArtLayoutType::BasicProcess);

        $presentation->save(__DIR__ . '/smart_art.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addSmartArt();
```

## **Access SmartArt**

Retrieve the first SmartArt object on a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessSmartArt() {
    $presentation = new Presentation(__DIR__ . '/fixtures/smart_art.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first SmartArt on the slide.
        $firstSmartArt = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.SmartArt"))) {
                $firstSmartArt = $shape;
                break;
            }
        }
        $value = java_values($firstSmartArt->getLayout());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessSmartArt.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessSmartArt();
```

## **Remove SmartArt**

Delete a SmartArt shape from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeSmartArt() {
    $presentation = new Presentation(__DIR__ . '/fixtures/smart_art.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is a SmartArt.
        $smartArt = $slide->getShapes()->get_Item(0);

        $slide->getShapes()->remove($smartArt);

        $presentation->save(__DIR__ . '/smart_art_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeSmartArt();
```

## **Change SmartArt Layout**

Update the layout type of an existing SmartArt graphic.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SmartArtLayoutType;

function changeSmartArtLayout() {
    $presentation = new Presentation(__DIR__ . '/fixtures/smart_art.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is a SmartArt.
        $smartArt = $slide->getShapes()->get_Item(0);

        // Change the layout of the SmartArt.
        $smartArt->setLayout(SmartArtLayoutType::VerticalPictureList);

        $presentation->save(__DIR__ . '/smart_art_layout_changed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

changeSmartArtLayout();
```
