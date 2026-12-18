---
title: Manage Videos in Presentations in Python
linktitle: Manage Videos
type: docs
weight: 10
url: /python-net/manage-video/
keywords:
- add video
- embed video
- online video
- video thumbnail
- YouTube
- video frame
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Embed a local video or link to an online video with a thumbnail in PowerPoint presentations using Aspose.Slides for Python via .NET."
---

## **Overview**

A video frame defines where a video appears on a slide and how much space it occupies. In Aspose.Slides for Python via .NET, [VideoFrame](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/) represents the frame and [Video](https://reference.aspose.com/slides/python-net/aspose.slides/video/) represents the video data.

Embed a local file to keep the video with the presentation, or link to an online video to keep the presentation smaller. Once you add a frame, you can [configure playback](/slides/python-net/configure-video-playback/) or [manage captions](/slides/python-net/manage-video-captions/).

## **Create an Embedded Video Frame**

If the video file you want to add to your slide is stored locally, you can create a video frame to embed the video in your presentation.

This example embeds a local video on the first slide of an existing presentation and saves the result. Frame coordinates and dimensions are in points. The stream stays open until saving finishes because [LoadingStreamBehavior.KEEP_LOCKED](https://reference.aspose.com/slides/python-net/aspose.slides/loadingstreambehavior/) keeps it locked while the presentation uses it.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    slide = presentation.slides[0]

    with open("video.mp4", "rb") as video_stream:
        video = presentation.videos.add_video(video_stream, slides.LoadingStreamBehavior.KEEP_LOCKED)
        slide.shapes.add_video_frame(10, 10, 150, 250, video)

        presentation.save("embedded_video.pptx", slides.export.SaveFormat.PPTX)
```

You can also pass a local video path directly to [add_video_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_video_frame/). This example embeds the video on the first slide of a new presentation. The video must remain accessible until the presentation is saved.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_video_frame(50, 150, 300, 150, "video.avi")

    presentation.save("video_from_path.pptx", slides.export.SaveFormat.PPTX)
```

## **Create a Video Frame with Video from a Web Source**

Microsoft [PowerPoint](https://support.microsoft.com/en-us/powerpoint/training/insert-a-video-from-youtube-or-another-site) supports online videos in presentations. You can create a video frame that links to an online video, such as a YouTube video.

This example adds a YouTube video link and thumbnail to the first slide. Replace the video identifier to use another video. The [play_mode](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/play_mode/) setting requests automatic playback. Downloading the thumbnail and playing the video require internet access. The presentation viewer must also support online video playback.

```python
from urllib.request import urlopen
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    video_id = "aqz-KE-bpKQ"
    video_url = f"https://www.youtube.com/embed/{video_id}"
    video_frame = slide.shapes.add_video_frame(10, 10, 427, 240, video_url)
    video_frame.play_mode = slides.VideoPlayModePreset.AUTO

    thumbnail_url = f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
    with urlopen(thumbnail_url) as response:
        thumbnail_data = response.read()
    thumbnail = presentation.images.add_image(thumbnail_data)
    video_frame.picture_format.picture.image = thumbnail

    presentation.save("online_video.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**Does adding a video affect the PPTX file size?**

Yes. When you embed a local video, the binary data is included in the document, so the presentation size grows in proportion to the file size. When you link to an online video and add a thumbnail, the presentation stores the link and preview image rather than the video data, so the size increase is usually smaller. Only embedded videos can be [extracted from the presentation](/slides/python-net/extract-video/).

**Can I replace the video in an existing video frame without changing its position and size?**

Yes. You can swap the [video content](https://reference.aspose.com/slides/python-net/aspose.slides/videoframe/embedded_video/) within the frame while preserving the shape's geometry.
