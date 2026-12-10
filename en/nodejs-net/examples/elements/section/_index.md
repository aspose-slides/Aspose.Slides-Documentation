---
title: "Section"
type: docs
weight: 70
url: /nodejs-net/examples/elements/section/
description: "Create, access, rename and remove PowerPoint slide sections with Node.js via .NET."
---

Create two slide sections, rename the first to Review and remove the second section while keeping its slide.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node section.js`. The program writes `output/section.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, SlideLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'section.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const first = presentation.slides.get(0);
  const layout = presentation.layoutSlides.getByType(SlideLayoutType.Blank);
  const second = presentation.slides.addEmptySlide(layout);

  const sections = presentation.sections;
  sections.addSection('Draft', first);
  const review = sections.get(0);
  assert.equal(review.name, 'Draft');
  review.name = 'Review';

  const temporary = sections.addSection('Temporary', second);
  sections.removeSection(temporary);
  assert.equal(presentation.slides.count, 2);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  assert.equal(saved.sections.count, 1);
  assert.equal(saved.sections.get(0).name, 'Review');
  assert.equal(saved.sections.get(0).startedFromSlide.slideId, saved.slides.get(0).slideId);
  assert.equal(saved.slides.count, 2);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
