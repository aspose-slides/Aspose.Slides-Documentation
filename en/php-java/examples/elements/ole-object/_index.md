---
title: OleObject
type: docs
weight: 210
url: /php-java/examples/elements/ole-object/
keywords:
- OLE object
- add OLE object
- access OLE object
- remove OLE object
- update OLE object
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with OLE objects in PHP using Aspose.Slides: insert or update embedded files, set icons or links, extract content, control behavior for PPT, PPTX and ODP."
---

Demonstrates embedding a file as an OLE object and updating its data using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add an OLE Object**

Embed a PDF file into a presentation.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addOleObject() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $pdfData = new OleEmbeddedDataInfo(file_get_contents(__DIR__ . '/doc.pdf'), "pdf");
        $oleFrame = $slide->getShapes()->addOleObjectFrame(20, 20, 50, 50, $pdfData);

        $presentation->save(__DIR__ . '/ole_object.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addOleObject();
```

## **Access an OLE Object**

Retrieve the first OLE object frame on a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessOleObject() {
    $presentation = new Presentation(__DIR__ . '/fixtures/ole_object.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first OLE frame on the slide.
        $firstOleFrame = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.OleObjectFrame"))) {
                $firstOleFrame = $shape;
                break;
            }
        }
        $value = java_values($firstOleFrame->getEmbeddedData()->getEmbeddedFileExtension());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessOleObject.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessOleObject();
```

## **Remove an OLE Object**

Delete an embedded OLE object from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeOleObject() {
    $presentation = new Presentation(__DIR__ . '/fixtures/ole_object.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is the OLE frame.
        $oleFrame = $slide->getShapes()->get_Item(0);

        $slide->getShapes()->remove($oleFrame);

        $presentation->save(__DIR__ . '/ole_object_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeOleObject();
```

## **Update OLE Object Data**

Replace the data embedded in an existing OLE object.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function updateOleObjectData() {
    $presentation = new Presentation(__DIR__ . '/fixtures/ole_object.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is the OLE frame.
        $oleFrame = $slide->getShapes()->get_Item(0);

        $newData = new OleEmbeddedDataInfo(file_get_contents(__DIR__ . '/picture.png'), "png");
        $oleFrame->setEmbeddedData($newData);

        $presentation->save(__DIR__ . '/ole_object_updated.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

updateOleObjectData();
```
