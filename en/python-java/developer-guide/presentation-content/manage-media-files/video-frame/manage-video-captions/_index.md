---
title: Manage Video Captions in Presentations Using Python
linktitle: Video Captions
type: docs
weight: 30
url: /python-java/manage-video-captions/
keywords:
- video captions
- closed captions
- WebVTT
- search captions
- video frame
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Add, extract, remove, and search WebVTT caption tracks in PowerPoint presentations with Aspose.Slides for Python via Java."
---

## **Overview**

Each video frame in a PowerPoint presentation can have multiple closed caption tracks, such as one for each language. Each track uses the WebVTT format to pair caption text with the times when it appears and disappears during playback.

With Aspose.Slides for Python via Java, you can use [VideoFrame.getCaptionTracks](https://reference.aspose.com/slides/python-java/aspose.slides/videoframe/#getCaptionTracks) to add a labeled track, save tracks as separate WebVTT files, or remove individual tracks or all captions from a frame. You can also search caption text across slides to find where a phrase occurs and when it appears in the video.

## **Add Captions to a Video Frame**

This example embeds a local video and adds a WebVTT caption track labeled English. The caption timestamps should match the video. The saved presentation includes both the video and its captions.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    video_data = Path("video.mp4").read_bytes()
    java_video_data = jpype.JArray(jpype.JByte)(video_data)

    video = presentation.getVideos().addVideo(java_video_data)
    video_frame = slide.getShapes().addVideoFrame(0, 0, 100, 100, video)

    video_frame.getCaptionTracks().add("English", "track.vtt")

    presentation.save("video_with_captions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

The [CaptionsCollection](https://reference.aspose.com/slides/python-java/aspose.slides/captionscollection/) class also provides an overload that lets you add captions from a stream.

## **Extract Captions from a Video Frame**

This example saves all caption tracks from video frames on the first slide as separate WebVTT files. Sequential numbers keep the output files distinct. The console reports the number of extracted tracks. The presentation must contain at least one slide.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, VideoFrame

presentation = Presentation("video_with_captions.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    track_count = 0
    for shape in slide.getShapes():
        if isinstance(shape, VideoFrame):
            for caption_track in shape.getCaptionTracks():
                track_count += 1
                output_path = Path(f"captions_{track_count}.vtt")
                caption_data = bytes(caption_track.getBinaryData())
                output_path.write_bytes(caption_data)

    print(f"Caption tracks extracted: {track_count}")
finally:
    presentation.dispose()
```

Each [Captions](https://reference.aspose.com/slides/python-java/aspose.slides/captions/) object exposes the caption identifier, label, binary data, and caption text as a UTF-8 string.

## **Remove Captions from a Video Frame**

This example removes all captions from the video frame at the first shape position on the first slide and saves the result. If the first shape is missing or is not a video frame, the example prints a message and exits.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, VideoFrame

presentation = Presentation("video_with_captions.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    shapes = slide.getShapes()
    video_frame = shapes.get_Item(0) if shapes.size() else None
    if isinstance(video_frame, VideoFrame):
        video_frame.getCaptionTracks().clear()

        presentation.save("video_without_captions.pptx", SaveFormat.Pptx)
    else:
        print("The first shape is not a video frame.")
finally:
    presentation.dispose()
```

If you need to remove only one caption track, use [remove](https://reference.aspose.com/slides/python-java/aspose.slides/captionscollection/#remove) or [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/captionscollection/#removeAt) instead of [clear](https://reference.aspose.com/slides/python-java/aspose.slides/captionscollection/#clear).

## **Search Video Captions**

[Captions.getDataAsString](https://reference.aspose.com/slides/python-java/aspose.slides/captions/#getDataAsString) returns the complete WebVTT track, including its header, timing lines, and caption text. To find a spoken phrase and its timestamp, read the cues in memory. For example, an English track on slide 2 might contain the following text.

```text
WEBVTT Café tour

00:00:01.000 --> 00:00:03.000 align:start
Meet me at the café
near the station.
```

The example opens `captioned_media.pptx`, visits each slide, and reads the tracks of its top-level video frames through [VideoFrame.getCaptionTracks](https://reference.aspose.com/slides/python-java/aspose.slides/videoframe/#getCaptionTracks). In a plain-text cue, the timing line contains `-->` and a blank line ends the cue. When the caption text contains “café”, the example prints the slide number, track label, original timing line, and full caption.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, VideoFrame

presentation = Presentation("captioned_media.pptx")
try:
    for slide in presentation.getSlides():
        for shape in slide.getShapes():
            if not isinstance(shape, VideoFrame):
                continue
            for track in shape.getCaptionTracks():
                track_text = str(track.getDataAsString())
                lines = iter(track_text.splitlines())
                for timing in lines:
                    if "-->" not in timing:
                        continue
                    caption_lines = []
                    for line in lines:
                        if not line:
                            break
                        caption_lines.append(line)
                    caption = "\n".join(caption_lines)
                    if "café" in caption.casefold():
                        print(f"Slide {slide.getSlideNumber()} | {track.getLabel()} | {timing}")
                        print(caption)
finally:
    presentation.dispose()
```

Searching for “café” produces one match for the sample track. The header and the timing setting are outside the cue text.

```text
Slide 2 | English | 00:00:01.000 --> 00:00:03.000 align:start
Meet me at the café
near the station.
```

## **FAQ**

**Can I search captions without saving a WebVTT file?**

Yes. Read each track as a string and search the cue text in memory. To exclude matches in the header and timing lines, search only the lines that follow each timestamp.
