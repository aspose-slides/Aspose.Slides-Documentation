---
title: Header Footer
type: docs
weight: 220
url: /cpp/examples/elements/header-footer/
keywords:
- code example
- header
- footer
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Show and set text for slide footer and date placeholders with Aspose.Slides for C++."
---

This article demonstrates how to add footers and update date and time placeholders using **Aspose.Slides for C++**.


[Download the complete CMake project](header-footer-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add a Footer**

Add text to the footer area of a slide and make it visible.

CMake target `add-a-footer`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IPlaceholder.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideHeaderFooterManager.h>
#include <DOM/ITextFrame.h>
#include <DOM/PlaceholderType.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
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

    slide->get_HeaderFooterManager()->SetFooterVisibility(true);
    slide->get_HeaderFooterManager()->SetFooterText(u"Note");

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-a-footer.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-a-footer.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-a-footer.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto slide = reopened->get_Slide(0);
        check(slide->get_HeaderFooterManager()->get_IsFooterVisible(), "visible placeholder");
        bool found = false;
        for (const auto& shape : slide->get_Shapes())
            if (shape->get_Placeholder() && shape->get_Placeholder()->get_Type() == PlaceholderType::Footer)
                found = ExplicitCast<IAutoShape>(shape)->get_TextFrame()->get_Text() == u"Note";
        check(found, "persisted placeholder text");
        result << "{\"visible\":true,\"text\":\"Note\"}\n";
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

## **Update Date and Time**

Modify the date and time placeholder on a slide.

CMake target `update-date-and-time`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IPlaceholder.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideHeaderFooterManager.h>
#include <DOM/ITextFrame.h>
#include <DOM/PlaceholderType.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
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

    slide->get_HeaderFooterManager()->SetDateTimeVisibility(true);
    slide->get_HeaderFooterManager()->SetDateTimeText(u"2026");

    // Reopen the saved deck and check the result.
    presentation->Save(u"update-date-and-time.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"update-date-and-time.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("update-date-and-time.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto slide = reopened->get_Slide(0);
        check(slide->get_HeaderFooterManager()->get_IsDateTimeVisible(), "visible placeholder");
        bool found = false;
        for (const auto& shape : slide->get_Shapes())
            if (shape->get_Placeholder() && shape->get_Placeholder()->get_Type() == PlaceholderType::DateAndTime)
                found = ExplicitCast<IAutoShape>(shape)->get_TextFrame()->get_Text() == u"2026";
        check(found, "persisted placeholder text");
        result << "{\"visible\":true,\"text\":\"2026\"}\n";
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
