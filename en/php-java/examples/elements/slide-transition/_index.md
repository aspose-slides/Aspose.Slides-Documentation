---
title: SlideTransition
type: docs
weight: 110
url: /php-java/examples/elements/slide-transition/
keywords:
- slide transition
- add slide transition
- access slide transition
- remove slide transition
- transition duration
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Control slide transitions in PHP with Aspose.Slides: choose types, speed, sound, and timing to polish presentations in PPT, PPTX and ODP."
---

Demonstrates applying slide transition effects and timings with **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Slide Transition**

Apply a fade transition effect to the first slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

function addSlideTransition() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Apply a fade transition.
        $slide->getSlideShowTransition()->setType(TransitionType::Fade);

        $presentation->save(__DIR__ . '/slide_transition.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addSlideTransition();
```

## **Access a Slide Transition**

Read the transition type assigned to a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessSlideTransition() {
    $presentation = new Presentation(__DIR__ . '/fixtures/slide_transition.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the transition type.
        $type = $slide->getSlideShowTransition()->getType();
        $value = java_values($type);
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessSlideTransition.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessSlideTransition();
```

## **Remove a Slide Transition**

Clear any transition effect by setting the type to `None`.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

function removeSlideTransition() {
    $presentation = new Presentation(__DIR__ . '/fixtures/slide_transition.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Remove transition by setting none.
        $slide->getSlideShowTransition()->setType(TransitionType::None);

        $presentation->save(__DIR__ . '/slide_transition_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeSlideTransition();
```

## **Set Transition Duration**

Specify how long the slide is displayed before advancing automatically.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function setTransitionDuration() {
    $presentation = new Presentation(__DIR__ . '/fixtures/slide_transition.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $slide->getSlideShowTransition()->setAdvanceOnClick(true);
        $slide->getSlideShowTransition()->setAdvanceAfterTime(2000); // in milliseconds.

        $presentation->save(__DIR__ . '/slide_transition_duration.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

setTransitionDuration();
```
