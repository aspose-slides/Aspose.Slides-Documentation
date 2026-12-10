---
title: Video
type: docs
weight: 80
url: /nodejs-java/examples/elements/video/
keywords:
- code example
- video
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Add and control videos with Aspose.Slides for Node.js: insert, play, trim, set poster frames, and export with examples for PPT, PPTX, and ODP presentations."
---

This article demonstrates how to embed video frames and set playback options using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Video Frame**

Embed the bundled MP4 and add a video frame to the slide.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const presentation = new slides.Presentation();
try {
    let slide = presentation.getSlides().get_Item(0);
    const mp4 = fs.readFileSync(path.join(__dirname, "fixtures", "video.mp4"));
    const bytes = java.newArray("byte", Array.from(mp4, value => (value << 24) >> 24));
    const video = presentation.getVideos().addVideo(bytes);
    slide.getShapes().addVideoFrame(50, 50, 320, 240, video);

    presentation.save(path.join(output, "add-a-video-frame.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a Video Frame**

Retrieve the first video frame added to a slide.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

let observed;
const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);
        const mp4 = fs.readFileSync(path.join(__dirname, "fixtures", "video.mp4"));
        const bytes = java.newArray("byte", Array.from(mp4, value => (value << 24) >> 24));
        const video = presentation.getVideos().addVideo(bytes);
        slide.getShapes().addVideoFrame(50, 50, 320, 240, video);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Access the first video frame on the slide.
    let firstVideo = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IVideoFrame")) {
            firstVideo = shape;
            break;
        }
    }
    observed = Buffer.from(firstVideo.getEmbeddedVideo().getBinaryData()).equals(fs.readFileSync(path.join(__dirname, 'fixtures', 'video.mp4')));

    presentation.save(path.join(output, "access-a-video-frame.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-video-frame.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Video Frame**

Delete a video frame from the slide.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);
        const mp4 = fs.readFileSync(path.join(__dirname, "fixtures", "video.mp4"));
        const bytes = java.newArray("byte", Array.from(mp4, value => (value << 24) >> 24));
        const video = presentation.getVideos().addVideo(bytes);
        slide.getShapes().addVideoFrame(50, 50, 320, 240, video);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assume the first shape is the video frame.
    let videoFrame = slide.getShapes().get_Item(0);

    // Remove the video frame.
    slide.getShapes().remove(videoFrame);

    presentation.save(path.join(output, "remove-a-video-frame.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Set Video Playback**

Configure the video to play automatically when the slide is displayed.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);
        const mp4 = fs.readFileSync(path.join(__dirname, "fixtures", "video.mp4"));
        const bytes = java.newArray("byte", Array.from(mp4, value => (value << 24) >> 24));
        const video = presentation.getVideos().addVideo(bytes);
        slide.getShapes().addVideoFrame(50, 50, 320, 240, video);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assume the first shape is the video frame.
    let videoFrame = slide.getShapes().get_Item(0);

    // Configure the video to play automatically.
    videoFrame.setPlayMode(slides.VideoPlayModePreset.Auto);

    presentation.save(path.join(output, "set-video-playback.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
