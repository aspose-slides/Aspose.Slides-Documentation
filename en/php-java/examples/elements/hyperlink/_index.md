---
title: Hyperlink
type: docs
weight: 130
url: /php-java/examples/elements/hyperlink/
keywords:
- hyperlink
- add hyperlink
- access hyperlink
- remove hyperlink
- update hyperlink
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Add, edit, and remove hyperlinks in PHP with Aspose.Slides: link text, shapes, slides, URLs and email; set targets and actions for PPT, PPTX and ODP."
---

Demonstrates adding, accessing, removing, and updating hyperlinks on shapes using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Hyperlink**

Create a rectangle shape with a hyperlink pointing to an external website.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Hyperlink;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

function addHyperlink() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 50, 50, 150, 50);
        $shape->getTextFrame()->setText("Aspose");

        $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
        $portion = $paragraph->getPortions()->get_Item(0);
        $portion->getPortionFormat()->setHyperlinkClick(new Hyperlink("https://www.aspose.com"));

        $presentation->save(__DIR__ . '/hyperlink.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addHyperlink();
```

## **Access a Hyperlink**

Read hyperlink information from a shape's text portion.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessHyperlink() {
    $presentation = new Presentation(__DIR__ . '/fixtures/hyperlink.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape contains the hyperlink.
        $shape = $slide->getShapes()->get_Item(0);

        $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
        $portion = $paragraph->getPortions()->get_Item(0);
        $hyperlink = $portion->getPortionFormat()->getHyperlinkClick();
        $value = java_values($hyperlink->getExternalUrl());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessHyperlink.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessHyperlink();
```

## **Remove a Hyperlink**

Clear the hyperlink from a shape's text.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeHyperlink() {
    $presentation = new Presentation(__DIR__ . '/fixtures/hyperlink.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape contains the hyperlink.
        $shape = $slide->getShapes()->get_Item(0);

        $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
        $portion = $paragraph->getPortions()->get_Item(0);
        $portion->getPortionFormat()->setHyperlinkClick(null);

        $presentation->save(__DIR__ . '/hyperlink_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeHyperlink();
```

## **Update a Hyperlink**

Change the target of an existing hyperlink. Use `HyperlinkManager` to modify text that already contains a hyperlink, which mimics how PowerPoint updates hyperlinks safely.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function updateHyperlink() {
    $presentation = new Presentation(__DIR__ . '/fixtures/hyperlink.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape contains the hyperlink.
        $shape = $slide->getShapes()->get_Item(0);

        $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
        $portion = $paragraph->getPortions()->get_Item(0);

        // Changing a hyperlink inside existing text should be done via
        // HyperlinkManager rather than setting the property directly.
        // This mimics how PowerPoint safely updates hyperlinks.
        $portion->getPortionFormat()->getHyperlinkManager()->setExternalHyperlinkClick("https://new.example.com");

        $presentation->save(__DIR__ . '/hyperlink_updated.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

updateHyperlink();
```
