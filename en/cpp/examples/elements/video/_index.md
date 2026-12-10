---
title: Video
type: docs
weight: 80
url: /cpp/examples/elements/video/
keywords:
- code example
- video
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Embed MP4 video on a slide, access and remove video frames, and set automatic playback with Aspose.Slides for C++."
---

This article demonstrates how to embed video frames and set playback options using **Aspose.Slides for C++**.


[Download the complete CMake project](video-cpp.zip).

## Project inputs

- `fixtures/video.mp4` — Original half-second synthetic H.264 clip showing a white square on blue, with no audio.

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add a Video Frame**

Embed the supplied MP4 clip in a video frame on the slide.

CMake target `add-a-video-frame`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/IVideo.h>
#include <DOM/IVideoCollection.h>
#include <DOM/IVideoFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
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

    // Add a video.
    auto input = System::IO::File::ReadAllBytes(u"fixtures/video.mp4");
    auto video = presentation->get_Videos()->AddVideo(input);
    auto videoFrame = slide->get_Shapes()->AddVideoFrame(50, 50, 320, 240, video);

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-a-video-frame.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-a-video-frame.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-a-video-frame.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IVideoFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto bytes = frame->get_EmbeddedVideo()->get_BinaryData();
        check(bytes->get_Length() == input->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), input->begin()), "embedded video bytes");
        result << "{\"embedded_bytes_match\":true}\n";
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

## **Access a Video Frame**

Retrieve the first video frame added to a slide.

CMake target `access-a-video-frame`.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/IVideo.h>
#include <DOM/IVideoCollection.h>
#include <DOM/IVideoFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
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

    auto input = System::IO::File::ReadAllBytes(u"fixtures/video.mp4");
    auto video = presentation->get_Videos()->AddVideo(input);
    auto videoFrame = slide->get_Shapes()->AddVideoFrame(50, 50, 320, 240, video);

    // Access the first video frame on the slide.
    auto firstVideo = SharedPtr<IVideoFrame>();
    for (auto&& shape : slide->get_Shapes())
    {
        if (ObjectExt::Is<IVideoFrame>(shape))
        {
            firstVideo = ExplicitCast<IVideoFrame>(shape);
            break;
        }
    }
    check(firstVideo == videoFrame, "selected video frame");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-a-video-frame.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-a-video-frame.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-a-video-frame.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IVideoFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto bytes = frame->get_EmbeddedVideo()->get_BinaryData();
        check(bytes->get_Length() == input->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), input->begin()), "embedded video bytes");
        result << "{\"embedded_bytes_match\":true}\n";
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

## **Remove a Video Frame**

Delete a video frame from the slide.

CMake target `remove-a-video-frame`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/IVideo.h>
#include <DOM/IVideoCollection.h>
#include <DOM/IVideoFrame.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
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

    auto input = System::IO::File::ReadAllBytes(u"fixtures/video.mp4");
    auto video = presentation->get_Videos()->AddVideo(input);
    auto videoFrame = slide->get_Shapes()->AddVideoFrame(50, 50, 320, 240, video);

    // Remove the video frame.
    slide->get_Shapes()->Remove(videoFrame);

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-a-video-frame.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-a-video-frame.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-a-video-frame.json");
    check(static_cast<bool>(result), "open results file");
    {
        int found = 0;
        for (const auto& shape : reopened->get_Slide(0)->get_Shapes())
            if (ObjectExt::Is<IVideoFrame>(shape))
                ++found;
        check(found == 0, "video shape count");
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

## **Set Video Playback**

Configure the video to play automatically when the slide is displayed.

CMake target `set-video-playback`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/IVideo.h>
#include <DOM/IVideoCollection.h>
#include <DOM/IVideoFrame.h>
#include <DOM/Presentation.h>
#include <DOM/VideoPlayModePreset.h>
#include <Export/SaveFormat.h>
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

    auto input = System::IO::File::ReadAllBytes(u"fixtures/video.mp4");
    auto video = presentation->get_Videos()->AddVideo(input);
    auto videoFrame = slide->get_Shapes()->AddVideoFrame(50, 50, 320, 240, video);

    // Configure the video to play automatically.
    videoFrame->set_PlayMode(VideoPlayModePreset::Auto);

    // Reopen the saved deck and check the result.
    presentation->Save(u"set-video-playback.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"set-video-playback.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("set-video-playback.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IVideoFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto bytes = frame->get_EmbeddedVideo()->get_BinaryData();
        check(bytes->get_Length() == input->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), input->begin()), "embedded video bytes");
        check(frame->get_PlayMode() == VideoPlayModePreset::Auto, "autoplay setting");
        result << "{\"embedded_bytes_match\":true,\"play_mode\":\"auto\"}\n";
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
