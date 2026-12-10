---
title: Layout Slide
type: docs
weight: 20
url: /cpp/examples/elements/layout-slide/
keywords:
- code example
- layout slide
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Add, access, clone, and remove slide layouts and clean up unused layouts with Aspose.Slides for C++."
---

This article demonstrates how to work with **Layout Slides** in Aspose.Slides for C++. A layout slide defines the design and formatting inherited by normal slides. You can add, access, clone, and remove layout slides, as well as clean up unused ones to reduce presentation size.


[Download the complete CMake project](layout-slide-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add a Layout Slide**

You can create a custom layout slide to define reusable formatting. For example, you might add a text box that appears on all slides using this layout.

CMake target `add-a-layout-slide`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGlobalLayoutSlideCollection.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideLayoutType.h>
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
    auto masterSlide = presentation->get_Master(0);

    // Create a layout slide with a blank layout type and a custom name.
    auto layoutSlide = presentation->get_LayoutSlides()->Add(masterSlide, SlideLayoutType::Blank, u"Main layout");

    // Add a text box to the layout slide.
    auto layoutTextBox = layoutSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 75, 75, 150, 150);
    layoutTextBox->get_TextFrame()->set_Text(u"Layout Slide Text");

    // Add two slides using this layout; both will inherit the text from the layout.
    presentation->get_Slides()->AddEmptySlide(layoutSlide);
    presentation->get_Slides()->AddEmptySlide(layoutSlide);

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-a-layout-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-a-layout-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-a-layout-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        check(reopened->get_Slides()->get_Count() == 3, "two new slides");
        auto layout = reopened->get_Slide(1)->get_LayoutSlide();
        check(layout == reopened->get_Slide(2)->get_LayoutSlide() && layout->get_Name() == u"Main layout", "same named layout");
        check(ExplicitCast<IAutoShape>(layout->get_Shape(layout->get_Shapes()->get_Count() - 1))
                  ->get_TextFrame()->get_Text().StartsWith(u"Layou"), "layout's inherited text");
        result << "{\"slides\":3,\"layout_name\":\"Main layout\"}\n";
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

> 💡 **Note 1:** Layout slides act as templates for individual slides. You can define common elements once and reuse them across many slides.

> 💡 **Note 2:** When you add shapes or text to a layout slide, all slides based on that layout will display this shared content automatically.
> The screenshot below shows two slides, each inheriting a text box from the same layout slide.

![Slides Inheriting Layout Content](layout-slide-result.png)

## **Access a Layout Slide**

Layout slides can be accessed by index or by layout type (e.g., `Blank`, `Title`, `SectionHeader`, etc.).

CMake target `access-a-layout-slide`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGlobalLayoutSlideCollection.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/SlideLayoutType.h>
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

    // Access a layout slide by index.
    auto firstLayoutSlide = presentation->get_LayoutSlide(0);

    // Access a layout slide by type.
    auto blankLayoutSlide = presentation->get_LayoutSlides()->GetByType(SlideLayoutType::Blank);

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-a-layout-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-a-layout-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-a-layout-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        check(reopened->get_LayoutSlide(0)->get_Name() == firstLayoutSlide->get_Name(), "access layout by index");
        check(reopened->get_LayoutSlides()->GetByType(SlideLayoutType::Blank)->get_Name() == blankLayoutSlide->get_Name(),
              "access layout by type");
        result << "{\"first_layout_verified\":true,\"blank_layout_verified\":true}\n";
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

## **Remove a Layout Slide**

Create an unused custom layout named `Unused demo`, then remove it. The preceding example shows how to look up a layout by type.

CMake target `remove-a-layout-slide`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGlobalLayoutSlideCollection.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/SlideLayoutType.h>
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

    // Get a layout slide by type and remove it.
    auto blankLayoutSlide = presentation->get_LayoutSlides()->Add(
        presentation->get_Master(0), SlideLayoutType::Custom, u"Unused demo");
    presentation->get_LayoutSlides()->Remove(blankLayoutSlide);

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-a-layout-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-a-layout-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-a-layout-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        for (const auto& layout : reopened->get_LayoutSlides())
            check(layout->get_Name() != u"Unused demo", "unused layout removed");
        result << "{\"removed_named_layout\":true}\n";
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

## **Remove Unused Layout Slides**

To reduce the presentation size, you may want to remove layout slides that are not used by any normal slides.

CMake target `remove-unused-layout-slides`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGlobalLayoutSlideCollection.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/SlideLayoutType.h>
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

    // Automatically removes all layout slides not referenced by any slide.
    auto layouts = presentation->get_LayoutSlides();
    const auto before = layouts->get_Count();
    layouts->RemoveUnused();
    const auto after = layouts->get_Count();
    check(after > 0 && after < before, "remove unused layouts and keep in-use layout");

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-unused-layout-slides.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-unused-layout-slides.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-unused-layout-slides.json");
    check(static_cast<bool>(result), "open results file");
    {
        check(reopened->get_LayoutSlides()->get_Count() == after, "persisted reduced layout count");
        check(reopened->get_Slide(0)->get_LayoutSlide() != nullptr, "kept layout in use");
        result << "{\"unused_layouts_removed\":true}\n";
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

## **Clone a Layout Slide**

You can duplicate a layout slide using the `AddClone` method.

CMake target `clone-a-layout-slide`.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IGlobalLayoutSlideCollection.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/SlideLayoutType.h>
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

    // Get an existing layout slide by type.
    auto blankLayoutSlide = presentation->get_LayoutSlides()->GetByType(SlideLayoutType::Blank);

    // Clone the layout slide to the end of the layout slide collection.
    auto clonedLayoutSlide = presentation->get_LayoutSlides()->AddClone(blankLayoutSlide);
    const auto layoutCount = presentation->get_LayoutSlides()->get_Count();
    check(clonedLayoutSlide != blankLayoutSlide, "distinct cloned layout");

    // Reopen the saved deck and check the result.
    presentation->Save(u"clone-a-layout-slide.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"clone-a-layout-slide.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("clone-a-layout-slide.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto last = reopened->get_LayoutSlide(layoutCount-1);
        check(reopened->get_LayoutSlides()->get_Count() == layoutCount &&
              last->get_LayoutType() == SlideLayoutType::Blank, "persisted clone of blank layout");
        result << "{\"blank_layout_cloned\":true}\n";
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

> ✅ **Summary:** Layout slides are powerful tools for managing consistent formatting across slides. Aspose.Slides allows full control over creating, managing, and optimizing layout slides.
