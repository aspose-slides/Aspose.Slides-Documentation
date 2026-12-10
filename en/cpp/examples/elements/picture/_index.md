---
title: Picture
type: docs
weight: 50
url: /cpp/examples/elements/picture/
keywords:
- code example
- picture
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Insert an in-memory image into a slide and access its picture frame with Aspose.Slides for C++."
---

This article demonstrates how to insert and access pictures from in-memory images using **Aspose.Slides for C++**. The examples below create an image in memory, place it on a slide, and then retrieve it.


[Download the complete CMake project](picture-cpp.zip).

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add a Picture**

This code generates a small bitmap, converts it to a stream, and inserts it as a picture frame on the first slide.

CMake target `add-a-picture`.

```cpp
#include <DOM/IImageCollection.h>
#include <DOM/IPPImage.h>
#include <DOM/IPictureFillFormat.h>
#include <DOM/IPictureFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlidesPicture.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <drawing/bitmap.h>
#include <drawing/color.h>
#include <drawing/graphics.h>
#include <drawing/imaging/image_format.h>
#include <drawing/imaging/pixel_format.h>
#include <drawing/solid_brush.h>
#include <system/environment.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;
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

    // Create a simple in-memory image.
    auto bitmap = MakeObject<Bitmap>(100, 100, System::Drawing::Imaging::PixelFormat::Format32bppArgb);
    auto graphics = Graphics::FromImage(bitmap.get());
    graphics->FillRectangle(MakeObject<SolidBrush>(Color::FromArgb(144, 238, 144)), 0, 0, 100, 100);
    graphics->Dispose();

    // Convert the bitmap to a byte array.
    auto bitmapStream = MakeObject<MemoryStream>();
    bitmap->Save(bitmapStream, System::Drawing::Imaging::ImageFormat::get_Png());
    auto pngBytes = bitmapStream->ToArray();

    // Add the image to the presentation.
    auto image = presentation->get_Images()->AddImage(MakeObject<MemoryStream>(pngBytes));

    // Insert a picture frame showing the image on the first slide.
    slide->get_Shapes()->AddPictureFrame(
        ShapeType::Rectangle, 50, 50, bitmap->get_Width(), bitmap->get_Height(), image);

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-a-picture.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-a-picture.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-a-picture.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto shape = ExplicitCast<IPictureFrame>(reopened->get_Slide(0)->get_Shape(0));
        check(shape->get_PictureFormat()->get_Picture()->get_Image()->get_Width() == 100 && shape->get_Height() == 100, "persisted picture properties");
        result << "{\"image_width\":100,\"frame_height\":100}\n";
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

## **Access a Picture**

This example ensures a slide contains a picture frame and then accesses the first one it finds.

CMake target `access-a-picture`.

```cpp
#include <DOM/IImageCollection.h>
#include <DOM/IPPImage.h>
#include <DOM/IPictureFillFormat.h>
#include <DOM/IPictureFrame.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlidesPicture.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <drawing/bitmap.h>
#include <drawing/imaging/image_format.h>
#include <drawing/imaging/pixel_format.h>
#include <system/environment.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
using namespace System;
using namespace System::Drawing;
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

    auto bitmap = MakeObject<Bitmap>(40, 40, System::Drawing::Imaging::PixelFormat::Format32bppArgb);
    auto bitmapStream = MakeObject<MemoryStream>();
    bitmap->Save(bitmapStream, System::Drawing::Imaging::ImageFormat::get_Png());
    auto pngBytes = bitmapStream->ToArray();

    auto image = presentation->get_Images()->AddImage(MakeObject<MemoryStream>(pngBytes));
    slide->get_Shapes()->AddPictureFrame(ShapeType::Rectangle, 0, 0, 40, 40, image);

    auto pictureFrame = SharedPtr<IPictureFrame>();
    for (auto&& shape : slide->get_Shapes())
    {
        if (ObjectExt::Is<IPictureFrame>(shape))
        {
            pictureFrame = ExplicitCast<IPictureFrame>(shape);
            break;
        }
    }
    check(pictureFrame != nullptr, "picture found");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-a-picture.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-a-picture.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-a-picture.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto shape = ExplicitCast<IPictureFrame>(reopened->get_Slide(0)->get_Shape(0));
        check(shape->get_PictureFormat()->get_Picture()->get_Image()->get_Width() == 40 && shape->get_Height() == 40, "persisted picture properties");
        result << "{\"image_width\":40,\"frame_height\":40}\n";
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
