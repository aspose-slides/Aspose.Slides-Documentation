---
title: Replace Text in PowerPoint Presentations in PHP
linktitle: Replace Text
type: docs
weight: 30
url: /php-java/replace-text/
keywords:
- replace text
- find and replace
- regular expression
- text formatting
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Replace words, version labels, and account numbers in one PowerPoint text frame or throughout a presentation with Aspose.Slides for PHP via Java."
---

## **Overview**

With Aspose.Slides for PHP via Java, you can correct wording in a single text frame or update a recurring term throughout a PowerPoint presentation. For example, a whole-word search can change **colour** to **color** while leaving **colourful** intact. A case-sensitive search can limit a company name update to the exact spelling **Contoso**.

When the text varies but follows a predictable pattern, use a regular expression to replace version labels such as **v2.1** or mask account numbers such as **ACCT-123456**. The examples save the changes to a separate presentation and use a callback to record the original text of each match.

## **Choose the Search Scope**

Call the replacement method on a text frame to change only the text in that shape or table cell. Call it on the presentation to apply the same replacement across slides.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Replace literal text | [TextFrame::replaceText](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#replaceText) | [Presentation::replaceText](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#replaceText) |
| Replace regular-expression matches | [TextFrame::replaceRegex](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#replaceRegex) | [Presentation::replaceRegex](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#replaceRegex) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/) to the replacement method. Set [TextSearchOptions::setWholeWordsOnly](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) to `true` to exclude partial words and [TextSearchOptions::setCaseSensitive](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions::setIncludeNotes](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setIncludeNotes) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `$patternClass->CASE_INSENSITIVE` to ignore capitalization.

The examples use the [TextSearchCallback class](#record-matches) defined at the end of this article. Include this class once in your project. Its `asProxy` method creates a Java proxy for the PHP callback object.

## **Replace Text in a Text Frame**

Use [TextFrame::replaceText](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#replaceText) for literal text and [TextFrame::replaceRegex](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#replaceRegex) for pattern-based replacement. These methods update matched text within the existing text frame, which retains the surrounding portion formatting instead of rebuilding the text frame from a plain string.

In `presentation.pptx`, the first shape on the first slide must contain a text frame. The example changes the whole word **colour** to **color** regardless of case and replaces version labels such as **v2.1** with **current version**. The same callback records the original terms matched by both operations.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TextSearchOptions;

$presentation = new Presentation("presentation.pptx");
try {
    $slides = $presentation->getSlides();
    if (java_values($slides->size()) === 0 || java_values($slides->get_Item(0)->getShapes()->size()) === 0) {
        echo "The first slide must contain a shape.\n";
        return;
    }

    $firstShape = $slides->get_Item(0)->getShapes()->get_Item(0);
    if (!java_instanceof($firstShape, java("com.aspose.slides.IAutoShape")) || java_is_null($firstShape->getTextFrame())) {
        echo "The first shape must contain a text frame.\n";
        return;
    }

    $textFrame = $firstShape->getTextFrame();

    $callbackHandler = new TextSearchCallback();
    $callback = $callbackHandler->asProxy();
    $searchOptions = new TextSearchOptions();
    $searchOptions->setWholeWordsOnly(true);
    $searchOptions->setCaseSensitive(false);

    $textFrame->replaceText("colour", "color", $searchOptions, $callback);

    $patternClass = java("java.util.regex.Pattern");
    $versionPattern = "\\bv\\d+(?:\\.\\d+)*\\b";
    $versionRegex = $patternClass->compile($versionPattern, $patternClass->CASE_INSENSITIVE);
    $textFrame->replaceRegex($versionRegex, "current version", $callback);

    $presentation->save("updated_text_frame.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

If one match spans portions with different formatting, review the output to confirm which formatting should apply to the replacement text.

## **Replace Text Across a Presentation**

Use [Presentation::replaceText](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#replaceText) and [Presentation::replaceRegex](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#replaceRegex) to apply the same operations across the presentation. For template cleanup and redaction, the example changes **Contoso** to **Example Corp** only when the case and whole word match. It also replaces account numbers such as **ACCT-123456** with **ACCT-REDACTED**. Both searches use the same callback to record the original terms.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TextSearchOptions;

$presentation = new Presentation("presentation.pptx");
try {
    $callbackHandler = new TextSearchCallback();
    $callback = $callbackHandler->asProxy();
    $searchOptions = new TextSearchOptions();
    $searchOptions->setWholeWordsOnly(true);
    $searchOptions->setCaseSensitive(true);

    $presentation->replaceText("Contoso", "Example Corp", $searchOptions, $callback);

    $accountNumberRegex = java("java.util.regex.Pattern")->compile("\\bACCT-\\d{6}\\b");
    $presentation->replaceRegex($accountNumberRegex, "ACCT-REDACTED", $callback);

    $presentation->save("updated_presentation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Record Matches**

The callback records the original text of each match before replacement. Use the results to review which terms changed and where they appeared. For matches in speaker notes, the callback uses the parent slide number.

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

## **FAQ**

**Can search and replacement include text in slide notes?**

Yes. Set [TextSearchOptions::setIncludeNotes](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setIncludeNotes) to `true` when using a presentation-level literal-text operation. The callback implementation used in these examples maps a match in a notes slide back to its parent slide number.

**Does replacing text preserve its formatting?**

[TextFrame::replaceText](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#replaceText) and [TextFrame::replaceRegex](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#replaceRegex) modify matched text within the existing text frame and retain the surrounding portion formatting. If a match spans portions with different formatting, inspect the result to ensure the replacement uses the desired style.
