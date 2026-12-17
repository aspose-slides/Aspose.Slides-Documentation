---
title: Highlight Text in PowerPoint Presentations on Android
linktitle: Highlight Text
type: docs
weight: 20
url: /androidjava/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for Android via Java."
---

## **Overview**

Aspose.Slides for Android via Java lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [ITextFrame.highlightText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#highlightText-java.lang.String-java.lang.Integer-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) | [Presentation.highlightText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#highlightText-java.lang.String-java.lang.Integer-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) |
| Highlight regular-expression matches | [ITextFrame.highlightRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#highlightRegex-java.util.regex.Pattern-java.lang.Integer-com.aspose.slides.IFindResultCallback-) | [Presentation.highlightRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#highlightRegex-java.util.regex.Pattern-java.lang.Integer-com.aspose.slides.IFindResultCallback-) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/) to the highlighting method. Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setWholeWordsOnly-boolean-) to `true` to exclude partial words and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setCaseSensitive-boolean-) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setIncludeNotes-boolean-) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `Pattern.CASE_INSENSITIVE` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Include both classes once in your project.

## **Highlight Text**

Use the [ITextFrame.highlightText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#highlightText-java.lang.String-java.lang.Integer-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) method to highlight literal-text matches in a text frame. Pass [TextSearchOptions](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/) to control the search and a callback to collect match details.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

The first example highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**. Both searches report their matches to the same callback.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation("sample.pptx");
try {
    if (presentation.getSlides().size() == 0 || presentation.getSlides().get_Item(0).getShapes().size() == 0) {
        System.out.println("The first slide must contain a shape.");
        return;
    }

    IShape firstShape = presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    if (!(firstShape instanceof IAutoShape) || ((IAutoShape) firstShape).getTextFrame() == null) {
        System.out.println("The first shape must contain a text frame.");
        return;
    }

    ITextFrame textFrame = ((IAutoShape) firstShape).getTextFrame();

    TextSearchCallback callback = new TextSearchCallback();

    TextSearchOptions substringSearchOptions = new TextSearchOptions();
    substringSearchOptions.setCaseSensitive(false);
    int substringHighlightColor = Color.rgb(173, 216, 230);

    // Highlight every occurrence of "try" in the text frame.
    textFrame.highlightText("try", substringHighlightColor, substringSearchOptions, callback);

    TextSearchOptions wholeWordSearchOptions = new TextSearchOptions();
    wholeWordSearchOptions.setWholeWordsOnly(true);
    wholeWordSearchOptions.setCaseSensitive(false);
    int wholeWordHighlightColor = Color.rgb(238, 130, 238);

    // Highlight only the complete word "to".
    textFrame.highlightText("to", wholeWordHighlightColor, wholeWordSearchOptions, callback);

    for (TextMatch result : callback.getResults()) {
        System.out.println("Found '" + result.getFoundText() + "' at position " + result.getTextPosition() + " on slide " + result.getSlideNumber() + ".");
    }

    presentation.save("highlighted_text.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The output shows **try** in light blue and **to** in violet.

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [ITextFrame.highlightRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#highlightRegex-java.util.regex.Pattern-java.lang.Integer-com.aspose.slides.IFindResultCallback-) method highlights text matches found by a regular expression in a text frame.

Open the original sample again to highlight sequences of seven or more non-whitespace characters between word boundaries. The callback collects each match.

```java
import com.aspose.slides.*;
import android.graphics.Color;
import java.util.regex.Pattern;

Presentation presentation = new Presentation("sample.pptx");
try {
    if (presentation.getSlides().size() == 0 || presentation.getSlides().get_Item(0).getShapes().size() == 0) {
        System.out.println("The first slide must contain a shape.");
        return;
    }

    IShape firstShape = presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    if (!(firstShape instanceof IAutoShape) || ((IAutoShape) firstShape).getTextFrame() == null) {
        System.out.println("The first shape must contain a text frame.");
        return;
    }

    ITextFrame textFrame = ((IAutoShape) firstShape).getTextFrame();

    TextSearchCallback callback = new TextSearchCallback();
    Pattern regex = Pattern.compile("\\b[^\\s]{7,}\\b");

    textFrame.highlightRegex(regex, Color.YELLOW, callback);

    presentation.save("highlighted_text_using_regex.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The matching text appears in yellow.

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [Presentation.highlightText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#highlightText-java.lang.String-java.lang.Integer-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) and [Presentation.highlightRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#highlightRegex-java.util.regex.Pattern-java.lang.Integer-com.aspose.slides.IFindResultCallback-) to search all applicable text frames in a presentation. In `presentation.pptx`, the example highlights the whole word **confidential** in orange and email addresses that match the pattern in yellow. Separate callbacks keep the two sets of matches distinct.

```java
import com.aspose.slides.*;
import android.graphics.Color;
import java.util.regex.Pattern;

Presentation presentation = new Presentation("presentation.pptx");
try {
    TextSearchCallback termCallback = new TextSearchCallback();
    TextSearchOptions searchOptions = new TextSearchOptions();
    searchOptions.setWholeWordsOnly(true);
    searchOptions.setCaseSensitive(false);

    presentation.highlightText("confidential", Color.rgb(255, 165, 0), searchOptions, termCallback);

    TextSearchCallback emailCallback = new TextSearchCallback();
    Pattern emailRegex = Pattern.compile("\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b", Pattern.CASE_INSENSITIVE);

    presentation.highlightRegex(emailRegex, Color.YELLOW, emailCallback);
    presentation.save("highlighted_presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Record Matches**

Each time the search finds a match, the callback records the matched text, its position, and the surrounding text. Use the slide number and text frame to locate the highlighted passage. For matches in speaker notes, the callback uses the parent slide number.

```java
import com.aspose.slides.*;
import java.util.ArrayList;
import java.util.List;

final class TextMatch {
    private final ITextFrame textFrame;
    private final String sourceText;
    private final String foundText;
    private final int textPosition;
    private final Integer slideNumber;

    TextMatch(ITextFrame textFrame, String sourceText, String foundText, int textPosition, Integer slideNumber) {
        this.textFrame = textFrame;
        this.sourceText = sourceText;
        this.foundText = foundText;
        this.textPosition = textPosition;
        this.slideNumber = slideNumber;
    }

    ITextFrame getTextFrame() {
        return textFrame;
    }

    String getSourceText() {
        return sourceText;
    }

    String getFoundText() {
        return foundText;
    }

    int getTextPosition() {
        return textPosition;
    }

    Integer getSlideNumber() {
        return slideNumber;
    }
}

final class TextSearchCallback implements IFindResultCallback {
    private final List<TextMatch> results = new ArrayList<>();

    List<TextMatch> getResults() {
        return results;
    }

    @Override
    public void foundResult(ITextFrame textFrame, String sourceText, String foundText, int textPosition) {
        Integer slideNumber = getSlideNumber(textFrame);
        TextMatch result = new TextMatch(textFrame, sourceText, foundText, textPosition, slideNumber);

        results.add(result);
    }

    private Integer getSlideNumber(ITextFrame textFrame) {
        IShape parentShape = textFrame.getParentShape();
        ICell parentCell = textFrame.getParentCell();
        IBaseSlide parentSlide = parentShape != null ? parentShape.getSlide() : parentCell != null ? parentCell.getSlide() : textFrame.getSlide();

        if (parentSlide instanceof ISlide) {
            return ((ISlide) parentSlide).getSlideNumber();
        }

        if (parentSlide instanceof INotesSlide) {
            return ((INotesSlide) parentSlide).getParentSlide().getSlideNumber();
        }

        return null;
    }
}
```

## **FAQ**

**How can I match complete words with the correct capitalization?**

Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setWholeWordsOnly-boolean-) and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setCaseSensitive-boolean-) to `true`, and pass the options to a literal-text highlighting method. For regular expressions, define word boundaries and case sensitivity in the Java `Pattern` itself.

**How can I highlight matches without changing the original file?**

Save the highlighted presentation under a different name, as in the examples above.
