---
title: "Video"
type: docs
weight: 200
url: /nodejs-net/examples/elements/video/
description: "Embed, access and remove video frames and set PowerPoint playback using Node.js via .NET."
---

Embed the included one-second MP4, access its video frame and set playback to start automatically. Remove a duplicate frame before saving.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node video.js`. The program writes `output/video.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, VideoFrame, VideoPlayModePreset } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'video.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const bytes = fs.readFileSync(path.join(__dirname, 'fixtures', 'video.mp4'));
  const video = presentation.videos.addVideoFromBuffer(bytes);
  const shapes = presentation.slides.get(0).shapes;
  shapes.addVideoFrame(30, 40, 160, 120, video);
  const frame = shapes.get(0);
  assert.ok(frame instanceof VideoFrame);
  frame.playMode = VideoPlayModePreset.Auto;

  const temporary = shapes.addVideoFrame(260, 40, 160, 120, video);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const frames = Array.from({ length: shapes.count }, (_, index) => shapes.get(index))
    .filter(shape => shape instanceof VideoFrame);
  assert.equal(frames.length, 1);
  assert.equal(frames[0].playMode, VideoPlayModePreset.Auto);
  const original = fs.readFileSync(path.join(__dirname, 'fixtures', 'video.mp4'));
  assert.deepEqual(Buffer.from(frames[0].embeddedVideo.binaryData), original);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
