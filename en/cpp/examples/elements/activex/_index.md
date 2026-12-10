---
title: ActiveX
type: docs
weight: 200
url: /cpp/examples/elements/activex/
keywords:
- code example
- ActiveX
- PowerPoint
- presentation
- C++
- Aspose.Slides
description: "Add, inspect, configure, and remove ActiveX controls in presentations with Aspose.Slides for C++."
---

This article demonstrates how to add, access, remove, and configure ActiveX controls in a presentation using **Aspose.Slides for C++**.


[Download the complete CMake project](activex-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add an ActiveX Control**

Insert a new ActiveX control and optionally set its properties.

CMake target `add-an-activex-control`.

```cpp
#include <DOM/ControlType.h>
#include <DOM/IControl.h>
#include <DOM/IControlCollection.h>
#include <DOM/IControlPropertiesCollection.h>
#include <DOM/ISlide.h>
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
using namespace Aspose::Slides::Export;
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

    // Add a new ActiveX control.
    auto control = slide->get_Controls()->AddControl(ControlType::WindowsMediaPlayer, 50, 50, 100, 50);

    // Optionally set some properties.
    control->get_Properties()->Add(u"Value", u"Default text");

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-an-activex-control.pptm", Aspose::Slides::Export::SaveFormat::Pptm);
    auto reopened = MakeObject<Presentation>(u"add-an-activex-control.pptm");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-an-activex-control.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto controls = reopened->get_Slide(0)->get_Controls();
        check(controls->get_Count() == 1, "ActiveX control count");
        check(reopened->get_Slide(0)->get_Control(0)->get_Property(u"Value") == u"Default text", "ActiveX value");
        result << "{\"controls\":1}\n";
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

## **Access an ActiveX Control**

Read information from the first ActiveX control on the slide.

CMake target `access-an-activex-control`.

```cpp
#include <DOM/ControlType.h>
#include <DOM/IControl.h>
#include <DOM/IControlCollection.h>
#include <DOM/IControlPropertiesCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/console.h>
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
    auto exampleControl = slide->get_Controls()->AddControl(ControlType::WindowsMediaPlayer, 50, 50, 100, 50);
    exampleControl->get_Properties()->Add(u"Value", u"Default text");

    if (slide->get_Controls()->get_Count() > 0)
    {
        // Access the first ActiveX control.
        auto control = slide->get_Control(0);

        Console::WriteLine(u"Control Name: {0}", control->get_Name());
        Console::WriteLine(u"Value: {0}", control->get_Property(u"Value"));
    }

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-an-activex-control.pptm", Aspose::Slides::Export::SaveFormat::Pptm);
    auto reopened = MakeObject<Presentation>(u"access-an-activex-control.pptm");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-an-activex-control.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto controls = reopened->get_Slide(0)->get_Controls();
        check(controls->get_Count() == 1, "ActiveX control count");
        check(reopened->get_Slide(0)->get_Control(0)->get_Property(u"Value") == u"Default text", "ActiveX value");
        result << "{\"controls\":1}\n";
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

## **Remove an ActiveX Control**

Delete an existing ActiveX control from the slide.

CMake target `remove-an-activex-control`.

```cpp
#include <DOM/ControlType.h>
#include <DOM/IControl.h>
#include <DOM/IControlCollection.h>
#include <DOM/IControlPropertiesCollection.h>
#include <DOM/ISlide.h>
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
using namespace Aspose::Slides::Export;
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
    auto exampleControl = slide->get_Controls()->AddControl(ControlType::WindowsMediaPlayer, 50, 50, 100, 50);
    exampleControl->get_Properties()->Add(u"Value", u"Default text");

    if (slide->get_Controls()->get_Count() > 0)
    {
        // Remove the first ActiveX control.
        slide->get_Controls()->RemoveAt(0);
    }

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-an-activex-control.pptm", Aspose::Slides::Export::SaveFormat::Pptm);
    auto reopened = MakeObject<Presentation>(u"remove-an-activex-control.pptm");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-an-activex-control.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto controls = reopened->get_Slide(0)->get_Controls();
        check(controls->get_Count() == 0, "ActiveX control count");
        result << "{\"controls\":0}\n";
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

## **Set ActiveX Properties**

Add a control and configure several ActiveX properties.

CMake target `set-activex-properties`.

```cpp
#include <DOM/ControlType.h>
#include <DOM/IControl.h>
#include <DOM/IControlCollection.h>
#include <DOM/IControlPropertiesCollection.h>
#include <DOM/ISlide.h>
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
using namespace Aspose::Slides::Export;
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

    // Add a Windows Media Player control and configure properties.
    auto control = slide->get_Controls()->AddControl(ControlType::WindowsMediaPlayer, 50, 50, 150, 50);
    control->set_Property(u"Caption", u"Click Me");
    control->set_Property(u"Enabled", u"true");

    // Reopen the saved deck and check the result.
    presentation->Save(u"set-activex-properties.pptm", Aspose::Slides::Export::SaveFormat::Pptm);
    auto reopened = MakeObject<Presentation>(u"set-activex-properties.pptm");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("set-activex-properties.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto controls = reopened->get_Slide(0)->get_Controls();
        check(controls->get_Count() == 1, "ActiveX control count");
        auto control = reopened->get_Slide(0)->get_Control(0);
        check(control->get_Property(u"Caption") == u"Click Me" &&
              control->get_Property(u"Enabled") == u"true", "ActiveX property values");
        result << "{\"controls\":1}\n";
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
