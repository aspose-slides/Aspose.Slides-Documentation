---
title: OLE Object
type: docs
weight: 210
url: /cpp/examples/elements/ole-object/
keywords:
- code example
- OLE object
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Embed a file as an OLE object, read and replace its data, and remove the object with Aspose.Slides for C++."
---

This article demonstrates embedding a file as an OLE object and updating its data using **Aspose.Slides for C++**.


[Download the complete CMake project](ole-object-cpp.zip).

## Project inputs

- `fixtures/document.pdf` — Original one-page PDF with synthetic text.
- `fixtures/picture.png` — Original 16 × 16 PNG filled with a solid color.

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add an OLE Object**

Embed a PDF file into the presentation.

CMake target `add-an-ole-object`.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace System;
using namespace System::IO;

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

    auto pdfData = File::ReadAllBytes(u"fixtures/document.pdf");
    auto dataInfo = MakeObject<OleEmbeddedDataInfo>(pdfData, u"pdf");
    auto oleFrame = slide->get_Shapes()->AddOleObjectFrame(20, 20, 50, 50, dataInfo);

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-an-ole-object.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-an-ole-object.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-an-ole-object.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IOleObjectFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto data = frame->get_EmbeddedData();
        auto bytes = data->get_EmbeddedFileData();
        const auto extension = data->get_EmbeddedFileExtension();
        check((extension == u"pdf" || extension == u".pdf") &&
              bytes->get_Length() == pdfData->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), pdfData->begin()), "OLE payload and extension");
        result << "{\"extension\":\"pdf\",\"embedded_bytes_match\":true}\n";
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

## **Access an OLE Object**

Retrieve the first OLE object frame on a slide.

CMake target `access-an-ole-object`.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace System;
using namespace System::IO;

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

    auto pdfData = File::ReadAllBytes(u"fixtures/document.pdf");
    auto dataInfo = MakeObject<OleEmbeddedDataInfo>(pdfData, u"pdf");
    auto oleFrame = slide->get_Shapes()->AddOleObjectFrame(20, 20, 50, 50, dataInfo);

    auto firstOleFrame = SharedPtr<IOleObjectFrame>();
    for (auto&& shape : slide->get_Shapes())
    {
        if (ObjectExt::Is<IOleObjectFrame>(shape))
        {
            firstOleFrame = ExplicitCast<IOleObjectFrame>(shape);
            break;
        }
    }
    check(firstOleFrame == oleFrame, "select OLE frame");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-an-ole-object.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-an-ole-object.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-an-ole-object.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IOleObjectFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto data = frame->get_EmbeddedData();
        auto bytes = data->get_EmbeddedFileData();
        const auto extension = data->get_EmbeddedFileExtension();
        check((extension == u"pdf" || extension == u".pdf") &&
              bytes->get_Length() == pdfData->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), pdfData->begin()), "OLE payload and extension");
        result << "{\"extension\":\"pdf\",\"embedded_bytes_match\":true}\n";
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

## **Remove an OLE Object**

Delete an embedded OLE object from the slide.

CMake target `remove-an-ole-object`.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <Util/License.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace System;
using namespace System::IO;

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

    auto pdfData = File::ReadAllBytes(u"fixtures/document.pdf");
    auto dataInfo = MakeObject<OleEmbeddedDataInfo>(pdfData, u"pdf");
    auto oleFrame = slide->get_Shapes()->AddOleObjectFrame(20, 20, 50, 50, dataInfo);

    slide->get_Shapes()->Remove(oleFrame);

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-an-ole-object.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-an-ole-object.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-an-ole-object.json");
    check(static_cast<bool>(result), "open results file");
    {
        int found = 0;
        for (const auto& shape : reopened->get_Slide(0)->get_Shapes())
            if (ObjectExt::Is<IOleObjectFrame>(shape))
                ++found;
        check(found == 0, "ole-object shape count");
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

## **Update OLE Object Data**

Replace the data embedded in an existing OLE object.

CMake target `update-ole-object-data`.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace System;
using namespace System::IO;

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

    auto pdfData = File::ReadAllBytes(u"fixtures/document.pdf");
    auto dataInfo = MakeObject<OleEmbeddedDataInfo>(pdfData, u"pdf");
    auto oleFrame = slide->get_Shapes()->AddOleObjectFrame(20, 20, 50, 50, dataInfo);

    auto newData = File::ReadAllBytes(u"fixtures/picture.png");
    auto newDataInfo = MakeObject<OleEmbeddedDataInfo>(newData, u"png");
    oleFrame->SetEmbeddedData(newDataInfo);

    // Reopen the saved deck and check the result.
    presentation->Save(u"update-ole-object-data.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"update-ole-object-data.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("update-ole-object-data.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IOleObjectFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto data = frame->get_EmbeddedData();
        auto bytes = data->get_EmbeddedFileData();
        const auto extension = data->get_EmbeddedFileExtension();
        check((extension == u"png" || extension == u".png") &&
              bytes->get_Length() == newData->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), newData->begin()), "OLE payload and extension");
        result << "{\"extension\":\"png\",\"embedded_bytes_match\":true}\n";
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
