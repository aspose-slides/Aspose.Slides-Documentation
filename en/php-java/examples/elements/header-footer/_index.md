---
title: HeaderFooter
type: docs
weight: 220
url: /php-java/examples/elements/header-footer/
keywords:
- header footer
- add header footer
- update header footer
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Control headers and footers in PHP with Aspose.Slides: add or edit date/time, slide numbers, and footer text, show or hide placeholders across PPT, PPTX and ODP."
---

Shows how to add footers and update date and time placeholders using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Footer**

Add text to the footer area of a slide and make it visible.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addHeaderFooter() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $manager = $slide->getHeaderFooterManager();
        $manager->setFooterVisibility(true);
        $manager->setFooterText("My footer");

        $presentation->save(__DIR__ . '/footer.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addHeaderFooter();
```

## **Update Date and Time**

Modify the date and time placeholder on a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function updateDateTime() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $manager = $slide->getHeaderFooterManager();
        $manager->setDateTimeVisibility(true);
        $manager->setDateTimeText("01/01/2024");

        $presentation->save(__DIR__ . '/datetime.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

updateDateTime();
```
