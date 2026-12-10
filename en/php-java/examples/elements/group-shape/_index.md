---
title: GroupShape
type: docs
weight: 170
url: /php-java/examples/elements/group-shape/
keywords:
- group
- add group shape
- access group shape
- remove group shape
- ungroup shapes
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with group shapes in PHP using Aspose.Slides: create and ungroup, reorder child shapes, set transforms and bounds across PowerPoint and OpenDocument."
---

Examples for creating groups of shapes, accessing them, ungrouping, and removal using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Group Shape**

Create a group containing two basic shapes.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

function addGroupShape() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $group = $slide->getShapes()->addGroupShape();
        $group->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, 50, 50);
        $group->getShapes()->addAutoShape(ShapeType::Ellipse, 60, 0, 50, 50);

        $presentation->save(__DIR__ . '/group_shape.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addGroupShape();
```

## **Access a Group Shape**

Retrieve the first group shape from a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessGroupShape() {
    $presentation = new Presentation(__DIR__ . '/fixtures/group_shape.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first group shape on the slide.
        $firstGroup = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.GroupShape"))) {
                $firstGroup = $shape;
                break;
            }
        }
        $value = java_values($firstGroup->getShapes()->size());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessGroupShape.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessGroupShape();
```

## **Remove a Group Shape**

Delete a group shape from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeGroupShape() {
    $presentation = new Presentation(__DIR__ . '/fixtures/group_shape.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);
        
        // Assuming the first shape on the slide is a group shape.
        $group = $slide->getShapes()->get_Item(0);

        $slide->getShapes()->remove($group);

        $presentation->save(__DIR__ . '/group_shape_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeGroupShape();
```

## **Ungroup Shapes**

Move shapes out of a group container.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function ungroupShapes() {
    $presentation = new Presentation(__DIR__ . '/fixtures/group_shape.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is a group shape.
        $group = $slide->getShapes()->get_Item(0);

        // Clone each shape from the group and add it to the slide.
        $shapeCount = java_values($group->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $group->getShapes()->get_Item($index);
            $slide->getShapes()->addClone($shape);
        }

        $slide->getShapes()->remove($group);

        $presentation->save(__DIR__ . '/ungrouped_shapes.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

ungroupShapes();
```
