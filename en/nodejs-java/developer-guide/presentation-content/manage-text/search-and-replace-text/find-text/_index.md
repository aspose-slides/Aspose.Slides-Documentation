---
title: Find and Report Text Matches in PowerPoint in JavaScript
linktitle: Find and Report Text Matches
type: docs
weight: 10
url: /nodejs-java/find-text/
keywords:
- find text
- search text
- text frame
- result callback
- audit report
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Find literal text or regex matches in PowerPoint with Aspose.Slides for Node.js via Java. Identify text frame owners and group results by slide and text frame."
---

## **Overview**

When you review a presentation for a term such as **confidential**, you may need to know which slides contain it, where it appears on each slide, and how it is used. Aspose.Slides for Node.js via Java can collect this information as you [highlight](/slides/nodejs-java/highlight-text/) or [replace text](/slides/nodejs-java/replace-text/) in a single text frame or throughout the presentation.

A callback records each match, its position, and the surrounding text. You can trace the text frame back to a shape or table cell and group the results by slide and text frame. The reporting example also includes matches in speaker notes under the corresponding slide and leaves the original file unchanged.

## **Choose the Search Scope**

Use methods on [TextFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/) to limit an operation to one text frame. Use methods on [Presentation](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/) to process all applicable text in the presentation.

The callback receives each match within the scope you choose. For example, to report every occurrence of **confidential** across slides, pass the callback to a presentation-level method. See the tables of [highlighting methods](/slides/nodejs-java/highlight-text/#choose-the-search-scope) and [replacement methods](/slides/nodejs-java/replace-text/#choose-the-search-scope) to choose the method for your search.

## **Configure Text Matching**

For literal-text operations, use [TextSearchOptions](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/) to control how the search works.

- [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) limits matches to complete words.
- [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setCaseSensitive) controls whether character case must match.
- [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textsearchoptions/#setIncludeNotes) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a Java `Pattern`, so matching rules such as case sensitivity and word boundaries are defined by the expression and its flags.

## **Identify the Owner of a Text Frame**

Generic text-processing workflows often receive a [TextFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/) while searching, replacing, validating, or exporting text. Use [TextFrame.getParentShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#getParentShape) and [TextFrame.getParentCell](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#getParentCell) to determine which presentation object owns the text frame.

The table shows which method identifies each owner.

| Text frame owner | `getParentShape` | `getParentCell` |
|---|---|---|
| An AutoShape or another text-containing shape | The owning [Shape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/) | `null` |
| A table cell | `null` | The owning [Cell](https://reference.aspose.com/slides/nodejs-java/aspose.slides/cell/) |

Both methods provide read-only navigation. Calling them does not move the text frame or change its owner. Generic code should check both values for `null` and handle the possibility that neither owner is available.

Open a file named `presentation.pptx` containing shapes or a table. The example uses [SlideUtil.getAllTextFrames](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideutil/#getAllTextFrames) to iterate through the text frames in a presentation. For shapes, it reports the shape name, shape type (a numeric code for geometry shapes or the Java class name for other shapes), and containing slide. For table cells, it reports the zero-based column and row coordinates and the containing slide.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

function getShapeType(shape) {
    if (java.instanceOf(shape, "com.aspose.slides.IGeometryShape")) {
        return String(shape.getShapeType());
    }

    return shape.getClass().getSimpleName();
}

function getSlideLabel(baseSlide) {
    if (baseSlide === null) {
        return "unknown slide";
    }

    if (java.instanceOf(baseSlide, "com.aspose.slides.Slide")) {
        return "slide " + baseSlide.getSlideNumber();
    }

    if (java.instanceOf(baseSlide, "com.aspose.slides.NotesSlide")) {
        return "notes for slide " + baseSlide.getParentSlide().getSlideNumber();
    }

    return baseSlide.getClass().getSimpleName();
}

const presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    const textFrames = aspose.slides.SlideUtil.getAllTextFrames(presentation, false);

    for (let index = 0; index < textFrames.length; index++) {
        const textFrame = textFrames[index];
        const ownerShape = textFrame.getParentShape();
        if (ownerShape !== null) {
            const shapeName = ownerShape.getName() || "(unnamed)";
            const shapeType = getShapeType(ownerShape);
            const slideLabel = getSlideLabel(ownerShape.getSlide());
            console.log("Shape: " + shapeName + "; type: " + shapeType + "; " + slideLabel);

            continue;
        }

        const ownerCell = textFrame.getParentCell();
        if (ownerCell !== null) {
            const slideLabel = getSlideLabel(ownerCell.getSlide());
            console.log("Table cell: column " + ownerCell.getFirstColumnIndex() + ", row " + ownerCell.getFirstRowIndex() + "; " + slideLabel);
            continue;
        }

        console.log("The text frame owner is not available as a shape or table cell.");
    }
} finally {
    presentation.dispose();
}
```

For SmartArt content, iterate through the shapes in [SmartArtNode.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/smartartnode/#getShapes) and access each [SmartArtShape.getTextFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/smartartshape/#getTextFrame). The text frame can be traced to its associated shape through [TextFrame.getParentShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#getParentShape), while [TextFrame.getParentCell](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/#getParentCell) returns `null`. Therefore, the shape branch in the example also handles text from SmartArt nodes.

## **Collect Match Information with a Callback**

Use `java.newProxy` to implement the Java interface `IFindResultCallback`. For each match, the `foundResult` method receives the related text frame, the source text, the matched text, and the match position.

The callback does not receive a slide number directly. The implementation below derives it from the parent slide and also handles text found in slide notes. For other slide types, the slide number is `null`.

Add the following functions to the same script as the reporting example below.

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

For replacement operations, `foundText` contains the original matched text, so the callback can record exactly which terms were replaced.

## **Group Matches for Reporting**

To list every occurrence of the word **confidential**, open `presentation.pptx` and pass the callback to [Presentation.highlightText](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#highlightText). The search includes slide notes and ignores capitalization. Highlighting changes the presentation in memory. The example closes it without saving, so the original file stays unchanged.

The report groups matches by slide and then by text frame. Each entry shows the matched text, its position, and the source text. Matches without a slide number appear under **Other**.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");
const Color = java.import("java.awt.Color");

const presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    const results = [];
    const callback = createTextSearchCallback(results);
    const searchOptions = new aspose.slides.TextSearchOptions();
    searchOptions.setWholeWordsOnly(true);
    searchOptions.setCaseSensitive(false);
    searchOptions.setIncludeNotes(true);

    presentation.highlightText("confidential", Color.ORANGE, searchOptions, callback);

    const matchesBySlide = new Map();
    for (const result of results) {
        const slideLabel = result.slideNumber ?? "Other";
        if (!matchesBySlide.has(slideLabel)) {
            matchesBySlide.set(slideLabel, []);
        }

        matchesBySlide.get(slideLabel).push(result);
    }

    for (const [slideLabel, slideMatches] of matchesBySlide) {
        console.log("Slide: " + slideLabel);

        const frameGroups = [];
        for (const result of slideMatches) {
            let group = frameGroups.find(item => item.textFrame.equals(result.textFrame));
            if (!group) {
                group = { textFrame: result.textFrame, matches: [] };
                frameGroups.push(group);
            }

            group.matches.push(result);
        }

        for (const group of frameGroups) {
            console.log("  Text frame: " + group.textFrame.getText());

            for (const result of group.matches) {
                console.log("    '%s' at position %d; context: '%s'", result.foundText, result.textPosition, result.sourceText);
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

Pass a Java proxy for `IFindResultCallback` to the highlighting or replacement operation. The callback receives every match while the operation runs, so the application can store the source text, matched text, position, text frame, and derived slide number for later grouping or export.
