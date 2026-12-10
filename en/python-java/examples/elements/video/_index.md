---
title: Video
type: docs
weight: 80
url: /python-java/examples/elements/video/
keywords:
- code example
- video
- video frame
- add video
- access video
- remove video
- video playback
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Use Aspose.Slides for Python via Java to add, access, remove, and configure video frames in PowerPoint and OpenDocument presentations."
---

This article demonstrates how to add video frames and set playback options using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Video Frame**

Embed the bundled MP4 in a video frame.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    video_data = (ROOT / "fixtures/video.mp4").read_bytes()
    video = presentation.getVideos().addVideo(jpype.JArray(jpype.JByte)(video_data))

    # Add a frame for the embedded MP4.
    video_frame = slide.getShapes().addVideoFrame(50, 50, 320, 240, video)

    observed = bytes(video_frame.getEmbeddedVideo().getBinaryData()) == video_data
    presentation.save(str(output / "add_a_video_frame.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_video_frame.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access a Video Frame**

Retrieve the first video frame added to a slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, VideoFrame

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    video_data = (ROOT / "fixtures/video.mp4").read_bytes()
    video = presentation.getVideos().addVideo(jpype.JArray(jpype.JByte)(video_data))
    slide.getShapes().addVideoFrame(50, 50, 320, 240, video)

    # Access the first video frame on the slide.
    first_video = None
    for shape in slide.getShapes():
        if isinstance(shape, VideoFrame):
            first_video = shape
            break

    if first_video is None:
        print("The slide contains no video frames.")

    observed = bytes(first_video.getEmbeddedVideo().getBinaryData()) == video_data
    presentation.save(str(output / "access_a_video_frame.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_a_video_frame.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Video Frame**

Delete a video frame from the slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    video_data = (ROOT / "fixtures/video.mp4").read_bytes()
    video = presentation.getVideos().addVideo(jpype.JArray(jpype.JByte)(video_data))
    video_frame = slide.getShapes().addVideoFrame(50, 50, 320, 240, video)

    # Remove the video frame.
    slide.getShapes().remove(video_frame)

    observed = slide.getShapes().size()
    presentation.save(str(output / "remove_a_video_frame.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_video_frame.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Set Video Playback**

Configure the video to play automatically when the slide is displayed.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, VideoPlayModePreset

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    video_data = (ROOT / "fixtures/video.mp4").read_bytes()
    video = presentation.getVideos().addVideo(jpype.JArray(jpype.JByte)(video_data))
    video_frame = slide.getShapes().addVideoFrame(50, 50, 320, 240, video)

    # Configure the video to play automatically.
    video_frame.setPlayMode(VideoPlayModePreset.Auto)

    observed = video_frame.getPlayMode() == VideoPlayModePreset.Auto
    presentation.save(str(output / "set_video_playback.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "set_video_playback.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
