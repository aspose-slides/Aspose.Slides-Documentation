---
title: "OLE Object"
type: docs
weight: 170
url: /nodejs-net/examples/elements/ole-object/
description: "Add, read, replace and remove embedded PowerPoint OLE objects in Node.js via .NET."
---

Embed the sample PDF, read the bytes through its OLE frame and replace it with an updated PDF. Remove a temporary attachment and reopen the presentation to compare the original replacement bytes.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node ole-object.js`. The program writes `output/ole-object.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, OleEmbeddedDataInfo, OleObjectFrame } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'ole-object.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const original = fs.readFileSync(path.join(__dirname, 'fixtures', 'sample.pdf'));
  const updated = fs.readFileSync(path.join(__dirname, 'fixtures', 'updated.pdf'));
  const initial = OleEmbeddedDataInfo.CreateOleEmbeddedDataInfo(original, 'pdf');
  const shapes = presentation.slides.get(0).shapes;
  shapes.addOleObjectFrame(20, 40, 100, 100, initial);
  const attachment = shapes.get(0);
  assert.ok(attachment instanceof OleObjectFrame);
  assert.deepEqual(Buffer.from(attachment.embeddedData.embeddedFileData), original);
  attachment.setEmbeddedData(OleEmbeddedDataInfo.CreateOleEmbeddedDataInfo(updated, 'pdf'));

  const temporary = shapes.addOleObjectFrame(250, 40, 100, 100, initial);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const objects = Array.from({ length: shapes.count }, (_, index) => shapes.get(index))
    .filter(shape => shape instanceof OleObjectFrame);
  assert.equal(objects.length, 1);
  const updated = fs.readFileSync(path.join(__dirname, 'fixtures', 'updated.pdf'));
  assert.equal(objects[0].embeddedData.embeddedFileExtension, '.pdf');
  assert.deepEqual(Buffer.from(objects[0].embeddedData.embeddedFileData), updated);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
