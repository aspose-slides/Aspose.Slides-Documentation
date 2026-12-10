---
title: ActiveX
type: docs
weight: 200
url: /php-java/examples/elements/activex/
keywords:
- ActiveX
- ActiveX control
- add ActiveX
- access ActiveX
- remove ActiveX
- ActiveX properties
- code examples
- PowerPoint
- presentation
- PHP
- Aspose.Slides
description: "Learn how to find, edit, and remove ActiveX controls in PHP with Aspose.Slides, including property updates for PowerPoint presentations."
---

Demonstrates how to add, access, remove, and configure ActiveX controls in a presentation using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add an ActiveX Control**

Insert a new ActiveX control.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\ControlType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addActiveX() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Add a new ActiveX control.
        $control = $slide->getControls()->addControl(ControlType::WindowsMediaPlayer, 50, 50, 100, 50);

        $presentation->save(__DIR__ . '/activex.pptm', SaveFormat::Pptm);
    } finally {
        // Dispose the presentation.
        $presentation->dispose();
    }
}

addActiveX();
```

## **Access an ActiveX Control**

Read information from the first ActiveX control on the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessActiveX() {
    $presentation = new Presentation(__DIR__ . '/fixtures/activex.pptm');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first ActiveX control.
        $control = $slide->getControls()->get_Item(0);

        $value = java_values($control->getName());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessActiveX.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        // Dispose the presentation.
        $presentation->dispose();
    }
}

accessActiveX();
```

## **Remove an ActiveX Control**

Delete an existing ActiveX control from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeActiveX() {
    $presentation = new Presentation(__DIR__ . '/fixtures/activex.pptm');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        if (java_values($slide->getControls()->size()) > 0) {
            // Remove the first ActiveX control.
            $slide->getControls()->removeAt(0);
        }

        $presentation->save(__DIR__ . '/activex_removed.pptm', SaveFormat::Pptm);
    } finally {
        // Dispose the presentation.
        $presentation->dispose();
    }
}

removeActiveX();
```

## **Set ActiveX Properties**

Configure several ActiveX properties.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function setActiveXProperties() {
    $presentation = new Presentation(__DIR__ . '/fixtures/activex.pptm');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first control is the one we added.
        $control = $slide->getControls()->get_Item(0);

        // Configure properties.
        $control->getProperties()->set_Item("Caption", "Click Me");
        $control->getProperties()->set_Item("Enabled", "true");

        $presentation->save(__DIR__ . '/activex_properties.pptm', SaveFormat::Pptm);
    } finally {
        // Dispose the presentation.
        $presentation->dispose();
    }
}

setActiveXProperties();
```
