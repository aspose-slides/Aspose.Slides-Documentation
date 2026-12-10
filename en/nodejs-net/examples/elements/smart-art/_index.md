---
title: "SmartArt"
type: docs
weight: 90
url: /nodejs-net/examples/elements/smart-art/
description: "Create, access, remove and change PowerPoint SmartArt layouts using Node.js via .NET."
---

Add SmartArt using a Basic Block List, then change it to a Vertical Picture List and label the first node Plan. Add and remove a temporary Basic Process diagram.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node smart-art.js`. The program writes `output/smart-art.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, SmartArt, SmartArtLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'smart-art.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const shapes = presentation.slides.get(0).shapes;
  const diagram = shapes.addSmartArt(40, 40, 400, 250, SmartArtLayoutType.BasicBlockList);
  assert.ok(shapes.get(0) instanceof SmartArt);
  assert.equal(shapes.get(0).layout, SmartArtLayoutType.BasicBlockList);
  diagram.layout = SmartArtLayoutType.VerticalPictureList;
  diagram.nodes.get(0).textFrame.text = 'Plan';

  const temporary = shapes.addSmartArt(50, 330, 400, 140, SmartArtLayoutType.BasicProcess);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const diagrams = Array.from({ length: shapes.count }, (_, index) => shapes.get(index))
    .filter(shape => shape instanceof SmartArt);
  assert.equal(diagrams.length, 1);
  assert.equal(diagrams[0].layout, SmartArtLayoutType.VerticalPictureList);
  assert.equal(diagrams[0].nodes.get(0).textFrame.text, 'Plan');
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
