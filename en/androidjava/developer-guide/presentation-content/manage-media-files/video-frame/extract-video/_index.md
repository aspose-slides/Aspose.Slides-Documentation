---
title: Extract Videos from Presentations on Android
linktitle: Extract Videos
type: docs
weight: 40
url: /androidjava/extract-video/
keywords:
- extract video
- embedded video
- linked video
- MIME type
- video frame
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Find video frames in PowerPoint presentations, save embedded video files, and identify linked videos with Aspose.Slides for Android via Java."
---

## **Overview**

When you [embed a video](/slides/androidjava/manage-video/), the presentation stores the media bytes. A linked frame stores a reference to an external source and may include a thumbnail. The thumbnail alone cannot be used to recover the video.

Aspose.Slides for Android via Java exposes the embedded data through [IVideoFrame.getEmbeddedVideo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ivideoframe/#getEmbeddedVideo--). If this method returns `null`, you need access to the original source to obtain the video.

## **Extract Video from a Slide**

This example extracts embedded videos from top-level video frames on every slide in `presentation_with_videos.pptx` into separate, numbered binary files. Linked videos are skipped because they have no embedded data. The console prints each video’s MIME type and the total count. Output uses the generic `.bin` extension. Change it to match the reported media type when needed.

```java
import com.aspose.slides.*;
import java.io.FileOutputStream;

Presentation presentation = new Presentation("presentation_with_videos.pptx");
try {
    int videoCount = 0;
    for (ISlide slide : presentation.getSlides()) {
        for (IShape shape : slide.getShapes()) {
            if (shape instanceof IVideoFrame) {
                IVideoFrame videoFrame = (IVideoFrame) shape;
                IVideo video = videoFrame.getEmbeddedVideo();
                if (video == null) {
                    System.out.println("Skipped a linked video: no embedded data is available.");
                    continue;
                }

                videoCount++;
                try (FileOutputStream outputStream = new FileOutputStream("extracted_video_" + videoCount + ".bin")) {
                    outputStream.write(video.getBinaryData());
                }
                System.out.println("Video " + videoCount + ": " + video.getContentType());
            }
        }
    }

    System.out.println("Embedded videos extracted: " + videoCount);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Can the content type (MIME) of an embedded video be determined?**

Yes. An embedded video has a [content type](https://reference.aspose.com/slides/androidjava/com.aspose.slides/video/#getContentType--) that you can read and use, for example when saving it to disk.

**Does extraction preserve the playback trim settings?**

The saved file contains the original video bytes. [Trim settings](/slides/androidjava/configure-video-playback/#trim-a-video-frame) apply only when the presentation plays the video.
