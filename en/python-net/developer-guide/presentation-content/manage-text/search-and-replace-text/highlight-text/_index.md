---
title: Highlight Text in PowerPoint Presentations in Python
linktitle: Highlight Text
type: docs
weight: 20
url: /python-net/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for Python via .NET."
---

## **Overview**

Aspose.Slides for Python via .NET lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [TextFrame.highlight_text](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/highlight_text/) | [Presentation.highlight_text](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/highlight_text/) |
| Highlight regular-expression matches | [TextFrame.highlight_regex](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/highlight_regex/) | [Presentation.highlight_regex](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/highlight_regex/) |

## **Configure Text Matching**

For literal-text operations, use [TextSearchOptions](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/) to control matching:

- [TextSearchOptions.whole_words_only](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/whole_words_only/) limits matches to complete words.
- [TextSearchOptions.case_sensitive](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/case_sensitive/) controls whether character case must match.
- [TextSearchOptions.include_notes](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/include_notes/) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a pattern string, so matching rules such as case sensitivity and word boundaries are defined by the expression.

## **Highlight Text**

Use the [TextFrame.highlight_text](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/highlight_text/) method to highlight literal-text matches in a text frame. Pass [TextSearchOptions](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/) to control the search.

The code example below highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    slide = presentation.slides[0]
    shape = slide.shapes[0]

    substring_search_options = slides.TextSearchOptions()
    substring_search_options.case_sensitive = False

    # Highlight every occurrence of "try" in the text frame.
    shape.text_frame.highlight_text(
        "try", slides.Color.light_blue, substring_search_options, None
    )

    whole_word_search_options = slides.TextSearchOptions()
    whole_word_search_options.whole_words_only = True
    whole_word_search_options.case_sensitive = False

    # Highlight only the complete word "to".
    shape.text_frame.highlight_text(
        "to", slides.Color.violet, whole_word_search_options, None
    )

    presentation.save("highlighted_text.pptx", slides.export.SaveFormat.PPTX)
```

The result:

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [TextFrame.highlight_regex](https://reference.aspose.com/slides/python-net/aspose.slides/textframe/highlight_regex/) method highlights text matches found by a regular expression in a text frame.

The following code highlights all words containing seven or more characters:

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    slide = presentation.slides[0]
    shape = slide.shapes[0]
    word_pattern = r"\b[^\s]{7,}\b"

    shape.text_frame.highlight_regex(word_pattern, slides.Color.yellow, None)

    presentation.save(
        "highlighted_text_using_regex.pptx", slides.export.SaveFormat.PPTX
    )
```

The result:

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [Presentation.highlight_text](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/highlight_text/) and [Presentation.highlight_regex](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/highlight_regex/) to search all applicable text frames in a presentation. The following example highlights a literal term and all email addresses:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    search_options = slides.TextSearchOptions()
    search_options.whole_words_only = True
    search_options.case_sensitive = False

    presentation.highlight_text(
        "confidential", slides.Color.orange, search_options, None
    )

    email_pattern = r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"
    presentation.highlight_regex(email_pattern, slides.Color.yellow)

    presentation.save(
        "highlighted_presentation.pptx", slides.export.SaveFormat.PPTX
    )
```

## **FAQ**

**How can I match complete words with the correct capitalization?**

Set [TextSearchOptions.whole_words_only](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/whole_words_only/) and [TextSearchOptions.case_sensitive](https://reference.aspose.com/slides/python-net/aspose.slides/textsearchoptions/case_sensitive/) to `True`, and pass the options to a literal-text highlighting or replacement method. For regular expressions, define word boundaries and case sensitivity in the pattern itself.
