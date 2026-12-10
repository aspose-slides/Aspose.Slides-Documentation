---
title: Text Box
type: docs
weight: 40
url: /cpp/examples/elements/text-box/
keywords:
- code example
- textbox
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Add text boxes, find them by their text, and remove matching text boxes with Aspose.Slides for C++."
---

In Aspose.Slides, a **text box** is represented by an `AutoShape`. Nearly any shape can contain text, but a typical text box has no fill or border and displays only text.

This guide explains how to add, access, and remove text boxes programmatically.


[Download the complete CMake project](text-box-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add a Text Box**

A text box is simply an `AutoShape` with no fill or border and some formatted text. Here's how to create one:

CMake target `add-a-text-box`.

```cpp
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IParagraph.h>
#include <DOM/IParagraphFormat.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <drawing/color.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;
using namespace System::Drawing;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);

    // Create a rectangle shape (defaults to filled with border and no text).
    auto textBox = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 50, 75, 150, 100);

    // Remove fill and border to make it look like a typical text box.
    textBox->get_FillFormat()->set_FillType(FillType::NoFill);
    textBox->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

    // Set text formatting.
    auto paragraph = textBox->get_TextFrame()->get_Paragraph(0);
    auto textFormat = paragraph->get_ParagraphFormat()->get_DefaultPortionFormat();
    textFormat->get_FillFormat()->set_FillType(FillType::Solid);
    textFormat->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Black());

    // Assign the actual text content.
    textBox->get_TextFrame()->set_Text(u"Hello");

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-a-text-box.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-a-text-box.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-a-text-box.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IAutoShape>(reopened->get_Slide(0)->get_Shape(0))->get_TextFrame();
        check(frame->get_Text() == u"Hello", "persisted text box content");
        result << "{\"text\":\"Hello\"}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```

> 💡 **Note:** Any `AutoShape` that contains a non-empty `TextFrame` can function as a text box.

## **Access Text Boxes by Content**

To find all text boxes containing a specific keyword (e.g. "Slide"), iterate through the shapes and check their text:

CMake target `access-text-boxes-by-content`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);
    slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 30, 20, 90, 30)->get_TextFrame()->set_Text(u"Slide");
    slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 30, 85, 90, 30)->get_TextFrame()->set_Text(u"Keep");

    int matches = 0;
    for (auto&& shape : slide->get_Shapes())
    {
        // Search the editable text on AutoShapes.
        if (ObjectExt::Is<IAutoShape>(shape))
        {
            auto autoShape = ExplicitCast<IAutoShape>(shape);
            auto text = autoShape->get_TextFrame()->get_Text();
            if (text.Contains(u"Slide"))
            {
                ++matches;
                std::cout << text.ToUtf8String() << '\n';
            }
        }
    }
    check(matches == 1, "find one matching text box");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-text-boxes-by-content.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-text-boxes-by-content.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-text-boxes-by-content.json");
    check(static_cast<bool>(result), "open results file");
    {
        int matching = 0;
        int kept = 0;
        for (const auto& shape : reopened->get_Slide(0)->get_Shapes())
        {
            if (ObjectExt::Is<IAutoShape>(shape))
            {
                const auto frame = ExplicitCast<IAutoShape>(shape)->get_TextFrame();
                if (frame && frame->get_Text() == u"Slide")
                    ++matching;
                if (frame && frame->get_Text() == u"Keep")
                    ++kept;
            }
        }
        check(matching == 1 && kept == 1, "matched text box and unrelated text box");
        result << "{\"matching_text_boxes\":1,\"unrelated_text_boxes\":1}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```

## **Remove Text Boxes by Content**

This example finds and deletes all text boxes on the first slide that contain a specific keyword:

CMake target `remove-text-boxes-by-content`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/collections/list.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;
using namespace System::Collections::Generic;

static void check(bool condition, const char* assertion)
{
    if (!condition)
        throw std::runtime_error(assertion);
}

int main()
try
{
    const auto licensePath = Environment::GetEnvironmentVariable(u"ASPOSE_LICENSE_PATH");
    const bool licensed = !String::IsNullOrEmpty(licensePath);
    if (licensed)
    {
        try { MakeObject<License>()->SetLicense(licensePath); }
        catch (...) { throw std::runtime_error("Could not apply the Aspose.Slides for C++ license."); }
    }

    auto presentation = MakeObject<Presentation>();
    const auto disposePresentation = MakeScopeGuard([&] { presentation->Dispose(); });
    auto slide = presentation->get_Slide(0);
    slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 30, 20, 90, 30)->get_TextFrame()->set_Text(u"Slide");
    slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 30, 85, 90, 30)->get_TextFrame()->set_Text(u"Keep");

    auto shapesToRemove = MakeObject<List<SharedPtr<IShape>>>();
    for (auto&& shape : slide->get_Shapes())
    {
        if (ObjectExt::Is<IAutoShape>(shape))
        {
            auto autoShape = ExplicitCast<IAutoShape>(shape);
            if (autoShape->get_TextFrame()->get_Text().Contains(u"Slide"))
            {
                shapesToRemove->Add(shape);
            }
        }
    }

    for (auto&& shape : shapesToRemove)
    {
        slide->get_Shapes()->Remove(shape);
    }
    check(shapesToRemove->get_Count() == 1, "remove exactly one matching text box");

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-text-boxes-by-content.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-text-boxes-by-content.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-text-boxes-by-content.json");
    check(static_cast<bool>(result), "open results file");
    {
        int matching = 0;
        int kept = 0;
        for (const auto& shape : reopened->get_Slide(0)->get_Shapes())
        {
            if (ObjectExt::Is<IAutoShape>(shape))
            {
                const auto frame = ExplicitCast<IAutoShape>(shape)->get_TextFrame();
                if (frame && frame->get_Text() == u"Slide")
                    ++matching;
                if (frame && frame->get_Text() == u"Keep")
                    ++kept;
            }
        }
        check(matching == 0 && kept == 1, "matched text box and unrelated text box");
        result << "{\"matching_text_boxes\":0,\"unrelated_text_boxes\":1}\n";
    }
    result.flush();
    check(static_cast<bool>(result), "write results file");
    return 0;
}
catch (const std::exception& error)
{
    std::cerr << error.what() << '\n';
    return 1;
}
```

> 💡 **Tip:** Always create a copy of the shape collection before modifying it during iteration to avoid collection modification errors.
