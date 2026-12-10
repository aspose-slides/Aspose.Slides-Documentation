---
title: Section
type: docs
weight: 90
url: /php-java/examples/elements/section/
keywords:
- section
- slide section
- add section
- access section
- remove section
- rename section
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Manage slide sections in PHP with Aspose.Slides: create, rename, reorder easily, move slides between sections, and control visibility for PPT, PPTX and ODP."
---

Examples for managing presentation sections—add, access, remove, and rename them programmatically using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Section**

Create a section that starts at a specific slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addSection() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Specify the slide that marks the beginning of the section.
        $presentation->getSections()->addSection("New Section", $slide);

        $presentation->save(__DIR__ . '/section.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addSection();
```

## **Access a Section**

Read section information from a presentation.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessSection() {
    $presentation = new Presentation(__DIR__ . '/fixtures/section.pptx');
    try {
        // Access a section by index.
        $section = $presentation->getSections()->get_Item(0);
        $sectionName = $section->getName();
        $value = java_values($sectionName);
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessSection.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessSection();
```

## **Remove a Section**

Delete a previously added section.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeSection() {
    $presentation = new Presentation(__DIR__ . '/fixtures/section.pptx');
    try {
        $section = $presentation->getSections()->get_Item(0);

        // Remove the section.
        $presentation->getSections()->removeSection($section);

        $presentation->save(__DIR__ . '/section_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeSection();
```

## **Rename a Section**

Change the name of an existing section.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function renameSection() {
    $presentation = new Presentation(__DIR__ . '/fixtures/section.pptx');
    try {
        $section = $presentation->getSections()->get_Item(0);
        $section->setName("New Name");

        $presentation->save(__DIR__ . '/section_renamed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

renameSection();
```
