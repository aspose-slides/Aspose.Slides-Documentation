---
title: "Text Box"
type: docs
weight: 190
url: /nodejs-net/examples/elements/text-box/
description: "Create and format PowerPoint text boxes and remove boxes by text content in Node.js via .NET."
---

Add a report text box with black text and no fill or border. Find a second box by the Draft prefix in its text and remove it.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node text-box.js`. The program writes `output/text-box.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, AutoShape, FillType, PresetColor, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'text-box.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const shapes = presentation.slides.get(0).shapes;
  const report = shapes.addAutoShape(ShapeType.Rectangle, 20, 40, 220, 75);
  report.name = 'Report box';
  report.fillFormat.fillType = FillType.NoFill;
  report.lineFormat.fillFormat.fillType = FillType.NoFill;
  const text = report.addTextFrame('Report summary').paragraphs.get(0).portions.get(0).portionFormat;
  text.fillFormat.fillType = FillType.Solid;
  text.fillFormat.solidFillColor.presetColor = PresetColor.Black;

  const draft = shapes.addAutoShape(ShapeType.Rectangle, 300, 40, 220, 75);
  draft.name = 'Draft box';
  draft.addTextFrame('Draft figures');

  // Match a short prefix so this also works with evaluation-mode text getters.
  for (let index = shapes.count - 1; index >= 0; index--) {
    const shape = shapes.get(index);
    if (shape instanceof AutoShape && shape.textFrame?.text.startsWith('Draft')) {
      assert.equal(shape.name, 'Draft box');
      shapes.removeAt(index);
    }
  }
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  assert.equal(shapes.get(0).name, 'Report box');
  const labels = Array.from({ length: shapes.count }, (_, index) => shapes.get(index).name);
  assert.ok(!labels.includes('Draft box'));
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
