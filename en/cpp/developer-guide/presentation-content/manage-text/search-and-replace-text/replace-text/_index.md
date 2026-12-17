---
title: Replace Text in PowerPoint Presentations in C++
linktitle: Replace Text
type: docs
weight: 30
url: /cpp/replace-text/
keywords:
- replace text
- find and replace
- regular expression
- text formatting
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Replace words, version labels, and account numbers in one PowerPoint text frame or throughout a presentation with Aspose.Slides for C++."
---

## **Overview**

With Aspose.Slides for C++, you can correct wording in a single text frame or update a recurring term throughout a PowerPoint presentation. For example, a whole-word search can change **colour** to **color** while leaving **colourful** intact. A case-sensitive search can limit a company name update to the exact spelling **Contoso**.

When the text varies but follows a predictable pattern, use a regular expression to replace version labels such as **v2.1** or mask account numbers such as **ACCT-123456**. The examples save the changes to a separate presentation and use a callback to record the original text of each match.

## **Choose the Search Scope**

Call the replacement method on a text frame to change only the text in that shape or table cell. Call it on the presentation to apply the same replacement across slides.

| Operation | One text frame | Entire presentation |
|---|---|---|
| Replace literal text | [ITextFrame::ReplaceText](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/replacetext/) | [IPresentation::ReplaceText](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/replacetext/) |
| Replace regular-expression matches | [ITextFrame::ReplaceRegex](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/replaceregex/) | [IPresentation::ReplaceRegex](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/replaceregex/) |

## **Configure Text Matching**

For literal text, pass [ITextSearchOptions](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/) to the replacement method. Call [ITextSearchOptions::set_WholeWordsOnly](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_wholewordsonly/) with `true` to exclude partial words and [ITextSearchOptions::set_CaseSensitive](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_casesensitive/) with `true` to require exact capitalization. For a presentation-wide literal search, call [ITextSearchOptions::set_IncludeNotes](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_includenotes/) with `true` to include slide notes.

For pattern matching, specify word boundaries in the regular expression and use `RegexOptions::IgnoreCase` to ignore capitalization.

The examples use the [TextSearchCallback and TextMatch classes](#record-matches) defined at the end of this article. Define both classes before using them in the examples.

## **Replace Text in a Text Frame**

Use [ITextFrame::ReplaceText](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/replacetext/) for literal text and [ITextFrame::ReplaceRegex](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/replaceregex/) for pattern-based replacement. These methods update matched text within the existing text frame, which retains the surrounding portion formatting instead of rebuilding the text frame from a plain string.

In `presentation.pptx`, the first shape on the first slide must contain a text frame. The example changes the whole word **colour** to **color** regardless of case and replaces version labels such as **v2.1** with **current version**. The same callback records the original terms matched by both operations.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/TextFind/TextSearchOptions.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/smart_ptr.h>
#include <system/text/regularexpressions/regex.h>
#include <system/text/regularexpressions/regex_options.h>

using namespace Aspose::Slides;
using namespace System;
using namespace Aspose::Slides::Export;
using namespace System::Text::RegularExpressions;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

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
auto searchOptions = MakeObject<TextSearchOptions>();
searchOptions->set_WholeWordsOnly(true);
searchOptions->set_CaseSensitive(false);

shape->get_TextFrame()->ReplaceText(u"colour", u"color", searchOptions, callback);

auto versionRegex = MakeObject<Regex>(u"\\bv\\d+(?:\\.\\d+)*\\b", RegexOptions::IgnoreCase);
shape->get_TextFrame()->ReplaceRegex(versionRegex, u"current version", callback);

presentation->Save(u"updated_text_frame.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

If one match spans portions with different formatting, review the output to confirm which formatting should apply to the replacement text.

## **Replace Text Across a Presentation**

Use [IPresentation::ReplaceText](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/replacetext/) and [IPresentation::ReplaceRegex](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/replaceregex/) to apply the same operations across the presentation. For template cleanup and redaction, the example changes **Contoso** to **Example Corp** only when the case and whole word match. It also replaces account numbers such as **ACCT-123456** with **ACCT-REDACTED**. Both searches use the same callback to record the original terms.

```cpp
#include <DOM/Presentation.h>
#include <DOM/TextFind/TextSearchOptions.h>
#include <Export/SaveFormat.h>
#include <system/smart_ptr.h>
#include <system/text/regularexpressions/regex.h>

using namespace Aspose::Slides;
using namespace System;
using namespace Aspose::Slides::Export;
using namespace System::Text::RegularExpressions;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

auto callback = MakeObject<TextSearchCallback>();
auto searchOptions = MakeObject<TextSearchOptions>();
searchOptions->set_WholeWordsOnly(true);
searchOptions->set_CaseSensitive(true);

presentation->ReplaceText(u"Contoso", u"Example Corp", searchOptions, callback);

auto accountNumberRegex = MakeObject<Regex>(u"\\bACCT-\\d{6}\\b");
presentation->ReplaceRegex(accountNumberRegex, u"ACCT-REDACTED", callback);

presentation->Save(u"updated_presentation.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

## **Record Matches**

The callback records the original text of each match before replacement. Use the results to review which terms changed and where they appeared. For matches in speaker notes, the callback uses the parent slide number.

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

**Can search and replacement include text in slide notes?**

Yes. Call [ITextSearchOptions::set_IncludeNotes](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_includenotes/) with `true` when using a presentation-level literal-text operation. The callback implementation used in these examples maps a match in a notes slide back to its parent slide number.

**Does replacing text preserve its formatting?**

[ITextFrame::ReplaceText](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/replacetext/) and [ITextFrame::ReplaceRegex](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/replaceregex/) modify matched text within the existing text frame and retain the surrounding portion formatting. If a match spans portions with different formatting, inspect the result to ensure the replacement uses the desired style.
