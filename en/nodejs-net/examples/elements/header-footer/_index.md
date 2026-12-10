---
title: "Header Footer"
type: docs
weight: 40
url: /nodejs-net/examples/elements/header-footer/
description: "Show and populate PowerPoint slide footer and date placeholders using Node.js via .NET."
---

Apply a layout with footer and date placeholders, then make the placeholders visible and set their text. The slide displays Quarterly Review and 01/01/2024.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node header-footer.js`. The program writes `output/header-footer.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, SlideLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'header-footer.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const layout = presentation.layoutSlides.getByType(SlideLayoutType.TitleOnly);
  const slide = presentation.slides.get(0);
  slide.layoutSlide = layout;
  const footer = slide.headerFooterManager;
  footer.setFooterVisibility(true);
  footer.setFooterText('Quarterly Review');
  footer.setDateTimeVisibility(true);
  footer.setDateTimeText('01/01/2024');
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const footer = saved.slides.get(0).headerFooterManager;
  assert.equal(footer.isFooterVisible, true);
  assert.equal(footer.isDateTimeVisible, true);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
