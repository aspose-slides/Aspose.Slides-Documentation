---
title: Find and Report Text Matches in PowerPoint in Python
linktitle: Find and Report Text Matches
type: docs
weight: 10
url: /python-net/find-text/
keywords:
- find text
- search text
- text frame
- regular expression
- audit report
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Find literal text or regex matches in PowerPoint with Aspose.Slides for Python via .NET. Identify text frame owners and group results by slide and text frame."
---

## **Overview**

When you review a presentation for a term such as **confidential**, you may need to know which slides contain it, where it appears on each slide, and how it is used. Use Aspose.Slides for Python via .NET to read text from a single text frame or throughout the presentation. You can also [highlight](/slides/python-net/highlight-text/) or [replace text](/slides/python-net/replace-text/) in either scope.

Python’s `re.finditer` lets you collect each match, its position, and the surrounding text. You can trace the text frame back to a shape or table cell and group the results by slide and text frame. The reporting example also includes matches in speaker notes under the corresponding slide and leaves the original file unchanged.

## **Choose the Search Scope**

Use methods on [TextFrame](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/) to limit an operation to one text frame. Use methods on [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) to process all applicable text in the presentation.

To report matches across slides, iterate through the text frames and apply `re.finditer` to the text in each one. See the tables of [highlighting methods](/slides/python-net/highlight-text/#choose-the-search-scope) and [replacement methods](/slides/python-net/replace-text/#choose-the-search-scope) to choose the method for your search.

## **Configure Text Matching**

For literal-text operations, use [TextSearchOptions](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/) to control how the search works.

- [TextSearchOptions.whole_words_only](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/whole_words_only/) limits matches to complete words.
- [TextSearchOptions.case_sensitive](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/case_sensitive/) controls whether character case must match.
- [TextSearchOptions.include_notes](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/include_notes/) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a pattern string, so matching rules such as case sensitivity and word boundaries are defined by the expression.

## **Identify the Owner of a Text Frame**

Generic text-processing workflows often receive a [TextFrame](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/) while searching, replacing, validating, or exporting text. Use [TextFrame.parent_shape](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/parent_shape/) and [TextFrame.parent_cell](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/parent_cell/) to determine which presentation object owns the text frame.

The table shows which property identifies each owner.

| Text frame owner | `parent_shape` | `parent_cell` |
|---|---|---|
| An AutoShape or another text-containing shape | The owning [Shape](https://reference.aspose.com/slides/python-net/aspose.slides/shape/) | `None` |
| A table cell | `None` | The owning [Cell](https://reference.aspose.com/slides/python-net/aspose.slides/cell/) |

Both properties are read-only navigation properties. Reading them does not move the text frame or change its owner. Generic code should check both values for `None` and handle the possibility that neither owner is available.

Open a file named `presentation.pptx` containing shapes or a table. The example uses [SlideUtil.get_all_text_frames](https://reference.aspose.com/slides/python-net/aspose.slides.util/slideutil/get_all_text_frames/) to iterate through the text frames in a presentation. For shapes, it reports the shape name, shape type, and containing slide. For table cells, it reports the zero-based column and row coordinates and the containing slide.

```python
import aspose.slides as slides


def get_slide_label(base_slide):
    if isinstance(base_slide, slides.Slide):
        return f"slide {base_slide.slide_number}"

    if isinstance(base_slide, slides.NotesSlide):
        return f"notes for slide {base_slide.parent_slide.slide_number}"

    return type(base_slide).__name__


def get_shape_type(shape):
    if isinstance(shape, slides.GeometryShape):
        return shape.shape_type.name

    return type(shape).__name__


with slides.Presentation("presentation.pptx") as presentation:
    text_frames = slides.util.SlideUtil.get_all_text_frames(presentation, False)

    for text_frame in text_frames:
        owner_shape = text_frame.parent_shape
        if owner_shape is not None:
            shape_name = owner_shape.name or "(unnamed)"
            shape_type = get_shape_type(owner_shape)
            slide_label = get_slide_label(owner_shape.slide)
            print(f"Shape: {shape_name}; type: {shape_type}; {slide_label}")

            continue

        owner_cell = text_frame.parent_cell
        if owner_cell is not None:
            slide_label = get_slide_label(owner_cell.slide)
            print(f"Table cell: column {owner_cell.first_column_index}, row {owner_cell.first_row_index}; {slide_label}")
            continue

        print("The text frame owner is not available as a shape or table cell.")
```

For SmartArt content, iterate through the shapes in [SmartArtNode.shapes](https://reference.aspose.com/slides/python-net/aspose.slides.smartart/smartartnode/shapes/) and access each [SmartArtShape.text_frame](https://reference.aspose.com/slides/python-net/aspose.slides.smartart/smartartshape/text_frame/). The text frame can be traced to its associated shape through [TextFrame.parent_shape](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/parent_shape/), while [TextFrame.parent_cell](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/parent_cell/) is `None`. Therefore, the shape branch in the example also handles text from SmartArt nodes.

## **Collect Match Information with re.finditer**

Use Python’s `re.finditer` to find each occurrence of a pattern in the text returned by [TextFrame.text](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/text/) for a shape or table cell. Each match provides the original source text, the matched substring, and its zero-based position within the text frame. The search uses Python’s regular expression flags independently of [TextSearchOptions](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/).

In `presentation.pptx`, the first shape on the first slide must contain a text frame. The example uses `re.escape` to treat the search term as literal text and `re.IGNORECASE` to ignore capitalization. It prints each match with its original capitalization, position, and context.

```python
import re

import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    slide = presentation.slides[0] if len(presentation.slides) else None
    shape = slide.shapes[0] if slide is not None and len(slide.shapes) else None
    if not isinstance(shape, slides.AutoShape) or shape.text_frame is None:
        print("The first slide must start with a shape that contains a text frame.")
    else:
        source_text = shape.text_frame.text or ""
        pattern = re.escape("confidential")

        for match in re.finditer(pattern, source_text, re.IGNORECASE):
            print(f"Slide {slide.slide_number}: '{match.group()}' at position {match.start()}; context: '{source_text}'")
```

For replacement operations, collect matches before changing the text so you can record the original terms.

## **Group Matches for Reporting**

To list every occurrence of the word **confidential**, open `presentation.pptx` and use [SlideUtil.get_all_text_boxes](https://reference.aspose.com/slides/python-net/aspose.slides.util/slideutil/get_all_text_boxes/) to get the text frames on each slide. The example also checks [NotesSlide.notes_text_frame](https://reference.aspose.com/slides/python-net/aspose.slides/notesslide/notes_text_frame/) when the slide has speaker notes. The word boundaries (`\b`) exclude partial matches such as **confidentiality**. The search ignores capitalization and leaves the presentation unchanged.

The report groups matches by slide and then by text frame. Each entry shows the matched text, its position, and the source text. Matches in speaker notes appear under the parent slide number.

```python
import re

import aspose.slides as slides

pattern = r"\bconfidential\b"

with slides.Presentation("presentation.pptx") as presentation:
    for slide in presentation.slides:
        text_frames = list(slides.util.SlideUtil.get_all_text_boxes(slide))

        notes = slide.notes_slide_manager.notes_slide
        if notes is not None and notes.notes_text_frame is not None:
            text_frames.append(notes.notes_text_frame)

        slide_reported = False
        for text_frame in text_frames:
            source_text = text_frame.text or ""
            matches = list(re.finditer(pattern, source_text, re.IGNORECASE))
            if not matches:
                continue

            if not slide_reported:
                print(f"Slide: {slide.slide_number}")
                slide_reported = True

            print(f"  Text frame: {source_text}")

            for match in matches:
                print(f"    '{match.group()}' at position {match.start()}; context: '{source_text}'")
```

## **FAQ**

**How can I search only one text box instead of the entire presentation?**

Pass the text from the shape’s text frame to `re.finditer`. To highlight or replace matches in that text box, call the corresponding method on the same text frame.

**How can I create a report without scanning the presentation a second time?**

Collect matches as you iterate through each slide’s text frames. Save the slide number, text frame, source text, matched text, and position for each match. You can then group or export the results without reading the slides again.
