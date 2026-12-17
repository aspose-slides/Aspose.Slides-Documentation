---
title: Replace Text in PowerPoint Presentations on Android
linktitle: Replace Text
type: docs
weight: 30
url: /androidjava/replace-text/
keywords:
- replace text
- find and replace
- regular expression
- text formatting
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Replace words, version labels, and account numbers in one PowerPoint text frame or throughout a presentation with Aspose.Slides for Android via Java."
---

## **Overview**

With Aspose.Slides for Android via Java, you can correct wording in a single text frame or update a recurring term throughout a PowerPoint presentation. For example, a whole-word search can change **colour** to **color** while leaving **colourful** intact. A case-sensitive search can limit a company name update to the exact spelling **Contoso**.

When the text varies but follows a predictable pattern, use a regular expression to replace version labels such as **v2.1** or mask account numbers such as **ACCT-123456**. The examples save the changes to a separate presentation and use a callback to record the original text of each match.

## **Choose the Search Scope**

Call the replacement method on a text frame to change only the text in that shape or table cell. Call it on the presentation to apply the same replacement across slides.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Replace literal text | [ITextFrame.replaceText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#replaceText-java.lang.String-java.lang.String-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) | [Presentation.replaceText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#replaceText-java.lang.String-java.lang.String-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) |
| Replace regular-expression matches | [ITextFrame.replaceRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#replaceRegex-java.util.regex.Pattern-java.lang.String-com.aspose.slides.IFindResultCallback-) | [Presentation.replaceRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#replaceRegex-java.util.regex.Pattern-java.lang.String-com.aspose.slides.IFindResultCallback-) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/) to the replacement method. Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setWholeWordsOnly-boolean-) to `true` to exclude partial words and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setCaseSensitive-boolean-) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setIncludeNotes-boolean-) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `Pattern.CASE_INSENSITIVE` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Include both classes once in your project.

## **Replace Text in a Text Frame**

Use [ITextFrame.replaceText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#replaceText-java.lang.String-java.lang.String-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) for literal text and [ITextFrame.replaceRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#replaceRegex-java.util.regex.Pattern-java.lang.String-com.aspose.slides.IFindResultCallback-) for pattern-based replacement. These methods update matched text within the existing text frame, which retains the surrounding portion formatting instead of rebuilding the text frame from a plain string.

In `presentation.pptx`, the first shape on the first slide must contain a text frame. The example changes the whole word **colour** to **color** regardless of case and replaces version labels such as **v2.1** with **current version**. The same callback records the original terms matched by both operations.

```java
import com.aspose.slides.*;
import java.util.regex.Pattern;

Presentation presentation = new Presentation("presentation.pptx");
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
    TextSearchOptions searchOptions = new TextSearchOptions();
    searchOptions.setWholeWordsOnly(true);
    searchOptions.setCaseSensitive(false);

    textFrame.replaceText("colour", "color", searchOptions, callback);

    Pattern versionRegex = Pattern.compile("\\bv\\d+(?:\\.\\d+)*\\b", Pattern.CASE_INSENSITIVE);
    textFrame.replaceRegex(versionRegex, "current version", callback);

    presentation.save("updated_text_frame.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

If one match spans portions with different formatting, review the output to confirm which formatting should apply to the replacement text.

## **Replace Text Across a Presentation**

Use [Presentation.replaceText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#replaceText-java.lang.String-java.lang.String-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) and [Presentation.replaceRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#replaceRegex-java.util.regex.Pattern-java.lang.String-com.aspose.slides.IFindResultCallback-) to apply the same operations across the presentation. For template cleanup and redaction, the example changes **Contoso** to **Example Corp** only when the case and whole word match. It also replaces account numbers such as **ACCT-123456** with **ACCT-REDACTED**. Both searches use the same callback to record the original terms.

```java
import com.aspose.slides.*;
import java.util.regex.Pattern;

Presentation presentation = new Presentation("presentation.pptx");
try {
    TextSearchCallback callback = new TextSearchCallback();
    TextSearchOptions searchOptions = new TextSearchOptions();
    searchOptions.setWholeWordsOnly(true);
    searchOptions.setCaseSensitive(true);

    presentation.replaceText("Contoso", "Example Corp", searchOptions, callback);

    Pattern accountNumberRegex = Pattern.compile("\\bACCT-\\d{6}\\b");
    presentation.replaceRegex(accountNumberRegex, "ACCT-REDACTED", callback);

    presentation.save("updated_presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Record Matches**

The callback records the original text of each match before replacement. Use the results to review which terms changed and where they appeared. For matches in speaker notes, the callback uses the parent slide number.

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

**Can search and replacement include text in slide notes?**

Yes. Set [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setIncludeNotes-boolean-) to `true` when using a presentation-level literal-text operation. The callback implementation used in these examples maps a match in a notes slide back to its parent slide number.

**Does replacing text preserve its formatting?**

[ITextFrame.replaceText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#replaceText-java.lang.String-java.lang.String-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-) and [ITextFrame.replaceRegex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#replaceRegex-java.util.regex.Pattern-java.lang.String-com.aspose.slides.IFindResultCallback-) modify matched text within the existing text frame and retain the surrounding portion formatting. If a match spans portions with different formatting, inspect the result to ensure the replacement uses the desired style.
