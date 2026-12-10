---
title: Audio
type: docs
weight: 70
url: /nodejs-java/examples/elements/audio/
keywords:
- code example
- audio
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Discover Aspose.Slides for Node.js audio examples: insert, play, trim, and extract sound in PPT, PPTX, and ODP presentations with clear JavaScript code."
---

This article demonstrates how to embed audio frames and control playback with **Aspose.Slides for Node.js via Java**. The following examples show basic audio operations.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add an Audio Frame**

Embed the bundled WAV tone from a Java input stream.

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
    const audioPath = path.join(__dirname, "fixtures", "tone.wav");
    const audioData = java.newInstanceSync("java.io.FileInputStream", audioPath);
    try {
        slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audioData);
    } finally {
        audioData.close();
    }

    presentation.save(path.join(output, "add-an-audio-frame.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access an Audio Frame**

This code retrieves the first audio frame on a slide.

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
        const audioPath = path.join(__dirname, "fixtures", "tone.wav");
        const audioData = java.newInstanceSync("java.io.FileInputStream", audioPath);
        try {
            slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audioData);
        } finally {
            audioData.close();
        }
    }

    let slide = presentation.getSlides().get_Item(0);

    // Access the first audio frame on the slide.
    let firstAudio = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IAudioFrame")) {
            firstAudio = shape;
            break;
        }
    }
    observed = Buffer.from(firstAudio.getEmbeddedAudio().getBinaryData()).equals(fs.readFileSync(path.join(__dirname, 'fixtures', 'tone.wav')));

    presentation.save(path.join(output, "access-an-audio-frame.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-an-audio-frame.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove an Audio Frame**

Delete a previously added audio frame.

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
        const audioPath = path.join(__dirname, "fixtures", "tone.wav");
        const audioData = java.newInstanceSync("java.io.FileInputStream", audioPath);
        try {
            slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audioData);
        } finally {
            audioData.close();
        }
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assume the first shape is the audio frame.
    let audioFrame = slide.getShapes().get_Item(0);

    // Remove the audio frame.
    slide.getShapes().remove(audioFrame);

    presentation.save(path.join(output, "remove-an-audio-frame.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Set Audio Playback**

Set the audio frame to play automatically at the Loud volume preset when the slide appears. The example reopens the saved deck and checks both settings.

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

const deckPath = path.join(output, "set-audio-playback.pptx");
const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);
        const audioPath = path.join(__dirname, "fixtures", "tone.wav");
        const audioData = java.newInstanceSync("java.io.FileInputStream", audioPath);
        try {
            slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audioData);
        } finally {
            audioData.close();
        }
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assume the first shape is an audio frame.
    let audioFrame = slide.getShapes().get_Item(0);

    // Play automatically when the slide appears, at the Loud volume preset.
    audioFrame.setPlayMode(slides.AudioPlayModePreset.Auto);
    audioFrame.setVolume(slides.AudioVolumeMode.Loud);

    presentation.save(deckPath, slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

const reopened = new slides.Presentation(deckPath);
try {
    const savedFrame = reopened.getSlides().get_Item(0).getShapes().get_Item(0);
    const automatic = savedFrame.getPlayMode() === slides.AudioPlayModePreset.Auto;
    const loud = savedFrame.getVolume() === slides.AudioVolumeMode.Loud;
    if (!automatic || !loud) {
        throw new Error("The saved audio frame must play automatically at Loud volume.");
    }
    fs.writeFileSync(path.join(output, "set-audio-playback.json"), JSON.stringify({ automatic, loud }) + "\n");
} finally {
    reopened.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
