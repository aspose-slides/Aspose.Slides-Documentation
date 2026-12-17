---
title: Highlight Text in PowerPoint Presentations in PHP
linktitle: Highlight Text
type: docs
weight: 20
url: /php-java/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for PHP via Java."
---

## **Overview**

Aspose.Slides for PHP via Java lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [TextFrame::highlightText](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#highlightText) | [Presentation::highlightText](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#highlightText) |
| Highlight regular-expression matches | [TextFrame::highlightRegex](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#highlightRegex) | [Presentation::highlightRegex](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#highlightRegex) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/) to the highlighting method. Set [TextSearchOptions::setWholeWordsOnly](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) to `true` to exclude partial words and [TextSearchOptions::setCaseSensitive](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions::setIncludeNotes](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setIncludeNotes) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `$patternClass->CASE_INSENSITIVE` to ignore capitalization.

The examples use the [TextSearchCallback class](#record-matches) defined at the end of this article. Include this class once in your project. Its `asProxy` method creates a Java proxy for the PHP callback object.

## **Highlight Text**

Use the [TextFrame::highlightText](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#highlightText) method to highlight literal-text matches in a text frame. Pass [TextSearchOptions](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/) to control the search and a callback to collect match details.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

The first example highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**. Both searches report their matches to the same callback.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TextSearchOptions;

$presentation = new Presentation("sample.pptx");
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

    $substringSearchOptions = new TextSearchOptions();
    $substringSearchOptions->setCaseSensitive(false);
    $substringHighlightColor = new Java("java.awt.Color", 173, 216, 230);

    // Highlight every occurrence of "try" in the text frame.
    $textFrame->highlightText("try", $substringHighlightColor, $substringSearchOptions, $callback);

    $wholeWordSearchOptions = new TextSearchOptions();
    $wholeWordSearchOptions->setWholeWordsOnly(true);
    $wholeWordSearchOptions->setCaseSensitive(false);
    $wholeWordHighlightColor = new Java("java.awt.Color", 238, 130, 238);

    // Highlight only the complete word "to".
    $textFrame->highlightText("to", $wholeWordHighlightColor, $wholeWordSearchOptions, $callback);

    foreach ($callbackHandler->getResults() as $result) {
        printf("Found '%s' at position %d on slide %d.\n", $result["foundText"], $result["textPosition"], $result["slideNumber"]);
    }

    $presentation->save("highlighted_text.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The output shows **try** in light blue and **to** in violet.

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [TextFrame::highlightRegex](https://reference.aspose.com/slides/php-java/aspose.slides/textframe/#highlightRegex) method highlights text matches found by a regular expression in a text frame.

Open the original sample again to highlight sequences of seven or more non-whitespace characters between word boundaries. The callback collects each match.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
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
    $regex = java("java.util.regex.Pattern")->compile("\\b[^\\s]{7,}\\b");
    $highlightColor = java("java.awt.Color")->YELLOW;

    $textFrame->highlightRegex($regex, $highlightColor, $callback);

    $presentation->save("highlighted_text_using_regex.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The matching text appears in yellow.

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [Presentation::highlightText](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#highlightText) and [Presentation::highlightRegex](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#highlightRegex) to search all applicable text frames in a presentation. In `presentation.pptx`, the example highlights the whole word **confidential** in orange and email addresses that match the pattern in yellow. Separate callbacks keep the two sets of matches distinct.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TextSearchOptions;

$presentation = new Presentation("presentation.pptx");
try {
    $termCallback = new TextSearchCallback();
    $searchOptions = new TextSearchOptions();
    $searchOptions->setWholeWordsOnly(true);
    $searchOptions->setCaseSensitive(false);
    $termHighlightColor = java("java.awt.Color")->ORANGE;

    $presentation->highlightText("confidential", $termHighlightColor, $searchOptions, $termCallback->asProxy());

    $emailCallback = new TextSearchCallback();
    $patternClass = java("java.util.regex.Pattern");
    $emailPattern = "\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b";
    $emailRegex = $patternClass->compile($emailPattern, $patternClass->CASE_INSENSITIVE);
    $emailHighlightColor = java("java.awt.Color")->YELLOW;

    $presentation->highlightRegex($emailRegex, $emailHighlightColor, $emailCallback->asProxy());
    $presentation->save("highlighted_presentation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Record Matches**

Each time the search finds a match, the callback records the matched text, its position, and the surrounding text. Use the slide number and text frame to locate the highlighted passage. For matches in speaker notes, the callback uses the parent slide number.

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

**How can I match complete words with the correct capitalization?**

Set [TextSearchOptions::setWholeWordsOnly](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) and [TextSearchOptions::setCaseSensitive](https://reference.aspose.com/slides/php-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `true`, and pass the options to a literal-text highlighting method. For regular expressions, define word boundaries and case sensitivity in the Java `Pattern` itself.

**How can I highlight matches without changing the original file?**

Save the highlighted presentation under a different name, as in the examples above.
