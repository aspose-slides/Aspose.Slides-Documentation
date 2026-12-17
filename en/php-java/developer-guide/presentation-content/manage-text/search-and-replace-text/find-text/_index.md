---
title: Find and Report Text Matches in PowerPoint in PHP
linktitle: Find and Report Text Matches
type: docs
weight: 10
url: /php-java/find-text/
keywords:
- find text
- search text
- text frame
- result callback
- audit report
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Find literal text or regex matches in PowerPoint with Aspose.Slides for PHP via Java. Identify text frame owners and group results by slide and text frame."
---

## **Overview**

When you review a presentation for a term such as **confidential**, you may need to know which slides contain it, where it appears on each slide, and how it is used. Aspose.Slides for PHP via Java can collect this information as you [highlight](/slides/php-java/highlight-text/) or [replace text](/slides/php-java/replace-text/) in a single text frame or throughout the presentation.

A callback records each match, its position, and the surrounding text. You can trace the text frame back to a shape or table cell and group the results by slide and text frame. The reporting example also includes matches in speaker notes under the corresponding slide and leaves the original file unchanged.

## **Choose the Search Scope**

Use methods on [TextFrame](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/) to limit an operation to one text frame. Use methods on [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) to process all applicable text in the presentation.

The callback receives each match within the scope you choose. For example, to report every occurrence of **confidential** across slides, pass the callback to a presentation-level method. See the tables of [highlighting methods](/slides/php-java/highlight-text/#choose-the-search-scope) and [replacement methods](/slides/php-java/replace-text/#choose-the-search-scope) to choose the method for your search.

## **Configure Text Matching**

For literal-text operations, use [TextSearchOptions](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/) to control how the search works.

- [TextSearchOptions::setWholeWordsOnly](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) limits matches to complete words.
- [TextSearchOptions::setCaseSensitive](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setCaseSensitive) controls whether character case must match.
- [TextSearchOptions::setIncludeNotes](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setIncludeNotes) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a Java `Pattern`, so matching rules such as case sensitivity and word boundaries are defined by the expression and its flags.

## **Identify the Owner of a Text Frame**

Generic text-processing workflows often receive a [TextFrame](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/) while searching, replacing, validating, or exporting text. Use [TextFrame::getParentShape](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#getParentShape) and [TextFrame::getParentCell](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#getParentCell) to determine which presentation object owns the text frame.

The table shows which method identifies each owner.

| Text frame owner | `getParentShape` | `getParentCell` |
|---|---|---|
| An AutoShape or another text-containing shape | The owning [Shape](https://reference.aspose.com/slides/php-java/aspose.slides/shape/) | `null` |
| A table cell | `null` | The owning [Cell](https://reference.aspose.com/slides/php-java/aspose.slides/cell/) |

Both methods provide read-only navigation. Calling them does not move the text frame or change its owner. Generic code should check both values with `java_is_null` and handle the possibility that neither owner is available.

Open a file named `presentation.pptx` containing shapes or a table. The example uses [SlideUtil::getAllTextFrames](https://reference.aspose.com/slides/php-java/aspose.slides/slideutil/#getAllTextFrames) to iterate through the text frames in a presentation. For shapes, it reports the shape name, shape type (a numeric code for geometry shapes or the Java class name for other shapes), and containing slide. For table cells, it reports the zero-based column and row coordinates and the containing slide.

```php
use aspose\slides\Presentation;
use aspose\slides\SlideUtil;

function getShapeType($shape) {
    if (java_instanceof($shape, java("com.aspose.slides.IGeometryShape"))) {
        return java_values($shape->getShapeType());
    }

    return java_values($shape->getClass()->getSimpleName());
}

function getSlideLabel($baseSlide) {
    if (java_is_null($baseSlide)) {
        return "unknown slide";
    }

    if (java_instanceof($baseSlide, java("com.aspose.slides.ISlide"))) {
        return "slide " . java_values($baseSlide->getSlideNumber());
    }

    if (java_instanceof($baseSlide, java("com.aspose.slides.INotesSlide"))) {
        return "notes for slide " . java_values($baseSlide->getParentSlide()->getSlideNumber());
    }

    return java_values($baseSlide->getClass()->getSimpleName());
}

$presentation = new Presentation("presentation.pptx");
try {
    $arrayClass = java("java.lang.reflect.Array");
    $textFrames = SlideUtil::getAllTextFrames($presentation, false);
    $textFrameCount = java_values($arrayClass->getLength($textFrames));

    for ($i = 0; $i < $textFrameCount; $i++) {
        $textFrame = $textFrames[$i];
        $ownerShape = $textFrame->getParentShape();
        if (!java_is_null($ownerShape)) {
            $name = java_values($ownerShape->getName());
            $shapeName = $name === null || $name === "" ? "(unnamed)" : $name;
            $shapeType = getShapeType($ownerShape);
            $slideLabel = getSlideLabel($ownerShape->getSlide());
            printf("Shape: %s; type: %s; %s\n", $shapeName, $shapeType, $slideLabel);

            continue;
        }

        $ownerCell = $textFrame->getParentCell();
        if (!java_is_null($ownerCell)) {
            $slideLabel = getSlideLabel($ownerCell->getSlide());
            printf("Table cell: column %d, row %d; %s\n", java_values($ownerCell->getFirstColumnIndex()), java_values($ownerCell->getFirstRowIndex()), $slideLabel);
            continue;
        }

        echo "The text frame owner is not available as a shape or table cell.\n";
    }
} finally {
    $presentation->dispose();
}
```

For SmartArt content, iterate through the shapes in [SmartArtNode::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/smartartnode/#getShapes) and access each [SmartArtShape::getTextFrame](https://reference.aspose.com/slides/php-java/aspose.slides/smartartshape/#getTextFrame). The text frame can be traced to its associated shape through [TextFrame::getParentShape](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#getParentShape), while [TextFrame::getParentCell](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#getParentCell) returns `null`. Therefore, the shape branch in the example also handles text from SmartArt nodes.

## **Collect Match Information with a Callback**

Use `java_closure` to create a Java proxy for the PHP callback object. The proxy implements `com.aspose.slides.IFindResultCallback` and receives a notification for every match. Its `foundResult` method provides the related text frame, the source text, the matched text, and the match position.

The callback does not receive a slide number directly. The implementation below derives it from the parent slide and also handles text found in slide notes. The result array uses `null` when text is associated with another slide type.

Include the `TextSearchCallback` class in the same project as the reporting example below. Call `asProxy` to pass the callback to Aspose.Slides.

```php
class TextSearchCallback {
    private $results = [];

    public function asProxy() {
        $callbackInterface = java("com.aspose.slides.IFindResultCallback");
        return java_closure($this, null, $callbackInterface);
    }

    public function getResults() {
        return $this->results;
    }

    public function foundResult($textFrame, $sourceText, $foundText, $textPosition) {
        $slideNumber = $this->getSlideNumber($textFrame);

        $this->results[] = [
            "textFrame" => $textFrame,
            "sourceText" => java_values($sourceText),
            "foundText" => java_values($foundText),
            "textPosition" => java_values($textPosition),
            "slideNumber" => $slideNumber
        ];
    }

    private function getSlideNumber($textFrame) {
        $parentShape = $textFrame->getParentShape();
        $parentCell = $textFrame->getParentCell();

        if (!java_is_null($parentShape)) {
            $parentSlide = $parentShape->getSlide();
        } elseif (!java_is_null($parentCell)) {
            $parentSlide = $parentCell->getSlide();
        } else {
            $parentSlide = $textFrame->getSlide();
        }

        if (java_is_null($parentSlide)) {
            return null;
        }

        $className = java_values($parentSlide->getClass()->getName());

        if ($className === "com.aspose.slides.Slide") {
            $slideNumber = $parentSlide->getSlideNumber();
            return java_values($slideNumber);
        }

        if ($className === "com.aspose.slides.NotesSlide") {
            $slide = $parentSlide->getParentSlide();
            $slideNumber = $slide->getSlideNumber();
            return java_values($slideNumber);
        }

        return null;
    }
}
```

For replacement operations, `foundText` contains the original matched text, so the callback can record exactly which terms were replaced.

## **Group Matches for Reporting**

To list every occurrence of the word **confidential**, open `presentation.pptx` and pass the callback to [Presentation::highlightText](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#highlightText). The search includes slide notes and ignores capitalization. Highlighting changes the presentation in memory. The example closes it without saving, so the original file stays unchanged.

The report groups matches by slide and then by text frame. Each entry shows the matched text, its position, and the source text. Matches without a slide number appear under **Other**.

```php
use aspose\slides\Presentation;
use aspose\slides\TextSearchOptions;

$presentation = new Presentation("presentation.pptx");
try {
    $callbackHandler = new TextSearchCallback();
    $callback = $callbackHandler->asProxy();
    $searchOptions = new TextSearchOptions();
    $searchOptions->setWholeWordsOnly(true);
    $searchOptions->setCaseSensitive(false);
    $searchOptions->setIncludeNotes(true);
    $termHighlightColor = java("java.awt.Color")->ORANGE;

    $presentation->highlightText("confidential", $termHighlightColor, $searchOptions, $callback);

    $matchesBySlide = [];
    foreach ($callbackHandler->getResults() as $result) {
        $slideLabel = $result["slideNumber"] ?? "Other";
        $matchesBySlide[$slideLabel][] = $result;
    }

    $systemClass = java("java.lang.System");
    foreach ($matchesBySlide as $slideLabel => $slideMatches) {
        echo "Slide: $slideLabel\n";

        $matchesByTextFrame = [];
        foreach ($slideMatches as $result) {
            $frameKey = java_values($systemClass->identityHashCode($result["textFrame"]));
            $matchesByTextFrame[$frameKey][] = $result;
        }

        foreach ($matchesByTextFrame as $frameMatches) {
            $textFrame = $frameMatches[0]["textFrame"];
            echo "  Text frame: " . $textFrame->getText() . "\n";

            foreach ($frameMatches as $result) {
                printf("    '%s' at position %d; context: '%s'\n", $result["foundText"], $result["textPosition"], $result["sourceText"]);
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**How can I search only one text box instead of the entire presentation?**

Get the shape's text frame and pass the callback to a highlighting or replacement method on that frame. The callback will receive matches only from that text box.

**How can I create a report without scanning the presentation a second time?**

Pass a Java proxy for the PHP callback object to the highlighting or replacement operation. The callback receives every match while the operation runs, so the application can store the source text, matched text, position, text frame, and derived slide number for later grouping or export.
