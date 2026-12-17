---
title: Highlight Text in PowerPoint Presentations in Python via Java
linktitle: Highlight Text
type: docs
weight: 20
url: /python-java/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for Python via Java."
---

## **Overview**

Aspose.Slides for Python via Java lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [TextFrame.highlightText](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#highlightText) | [Presentation.highlightText](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#highlightText) |
| Highlight regular-expression matches | [TextFrame.highlightRegex](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#highlightRegex) | [Presentation.highlightRegex](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#highlightRegex) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/) to the highlighting method. Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) to `True` to exclude partial words and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `True` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions.setIncludeNotes](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setIncludeNotes) to `True` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `Pattern.CASE_INSENSITIVE` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Define both classes once before running the examples.

## **Highlight Text**

Use the [TextFrame.highlightText](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#highlightText) method to highlight literal-text matches in a text frame. Pass [TextSearchOptions](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/) to control the search and a callback to collect match details.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

The first example highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**. Both searches report their matches to the same callback.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import AutoShape, Presentation, SaveFormat, TextSearchOptions

Color = jpype.JClass("java.awt.Color")


def main():
    presentation = Presentation("sample.pptx")
    try:
        if presentation.getSlides().size() == 0 or presentation.getSlides().get_Item(0).getShapes().size() == 0:
            print("The first slide must contain a shape.")
            return

        first_shape = presentation.getSlides().get_Item(0).getShapes().get_Item(0)
        if not isinstance(first_shape, AutoShape) or first_shape.getTextFrame() is None:
            print("The first shape must contain a text frame.")
            return

        text_frame = first_shape.getTextFrame()

        callback = TextSearchCallback()

        substring_search_options = TextSearchOptions()
        substring_search_options.setCaseSensitive(False)
        substring_highlight_color = Color(173, 216, 230)

        # Highlight every occurrence of "try" in the text frame.
        text_frame.highlightText("try", substring_highlight_color, substring_search_options, callback)

        whole_word_search_options = TextSearchOptions()
        whole_word_search_options.setWholeWordsOnly(True)
        whole_word_search_options.setCaseSensitive(False)
        whole_word_highlight_color = Color(238, 130, 238)

        # Highlight only the complete word "to".
        text_frame.highlightText("to", whole_word_highlight_color, whole_word_search_options, callback)

        for result in callback.results:
            print(f"Found '{result.found_text}' at position {result.text_position} on slide {result.slide_number}.")

        presentation.save("highlighted_text.pptx", SaveFormat.Pptx)
    finally:
        presentation.dispose()


main()
```

The output shows **try** in light blue and **to** in violet.

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [TextFrame.highlightRegex](https://reference.aspose.com/slides/python-java/aspose.slides/textframe/#highlightRegex) method highlights text matches found by a regular expression in a text frame.

Open the original sample again to highlight sequences of seven or more non-whitespace characters between word boundaries. The callback collects each match.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import AutoShape, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")
Pattern = jpype.JClass("java.util.regex.Pattern")


def main():
    presentation = Presentation("sample.pptx")
    try:
        if presentation.getSlides().size() == 0 or presentation.getSlides().get_Item(0).getShapes().size() == 0:
            print("The first slide must contain a shape.")
            return

        first_shape = presentation.getSlides().get_Item(0).getShapes().get_Item(0)
        if not isinstance(first_shape, AutoShape) or first_shape.getTextFrame() is None:
            print("The first shape must contain a text frame.")
            return

        text_frame = first_shape.getTextFrame()

        callback = TextSearchCallback()
        regex = Pattern.compile(r"\b[^\s]{7,}\b")

        text_frame.highlightRegex(regex, Color.YELLOW, callback)

        presentation.save("highlighted_text_using_regex.pptx", SaveFormat.Pptx)
    finally:
        presentation.dispose()


main()
```

The matching text appears in yellow.

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [Presentation.highlightText](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#highlightText) and [Presentation.highlightRegex](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#highlightRegex) to search all applicable text frames in a presentation. In `presentation.pptx`, the example highlights the whole word **confidential** in orange and email addresses that match the pattern in yellow. Separate callbacks keep the two sets of matches distinct.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TextSearchOptions

Color = jpype.JClass("java.awt.Color")
Pattern = jpype.JClass("java.util.regex.Pattern")

presentation = Presentation("presentation.pptx")
try:
    term_callback = TextSearchCallback()
    search_options = TextSearchOptions()
    search_options.setWholeWordsOnly(True)
    search_options.setCaseSensitive(False)

    presentation.highlightText("confidential", Color.ORANGE, search_options, term_callback)

    email_callback = TextSearchCallback()
    email_regex = Pattern.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", Pattern.CASE_INSENSITIVE)

    presentation.highlightRegex(email_regex, Color.YELLOW, email_callback)
    presentation.save("highlighted_presentation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Record Matches**

Each time the search finds a match, the callback records the matched text, its position, and the surrounding text. Use the slide number and text frame to locate the highlighted passage. For matches in speaker notes, the callback uses the parent slide number.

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

## **FAQ**

**How can I match complete words with the correct capitalization?**

Set [TextSearchOptions.setWholeWordsOnly](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setWholeWordsOnly) and [TextSearchOptions.setCaseSensitive](https://reference.aspose.com/slides/python-java/aspose.slides/textsearchoptions/#setCaseSensitive) to `True`, and pass the options to a literal-text highlighting method. For regular expressions, define word boundaries and case sensitivity in the Java `Pattern` itself.

**How can I highlight matches without changing the original file?**

Save the highlighted presentation under a different name, as in the examples above.
