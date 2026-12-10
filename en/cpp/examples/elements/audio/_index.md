---
title: Audio
type: docs
weight: 70
url: /cpp/examples/elements/audio/
keywords:
- code example
- audio
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Embed WAV audio on a slide, access and remove audio frames, and set automatic playback with Aspose.Slides for C++."
---

This article demonstrates how to embed audio frames and control playback with **Aspose.Slides for C++**. The following examples show basic audio operations.


[Download the complete CMake project](audio-cpp.zip).

## Project inputs

- `fixtures/tone.wav` — Original synthetic 0.2-second 440 Hz tone, mono 16-bit PCM at 8 kHz.

## Build and run

1. Install the [tested C++ toolchain and Aspose.Slides 26.11 ZIP](/slides/cpp/examples/getting-started/).
2. Extract the project ZIP. On Windows, use project and build paths without spaces. In an x64 Native Tools Command Prompt, configure with `cmake -S . -B build -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release -DCMAKE_TRY_COMPILE_CONFIGURATION=Release -DASPOSE_SLIDES_DIR="C:\path\to\sdk"`. On Linux use `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DASPOSE_SLIDES_DIR=/path/to/sdk`. Use the directory that contains both SDK subdirectories.
3. Run `cmake --build build` and `ctest --test-dir build --output-on-failure`. Each program writes its deck and JSON check to `build`.

For a single example, add `-DSLIDES_EXAMPLE=<target>` using the target shown above its source. Set `ASPOSE_LICENSE_PATH` to the absolute path of your valid Aspose.Slides for C++ license for licensed output. Leave it unset for evaluation. Evaluation adds a watermark and can truncate text returned by getters.

## **Add an Audio Frame**

Embed the supplied WAV file in an audio frame on the slide.

CMake target `add-an-audio-frame`.

```cpp
#include <DOM/IAudio.h>
#include <DOM/IAudioCollection.h>
#include <DOM/IAudioFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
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

    // Create an empty audio frame (audio will be embedded later).
    auto input = System::IO::File::ReadAllBytes(u"fixtures/tone.wav");
    auto audio = presentation->get_Audios()->AddAudio(input);
    auto audioFrame = slide->get_Shapes()->AddAudioFrameEmbedded(50.0f, 50.0f, 100.0f, 100.0f, audio);

    // Reopen the saved deck and check the result.
    presentation->Save(u"add-an-audio-frame.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"add-an-audio-frame.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("add-an-audio-frame.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IAudioFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto bytes = frame->get_EmbeddedAudio()->get_BinaryData();
        check(bytes->get_Length() == input->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), input->begin()), "embedded audio bytes");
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

## **Access an Audio Frame**

This code retrieves the first audio frame on a slide.

CMake target `access-an-audio-frame`.

```cpp
#include <DOM/IAudio.h>
#include <DOM/IAudioCollection.h>
#include <DOM/IAudioFrame.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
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

    auto input = System::IO::File::ReadAllBytes(u"fixtures/tone.wav");
    auto audio = presentation->get_Audios()->AddAudio(input);
    auto audioFrame = slide->get_Shapes()->AddAudioFrameEmbedded(50.0f, 50.0f, 100.0f, 100.0f, audio);

    // Access the first audio frame on the slide.
    auto firstAudio = SharedPtr<IAudioFrame>();
    for (auto&& shape : slide->get_Shapes())
    {
        if (ObjectExt::Is<IAudioFrame>(shape))
        {
            firstAudio = ExplicitCast<IAudioFrame>(shape);
            break;
        }
    }
    check(firstAudio == audioFrame, "selected audio frame");

    // Reopen the saved deck and check the result.
    presentation->Save(u"access-an-audio-frame.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"access-an-audio-frame.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("access-an-audio-frame.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IAudioFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto bytes = frame->get_EmbeddedAudio()->get_BinaryData();
        check(bytes->get_Length() == input->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), input->begin()), "embedded audio bytes");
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

## **Remove an Audio Frame**

Delete a previously added audio frame.

CMake target `remove-an-audio-frame`.

```cpp
#include <DOM/IAudio.h>
#include <DOM/IAudioCollection.h>
#include <DOM/IAudioFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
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

    auto input = System::IO::File::ReadAllBytes(u"fixtures/tone.wav");
    auto audio = presentation->get_Audios()->AddAudio(input);
    auto audioFrame = slide->get_Shapes()->AddAudioFrameEmbedded(50.0f, 50.0f, 100.0f, 100.0f, audio);

    // Remove the audio frame.
    slide->get_Shapes()->Remove(audioFrame);

    // Reopen the saved deck and check the result.
    presentation->Save(u"remove-an-audio-frame.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"remove-an-audio-frame.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("remove-an-audio-frame.json");
    check(static_cast<bool>(result), "open results file");
    {
        int found = 0;
        for (const auto& shape : reopened->get_Slide(0)->get_Shapes())
            if (ObjectExt::Is<IAudioFrame>(shape))
                ++found;
        check(found == 0, "audio shape count");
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

## **Set Audio Playback**

Configure the audio frame to play automatically at 75% volume when the slide appears.

CMake target `set-audio-playback`.

```cpp
#include <DOM/AudioPlayModePreset.h>
#include <DOM/IAudio.h>
#include <DOM/IAudioCollection.h>
#include <DOM/IAudioFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Util/License.h>
#include <system/array.h>
#include <system/environment.h>
#include <system/io/file.h>
#include <system/io/memory_stream.h>
#include <system/object_ext.h>
#include <system/scope_guard.h>
#include <system/smart_ptr.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>

using namespace Aspose::Slides;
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

    auto input = System::IO::File::ReadAllBytes(u"fixtures/tone.wav");
    auto audio = presentation->get_Audios()->AddAudio(input);
    auto audioFrame = slide->get_Shapes()->AddAudioFrameEmbedded(50.0f, 50.0f, 100.0f, 100.0f, audio);

    // Play automatically at 75% volume when the slide appears.
    audioFrame->set_PlayMode(AudioPlayModePreset::Auto);
    audioFrame->set_VolumeValue(75.0f);

    // Reopen the saved deck and check the result.
    presentation->Save(u"set-audio-playback.pptx", Aspose::Slides::Export::SaveFormat::Pptx);
    auto reopened = MakeObject<Presentation>(u"set-audio-playback.pptx");
    const auto disposeReopened = MakeScopeGuard([&] { reopened->Dispose(); });
    std::ofstream result("set-audio-playback.json");
    check(static_cast<bool>(result), "open results file");
    {
        auto frame = ExplicitCast<IAudioFrame>(reopened->get_Slide(0)->get_Shape(0));
        auto bytes = frame->get_EmbeddedAudio()->get_BinaryData();
        check(bytes->get_Length() == input->get_Length() &&
              std::equal(bytes->begin(), bytes->end(), input->begin()), "embedded audio bytes");
        check(frame->get_PlayMode() == AudioPlayModePreset::Auto, "autoplay setting");
        check(frame->get_VolumeValue() == 75.0f, "audio volume");
        result << "{\"embedded_bytes_match\":true,\"play_mode\":\"auto\",\"volume_percent\":75}\n";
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
