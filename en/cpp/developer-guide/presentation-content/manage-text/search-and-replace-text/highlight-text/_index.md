---
title: Highlight Text in PowerPoint Presentations in C++
linktitle: Highlight Text
type: docs
weight: 20
url: /cpp/highlight-text/
keywords:
- highlight text
- text frame
- regular expression
- highlight color
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Highlight words, substrings, and regular expression matches in a single PowerPoint text frame or across a presentation with Aspose.Slides for C++."
---

## **Overview**

Aspose.Slides for C++ lets you draw attention to specific words or patterns in a PowerPoint presentation without changing the text itself. You can limit highlighting to one text box or apply the same color scheme across all slides.

The first examples show how the choice of search rule affects what readers see. A substring search highlights **try** even inside **tryouts**, while a whole-word search highlights **to** and leaves **Today** untouched. The final example combines a literal search with a regular expression so reviewers can spot **confidential** in orange and email addresses in yellow.

## **Choose the Search Scope**

To mark text in a single shape or table cell, call the highlighting method on its text frame. To mark matches across slides, call the method on the presentation.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Highlight literal text | [ITextFrame::HighlightText](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/highlighttext/) | [IPresentation::HighlightText](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/highlighttext/) |
| Highlight regular-expression matches | [ITextFrame::HighlightRegex](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/highlightregex/) | [IPresentation::HighlightRegex](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/highlightregex/) |

## **Configure Text Matching**

For literal text, pass [ITextSearchOptions](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/) to the highlighting method. Call [ITextSearchOptions::set_WholeWordsOnly](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_wholewordsonly/) with `true` to exclude partial words and [ITextSearchOptions::set_CaseSensitive](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_casesensitive/) with `true` to require exact capitalization. For a presentation-wide literal search, call [ITextSearchOptions::set_IncludeNotes](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_includenotes/) with `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `RegexOptions::IgnoreCase` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Define both classes before using them in the examples.

## **Highlight Text**

Use the [ITextFrame::HighlightText](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/highlighttext/) method to highlight literal-text matches in a text frame. Pass [ITextSearchOptions](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/) to control the search and a callback to collect match details.

The first two examples use [sample.pptx](sample.pptx), which has a single text box on the first slide.

![Sample text](sample_text.png)

The first example highlights all occurrences of the characters **"try"** and then highlights only the complete word **"to"**. Both searches report their matches to the same callback.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/TextFind/TextSearchOptions.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/console.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

// Get the first shape from the first slide.
SharedPtr<IAutoShape> shape;
if (presentation->get_Slides()->get_Count() > 0 && presentation->get_Slide(0)->get_Shapes()->get_Count() > 0)
{
    shape = AsCast<IAutoShape>(presentation->get_Slide(0)->get_Shape(0));
}

if (shape == nullptr || shape->get_TextFrame() == nullptr)
{
    Console::WriteLine(u"The first slide must start with a shape that contains a text frame.");
    presentation->Dispose();
    return;
}

auto callback = MakeObject<TextSearchCallback>();

auto substringSearchOptions = MakeObject<TextSearchOptions>();
substringSearchOptions->set_CaseSensitive(false);

// Highlight every occurrence of "try" in the text frame.
shape->get_TextFrame()->HighlightText(u"try", System::Drawing::Color::get_LightBlue(), substringSearchOptions, callback);

auto wholeWordSearchOptions = MakeObject<TextSearchOptions>();
wholeWordSearchOptions->set_WholeWordsOnly(true);
wholeWordSearchOptions->set_CaseSensitive(false);

// Highlight only the complete word "to".
shape->get_TextFrame()->HighlightText(u"to", System::Drawing::Color::get_Violet(), wholeWordSearchOptions, callback);

for (auto&& result : callback->Results)
{
    auto slideLabel = result->SlideNumber.get_HasValue() ? String::Format(u"{0}", result->SlideNumber.get_Value()) : u"Other";

    Console::WriteLine(u"Found '{0}' at position {1} on slide {2}.", result->FoundText, result->TextPosition, slideLabel);
}

presentation->Save(u"highlighted_text.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

The output shows **try** in light blue and **to** in violet.

![The highlighted text](highlighted_text.png)

## **Highlight Text Using Regular Expressions**

The [ITextFrame::HighlightRegex](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/highlightregex/) method highlights text matches found by a regular expression in a text frame.

Open the original sample again to highlight sequences of seven or more non-whitespace characters between word boundaries. The callback collects each match.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/console.h>
#include <system/smart_ptr.h>
#include <system/text/regularexpressions/regex.h>

using namespace Aspose::Slides;
using namespace System;
using namespace Aspose::Slides::Export;
using namespace System::Text::RegularExpressions;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

SharedPtr<IAutoShape> shape;
if (presentation->get_Slides()->get_Count() > 0 && presentation->get_Slide(0)->get_Shapes()->get_Count() > 0)
{
    shape = AsCast<IAutoShape>(presentation->get_Slide(0)->get_Shape(0));
}

if (shape == nullptr || shape->get_TextFrame() == nullptr)
{
    Console::WriteLine(u"The first slide must start with a shape that contains a text frame.");
    presentation->Dispose();
    return;
}

auto callback = MakeObject<TextSearchCallback>();
auto regex = MakeObject<Regex>(u"\\b[^\\s]{7,}\\b");

shape->get_TextFrame()->HighlightRegex(regex, System::Drawing::Color::get_Yellow(), callback);

presentation->Save(u"highlighted_text_using_regex.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

The matching text appears in yellow.

![The highlighted text using the regular expression](highlighted_text_using_regex.png)

## **Highlight Text Across a Presentation**

Use [IPresentation::HighlightText](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/highlighttext/) and [IPresentation::HighlightRegex](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/highlightregex/) to search all applicable text frames in a presentation. In `presentation.pptx`, the example highlights the whole word **confidential** in orange and email addresses that match the pattern in yellow. Separate callbacks keep the two sets of matches distinct.

```cpp
#include <DOM/Presentation.h>
#include <DOM/TextFind/TextSearchOptions.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/smart_ptr.h>
#include <system/text/regularexpressions/regex.h>
#include <system/text/regularexpressions/regex_options.h>

using namespace Aspose::Slides;
using namespace System;
using namespace Aspose::Slides::Export;
using namespace System::Text::RegularExpressions;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

auto termCallback = MakeObject<TextSearchCallback>();
auto searchOptions = MakeObject<TextSearchOptions>();
searchOptions->set_WholeWordsOnly(true);
searchOptions->set_CaseSensitive(false);

presentation->HighlightText(u"confidential", System::Drawing::Color::get_Orange(), searchOptions, termCallback);

auto emailCallback = MakeObject<TextSearchCallback>();
auto emailRegex = MakeObject<Regex>(u"\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b", RegexOptions::IgnoreCase);

presentation->HighlightRegex(emailRegex, System::Drawing::Color::get_Yellow(), emailCallback);

presentation->Save(u"highlighted_presentation.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

## **Record Matches**

Each time the search finds a match, the callback records the matched text, its position, and the surrounding text. Use the slide number and text frame to locate the highlighted passage. For matches in speaker notes, the callback uses the parent slide number.

```cpp
#include <DOM/IBaseSlide.h>
#include <DOM/INotesSlide.h>
#include <DOM/IShape.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Table/ICell.h>
#include <IFindResultCallback.h>
#include <system/collections/list.h>
#include <system/nullable.h>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::Collections::Generic;

class TextMatch : public System::Object
{
public:
    TextMatch(SharedPtr<ITextFrame> textFrame, String sourceText, String foundText, int32_t textPosition, Nullable<int32_t> slideNumber)
    {
        TextFrame = textFrame;
        SourceText = sourceText;
        FoundText = foundText;
        TextPosition = textPosition;
        SlideNumber = slideNumber;
    }

    SharedPtr<ITextFrame> TextFrame;
    String SourceText;
    String FoundText;
    int32_t TextPosition;
    Nullable<int32_t> SlideNumber;
};

class TextSearchCallback : public IFindResultCallback
{
public:
    TextSearchCallback() : Results(MakeObject<List<SharedPtr<TextMatch>>>())
    {
    }

    void FoundResult(SharedPtr<ITextFrame> textFrame, String sourceText, String foundText, int32_t textPosition) override
    {
        auto slideNumber = GetSlideNumber(textFrame);
        auto result = MakeObject<TextMatch>(textFrame, sourceText, foundText, textPosition, slideNumber);

        Results->Add(result);
    }

    SharedPtr<List<SharedPtr<TextMatch>>> Results;

private:
    static Nullable<int32_t> GetSlideNumber(SharedPtr<ITextFrame> textFrame)
    {
        auto parentShape = textFrame->get_ParentShape();
        auto parentCell = textFrame->get_ParentCell();
        SharedPtr<IBaseSlide> baseSlide;

        if (parentShape != nullptr)
        {
            baseSlide = parentShape->get_Slide();
        }
        else if (parentCell != nullptr)
        {
            baseSlide = parentCell->get_Slide();
        }
        else
        {
            baseSlide = textFrame->get_Slide();
        }

        auto slide = AsCast<ISlide>(baseSlide);
        if (slide != nullptr)
        {
            return slide->get_SlideNumber();
        }

        auto notesSlide = AsCast<INotesSlide>(baseSlide);
        if (notesSlide != nullptr && notesSlide->get_ParentSlide() != nullptr)
        {
            auto parentSlide = notesSlide->get_ParentSlide();
            return parentSlide->get_SlideNumber();
        }

        return nullptr;
    }
};
```

## **FAQ**

**How can I match complete words with the correct capitalization?**

Call [ITextSearchOptions::set_WholeWordsOnly](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_wholewordsonly/) and [ITextSearchOptions::set_CaseSensitive](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_casesensitive/) with `true`, and pass the options to a literal-text highlighting method. For regular expressions, define word boundaries and case sensitivity in the `System::Text::RegularExpressions::Regex` itself.

**How can I highlight matches without changing the original file?**

Save the highlighted presentation under a different name, as in the examples above.
