---
title: Slide
type: docs
weight: 10
url: /php-java/examples/elements/slide/
keywords:
- slide
- add slide
- access slide
- slide index
- clone slide
- reorder slides
- remove slide
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Manage slides in PHP with Aspose.Slides: create, clone, reorder, hide, set backgrounds and size, apply transitions, and export for PowerPoint and OpenDocument."
---

This article provides a series of examples that demonstrate how to work with slides using **Aspose.Slides for PHP via Java**. You’ll learn how to add, access, clone, reorder, and remove slides using the `Presentation` class.

Each example below includes a brief explanation followed by a code snippet in PHP.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Slide**

To add a new slide, you must first select a layout. In this example, we use the `Blank` layout and add two empty slides to the presentation.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideLayoutType;

function addSlide() {
    $presentation = new Presentation();
    try {
        // Each slide is based on a layout, which itself is based on a master slide.
        // Use the Blank layout to create a new slide.
        $blankLayout = $presentation->getLayoutSlides()->getByType(SlideLayoutType::Blank);

        // Add two slides and identify each slide so the sample order is visible.
        $slides = $presentation->getSlides();
        $first = $slides->get_Item(0);
        $second = $slides->addEmptySlide($blankLayout);
        $third = $slides->addEmptySlide($blankLayout);
        foreach ([[$first, 'One'], [$second, 'Two'], [$third, 'Three']] as [$slide, $label]) {
            $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 30, 30, 150, 50);
            $shape->setName($label);
            $shape->addTextFrame($label);
        }

        $presentation->save(__DIR__ . '/slide.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addSlide();
```

> 💡 **Tip:** Each slide layout is derived from a master slide, which defines the overall design and placeholder structure. The image below illustrates how master slides and their associated layouts are organized in PowerPoint.

![Master and Layout Relationship](master-layout-slide.png)

## **Access Slides by Index**

You can access slides using their index.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/slide.pptx');
    try {
        // Access a slide by index.
        $firstSlide = $presentation->getSlides()->get_Item(0);
        $value = java_values($firstSlide->getSlideNumber());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessSlide.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessSlide();
```

## **Clone a Slide**

This example demonstrates how to clone an existing slide. The cloned slide is automatically added to the end of the slide collection.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

function cloneSlide() {
    // By default, the presentation contains one empty slide.
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);
        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 30, 30, 150, 50);
        $shape->setName('Clone');
        $shape->addTextFrame('Clone');

        // Clone the first slide; it will be added at the end of the presentation.
        $clonedSlide = $presentation->getSlides()->addClone($slide);

        // The cloned slide index is 1 (second slide in the presentation).
        $clonedSlideIndex = $presentation->getSlides()->indexOf($clonedSlide);

        $presentation->save(__DIR__ . '/slide_cloned.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

cloneSlide();
```

## **Reorder Slides**

You can change the order of slides by moving one to a new index. In this case, we move a slide to the first position.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function reorderSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/slide.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(1);

        // Move the slide to the first position (others shift down).
        $presentation->getSlides()->reorder(0, $slide);

        $presentation->save(__DIR__ . '/slide_reordered.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

reorderSlide();
```

## **Remove a Slide**

To remove a slide, simply reference it and call `remove`. This example removes slides by index and by reference.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeSlide() {
    $presentation = new Presentation(__DIR__ . '/fixtures/slide.pptx');
    try {
        // Remove a slide by index.
        $presentation->getSlides()->removeAt(0);

        // Remove a slide by reference.
        $slide = $presentation->getSlides()->get_Item(0);
        $presentation->getSlides()->remove($slide);

        $presentation->save(__DIR__ . '/slides_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeSlide();
```
