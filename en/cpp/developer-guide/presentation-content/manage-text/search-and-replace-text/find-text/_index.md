---
title: Find and Report Text Matches in PowerPoint in C++
linktitle: Find and Report Text Matches
type: docs
weight: 10
url: /cpp/find-text/
keywords:
- find text
- search text
- text frame
- result callback
- audit report
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Find literal text or regex matches in PowerPoint with Aspose.Slides for C++. Identify text frame owners and group results by slide and text frame."
---

## **Overview**

When you review a presentation for a term such as **confidential**, you may need to know which slides contain it, where it appears on each slide, and how it is used. Aspose.Slides for C++ can collect this information as you [highlight](/slides/cpp/highlight-text/) or [replace text](/slides/cpp/replace-text/) in a single text frame or throughout the presentation.

A callback records each match, its position, and the surrounding text. You can trace the text frame back to a shape or table cell and group the results by slide and text frame. The reporting example also includes matches in speaker notes under the corresponding slide and leaves the original file unchanged.

## **Choose the Search Scope**

Use methods on [ITextFrame](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/) to limit an operation to one text frame. Use methods on [IPresentation](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/) to process all applicable text in the presentation.

The callback receives each match within the scope you choose. For example, to report every occurrence of **confidential** across slides, pass the callback to a presentation-level method. See the tables of [highlighting methods](/slides/cpp/highlight-text/#choose-the-search-scope) and [replacement methods](/slides/cpp/replace-text/#choose-the-search-scope) to choose the method for your search.

## **Configure Text Matching**

For literal-text operations, use [ITextSearchOptions](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/) to control how the search works.

- [ITextSearchOptions::set_WholeWordsOnly](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_wholewordsonly/) limits matches to complete words.
- [ITextSearchOptions::set_CaseSensitive](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_casesensitive/) controls whether character case must match.
- [ITextSearchOptions::set_IncludeNotes](https://reference.aspose.com/slides/cpp/aspose.slides/itextsearchoptions/set_includenotes/) includes slide notes in presentation-level search, replacement, and highlighting operations.

Regular-expression operations use a `System::Text::RegularExpressions::Regex`, so matching rules such as case sensitivity and word boundaries are defined by the expression and its options.

## **Identify the Owner of a Text Frame**

Generic text-processing workflows often receive an [ITextFrame](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/) while searching, replacing, validating, or exporting text. Use [ITextFrame::get_ParentShape](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/get_parentshape/) and [ITextFrame::get_ParentCell](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/get_parentcell/) to determine which presentation object owns the text frame.

The table shows which method identifies each owner.

| Text frame owner | `get_ParentShape` | `get_ParentCell` |
|---|---|---|
| An AutoShape or another text-containing shape | The owning [IShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/) | `nullptr` |
| A table cell | `nullptr` | The owning [ICell](https://reference.aspose.com/slides/cpp/aspose.slides/icell/) |

Both methods provide read-only navigation. Calling them does not move the text frame or change its owner. Generic code should check both values for `nullptr` and handle the possibility that neither owner is available.

Open a file named `presentation.pptx` containing shapes or a table. The example uses [SlideUtil::GetAllTextFrames](https://reference.aspose.com/slides/cpp/aspose.slides.util/slideutil/getalltextframes/) to iterate through the text frames in a presentation. For shapes, it reports the shape name, shape type, and containing slide. For table cells, it reports the zero-based column and row coordinates and the containing slide.

```cpp
#include <DOM/IBaseSlide.h>
#include <DOM/IGeometryShape.h>
#include <DOM/ShapeType.h>
#include <system/enum_helpers.h>
#include <DOM/INotesSlide.h>
#include <DOM/IShape.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/Table/ICell.h>
#include <Util/SlideUtil.h>
#include <system/console.h>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;

auto getSlideLabel = [](SharedPtr<IBaseSlide> baseSlide) -> String
{
    auto slide = AsCast<ISlide>(baseSlide);
    if (slide != nullptr)
    {
        return String::Format(u"slide {0}", slide->get_SlideNumber());
    }

    auto notesSlide = AsCast<INotesSlide>(baseSlide);
    if (notesSlide != nullptr && notesSlide->get_ParentSlide() != nullptr)
    {
        return String::Format(u"notes for slide {0}", notesSlide->get_ParentSlide()->get_SlideNumber());
    }

    return baseSlide != nullptr ? baseSlide->GetType().get_Name() : String(u"Unknown slide");
};

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

auto textFrames = Util::SlideUtil::GetAllTextFrames(presentation, false);

for (const auto& textFrame : textFrames)
{
    auto ownerShape = textFrame->get_ParentShape();
    if (ownerShape != nullptr)
    {
        auto shapeName = String::IsNullOrEmpty(ownerShape->get_Name()) ? u"(unnamed)" : ownerShape->get_Name();
        auto geometryShape = AsCast<IGeometryShape>(ownerShape);
        auto shapeType = geometryShape != nullptr ? Enum<ShapeType>::GetName(geometryShape->get_ShapeType()) : ownerShape->GetType().get_Name();
        auto slideLabel = getSlideLabel(ownerShape->get_Slide());
        Console::WriteLine(u"Shape: {0}; type: {1}; {2}", shapeName, shapeType, slideLabel);

        continue;
    }

    auto ownerCell = textFrame->get_ParentCell();
    if (ownerCell != nullptr)
    {
        auto slideLabel = getSlideLabel(ownerCell->get_Slide());
        Console::WriteLine(u"Table cell: column {0}, row {1}; {2}", ownerCell->get_FirstColumnIndex(), ownerCell->get_FirstRowIndex(), slideLabel);
        continue;
    }

    Console::WriteLine(u"The text frame owner is not available as a shape or table cell.");
}

presentation->Dispose();
```

For SmartArt content, iterate through the shapes in [ISmartArtNode::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides.smartart/ismartartnode/get_shapes/) and access each [ISmartArtShape::get_TextFrame](https://reference.aspose.com/slides/cpp/aspose.slides.smartart/ismartartshape/get_textframe/). The text frame can be traced to its associated shape through [ITextFrame::get_ParentShape](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/get_parentshape/), while [ITextFrame::get_ParentCell](https://reference.aspose.com/slides/cpp/aspose.slides/itextframe/get_parentcell/) returns `nullptr`. Therefore, the shape branch in the example also handles text from SmartArt nodes.

## **Collect Match Information with a Callback**

Implement [IFindResultCallback](https://reference.aspose.com/slides/cpp/aspose.slides/ifindresultcallback/) to receive a notification for every match. Its [IFindResultCallback::FoundResult](https://reference.aspose.com/slides/cpp/aspose.slides/ifindresultcallback/foundresult/) method provides the related text frame, the source text, the matched text, and the match position.

The callback does not receive a slide number directly. The implementation below derives it from the parent slide and also handles text found in slide notes. A nullable slide number allows the same result model to represent text associated with other slide types.

Define both classes before the reporting example below.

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

For replacement operations, `FoundText` contains the original matched text, so the callback can record exactly which terms were replaced.

## **Group Matches for Reporting**

To list every occurrence of the word **confidential**, open `presentation.pptx` and pass the callback to [IPresentation::HighlightText](https://reference.aspose.com/slides/cpp/aspose.slides/ipresentation/highlighttext/). The search includes slide notes and ignores capitalization. Highlighting changes the presentation in memory. The example closes it without saving, so the original file stays unchanged.

The report groups matches by slide and then by text frame. Each entry shows the matched text, its position, and the source text. Matches without a slide number appear under **Other**.

```cpp
#include <DOM/Presentation.h>
#include <DOM/TextFind/TextSearchOptions.h>
#include <drawing/color.h>
#include <DOM/ITextFrame.h>
#include <system/console.h>
#include <system/string.h>
#include <map>
#include <vector>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");
auto callback = MakeObject<TextSearchCallback>();
auto searchOptions = MakeObject<TextSearchOptions>();
searchOptions->set_WholeWordsOnly(true);
searchOptions->set_CaseSensitive(false);
searchOptions->set_IncludeNotes(true);

presentation->HighlightText(u"confidential", System::Drawing::Color::get_Orange(), searchOptions, callback);

using FrameMatches = std::map<ITextFrame*, std::vector<SharedPtr<TextMatch>>>;
std::map<int64_t, FrameMatches> matchesBySlide;

for (auto&& result : callback->Results)
{
    int64_t slideKey = result->SlideNumber.get_HasValue() ? result->SlideNumber.get_Value() : -1;
    auto textFrameKey = result->TextFrame.get();

    matchesBySlide[slideKey][textFrameKey].push_back(result);
}

for (const auto& slideGroup : matchesBySlide)
{
    auto slideLabel = slideGroup.first == -1 ? String(u"Other") : String::Format(u"{0}", slideGroup.first);
    Console::WriteLine(u"Slide: {0}", slideLabel);

    for (const auto& textFrameGroup : slideGroup.second)
    {
        auto textFrameText = textFrameGroup.first->get_Text();
        Console::WriteLine(u"  Text frame: {0}", textFrameText);

        for (const auto& result : textFrameGroup.second)
        {
            Console::WriteLine(u"    '{0}' at position {1}; context: '{2}'", result->FoundText, result->TextPosition, result->SourceText);
        }
    }
}

presentation->Dispose();
```

## **FAQ**

**How can I search only one text box instead of the entire presentation?**

Get the shape's text frame and pass the callback to a highlighting or replacement method on that frame. The callback will receive matches only from that text box.

**How can I create a report without scanning the presentation a second time?**

Pass an [IFindResultCallback](https://reference.aspose.com/slides/cpp/aspose.slides/ifindresultcallback/) implementation to the highlighting or replacement operation. The callback receives every match while the operation runs, so the application can store the source text, matched text, position, text frame, and derived slide number for later grouping or export.
