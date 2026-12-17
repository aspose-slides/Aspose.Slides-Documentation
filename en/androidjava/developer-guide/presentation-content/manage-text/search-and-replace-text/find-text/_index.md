---
title: Find and Report Text Matches in PowerPoint on Android
linktitle: Find and Report Text Matches
type: docs
weight: 10
url: /androidjava/find-text/
keywords:
- find text
- search text
- text frame
- result callback
- audit report
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Find literal text or regex matches in PowerPoint with Aspose.Slides for Android via Java. Identify text frame owners and group results by slide and text frame."
---

## **Overview**

When you review a presentation for a term such as **confidential**, you may need to know which slides contain it, where it appears on each slide, and how it is used. Aspose.Slides for Android via Java can collect this information as you [highlight](/slides/androidjava/highlight-text/) or [replace text](/slides/androidjava/replace-text/) in a single text frame or throughout the presentation.

A callback records each match, its position, and the surrounding text. You can trace the text frame back to a shape or table cell and group the results by slide and text frame. The reporting example also includes matches in speaker notes under the corresponding slide and leaves the original file unchanged.

## **Choose the Search Scope**

Use methods on [ITextFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/) to limit an operation to one text frame. Use methods on [Presentation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/) to process all applicable text in the presentation.

The callback receives each match within the scope you choose. For example, to report every occurrence of **confidential** across slides, pass the callback to a presentation-level method. See the tables of [highlighting methods](/slides/androidjava/highlight-text/#choose-the-search-scope) and [replacement methods](/slides/androidjava/replace-text/#choose-the-search-scope) to choose the method for your search.

## **Configure Text Matching**

For literal-text operations, use [TextSearchOptions](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/) to control how the search works.

- [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setWholeWordsOnly-boolean-) limits matches to complete words.
- [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setCaseSensitive-boolean-) controls whether character case must match.
- [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textsearchoptions/#setIncludeNotes-boolean-) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a Java `Pattern`, so matching rules such as case sensitivity and word boundaries are defined by the expression and its flags.

## **Identify the Owner of a Text Frame**

Generic text-processing workflows often receive an [ITextFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/) while searching, replacing, validating, or exporting text. Use [ITextFrame.getParentShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#getParentShape--) and [ITextFrame.getParentCell](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#getParentCell--) to determine which presentation object owns the text frame.

The table shows which method identifies each owner.

| Text frame owner | `getParentShape` | `getParentCell` |
|---|---|---|
| An AutoShape or another text-containing shape | The owning [IShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/) | `null` |
| A table cell | `null` | The owning [ICell](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icell/) |

Both methods provide read-only navigation. Calling them does not move the text frame or change its owner. Generic code should check both values for `null` and handle the possibility that neither owner is available.

Open a file named `presentation.pptx` containing shapes or a table. The example uses [SlideUtil.getAllTextFrames](https://reference.aspose.com/slides/androidjava/com.aspose.slides/slideutil/#getAllTextFrames-com.aspose.slides.IPresentation-boolean-) to iterate through the text frames in a presentation. For shapes, it reports the shape name, shape type (a numeric code for geometry shapes or the Java class name for other shapes), and containing slide. For table cells, it reports the zero-based column and row coordinates and the containing slide.

```java
import com.aspose.slides.*;

class OwnerInfo {
    String getShapeType(IShape shape) {
        if (shape instanceof IGeometryShape) {
            return Integer.toString(((IGeometryShape) shape).getShapeType());
        }

        return shape.getClass().getSimpleName();
    }

    String getSlideLabel(IBaseSlide baseSlide) {
        if (baseSlide instanceof ISlide) {
            return "slide " + ((ISlide) baseSlide).getSlideNumber();
        }

        if (baseSlide instanceof INotesSlide) {
            return "notes for slide " + ((INotesSlide) baseSlide).getParentSlide().getSlideNumber();
        }

        return baseSlide == null ? "unknown slide" : baseSlide.getClass().getSimpleName();
    }
}

Presentation presentation = new Presentation("presentation.pptx");
try {
    OwnerInfo ownerInfo = new OwnerInfo();
    ITextFrame[] textFrames = SlideUtil.getAllTextFrames(presentation, false);

    for (ITextFrame textFrame : textFrames) {
        IShape ownerShape = textFrame.getParentShape();
        if (ownerShape != null) {
            String name = ownerShape.getName();
            String shapeName = name == null || name.isEmpty() ? "(unnamed)" : name;
            String shapeType = ownerInfo.getShapeType(ownerShape);
            String slideLabel = ownerInfo.getSlideLabel(ownerShape.getSlide());
            System.out.printf("Shape: %s; type: %s; %s%n", shapeName, shapeType, slideLabel);

            continue;
        }

        ICell ownerCell = textFrame.getParentCell();
        if (ownerCell != null) {
            String slideLabel = ownerInfo.getSlideLabel(ownerCell.getSlide());
            System.out.printf("Table cell: column %d, row %d; %s%n", ownerCell.getFirstColumnIndex(), ownerCell.getFirstRowIndex(), slideLabel);
            continue;
        }

        System.out.println("The text frame owner is not available as a shape or table cell.");
    }
} finally {
    presentation.dispose();
}
```

For SmartArt content, iterate through the shapes in [ISmartArtNode.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ismartartnode/#getShapes--) and access each [ISmartArtShape.getTextFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ismartartshape/#getTextFrame--). The text frame can be traced to its associated shape through [ITextFrame.getParentShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#getParentShape--), while [ITextFrame.getParentCell](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/#getParentCell--) returns `null`. Therefore, the shape branch in the example also handles text from SmartArt nodes.

## **Collect Match Information with a Callback**

Implement [IFindResultCallback](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifindresultcallback/) to receive a notification for every match. Its [IFindResultCallback.foundResult](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifindresultcallback/#foundResult-com.aspose.slides.ITextFrame-java.lang.String-java.lang.String-int-) method provides the related text frame, the source text, the matched text, and the match position.

The callback does not receive a slide number directly. The implementation below derives it from the parent slide and also handles text found in slide notes. A nullable `Integer` for the slide number allows the same result model to represent text associated with other slide types.

Include both classes in the same project as the reporting example below.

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

For replacement operations, `foundText` contains the original matched text, so the callback can record exactly which terms were replaced.

## **Group Matches for Reporting**

To list every occurrence of the word **confidential**, open `presentation.pptx` and pass the callback to [Presentation.highlightText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#highlightText-java.lang.String-java.lang.Integer-com.aspose.slides.ITextSearchOptions-com.aspose.slides.IFindResultCallback-). The search includes slide notes and ignores capitalization. Highlighting changes the presentation in memory. The example closes it without saving, so the original file stays unchanged.

The report groups matches by slide and then by text frame. Each entry shows the matched text, its position, and the source text. Matches without a slide number appear under **Other**.

```java
import com.aspose.slides.*;
import android.graphics.Color;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

Presentation presentation = new Presentation("presentation.pptx");
try {
    TextSearchCallback callback = new TextSearchCallback();
    TextSearchOptions searchOptions = new TextSearchOptions();
    searchOptions.setWholeWordsOnly(true);
    searchOptions.setCaseSensitive(false);
    searchOptions.setIncludeNotes(true);

    presentation.highlightText("confidential", Color.rgb(255, 165, 0), searchOptions, callback);

    Map<Integer, List<TextMatch>> matchesBySlide = new LinkedHashMap<>();
    for (TextMatch result : callback.getResults()) {
        Integer slideNumber = result.getSlideNumber();
        if (!matchesBySlide.containsKey(slideNumber)) {
            matchesBySlide.put(slideNumber, new ArrayList<>());
        }
        matchesBySlide.get(slideNumber).add(result);
    }

    for (Map.Entry<Integer, List<TextMatch>> slideGroup : matchesBySlide.entrySet()) {
        String slideLabel = slideGroup.getKey() == null ? "Other" : slideGroup.getKey().toString();
        System.out.println("Slide: " + slideLabel);

        Map<ITextFrame, List<TextMatch>> matchesByTextFrame = new LinkedHashMap<>();
        for (TextMatch result : slideGroup.getValue()) {
            ITextFrame textFrame = result.getTextFrame();
            if (!matchesByTextFrame.containsKey(textFrame)) {
                matchesByTextFrame.put(textFrame, new ArrayList<>());
            }
            matchesByTextFrame.get(textFrame).add(result);
        }

        for (Map.Entry<ITextFrame, List<TextMatch>> frameGroup : matchesByTextFrame.entrySet()) {
            System.out.println("  Text frame: " + frameGroup.getKey().getText());

            for (TextMatch result : frameGroup.getValue()) {
                System.out.printf("    '%s' at position %d; context: '%s'%n", result.getFoundText(), result.getTextPosition(), result.getSourceText());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**How can I search only one text box instead of the entire presentation?**

Get the shape's text frame and pass the callback to a highlighting or replacement method on that frame. The callback will receive matches only from that text box.

**How can I create a report without scanning the presentation a second time?**

Pass an [IFindResultCallback](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifindresultcallback/) implementation to the highlighting or replacement operation. The callback receives every match while the operation runs, so the application can store the source text, matched text, position, text frame, and derived slide number for later grouping or export.
