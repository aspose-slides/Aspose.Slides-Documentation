---
title: Configure Video Playback in Presentations in Python
linktitle: Video Playback
type: docs
weight: 20
url: /python-net/configure-video-playback/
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
- Python
- Aspose.Slides
description: "Set video volume, enable full-screen playback, rewind videos, and adjust trim times in PowerPoint with Aspose.Slides for Python via .NET."
---

## **Overview**

After you [add a video to a slide](/slides/python-net/manage-video/), you can set the volume, choose whether playback starts automatically or on click, and enable full-screen playback. Aspose.Slides for Python via .NET stores these settings on the video frame, so you can also change them in an existing presentation.

For a live demonstration, you might want the video to rewind when it ends so the presenter can replay it on demand. For an unattended presentation, you can loop the video so it repeats automatically. If only part of the recording is relevant, set trim times to skip the beginning or end while keeping the original video intact.

## **Set Video Volume Precisely**

[VideoFrame.volume_value](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/volume_value/) sets a floating-point percentage from 0 to 100. Use it when the [volume](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/volume/) presets are too coarse. For example, `75.5` requests 75.5% volume.

This example embeds `video.mp4`, enables automatic playback, saves the presentation, and reads the stored percentage back.

```python
from pathlib import Path
import aspose.slides as slides

volume = 75.5

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    video_bytes = Path("video.mp4").read_bytes()
    video = presentation.videos.add_video(video_bytes)

    frame = slide.shapes.add_video_frame(50, 50, 320, 180, video)
    frame.play_mode = slides.VideoPlayModePreset.AUTO
    frame.volume_value = volume

    presentation.save("video-volume.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("video-volume.pptx") as saved:
    saved_frame = next(shape for shape in saved.slides[0].shapes if isinstance(shape, slides.VideoFrame))
    print(saved_frame.volume_value)
```

Validate the input before assigning it because the setter may accept values outside the documented range. The LOW, MEDIUM, and LOUD presets correspond to 20%, 50%, and 80%, respectively. Setting a preset can replace an earlier percentage, so assign the percentage last when you need an exact value. Use [AudioVolumeMode.MUTE](https://reference.aspose.com/slides/python-net/aspose.slides/audiovolumemode/) to mute the video explicitly. Setting the volume to zero does not select the mute preset.

Explicitly set [play_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_mode/) when configuring a linked video too, and keep its media file available to the viewer. Saving and reopening verifies the stored setting. Actual playback and loudness depend on the presentation player and its audio settings.

## **Play a Video in Full-Screen Mode**

In a training presentation, you can play a software demonstration in full-screen mode so the audience can see the details. Set [full_screen_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/full_screen_mode/) to `True` to enable this behavior during playback.

This example opens a presentation, finds the first [VideoFrame](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/) on the first slide, and enables full-screen playback. The input presentation must contain at least one slide with an existing video frame on the first slide.

```python
import aspose.slides as slides

with slides.Presentation("training.pptx") as presentation:
    slide = presentation.slides[0]

    video_frame = next((shape for shape in slide.shapes if isinstance(shape, slides.VideoFrame)), None)
    if video_frame is None:
        print("No video frame found on the first slide.")
    else:
        video_frame.full_screen_mode = True

        presentation.save("full_screen_video.pptx", slides.export.SaveFormat.PPTX)
```

Full-screen playback controls how the video is displayed. Independently, [play_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_mode/) controls whether it starts automatically or on click, and [play_loop_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_loop_mode/) controls whether it repeats. To choose the start behavior, set the playback mode to [VideoPlayModePreset.AUTO or VideoPlayModePreset.ON_CLICK](https://reference.aspose.com/slides/python-net/aspose.slides/videoplaymodepreset/). The example preserves the existing start and loop settings.

## **Rewind a Video After Playback**

In a training presentation, returning a demonstration video to its beginning makes it ready for the presenter to play again. Set [rewind_video](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/rewind_video/) to `True` to return the video to the beginning after playback finishes.

This example opens a presentation, finds the first [VideoFrame](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/) on the first slide, and enables rewinding. It disables looping so playback can finish and sets playback to start on click. The input presentation must contain at least one slide with an existing video frame on the first slide.

```python
import aspose.slides as slides

with slides.Presentation("training.pptx") as presentation:
    slide = presentation.slides[0]

    video_frame = next((shape for shape in slide.shapes if isinstance(shape, slides.VideoFrame)), None)
    if video_frame is None:
        print("No video frame found on the first slide.")
    else:
        video_frame.rewind_video = True
        video_frame.play_loop_mode = False
        video_frame.play_mode = slides.VideoPlayModePreset.ON_CLICK

        presentation.save("rewind_video.pptx", slides.export.SaveFormat.PPTX)
```

Rewinding returns the video to its beginning without starting it again. In contrast, enabling [play_loop_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_loop_mode/) repeats playback automatically. Keep looping disabled when you want the video to finish and remain ready to replay. [play_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_mode/) independently controls automatic or on-click startup. This example uses [VideoPlayModePreset.ON_CLICK](https://reference.aspose.com/slides/python-net/aspose.slides/videoplaymodepreset/) so the presenter controls when playback starts. Set the playback mode after the loop setting, as shown in the example. Rewinding works independently of [full_screen_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/full_screen_mode/).

## **Trim a Video Frame**

Use [VideoFrame.trim_from_start](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/trim_from_start/) and [VideoFrame.trim_from_end](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/trim_from_end/) to skip part of the beginning or end of a video during playback. Both values are in milliseconds. Trimming changes playback settings without modifying the embedded video data.

### **Set Trim Settings**

This example embeds a local video and skips the first 2.5 seconds and the last second during playback. Use a video longer than 3.5 seconds so a playable segment remains.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("video.mp4", "rb") as video_stream:
        video_data = video_stream.read()
    video = presentation.videos.add_video(video_data)

    video_frame = slide.shapes.add_video_frame(50, 50, 640, 360, video)
    video_frame.trim_from_start = 2500.0
    video_frame.trim_from_end = 1000.0

    presentation.save("video_with_trim.pptx", slides.export.SaveFormat.PPTX)
```

### **Read Trim Settings**

This example prints the trim values of the first video frame on the first slide in milliseconds. The presentation must contain at least one slide. If that slide has no video frame, the example prints a diagnostic message. The preceding example produces values of 2500 and 1000.

```python
import aspose.slides as slides

with slides.Presentation("video_with_trim.pptx") as presentation:
    slide = presentation.slides[0]

    for shape in slide.shapes:
        if isinstance(shape, slides.VideoFrame):
            print(f"Trim from start: {shape.trim_from_start} ms")
            print(f"Trim from end: {shape.trim_from_end} ms")
            break
    else:
        print("No video frame found on the first slide.")
```

## **FAQ**

**Which video playback parameters can be changed for a video frame?**

You can control the [playback mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_mode/) (auto or on click) and [looping](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_loop_mode/). These options are available via the [VideoFrame](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/) object's properties.
