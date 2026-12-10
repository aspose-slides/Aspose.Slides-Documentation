---
title: "Audio"
type: docs
weight: 130
url: /nodejs-net/examples/elements/audio/
description: "Embed, access and remove PowerPoint audio frames and set playback using Node.js via .NET."
---

Embed the included short WAV tone, access its frame and set automatic playback at the Loud volume preset. Create and remove a temporary duplicate frame before saving.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node audio.js`. The program writes `output/audio.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, AudioFrame, AudioPlayModePreset, AudioVolumeMode } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'audio.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const bytes = fs.readFileSync(path.join(__dirname, 'fixtures', 'tone.wav'));
  const shapes = presentation.slides.get(0).shapes;
  shapes.addAudioFrameEmbedded(40, 50, 100, 60, bytes);
  const frame = shapes.get(0);
  assert.ok(frame instanceof AudioFrame);
  frame.playMode = AudioPlayModePreset.Auto;
  frame.volume = AudioVolumeMode.Loud;

  const temporary = shapes.addAudioFrameEmbedded(210, 50, 100, 60, bytes);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const frames = Array.from({ length: shapes.count }, (_, index) => shapes.get(index))
    .filter(shape => shape instanceof AudioFrame);
  assert.equal(frames.length, 1);
  assert.equal(frames[0].playMode, AudioPlayModePreset.Auto);
  assert.equal(frames[0].volume, AudioVolumeMode.Loud);
  const original = fs.readFileSync(path.join(__dirname, 'fixtures', 'tone.wav'));
  assert.deepEqual(Buffer.from(frames[0].embeddedAudio.binaryData), original);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
