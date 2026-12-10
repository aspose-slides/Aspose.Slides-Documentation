---
title: Connector
type: docs
weight: 190
url: /php-java/examples/elements/connector/
keywords:
- connector
- add connector
- access connector
- remove connector
- reconnect shapes
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Draw and control connectors in PHP with Aspose.Slides: add, route, reroute, set connection points, arrows and styles to link shapes in PPT, PPTX and ODP."
---

Shows how to connect shapes with connectors and change their targets using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Connector**

Insert a connector shape between two points on the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

function addConnector() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $connector = $slide->Shapes->addConnector(ShapeType::BentConnector2, 0, 0, 100, 100);

        $presentation->save(__DIR__ . '/connector.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addConnector();
```

## **Access a Connector**

Retrieve the first connector shape added to a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessConnector() {
    $presentation = new Presentation(__DIR__ . '/fixtures/connector.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first connector on the slide.
        $firstConnector = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.Connector"))) {
                $firstConnector = $shape;
                break;
            }
        }
        $value = java_values($firstConnector->getShapeType());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessConnector.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessConnector();
```

## **Remove a Connector**

Delete a connector from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeConnector() {
    $presentation = new Presentation(__DIR__ . '/fixtures/connector.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is a connector.
        $connector = $slide->getShapes()->get_Item(0);

        $slide->getShapes()->remove($connector);

        $presentation->save(__DIR__ . '/connector_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeConnector();
```

## **Reconnect Shapes**

Attach a connector to two shapes by assigning start and end targets.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

function reconnectShapes() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $shape1 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, 50, 50);
        $shape2 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 50, 50);
        $connector = $slide->getShapes()->addConnector(ShapeType::BentConnector2, 0, 0, 100, 100);

        $connector->setStartShapeConnectedTo($shape1);
        $connector->setEndShapeConnectedTo($shape2);

        $presentation->save(__DIR__ . '/shapes_reconnected.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

reconnectShapes();
```
