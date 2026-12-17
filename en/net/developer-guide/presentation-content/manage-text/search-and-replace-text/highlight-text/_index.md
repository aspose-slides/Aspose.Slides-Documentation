---
title: Highlight Text in PowerPoint Presentations in .NET
linktitle: Highlight Text
type: docs
weight: 20
url: /net/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- .NET
- C#
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for .NET."
---

## **Overview**

Aspose.Slides for .NET lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [ITextFrame.HighlightText](https://reference.aspose.com/slides/net/aspose.slides/itextframe/highlighttext/) | [Presentation.HighlightText](https://reference.aspose.com/slides/net/aspose.slides/presentation/highlighttext/) |
| Highlight regular-expression matches | [ITextFrame.HighlightRegex](https://reference.aspose.com/slides/net/aspose.slides/itextframe/highlightregex/) | [Presentation.HighlightRegex](https://reference.aspose.com/slides/net/aspose.slides/presentation/highlightregex/) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/) to the highlighting method. Set [TextSearchOptions.WholeWordsOnly](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/wholewordsonly/) to `true` to exclude partial words and [TextSearchOptions.CaseSensitive](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/casesensitive/) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions.IncludeNotes](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/includenotes/) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `RegexOptions.IgnoreCase` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Include both classes once in your project.

## **Highlight Text**

Use the [ITextFrame.HighlightText](https://reference.aspose.com/slides/net/aspose.slides/itextframe/highlighttext/) method to highlight literal-text matches in a text frame. Pass [TextSearchOptions](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/) to control the search and a callback to collect match details.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

The first example highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**. Both searches report their matches to the same callback.

```cs
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");

// Get the first shape from the first slide.
if (presentation.Slides.Count == 0 || presentation.Slides[0].Shapes.Count == 0 ||
    presentation.Slides[0].Shapes[0] is not IAutoShape shape || shape.TextFrame == null)
{
    Console.WriteLine("The first slide must start with a shape that contains a text frame.");
    return;
}

var callback = new TextSearchCallback();

var substringSearchOptions = new TextSearchOptions
{
    CaseSensitive = false
};

// Highlight every occurrence of "try" in the text frame.
shape.TextFrame.HighlightText("try", Color.LightBlue, substringSearchOptions, callback);

var wholeWordSearchOptions = new TextSearchOptions
{
    WholeWordsOnly = true,
    CaseSensitive = false
};

// Highlight only the complete word "to".
shape.TextFrame.HighlightText("to", Color.Violet, wholeWordSearchOptions, callback);

foreach (var result in callback.Results)
{
    Console.WriteLine($"Found '{result.FoundText}' at position {result.TextPosition} on slide {result.SlideNumber}.");
}

presentation.Save("highlighted_text.pptx", SaveFormat.Pptx);
```

The output shows **try** in light blue and **to** in violet.

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [ITextFrame.HighlightRegex](https://reference.aspose.com/slides/net/aspose.slides/itextframe/highlightregex/) method highlights text matches found by a regular expression in a text frame.

Open the original sample again to highlight sequences of seven or more non-whitespace characters between word boundaries. The callback collects each match.

```cs
using System;
using System.Drawing;
using System.Text.RegularExpressions;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");

if (presentation.Slides.Count == 0 || presentation.Slides[0].Shapes.Count == 0 ||
    presentation.Slides[0].Shapes[0] is not IAutoShape shape || shape.TextFrame == null)
{
    Console.WriteLine("The first slide must start with a shape that contains a text frame.");
    return;
}

var callback = new TextSearchCallback();
var regex = new Regex(@"\b[^\s]{7,}\b");

shape.TextFrame.HighlightRegex(regex, Color.Yellow, callback);

presentation.Save("highlighted_text_using_regex.pptx", SaveFormat.Pptx);
```

The matching text appears in yellow.

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [Presentation.HighlightText](https://reference.aspose.com/slides/net/aspose.slides/presentation/highlighttext/) and [Presentation.HighlightRegex](https://reference.aspose.com/slides/net/aspose.slides/presentation/highlightregex/) to search all applicable text frames in a presentation. In `presentation.pptx`, the example highlights the whole word **confidential** in orange and email addresses that match the pattern in yellow. Separate callbacks keep the two sets of matches distinct.

```cs
using System.Drawing;
using System.Text.RegularExpressions;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var termCallback = new TextSearchCallback();
var searchOptions = new TextSearchOptions
{
    WholeWordsOnly = true,
    CaseSensitive = false
};

presentation.HighlightText("confidential", Color.Orange, searchOptions, termCallback);

var emailCallback = new TextSearchCallback();
var emailRegex = new Regex(@"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", RegexOptions.IgnoreCase);

presentation.HighlightRegex(emailRegex, Color.Yellow, emailCallback);

presentation.Save("highlighted_presentation.pptx", SaveFormat.Pptx);
```

## **Record Matches**

Each time the search finds a match, the callback records the matched text, its position, and the surrounding text. Use the slide number and text frame to locate the highlighted passage. For matches in speaker notes, the callback uses the parent slide number.

```cs
using System.Collections.Generic;
using Aspose.Slides;

public sealed class TextMatch
{
    public TextMatch(ITextFrame textFrame, string sourceText, string foundText, int textPosition, int? slideNumber)
    {
        TextFrame = textFrame;
        SourceText = sourceText;
        FoundText = foundText;
        TextPosition = textPosition;
        SlideNumber = slideNumber;
    }

    public ITextFrame TextFrame { get; }
    public string SourceText { get; }
    public string FoundText { get; }
    public int TextPosition { get; }
    public int? SlideNumber { get; }
}

public sealed class TextSearchCallback : IFindResultCallback
{
    public List<TextMatch> Results { get; } = new();

    public void FoundResult(ITextFrame textFrame, string sourceText, string foundText, int textPosition)
    {
        var slideNumber = GetSlideNumber(textFrame);
        var result = new TextMatch(textFrame, sourceText, foundText, textPosition, slideNumber);

        Results.Add(result);
    }

    private static int? GetSlideNumber(ITextFrame textFrame)
    {
        var parentSlide = textFrame.ParentShape?.Slide ?? textFrame.ParentCell?.Slide ?? textFrame.Slide;

        if (parentSlide is ISlide slide)
        {
            return slide.SlideNumber;
        }

        if (parentSlide is INotesSlide notesSlide)
        {
            return notesSlide.ParentSlide.SlideNumber;
        }

        return null;
    }
}
```

## **FAQ**

**How can I match complete words with the correct capitalization?**

Set [TextSearchOptions.WholeWordsOnly](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/wholewordsonly/) and [TextSearchOptions.CaseSensitive](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/casesensitive/) to `true`, and pass the options to a literal-text highlighting method. For regular expressions, define word boundaries and case sensitivity in the .NET `Regex` itself.

**How can I highlight matches without changing the original file?**

Save the highlighted presentation under a different name, as in the examples above.
