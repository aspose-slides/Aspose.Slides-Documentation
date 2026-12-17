---
title: Highlight Text in PowerPoint Presentations in JavaScript
linktitle: Highlight Text
type: docs
weight: 20
url: /nodejs-java/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for Node.js via Java."
---

## **Overview**

Aspose.Slides for Node.js via Java lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [TextFrame.highlightText](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#highlightText) | [Presentation.highlightText](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#highlightText) |
| Highlight regular-expression matches | [TextFrame.highlightRegex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#highlightRegex) | [Presentation.highlightRegex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#highlightRegex) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/) to the highlighting method. Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) to `true` to exclude partial words and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setIncludeNotes) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `Pattern.CASE_INSENSITIVE` to ignore capitalization.

The examples use the [callback functions](#record-matches) defined at the end of this article. Add both functions to the same script as the example you want to run.

## **Highlight Text**

Use the [TextFrame.highlightText](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#highlightText) method to highlight literal-text matches in a text frame. Pass [TextSearchOptions](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/) to control the search and a callback to collect match details.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

The first example highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**. Both searches report their matches to the same callback.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");
const Color = java.import("java.awt.Color");

const presentation = new aspose.slides.Presentation("sample.pptx");
try {
    if (presentation.getSlides().size() === 0 || presentation.getSlides().get_Item(0).getShapes().size() === 0) {
        console.log("The first slide must contain a shape.");
        return;
    }

    const firstShape = presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    if (!java.instanceOf(firstShape, "com.aspose.slides.AutoShape") || firstShape.getTextFrame() === null) {
        console.log("The first shape must contain a text frame.");
        return;
    }

    const textFrame = firstShape.getTextFrame();

    const results = [];
    const callback = createTextSearchCallback(results);

    const substringSearchOptions = new aspose.slides.TextSearchOptions();
    substringSearchOptions.setCaseSensitive(false);
    const substringHighlightColor = new Color(173, 216, 230);

    // Highlight every occurrence of "try" in the text frame.
    textFrame.highlightText("try", substringHighlightColor, substringSearchOptions, callback);

    const wholeWordSearchOptions = new aspose.slides.TextSearchOptions();
    wholeWordSearchOptions.setWholeWordsOnly(true);
    wholeWordSearchOptions.setCaseSensitive(false);
    const wholeWordHighlightColor = new Color(238, 130, 238);

    // Highlight only the complete word "to".
    textFrame.highlightText("to", wholeWordHighlightColor, wholeWordSearchOptions, callback);

    for (const result of results) {
        console.log("Found '" + result.foundText + "' at position " + result.textPosition + " on slide " + result.slideNumber + ".");
    }

    presentation.save("highlighted_text.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The output shows **try** in light blue and **to** in violet.

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [TextFrame.highlightRegex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#highlightRegex) method highlights text matches found by a regular expression in a text frame.

Open the original sample again to highlight sequences of seven or more non-whitespace characters between word boundaries. The callback collects each match.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");
const Color = java.import("java.awt.Color");
const Pattern = java.import("java.util.regex.Pattern");

const presentation = new aspose.slides.Presentation("sample.pptx");
try {
    if (presentation.getSlides().size() === 0 || presentation.getSlides().get_Item(0).getShapes().size() === 0) {
        console.log("The first slide must contain a shape.");
        return;
    }

    const firstShape = presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    if (!java.instanceOf(firstShape, "com.aspose.slides.AutoShape") || firstShape.getTextFrame() === null) {
        console.log("The first shape must contain a text frame.");
        return;
    }

    const textFrame = firstShape.getTextFrame();

    const results = [];
    const callback = createTextSearchCallback(results);
    const regex = Pattern.compile("\\b[^\\s]{7,}\\b");

    textFrame.highlightRegex(regex, Color.YELLOW, callback);

    presentation.save("highlighted_text_using_regex.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The matching text appears in yellow.

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [Presentation.highlightText](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#highlightText) and [Presentation.highlightRegex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#highlightRegex) to search all applicable text frames in a presentation. In `presentation.pptx`, the example highlights the whole word **confidential** in orange and email addresses that match the pattern in yellow. Separate callbacks keep the two sets of matches distinct.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");
const Color = java.import("java.awt.Color");
const Pattern = java.import("java.util.regex.Pattern");

const presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    const termResults = [];
    const termCallback = createTextSearchCallback(termResults);
    const searchOptions = new aspose.slides.TextSearchOptions();
    searchOptions.setWholeWordsOnly(true);
    searchOptions.setCaseSensitive(false);

    presentation.highlightText("confidential", Color.ORANGE, searchOptions, termCallback);

    const emailResults = [];
    const emailCallback = createTextSearchCallback(emailResults);
    const emailRegex = Pattern.compile("\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b", Pattern.CASE_INSENSITIVE);

    presentation.highlightRegex(emailRegex, Color.YELLOW, emailCallback);
    presentation.save("highlighted_presentation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Record Matches**

Each time the search finds a match, the callback records the matched text, its position, and the surrounding text. Use the slide number and text frame to locate the highlighted passage. For matches in speaker notes, the callback uses the parent slide number.

```javascript
function getSlideNumber(textFrame) {
    const parentShape = textFrame.getParentShape();
    const parentCell = textFrame.getParentCell();
    let parentSlide;
    if (parentShape !== null) {
        parentSlide = parentShape.getSlide();
    } else if (parentCell !== null) {
        parentSlide = parentCell.getSlide();
    } else {
        parentSlide = textFrame.getSlide();
    }

    if (parentSlide === null) {
        return null;
    }

    if (java.instanceOf(parentSlide, "com.aspose.slides.Slide")) {
        return parentSlide.getSlideNumber();
    }

    if (java.instanceOf(parentSlide, "com.aspose.slides.NotesSlide")) {
        return parentSlide.getParentSlide().getSlideNumber();
    }

    return null;
}

function createTextSearchCallback(results) {
    return java.newProxy("com.aspose.slides.IFindResultCallback", {
        foundResult: function(textFrame, sourceText, foundText, textPosition) {
            results.push({
                textFrame: textFrame,
                sourceText: sourceText,
                foundText: foundText,
                textPosition: textPosition,
                slideNumber: getSlideNumber(textFrame)
            });
        }
    });
}
```

## **FAQ**

**How can I match complete words with the correct capitalization?**

Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `true`, and pass the options to a literal-text highlighting method. For regular expressions, define word boundaries and case sensitivity in the Java `Pattern` itself.

**How can I highlight matches without changing the original file?**

Save the highlighted presentation under a different name, as in the examples above.
