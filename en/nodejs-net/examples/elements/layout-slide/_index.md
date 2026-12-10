---
title: "Layout Slide"
type: docs
weight: 150
url: /nodejs-net/examples/elements/layout-slide/
description: "Create, access, clone and remove PowerPoint slide layouts with Node.js via .NET."
---

Create a reusable layout with a text shape and apply it to two slides. Clone the layout for a third slide, then remove a temporary layout and clean up unused layouts.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node layout-slide.js`. The program writes `output/layout-slide.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, ShapeType, SlideLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'layout-slide.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const master = presentation.masters.get(0);
  const layout = master.layoutSlides.add(SlideLayoutType.Custom, 'Team layout');
  layout.shapes.addAutoShape(ShapeType.Rectangle, 75, 75, 220, 65).addTextFrame('Team layout text');
  presentation.slides.get(0).layoutSlide = layout;
  presentation.slides.addEmptySlide(layout);

  const layouts = presentation.layoutSlides;
  const source = presentation.slides.get(0).layoutSlide;
  assert.equal(source.name, 'Team layout');
  const cloned = layouts.addClone(source);
  cloned.name = 'Cloned layout';
  presentation.slides.addEmptySlide(cloned);

  const temporary = master.layoutSlides.add(SlideLayoutType.Custom, 'Temporary');
  layouts.remove(temporary);
  layouts.removeUnused();
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  assert.equal(saved.layoutSlides.count, 2);
  assert.equal(saved.slides.count, 3);
  assert.deepEqual([0, 1, 2].map(index => saved.slides.get(index).layoutSlide.name),
    ['Team layout', 'Team layout', 'Cloned layout']);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
