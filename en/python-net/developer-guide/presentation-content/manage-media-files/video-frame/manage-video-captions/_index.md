---
title: Manage Video Captions in Presentations in Python
linktitle: Video Captions
type: docs
weight: 30
url: /python-net/manage-video-captions/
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
description: "Add, extract, remove, and search WebVTT caption tracks in PowerPoint presentations with Aspose.Slides for Python via .NET."
---

## **Overview**

Each video frame in a PowerPoint presentation can have multiple closed caption tracks, such as one for each language. Each track uses the WebVTT format to pair caption text with the times when it appears and disappears during playback.

With Aspose.Slides for Python via .NET, you can use [VideoFrame.caption_tracks](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/caption_tracks/) to add a labeled track, save tracks as separate WebVTT files, or remove individual tracks or all captions from a frame. You can also search caption text across slides to find where a phrase occurs and when it appears in the video.

## **Add Captions to a Video Frame**

This example embeds a local video and adds a WebVTT caption track labeled English. The caption timestamps should match the video. The saved presentation includes both the video and its captions.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("video.mp4", "rb") as video_stream:
        video_data = video_stream.read()
    video = presentation.videos.add_video(video_data)

    video_frame = slide.shapes.add_video_frame(0, 0, 100, 100, video)
    video_frame.caption_tracks.add("English", "track.vtt")

    presentation.save("video_with_captions.pptx", slides.export.SaveFormat.PPTX)
```

The [CaptionsCollection](https://reference.aspose.com/slides/python-net/aspose.slides/captionscollection/) class also provides an overload that lets you add captions from a stream.

## **Extract Captions from a Video Frame**

This example saves all caption tracks from video frames on the first slide as separate WebVTT files. Sequential numbers keep the output files distinct. The console reports the number of extracted tracks. The presentation must contain at least one slide.

```python
import aspose.slides as slides

with slides.Presentation("video_with_captions.pptx") as presentation:
    slide = presentation.slides[0]

    track_count = 0
    for shape in slide.shapes:
        if isinstance(shape, slides.VideoFrame):
            for caption_track in shape.caption_tracks:
                track_count += 1
                output_path = f"captions_{track_count}.vtt"
                with open(output_path, "wb") as track_stream:
                    track_stream.write(bytes(caption_track.binary_data))

    print(f"Caption tracks extracted: {track_count}")
```

Each [Captions](https://reference.aspose.com/slides/python-net/aspose.slides/captions/) object exposes the caption identifier, label, binary data, and caption text as a UTF-8 string.

## **Remove Captions from a Video Frame**

This example removes all captions from the video frame at the first shape position on the first slide and saves the result. If the first shape is missing or is not a video frame, the example prints a message and exits.

```python
import aspose.slides as slides

with slides.Presentation("video_with_captions.pptx") as presentation:
    slide = presentation.slides[0]

    if len(slide.shapes) == 0 or not isinstance(slide.shapes[0], slides.VideoFrame):
        print("The first shape is not a video frame.")
    else:
        video_frame = slide.shapes[0]
        video_frame.caption_tracks.clear()

        presentation.save("video_without_captions.pptx", slides.export.SaveFormat.PPTX)
```

If you need to remove only one caption track, use the [remove](https://reference.aspose.com/slides/python-net/aspose.slides/captionscollection/remove/) or [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/captionscollection/remove_at/) methods instead of [clear](https://reference.aspose.com/slides/python-net/aspose.slides/captionscollection/clear/).

## **Search Video Captions**

[Captions.data_as_string](https://reference.aspose.com/slides/python-net/aspose.slides/captions/data_as_string/) returns the complete WebVTT track, including its header, timing lines, and caption text. To find a spoken phrase and its timestamp, read the cues in memory. For example, an English track on slide 2 might contain the following text.

```text
WEBVTT Café tour

00:00:01.000 --> 00:00:03.000 align:start
Meet me at the café
near the station.
```

The example opens `captioned_media.pptx`, visits each slide, and reads the tracks of its top-level video frames through [VideoFrame.caption_tracks](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/caption_tracks/). In a plain-text cue, the timing line contains `-->` and a blank line ends the cue. When the caption text contains “café”, the example prints the slide number, track label, original timing line, and full caption.

```python
import aspose.slides as slides

with slides.Presentation("captioned_media.pptx") as presentation:
    for slide in presentation.slides:
        for shape in slide.shapes:
            if not isinstance(shape, slides.VideoFrame):
                continue

            for track in shape.caption_tracks:
                lines = iter(track.data_as_string.splitlines())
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
                        print(f"Slide {slide.slide_number} | {track.label} | {timing}")
                        print(caption)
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
