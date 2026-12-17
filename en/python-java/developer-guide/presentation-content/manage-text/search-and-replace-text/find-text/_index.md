---
title: Find and Report Text Matches in PowerPoint in Python via Java
linktitle: Find and Report Text Matches
type: docs
weight: 10
url: /python-java/find-text/
keywords:
- find text
- search text
- text frame
- result callback
- audit report
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Find literal text or regex matches in PowerPoint with Aspose.Slides for Python via Java. Identify text frame owners and group results by slide and text frame."
---

## **Overview**

When you review a presentation for a term such as **confidential**, you may need to know which slides contain it, where it appears on each slide, and how it is used. Aspose.Slides for Python via Java can collect this information as you [highlight](/slides/python-java/highlight-text/) or [replace text](/slides/python-java/replace-text/) in a single text frame or throughout the presentation.

A callback records each match, its position, and the surrounding text. You can trace the text frame back to a shape or table cell and group the results by slide and text frame. The reporting example also includes matches in speaker notes under the corresponding slide and leaves the original file unchanged.

## **Choose the Search Scope**

Use methods on [TextFrame](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/) to limit an operation to one text frame. Use methods on [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) to process all applicable text in the presentation.

The callback receives each match within the scope you choose. For example, to report every occurrence of **confidential** across slides, pass the callback to a presentation-level method. See the tables of [highlighting methods](/slides/python-java/highlight-text/#choose-the-search-scope) and [replacement methods](/slides/python-java/replace-text/#choose-the-search-scope) to choose the method for your search.

## **Configure Text Matching**

For literal-text operations, use [TextSearchOptions](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/) to control how the search works.

- [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) limits matches to complete words.
- [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setCaseSensitive) controls whether character case must match.
- [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setIncludeNotes) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a Java `Pattern`, so matching rules such as case sensitivity and word boundaries are defined by the expression and its flags.

## **Identify the Owner of a Text Frame**

Generic text-processing workflows often receive a [TextFrame](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/) while searching, replacing, validating, or exporting text. Use [TextFrame.getParentShape](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#getParentShape) and [TextFrame.getParentCell](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#getParentCell) to determine which presentation object owns the text frame.

The table shows which method identifies each owner.

| Text frame owner | `getParentShape` | `getParentCell` |
|---|---|---|
| An [AutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/) or another text-containing shape | The owning [Shape](https://reference.aspose.com/slides/python-java/aspose.slides/shape/) | `None` |
| A table cell | `None` | The owning [Cell](https://reference.aspose.com/slides/python-java/aspose.slides/cell/) |

Both methods provide read-only navigation. Calling them does not move the text frame or change its owner. Generic code should check both values for `None` and handle the possibility that neither owner is available.

Open a file named `presentation.pptx` containing shapes or a table. The example uses [SlideUtil.getAllTextFrames](https://reference.aspose.com/slides/python-java/aspose.slides/slideutil/#getAllTextFrames) to iterate through the text frames in a presentation. For shapes, it reports the shape name, shape type (a numeric code for geometry shapes or the Java class name for other shapes), and containing slide. For table cells, it reports the zero-based column and row coordinates and the containing slide.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GeometryShape, NotesSlide, Presentation, Slide, SlideUtil


def get_shape_type(shape):
    if isinstance(shape, GeometryShape):
        return str(shape.getShapeType())

    return str(shape.getClass().getSimpleName())


def get_slide_label(base_slide):
    if isinstance(base_slide, Slide):
        return f"slide {base_slide.getSlideNumber()}"

    if isinstance(base_slide, NotesSlide):
        return f"notes for slide {base_slide.getParentSlide().getSlideNumber()}"

    return "unknown slide" if base_slide is None else str(base_slide.getClass().getSimpleName())


presentation = Presentation("presentation.pptx")
try:
    text_frames = SlideUtil.getAllTextFrames(presentation, False)

    for text_frame in text_frames:
        owner_shape = text_frame.getParentShape()
        if owner_shape is not None:
            shape_name = str(owner_shape.getName() or "(unnamed)")
            shape_type = get_shape_type(owner_shape)
            slide_label = get_slide_label(owner_shape.getSlide())
            print(f"Shape: {shape_name}; type: {shape_type}; {slide_label}")

            continue

        owner_cell = text_frame.getParentCell()
        if owner_cell is not None:
            slide_label = get_slide_label(owner_cell.getSlide())
            print(f"Table cell: column {owner_cell.getFirstColumnIndex()}, row {owner_cell.getFirstRowIndex()}; {slide_label}")
            continue

        print("The text frame owner is not available as a shape or table cell.")
finally:
    presentation.dispose()
```

For SmartArt content, iterate through the shapes in [SmartArtNode.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/smartartnode/#getShapes) and access each [SmartArtShape.getTextFrame](https://reference.aspose.com/slides/python-java/aspose.slides/smartartshape/#getTextFrame). The text frame can be traced to its associated shape through [TextFrame.getParentShape](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#getParentShape), while [TextFrame.getParentCell](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#getParentCell) returns `None`. Therefore, the shape branch in the example also handles text from SmartArt nodes.

## **Collect Match Information with a Callback**

Implement `IFindResultCallback` with `jpype.JImplements` to receive a notification for every match. Its `foundResult` method provides the related text frame, the source text, the matched text, and the match position.

The callback does not receive a slide number directly. The implementation below derives it from the parent slide and also handles text found in slide notes. An optional `int` for the slide number allows the same result model to represent text associated with other slide types.

Define both classes before running the reporting example below.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import NotesSlide, Slide


class TextMatch:
    def __init__(self, text_frame, source_text, found_text, text_position, slide_number):
        self.text_frame = text_frame
        self.source_text = source_text
        self.found_text = found_text
        self.text_position = text_position
        self.slide_number = slide_number


@jpype.JImplements("com.aspose.slides.IFindResultCallback")
class TextSearchCallback:
    def __init__(self):
        self.results = []

    @jpype.JOverride
    def foundResult(self, text_frame, source_text, found_text, text_position):
        parent_shape = text_frame.getParentShape()
        parent_cell = text_frame.getParentCell()
        if parent_shape is not None:
            parent_slide = parent_shape.getSlide()
        elif parent_cell is not None:
            parent_slide = parent_cell.getSlide()
        else:
            parent_slide = text_frame.getSlide()

        slide_number = None
        if isinstance(parent_slide, Slide):
            slide_number = parent_slide.getSlideNumber()
        elif isinstance(parent_slide, NotesSlide):
            slide_number = parent_slide.getParentSlide().getSlideNumber()

        result = TextMatch(text_frame, str(source_text), str(found_text), text_position, slide_number)

        self.results.append(result)
```

For replacement operations, `found_text` contains the original matched text, so the callback can record exactly which terms were replaced.

## **Group Matches for Reporting**

To list every occurrence of the word **confidential**, open `presentation.pptx` and pass the callback to [Presentation.highlightText](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#highlightText). The search includes slide notes and ignores capitalization. Highlighting changes the presentation in memory. The example closes it without saving, so the original file stays unchanged.

The report groups matches by slide and then by text frame. Each entry shows the matched text, its position, and the source text. Matches without a slide number appear under **Other**.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, TextSearchOptions

Color = jpype.JClass("java.awt.Color")

presentation = Presentation("presentation.pptx")
try:
    callback = TextSearchCallback()
    search_options = TextSearchOptions()
    search_options.setWholeWordsOnly(True)
    search_options.setCaseSensitive(False)
    search_options.setIncludeNotes(True)

    presentation.highlightText("confidential", Color.ORANGE, search_options, callback)

    matches_by_slide = {}
    for result in callback.results:
        matches_by_text_frame = matches_by_slide.setdefault(result.slide_number, {})
        text_frame_matches = matches_by_text_frame.setdefault(result.text_frame, [])
        text_frame_matches.append(result)

    for slide_number, matches_by_text_frame in matches_by_slide.items():
        slide_label = "Other" if slide_number is None else str(slide_number)
        print(f"Slide: {slide_label}")

        for text_frame, results in matches_by_text_frame.items():
            print(f"  Text frame: {text_frame.getText()}")

            for result in results:
                print(f"    '{result.found_text}' at position {result.text_position}; context: '{result.source_text}'")
finally:
    presentation.dispose()
```

## **FAQ**

**How can I search only one text box instead of the entire presentation?**

Get the shape's text frame and pass the callback to a highlighting or replacement method on that frame. The callback will receive matches only from that text box.

**How can I create a report without scanning the presentation a second time?**

Pass an `IFindResultCallback` implementation to the highlighting or replacement operation. The callback receives every match while the operation runs, so the application can store the source text, matched text, position, text frame, and derived slide number for later grouping or export.
