---
title: Extract Videos from Presentations Using Node.js
linktitle: Extract Videos
type: docs
weight: 40
url: /nodejs-java/extract-video/
keywords:
- extract video
- embedded video
- linked video
- MIME type
- video frame
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Find video frames in PowerPoint presentations, save embedded video files, and identify linked videos with Aspose.Slides for Node.js via Java."
---

## **Overview**

When you [embed a video](/slides/nodejs-java/manage-video/), the presentation stores the media bytes. A linked frame stores a reference to an external source and may include a thumbnail. The thumbnail alone cannot be used to recover the video.

Aspose.Slides for Node.js via Java exposes the embedded data through [VideoFrame.getEmbeddedVideo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/videoframe/#getEmbeddedVideo). If this method returns `null`, you need access to the original source to obtain the video.

## **Extract Video from a Slide**

This example extracts embedded videos from top-level video frames on every slide in `presentation_with_videos.pptx` into separate, numbered binary files. Linked videos are skipped because they have no embedded data. The console prints each video’s MIME type and the total count. Output uses the generic `.bin` extension. Change it to match the reported media type when needed.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");
const fs = require("fs");

const presentation = new aspose.slides.Presentation("presentation_with_videos.pptx");
try {
    let videoCount = 0;
    for (let slideIndex = 0; slideIndex < presentation.getSlides().size(); slideIndex++) {
        const slide = presentation.getSlides().get_Item(slideIndex);
        for (let shapeIndex = 0; shapeIndex < slide.getShapes().size(); shapeIndex++) {
            const shape = slide.getShapes().get_Item(shapeIndex);
            if (java.instanceOf(shape, "com.aspose.slides.VideoFrame")) {
                const videoFrame = shape;
                const video = videoFrame.getEmbeddedVideo();
                if (video == null) {
                    console.log("Skipped a linked video: no embedded data is available.");
                    continue;
                }

                videoCount++;
                const outputPath = "extracted_video_" + videoCount + ".bin";
                const outputData = Buffer.from(video.getBinaryData());
                fs.writeFileSync(outputPath, outputData);
                console.log("Video " + videoCount + ": " + video.getContentType());
            }
        }
    }

    console.log("Embedded videos extracted: " + videoCount);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Can the content type (MIME) of an embedded video be determined?**

Yes. An embedded video has a [content type](https://reference.aspose.com/slides/nodejs-java/aspose.slides/video/#getContentType) that you can read and use, for example when saving it to disk.

**Does extraction preserve the playback trim settings?**

The saved file contains the original video bytes. [Trim settings](/slides/nodejs-java/configure-video-playback/#trim-a-video-frame) apply only when the presentation plays the video.
