---
title: Layout Slide
type: docs
weight: 20
url: /php-java/examples/elements/layout-slide/
keywords:
- layout slide
- add layout slide
- access layout slide
- remove layout slide
- unused layout slide
- clone layout slide
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Use PHP to manage layout slides with Aspose.Slides: create, apply, clone, rename, and customize placeholders and themes in presentations for PPT, PPTX and ODP."
---

This article demonstrates how to work with **Layout Slides** in Aspose.Slides for PHP via Java. A layout slide defines the design and formatting inherited by normal slides. You can add, access, clone, and remove layout slides, as well as clean up unused ones to reduce presentation size.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Layout Slide**

You can create a custom layout slide to define reusable formatting. For example, you might add a text box that appears on all slides using this layout.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SlideLayoutType;

function addLayoutSlide() {
    $presentation = new Presentation();
    try {
        $masterSlide = $presentation->getMasters()->get_Item(0);

        // Add a custom layout that can be selected independently of the built-in blank layout.
        $layoutSlide = $presentation->getLayoutSlides()->add($masterSlide, SlideLayoutType::Custom, "Main layout");

        $presentation->save(__DIR__ . '/layout_slide.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addLayoutSlide();
```

> 💡 **Tip 1:** Layout slides act as templates for individual slides. You can define common elements once and reuse them across many slides.

> 💡 **Tip 2:** When you add shapes or text to a layout slide, all slides based on that layout will display this shared content automatically.
> The screenshot below shows two slides, each inheriting a text box from the same layout slide.

![Slides Inheriting Layout Content](layout-slide-result.png)


## **Access a Layout Slide**

Layout slides can be accessed by index or by layout type (e.g., `Blank`, `Title`, `SectionHeader`, etc.).

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SlideLayoutType;

function accessLayoutSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/layout_slide.pptx');
    try {
        // Access by index.
        $firstLayoutSlide = $presentation->getLayoutSlides()->get_Item(0);

        // Access by layout type.
        $blankLayoutSlide = $presentation->getLayoutSlides()->getByType(SlideLayoutType::Blank);
        $value = java_values($blankLayoutSlide->getLayoutType());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessLayoutSlide.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessLayoutSlide();
```

## **Remove a Layout Slide**

You can remove a specific layout slide if it's no longer needed.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SlideLayoutType;

function removeLayoutSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/layout_slide.pptx');
    try {
        // Get a layout slide by type and remove it.
        $layoutSlide = $presentation->getLayoutSlides()->getByType(SlideLayoutType::Custom);
        $presentation->getLayoutSlides()->remove($layoutSlide);

        $presentation->save(__DIR__ . '/layout_slide_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeLayoutSlide();
```

## **Remove Unused Layout Slides**

To reduce the presentation size, you may want to remove layout slides that are not used by any normal slides.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeUnusedLayoutSlides() {
    $presentation = new Presentation(__DIR__ . '/fixtures/layout_slide.pptx');
    try {
        // Automatically removes all layout slides not referenced by any slide.
        $presentation->getLayoutSlides()->removeUnused();

        $presentation->save(__DIR__ . '/layout_slides_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeUnusedLayoutSlides();
```

## **Clone a Layout Slide**

You can duplicate a layout slide using the `addClone` method.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SlideLayoutType;

function cloneLayoutSlides() {
    $presentation = new Presentation(__DIR__ . '/fixtures/layout_slide.pptx');
    try {
        // Get an existing layout slide by type.
        $blankLayoutSlide = $presentation->getLayoutSlides()->getByType(SlideLayoutType::Blank);

        // Clone the layout slide to the end of the layout slide collection.
        $clonedLayoutSlide = $presentation->getLayoutSlides()->addClone($blankLayoutSlide);

        $presentation->save(__DIR__ . '/layout_slide_cloned.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

cloneLayoutSlides();
```

> ✅ **Summary:** Layout slides are powerful tools for managing consistent formatting across slides. Aspose.Slides allows full control over creating, managing, and optimizing layout slides.
