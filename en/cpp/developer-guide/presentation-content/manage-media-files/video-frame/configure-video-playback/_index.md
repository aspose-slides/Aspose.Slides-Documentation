---
title: Configure Video Playback in Presentations Using C++
linktitle: Video Playback
type: docs
weight: 20
url: /cpp/configure-video-playback/
keywords:
- video playback
- volume
- full screen
- rewind
- trim video
- loop video
- video frame
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Set video volume, enable full-screen playback, rewind videos, and adjust trim times in PowerPoint with Aspose.Slides for C++."
---

## **Overview**

After you [add a video to a slide](/slides/cpp/manage-video/), you can set the volume, choose whether playback starts automatically or on click, and enable full-screen playback. Aspose.Slides for C++ stores these settings on the video frame, so you can also change them in an existing presentation.

For a live demonstration, you might want the video to rewind when it ends so the presenter can replay it on demand. For an unattended presentation, you can loop the video so it repeats automatically. If only part of the recording is relevant, set trim times to skip the beginning or end while keeping the original video intact.

## **Set Video Volume Precisely**

[IVideoFrame::set_VolumeValue](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/set_volumevalue/) sets a floating-point percentage from 0 to 100. Use it when the presets available through [set_Volume](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/set_volume/) are too coarse. For example, `75.5f` requests 75.5% volume.

This example embeds `video.mp4`, enables automatic playback, saves the presentation, and reads the stored percentage back.

```cpp
#include <system/console.h>
#include <DOM/VideoPlayModePreset.h>
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IVideoCollection.h>
#include <DOM/IVideoFrame.h>
#include <Export/SaveFormat.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto volume = 75.5f;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto videoBytes = File::ReadAllBytes(u"video.mp4");
auto video = presentation->get_Videos()->AddVideo(videoBytes);

auto frame = slide->get_Shapes()->AddVideoFrame(50, 50, 320, 180, video);
frame->set_PlayMode(VideoPlayModePreset::Auto);
frame->set_VolumeValue(volume);

presentation->Save(u"video-volume.pptx", SaveFormat::Pptx);
presentation->Dispose();

auto saved = MakeObject<Presentation>(u"video-volume.pptx");
auto savedFrame = AsCast<IVideoFrame>(saved->get_Slide(0)->get_Shape(0));
if (savedFrame)
    Console::WriteLine(savedFrame->get_VolumeValue());
else
    Console::WriteLine(u"The first shape is not a video frame.");
saved->Dispose();
```

Validate the input before assigning it because the setter may accept values outside the documented range. The Low, Medium, and Loud presets correspond to 20%, 50%, and 80%, respectively. Setting a preset can replace an earlier percentage, so assign the percentage last when you need an exact value. Pass [AudioVolumeMode::Mute](https://reference.aspose.com/slides/cpp/aspose.slides/audiovolumemode/) to [set_Volume](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/set_volume/) to mute the video explicitly. Setting the volume to zero does not select the mute preset.

Explicitly call [set_PlayMode](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/set_playmode/) when configuring a linked video too, and keep its media file available to the viewer. Saving and reopening verifies the stored setting. Actual playback and loudness depend on the presentation player and its audio settings.

## **Play a Video in Full-Screen Mode**

In a training presentation, you can play a software demonstration in full-screen mode so the audience can see the details. Call [set_FullScreenMode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_fullscreenmode/) with `true` to enable this behavior during playback.

This example opens a presentation, finds the first [IVideoFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/) on the first slide, and enables full-screen playback. The input presentation must contain at least one slide with an existing video frame on the first slide.

```cpp
#include <system/console.h>
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IVideoFrame.h>
#include <Export/SaveFormat.h>
#include <system/enumerator_adapter.h>
#include <system/shared_ptr.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"training.pptx");
auto slide = presentation->get_Slide(0);

SharedPtr<IVideoFrame> videoFrame;
for (auto&& shape : IterateOver(slide->get_Shapes()))
{
    videoFrame = AsCast<IVideoFrame>(shape);
    if (videoFrame)
        break;
}
if (!videoFrame)
{
    Console::WriteLine(u"No video frame found on the first slide.");
    presentation->Dispose();
    return;
}

videoFrame->set_FullScreenMode(true);

presentation->Save(u"full_screen_video.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

Full-screen playback controls how the video is displayed. Independently, [set_PlayMode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_playmode/) controls whether it starts automatically or on click, and [set_PlayLoopMode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_playloopmode/) controls whether it repeats. To choose the start behavior, set the playback mode to [VideoPlayModePreset::Auto or VideoPlayModePreset::OnClick](https://reference.aspose.com/slides/cpp/aspose.slides/videoplaymodepreset/). The example preserves the existing start and loop settings.

## **Rewind a Video After Playback**

In a training presentation, returning a demonstration video to its beginning makes it ready for the presenter to play again. Call [set_RewindVideo](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_rewindvideo/) with `true` to return the video to the beginning after playback finishes.

This example opens a presentation, finds the first [IVideoFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/) on the first slide, and enables rewinding. It disables looping so playback can finish and sets playback to start on click. The input presentation must contain at least one slide with an existing video frame on the first slide.

```cpp
#include <system/console.h>
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IVideoFrame.h>
#include <Export/SaveFormat.h>
#include <system/enumerator_adapter.h>
#include <system/shared_ptr.h>
#include <DOM/VideoPlayModePreset.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"training.pptx");
auto slide = presentation->get_Slide(0);

SharedPtr<IVideoFrame> videoFrame;
for (auto&& shape : IterateOver(slide->get_Shapes()))
{
    videoFrame = AsCast<IVideoFrame>(shape);
    if (videoFrame)
        break;
}
if (!videoFrame)
{
    Console::WriteLine(u"No video frame found on the first slide.");
    presentation->Dispose();
    return;
}

videoFrame->set_RewindVideo(true);
videoFrame->set_PlayLoopMode(false);
videoFrame->set_PlayMode(VideoPlayModePreset::OnClick);

presentation->Save(u"rewind_video.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

Rewinding returns the video to its beginning without starting it again. In contrast, enabling [set_PlayLoopMode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_playloopmode/) repeats playback automatically. Keep looping disabled when you want the video to finish and remain ready to replay. [set_PlayMode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_playmode/) independently controls automatic or on-click startup. This example uses [VideoPlayModePreset::OnClick](https://reference.aspose.com/slides/cpp/aspose.slides/videoplaymodepreset/) so the presenter controls when playback starts. Set the playback mode after the loop setting, as shown in the example. Rewinding works independently of [set_FullScreenMode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_fullscreenmode/).

## **Trim a Video Frame**

Use [IVideoFrame::set_TrimFromStart](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/set_trimfromstart/) and [IVideoFrame::set_TrimFromEnd](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/set_trimfromend/) to skip part of the beginning or end of a video during playback. Both values are in milliseconds. Trimming changes playback settings without modifying the embedded video data.

### **Set Trim Settings**

This example embeds a local video and skips the first 2.5 seconds and the last second during playback. Use a video longer than 3.5 seconds so a playable segment remains.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IVideoCollection.h>
#include <DOM/IVideoFrame.h>
#include <Export/SaveFormat.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto videoData = File::ReadAllBytes(u"video.mp4");
auto video = presentation->get_Videos()->AddVideo(videoData);

auto videoFrame = slide->get_Shapes()->AddVideoFrame(50, 50, 640, 360, video);
videoFrame->set_TrimFromStart(2500.0f);
videoFrame->set_TrimFromEnd(1000.0f);

presentation->Save(u"video_with_trim.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

### **Read Trim Settings**

This example prints the trim values of the first video frame on the first slide in milliseconds. The presentation must contain at least one slide. If that slide has no video frame, the example prints a diagnostic message. The preceding example produces values of 2500 and 1000.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IVideoFrame.h>
#include <system/enumerator_adapter.h>
#include <system/shared_ptr.h>
#include <system/console.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"video_with_trim.pptx");
auto slide = presentation->get_Slide(0);

SharedPtr<IVideoFrame> videoFrame;
for (auto&& shape : IterateOver(slide->get_Shapes()))
{
    videoFrame = AsCast<IVideoFrame>(shape);
    if (videoFrame)
        break;
}
if (!videoFrame)
{
    Console::WriteLine(u"No video frame found on the first slide.");
    presentation->Dispose();
    return;
}

Console::WriteLine(String::Format(u"Trim from start: {0} ms", videoFrame->get_TrimFromStart()));
Console::WriteLine(String::Format(u"Trim from end: {0} ms", videoFrame->get_TrimFromEnd()));
presentation->Dispose();
```

## **FAQ**

**Which video playback parameters can be changed for a video frame?**

You can control the [playback mode](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_playmode/) (auto or on click) and [looping](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/set_playloopmode/). These options are available via the [VideoFrame](https://reference.aspose.com/slides/cpp/aspose.slides/videoframe/) object's methods.
