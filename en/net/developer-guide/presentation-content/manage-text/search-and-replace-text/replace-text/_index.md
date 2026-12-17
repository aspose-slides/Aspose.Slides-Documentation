---
title: Replace Text in PowerPoint Presentations in .NET
linktitle: Replace Text
type: docs
weight: 30
url: /net/replace-text/
keywords:
- replace text
- find and replace
- regular expression
- text formatting
- PowerPoint
- OpenDocument
- presentation
- .NET
- C#
- Aspose.Slides
description: "Replace words, version labels, and account numbers in one PowerPoint text frame or throughout a presentation with Aspose.Slides for .NET."
---

## **Overview**

With Aspose.Slides for .NET, you can correct wording in a single text frame or update a recurring term throughout a PowerPoint presentation. For example, a whole-word search can change **colour** to **color** while leaving **colourful** intact. A case-sensitive search can limit a company name update to the exact spelling **Contoso**.

When the text varies but follows a predictable pattern, use a regular expression to replace version labels such as **v2.1** or mask account numbers such as **ACCT-123456**. The examples save the changes to a separate presentation and use a callback to record the original text of each match.

## **Choose the Search Scope**

Call the replacement method on a text frame to change only the text in that shape or table cell. Call it on the presentation to apply the same replacement across slides.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Replace literal text | [ITextFrame.ReplaceText](https://reference.aspose.com/slides/net/aspose.slides/itextframe/replacetext/) | [Presentation.ReplaceText](https://reference.aspose.com/slides/net/aspose.slides/presentation/replacetext/) |
| Replace regular-expression matches | [ITextFrame.ReplaceRegex](https://reference.aspose.com/slides/net/aspose.slides/itextframe/replaceregex/) | [Presentation.ReplaceRegex](https://reference.aspose.com/slides/net/aspose.slides/presentation/replaceregex/) |

## **Configure Text Matching**

For literal text, pass [TextSearchOptions](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/) to the replacement method. Set [TextSearchOptions.WholeWordsOnly](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/wholewordsonly/) to `true` to exclude partial words and [TextSearchOptions.CaseSensitive](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/casesensitive/) to `true` to require exact capitalization. For a presentation-wide literal search, set [TextSearchOptions.IncludeNotes](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/includenotes/) to `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `RegexOptions.IgnoreCase` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Include both classes once in your project.

## **Replace Text in a Text Frame**

Use [ITextFrame.ReplaceText](https://reference.aspose.com/slides/net/aspose.slides/itextframe/replacetext/) for literal text and [ITextFrame.ReplaceRegex](https://reference.aspose.com/slides/net/aspose.slides/itextframe/replaceregex/) for pattern-based replacement. These methods update matched text within the existing text frame, which retains the surrounding portion formatting instead of rebuilding the text frame from a plain string.

In `presentation.pptx`, the first shape on the first slide must contain a text frame. The example changes the whole word **colour** to **color** regardless of case and replaces version labels such as **v2.1** with **current version**. The same callback records the original terms matched by both operations.

```cs
using System;
using System.Text.RegularExpressions;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

if (presentation.Slides.Count == 0 || presentation.Slides[0].Shapes.Count == 0 ||
    presentation.Slides[0].Shapes[0] is not IAutoShape shape || shape.TextFrame == null)
{
    Console.WriteLine("The first slide must start with a shape that contains a text frame.");
    return;
}

var callback = new TextSearchCallback();
var searchOptions = new TextSearchOptions
{
    WholeWordsOnly = true,
    CaseSensitive = false
};

shape.TextFrame.ReplaceText("colour", "color", searchOptions, callback);

var versionRegex = new Regex(@"\bv\d+(?:\.\d+)*\b", RegexOptions.IgnoreCase);
shape.TextFrame.ReplaceRegex(versionRegex, "current version", callback);

presentation.Save("updated_text_frame.pptx", SaveFormat.Pptx);
```

If one match spans portions with different formatting, review the output to confirm which formatting should apply to the replacement text.

## **Replace Text Across a Presentation**

Use [Presentation.ReplaceText](https://reference.aspose.com/slides/net/aspose.slides/presentation/replacetext/) and [Presentation.ReplaceRegex](https://reference.aspose.com/slides/net/aspose.slides/presentation/replaceregex/) to apply the same operations across the presentation. For template cleanup and redaction, the example changes **Contoso** to **Example Corp** only when the case and whole word match. It also replaces account numbers such as **ACCT-123456** with **ACCT-REDACTED**. Both searches use the same callback to record the original terms.

```cs
using System.Text.RegularExpressions;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var callback = new TextSearchCallback();
var searchOptions = new TextSearchOptions
{
    WholeWordsOnly = true,
    CaseSensitive = true
};

presentation.ReplaceText("Contoso", "Example Corp", searchOptions, callback);

var accountNumberRegex = new Regex(@"\bACCT-\d{6}\b");
presentation.ReplaceRegex(accountNumberRegex, "ACCT-REDACTED", callback);

presentation.Save("updated_presentation.pptx", SaveFormat.Pptx);
```

## **Record Matches**

The callback records the original text of each match before replacement. Use the results to review which terms changed and where they appeared. For matches in speaker notes, the callback uses the parent slide number.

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

**Can search and replacement include text in slide notes?**

Yes. Set [TextSearchOptions.IncludeNotes](https://reference.aspose.com/slides/net/aspose.slides/textsearchoptions/includenotes/) to `true` when using a presentation-level literal-text operation. The callback implementation used in these examples maps a match in a notes slide back to its parent slide number.

**Does replacing text preserve its formatting?**

[ITextFrame.ReplaceText](https://reference.aspose.com/slides/net/aspose.slides/itextframe/replacetext/) and [ITextFrame.ReplaceRegex](https://reference.aspose.com/slides/net/aspose.slides/itextframe/replaceregex/) modify matched text within the existing text frame and retain the surrounding portion formatting. If a match spans portions with different formatting, inspect the result to ensure the replacement uses the desired style.
