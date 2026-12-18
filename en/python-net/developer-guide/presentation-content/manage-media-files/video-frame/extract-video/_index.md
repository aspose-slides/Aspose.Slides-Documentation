---
title: Extract Videos from Presentations in Python
linktitle: Extract Videos
type: docs
weight: 40
url: /python-net/extract-video/
keywords:
- extract video
- embedded video
- linked video
- MIME type
- video frame
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Find video frames in PowerPoint presentations, save embedded video files, and identify linked videos with Aspose.Slides for Python via .NET."
---

## **Overview**

When you [embed a video](/slides/python-net/manage-video/), the presentation stores the media bytes. A linked frame stores a reference to an external source and may include a thumbnail. The thumbnail alone cannot be used to recover the video.

Aspose.Slides for Python via .NET exposes the embedded data through [VideoFrame.embedded_video](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/embedded_video/). If this property returns `None`, you need access to the original source to obtain the video.

## **Extract Video from a Slide**

This example extracts embedded videos from top-level video frames on every slide in `presentation_with_videos.pptx` into separate, numbered binary files. Linked videos are skipped because they have no embedded data. The console prints each video’s MIME type and the total count. Output uses the generic `.bin` extension. Change it to match the reported media type when needed.

```python
import aspose.slides as slides

with slides.Presentation("presentation_with_videos.pptx") as presentation:
    video_count = 0
    for slide in presentation.slides:
        for shape in slide.shapes:
            if isinstance(shape, slides.VideoFrame):
                video = shape.embedded_video
                if video is None:
                    print("Skipped a linked video: no embedded data is available.")
                    continue

                video_count += 1
                output_path = f"extracted_video_{video_count}.bin"
                with open(output_path, "wb") as video_stream:
                    video_stream.write(bytes(video.binary_data))
                print(f"Video {video_count}: {video.content_type}")

    print(f"Embedded videos extracted: {video_count}")
```

## **FAQ**

**Can the content type (MIME) of an embedded video be determined?**

Yes. An embedded video has a [content type](https://reference.aspose.com/slides/python-net/aspose.slides/video/content_type/) that you can read and use, for example when saving it to disk.

**Does extraction preserve the playback trim settings?**

The saved file contains the original video bytes. [Trim settings](/slides/python-net/configure-video-playback/#trim-a-video-frame) apply only when the presentation plays the video.
