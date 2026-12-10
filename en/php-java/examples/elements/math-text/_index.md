---
title: MathText
type: docs
weight: 160
url: /php-java/examples/elements/math-text/
keywords:
- math text
- add math text
- access math text
- remove math text
- format math text
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with math text in PHP using Aspose.Slides: create and edit equations, fractions, radicals, scripts, formatting, and render results for PPT and PPTX."
---

Illustrates working with mathematical text shapes and formatting equations using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add Math Text**

Create a math shape containing a fraction and the Pythagorean formula.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\MathBlock;
use aspose\slides\MathematicalText;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addMathText() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Add a Math shape to the slide.
        $mathShape = $slide->getShapes()->addMathShape(0, 0, 720, 150);

        // Access the math paragraph.
        $paragraph = $mathShape->getTextFrame()->getParagraphs()->get_Item(0);
        $portion = $paragraph->getPortions()->get_Item(0);
        $mathParagraph = $portion->getMathParagraph();

        // Add a simple fraction: x / y.
        $fraction = (new MathematicalText("x"))->divide("y");
        $mathParagraph->add(new MathBlock($fraction));

        // Add equation: c² = a² + b².
        $mathBlock = (new MathematicalText("c"))
            ->setSuperscript("2")
            ->join("=")
            ->join((new MathematicalText("a"))->setSuperscript("2"))
            ->join("+")
            ->join((new MathematicalText("b"))->setSuperscript("2"));
        $mathParagraph->add($mathBlock);

        $presentation->save(__DIR__ . '/math_text.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addMathText();
```

## **Access Math Text**

Locate a shape that contains a math paragraph on the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessMathText() {
    $presentation = new Presentation(__DIR__ . '/fixtures/math_text.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Find the first shape that contains a math paragraph.
        $mathShape = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            if (java_instanceof($shape, java("com.aspose.slides.AutoShape"))) {
                $textFrame = $shape->getTextFrame();
                if ($textFrame !== null) {
                    $paragraphCount = java_values($textFrame->getParagraphs()->getCount());
                    for ($paragraphIndex = 0; $paragraphIndex < $paragraphCount; $paragraphIndex++) {
                        $paragraph = $textFrame->getParagraphs()->get_Item($paragraphIndex);
                        $portionCount = java_values($paragraph->getPortions()->getCount());
                        for ($portionIndex = 0; $portionIndex < $portionCount; $portionIndex++) {
                            $portion = $paragraph->getPortions()->get_Item($portionIndex);
                            if (java_instanceof($portion, java("com.aspose.slides.MathPortion"))) {
                                $mathShape = $shape;
                                break 3;
                            }
                        }
                    }
                }
            }
        }
        $value = java_values($mathShape->getShapeType());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessMathText.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessMathText();
```

## **Remove Math Text**

Delete a math shape from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeMathText() {
    $presentation = new Presentation(__DIR__ . '/fixtures/math_text.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is a Math shape.
        $mathShape = $slide->getShapes()->get_Item(0);

        // Remove the Math shape from the slide.
        $slide->getShapes()->remove($mathShape);

        $presentation->save(__DIR__ . '/math_text_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeMathText();
```

## **Format Math Text**

Set font properties for a math portion.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function formatMathText() {
    $presentation = new Presentation(__DIR__ . '/fixtures/math_text.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is a Math shape.
        $mathShape = $slide->getShapes()->get_Item(0);

        $paragraph = $mathShape->getTextFrame()->getParagraphs()->get_Item(0);
        $portion = $paragraph->getPortions()->get_Item(0);
        $portion->getPortionFormat()->setFontHeight(20);

        $presentation->save(__DIR__ . '/math_text_formatted.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

formatMathText();
```
