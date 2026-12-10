---
title: "Master Slide"
type: docs
weight: 160
url: /nodejs-net/examples/elements/master-slide/
description: "Add, access and remove PowerPoint slide masters in Node.js via .NET."
---

Clone a master, add a company label and set its background to white. Apply a layout from the new master to the slide, then remove a temporary master and clean up unused masters.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node master-slide.js`. The program writes `output/master-slide.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, BackgroundType, FillType, PresetColor, ShapeType, SlideLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'master-slide.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const original = presentation.masters.get(0);
  const company = presentation.masters.addClone(original);
  company.name = 'Company master';
  company.background.type = BackgroundType.OwnBackground;
  company.background.fillFormat.fillType = FillType.Solid;
  company.background.fillFormat.solidFillColor.presetColor = PresetColor.White;

  const label = company.shapes.addAutoShape(ShapeType.Rectangle, 10, 10, 600, 32);
  label.name = 'Company label';
  label.fillFormat.fillType = FillType.NoFill;
  label.lineFormat.fillFormat.fillType = FillType.NoFill;
  const text = label.addTextFrame('Company Name').paragraphs.get(0).portions.get(0).portionFormat;
  text.fillFormat.fillType = FillType.Solid;
  text.fillFormat.solidFillColor.presetColor = PresetColor.Black;

  presentation.slides.get(0).layoutSlide = company.layoutSlides.getByType(SlideLayoutType.Blank);
  const temporary = presentation.masters.addClone(original);
  presentation.masters.remove(temporary);
  presentation.masters.removeUnused(true);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  assert.equal(saved.masters.count, 1);
  const company = saved.masters.get(0);
  assert.equal(company.name, 'Company master');
  assert.equal(company.background.type, BackgroundType.OwnBackground);
  assert.equal(saved.slides.get(0).layoutSlide.masterSlide.name, company.name);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
