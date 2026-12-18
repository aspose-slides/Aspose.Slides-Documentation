---
title: Extract Videos from Presentations Using Python
linktitle: Extract Videos
type: docs
weight: 40
url: /python-java/extract-video/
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
description: "Find video frames in PowerPoint presentations, save embedded video files, and identify linked videos with Aspose.Slides for Python via Java."
---

## **Overview**

When you [embed a video](/slides/python-java/manage-video/), the presentation stores the media bytes. A linked frame stores a reference to an external source and may include a thumbnail. The thumbnail alone cannot be used to recover the video.

Aspose.Slides for Python via Java exposes the embedded data through [VideoFrame.getEmbeddedVideo](https://reference.aspose.com/slides/python-java/aspose.slides/videoframe/#getEmbeddedVideo). If this method returns `None`, you need access to the original source to obtain the video.

## **Extract Video from a Slide**

This example extracts embedded videos from top-level video frames on every slide in `presentation_with_videos.pptx` into separate, numbered binary files. Linked videos are skipped because they have no embedded data. The console prints each video’s MIME type and the total count. Output uses the generic `.bin` extension. Change it to match the reported media type when needed.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, VideoFrame

presentation = Presentation("presentation_with_videos.pptx")
try:
    video_count = 0
    for slide in presentation.getSlides():
        for shape in slide.getShapes():
            if isinstance(shape, VideoFrame):
                video = shape.getEmbeddedVideo()
                if video is None:
                    print("Skipped a linked video: no embedded data is available.")
                    continue

                video_count += 1
                output_path = Path(f"extracted_video_{video_count}.bin")
                video_data = bytes(video.getBinaryData())
                output_path.write_bytes(video_data)
                print(f"Video {video_count}: {video.getContentType()}")

    print(f"Embedded videos extracted: {video_count}")
finally:
    presentation.dispose()
```

## **FAQ**

**Can the content type (MIME) of an embedded video be determined?**

Yes. An embedded video has a [content type](https://reference.aspose.com/slides/python-java/aspose.slides/video/#getContentType) that you can read and use, for example when saving it to disk.

**Does extraction preserve the playback trim settings?**

The saved file contains the original video bytes. [Trim settings](/slides/python-java/configure-video-playback/#trim-a-video-frame) apply only when the presentation plays the video.
