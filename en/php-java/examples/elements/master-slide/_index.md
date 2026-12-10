---
title: Master Slide
type: docs
weight: 30
url: /php-java/examples/elements/master-slide/
keywords:
- master slide
- add master slide
- access master slide
- remove master slide
- unused master slide
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Manage master slides in PHP with Aspose.Slides: create, edit, clone, and format themes, backgrounds, placeholders to unify slides in PowerPoint and OpenDocument."
---

Master slides form the top level of the slide inheritance hierarchy in PowerPoint. A **master slide** defines common design elements such as backgrounds, logos, and text formatting. **Layout slides** inherit from master slides, and **normal slides** inherit from layout slides.

This article demonstrates how to create, modify, and manage master slides using Aspose.Slides for PHP via Java.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Master Slide**

This example shows how to create a new master slide by cloning the default one.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addMasterSlide() {
    $presentation = new Presentation();
    try {
        // Clone the default master slide.
        $defaultMasterSlide = $presentation->getMasters()->get_Item(0);
        $newMasterSlide = $presentation->getMasters()->addClone($defaultMasterSlide);

        $presentation->save(__DIR__ . '/master_slide.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addMasterSlide();
```

> 💡 **Tip 1:** Master slides provide a way to apply consistent branding or shared design elements across all slides. Any changes made to the master will automatically reflect on dependent layout and normal slides.

> 💡 **Tip 2:** Any shapes or formatting added to a master slide are inherited by layout slides and, in turn, all normal slides using those layouts.
> The image below illustrates how a text box added on a master slide is automatically rendered on the final slide.

![Master Inheritance Example](master-slide-banner.png)

## **Access a Master Slide**

You can access master slides using the `Presentation::getMasters` method. Here’s how to retrieve and work with them:

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessMasterSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/master_slide.pptx');
    try {
        // Access the first master slide.
        $firstMasterSlide = $presentation->getMasters()->get_Item(0);
        $value = java_values($firstMasterSlide->getLayoutSlides()->size());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessMasterSlide.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessMasterSlide();
```

## **Remove a Master Slide**

Master slides can be removed either by index or by reference.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeMasterSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/master_slide.pptx');
    try {
        // The original master at index 0 is in use. Remove the unused clone.
        $masters = $presentation->getMasters();
        $masters->removeAt(1);

        // The collection also accepts a master object. Create and remove another unused clone.
        $unused = $masters->addClone($masters->get_Item(0));
        $masters->remove($unused);

        $presentation->save(__DIR__ . '/master_slide_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeMasterSlide();
```

## **Remove Unused Master Slides**

Some presentations contain master slides that are not in use. Removing these slides can help reduce file size.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeUnusedMasterSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/master_slide.pptx');
    try {
        // Remove all unused master slides (even those marked as Preserve).
        $presentation->getMasters()->removeUnused(true);

        $presentation->save(__DIR__ . '/master_slides_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeUnusedMasterSlide();
```

> ⚙️ **Tip:** Use `removeUnused(true)` to clean up unused master slides and minimize the presentation size.
