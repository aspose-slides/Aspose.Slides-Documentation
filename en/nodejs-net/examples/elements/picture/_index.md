---
title: "Picture"
type: docs
weight: 180
url: /nodejs-net/examples/elements/picture/
description: "Insert, access and reopen PowerPoint pictures in Node.js via .NET."
---

Embed the included 64 × 48 PNG in a picture frame. Read its dimensions and original image bytes after reopening the saved presentation.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node picture.js`. The program writes `output/picture.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, PictureFrame, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'picture.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const bytes = fs.readFileSync(path.join(__dirname, 'fixtures', 'sample.png'));
  const image = presentation.images.addImageBuffer(bytes);
  const shapes = presentation.slides.get(0).shapes;
  const frame = shapes.addPictureFrame(ShapeType.Rectangle, 50, 50, image.width, image.height, image);
  frame.name = 'Sample picture';
  assert.ok(shapes.get(0) instanceof PictureFrame);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const frame = saved.slides.get(0).shapes.get(0);
  const image = frame.pictureFormat.picture.image;
  assert.equal(frame.name, 'Sample picture');
  assert.deepEqual([image.width, image.height], [64, 48]);
  const source = fs.readFileSync(path.join(__dirname, 'fixtures', 'sample.png'));
  assert.deepEqual(Buffer.from(image.binaryData), source);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
