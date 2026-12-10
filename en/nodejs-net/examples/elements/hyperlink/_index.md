---
title: "Hyperlink"
type: docs
weight: 50
url: /nodejs-net/examples/elements/hyperlink/
description: "Add, read, update and remove PowerPoint text hyperlinks using Node.js via .NET."
---

Add web links to portions of text. Replace the first link with a new URL and clear the second link while keeping the text.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node hyperlink.js`. The program writes `output/hyperlink.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'hyperlink.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const shapes = presentation.slides.get(0).shapes;
  const linkBox = shapes.addAutoShape(ShapeType.Rectangle, 40, 40, 260, 65);
  linkBox.addTextFrame('Read the documentation');
  const link = linkBox.textFrame.paragraphs.get(0).portions.get(0).portionFormat;
  link.hyperlinkManager.setExternalHyperlinkClick('https://www.aspose.com/');
  assert.equal(link.hyperlinkClick.externalUrl, 'https://www.aspose.com/');
  link.hyperlinkManager.setExternalHyperlinkClick('https://docs.aspose.com/slides/');

  const oldBox = shapes.addAutoShape(ShapeType.Rectangle, 40, 150, 260, 65);
  oldBox.addTextFrame('Archived reference');
  const oldLink = oldBox.textFrame.paragraphs.get(0).portions.get(0).portionFormat;
  oldLink.hyperlinkManager.setExternalHyperlinkClick('https://example.com/archived');
  oldLink.hyperlinkManager.removeHyperlinkClick();
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const first = shapes.get(0).textFrame.paragraphs.get(0).portions.get(0).portionFormat;
  const second = shapes.get(1).textFrame.paragraphs.get(0).portions.get(0).portionFormat;
  assert.equal(first.hyperlinkClick.externalUrl, 'https://docs.aspose.com/slides/');
  assert.equal(second.hyperlinkClick, null);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
