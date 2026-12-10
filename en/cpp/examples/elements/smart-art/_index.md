---
title: SmartArt
type: docs
weight: 140
url: /cpp/examples/elements/smart-art/
keywords:
- code example
- SmartArt
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Add, access, and remove SmartArt and change its layout with Aspose.Slides for C++."
---

This article demonstrates how to add SmartArt graphics, access them, remove them, and change layouts using **Aspose.Slides for C++**.


[Download the complete CMake project](smart-art-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add SmartArt**

Insert a SmartArt graphic using one of the built-in layouts.

CMake target `add-smartart`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/SmartArt/ISmartArt.h>
#include <DOM/SmartArt/ISmartArtNodeCollection.h>
#include <DOM/SmartArt/SmartArtLayoutType.h>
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
using namespace Aspose::Slides::SmartArt;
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

    auto smartArt = slide->get_Shapes()->AddSmartArt(50.0f, 50.0f, 400.0f, 300.0f, SmartArtLayoutType::BasicProcess);

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-smartart.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-smartart.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-smartart.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto shape = ExplicitCast<ISmartArt>(reopened->get_Slide(0)->get_Shape(0));
        check(shape->get_Layout() == SmartArtLayoutType::BasicProcess && shape->get_AllNodes()->get_Count() > 0, "persisted smart-art properties");
        result << "{\"layout\":\"BasicProcess\",\"has_nodes\":true}\n";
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

## **Access SmartArt**

Retrieve the first SmartArt object on a slide.

CMake target `access-smartart`.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/SmartArt/ISmartArt.h>
#include <DOM/SmartArt/ISmartArtNodeCollection.h>
#include <DOM/SmartArt/SmartArtLayoutType.h>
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
using namespace Aspose::Slides::SmartArt;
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

    auto smartArt = slide->get_Shapes()->AddSmartArt(50.0f, 50.0f, 400.0f, 300.0f, SmartArtLayoutType::BasicProcess);

    auto firstSmartArt = SharedPtr<ISmartArt>();
    for (auto&& shape : slide->get_Shapes())
    {
        if (ObjectExt::Is<ISmartArt>(shape))
        {
            firstSmartArt = ExplicitCast<ISmartArt>(shape);
            break;
        }
    }
    check(firstSmartArt == smartArt, "find SmartArt shape");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-smartart.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-smartart.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-smartart.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto shape = ExplicitCast<ISmartArt>(reopened->get_Slide(0)->get_Shape(0));
        check(shape->get_Layout() == SmartArtLayoutType::BasicProcess && shape->get_AllNodes()->get_Count() > 0, "persisted smart-art properties");
        result << "{\"layout\":\"BasicProcess\",\"has_nodes\":true}\n";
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

## **Remove SmartArt**

Delete a SmartArt shape from the slide.

CMake target `remove-smartart`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/SmartArt/ISmartArt.h>
#include <DOM/SmartArt/SmartArtLayoutType.h>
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
using namespace Aspose::Slides::SmartArt;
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

    auto smartArt = slide->get_Shapes()->AddSmartArt(50.0f, 50.0f, 400.0f, 300.0f, SmartArtLayoutType::BasicProcess);

    slide->get_Shapes()->Remove(smartArt);

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-smartart.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-smartart.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-smartart.json");
    check(static_cast<bool>(result), "open results file");
    {
        int found = 0;
        for (const auto& shape : reopened->get_Slide(0)->get_Shapes())
            if (ObjectExt::Is<ISmartArt>(shape))
                ++found;
        check(found == 0, "smart-art shape count");
        result << "{\"shape_count\":0}\n";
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

## **Change SmartArt Layout**

Update the layout type of an existing SmartArt graphic.

CMake target `change-smartart-layout`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/SmartArt/ISmartArt.h>
#include <DOM/SmartArt/ISmartArtNodeCollection.h>
#include <DOM/SmartArt/SmartArtLayoutType.h>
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
using namespace Aspose::Slides::SmartArt;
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

    auto smartArt = slide->get_Shapes()->AddSmartArt(50.0f, 50.0f, 400.0f, 300.0f, SmartArtLayoutType::BasicBlockList);
    smartArt->set_Layout(SmartArtLayoutType::VerticalPictureList);

    // Reopen the saved deck and check the result.
    presentation->Save(u"change-smartart-layout.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"change-smartart-layout.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("change-smartart-layout.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto shape = ExplicitCast<ISmartArt>(reopened->get_Slide(0)->get_Shape(0));
        check(shape->get_Layout() == SmartArtLayoutType::VerticalPictureList && shape->get_AllNodes()->get_Count() > 0, "persisted smart-art properties");
        result << "{\"layout\":\"VerticalPictureList\",\"has_nodes\":true}\n";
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
