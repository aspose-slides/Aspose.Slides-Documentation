---
title: "Slide"
type: docs
weight: 10
url: /nodejs-net/examples/elements/slide/
description: "Add, find, clone, reorder, and remove PowerPoint slides with Aspose.Slides for Node.js via .NET."
---

Add a blank slide and retrieve it by index. Clone the slide, move the original to the front, and remove the copy. The saved deck contains the Workshop slide followed by Kickoff.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node slide.js`. The program writes `output/slides.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, ShapeType, SlideLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'slides.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const slides = presentation.slides;
  const first = slides.get(0);
  const kickoffLabel = first.shapes.addAutoShape(ShapeType.Rectangle, 40, 40, 240, 100);
  kickoffLabel.name = 'Kickoff label';
  kickoffLabel.addTextFrame('Kickoff');

  // Add a blank slide, then retrieve it through its index in the collection.
  const blank = presentation.layoutSlides.getByType(SlideLayoutType.Blank);
  const workshop = slides.addEmptySlide(blank);
  const workshopLabel = workshop.shapes.addAutoShape(ShapeType.Ellipse, 80, 80, 240, 100);
  workshopLabel.name = 'Workshop label';
  workshopLabel.addTextFrame('Workshop');
  const workshopIndex = slides.indexOf(workshop);
  assert.equal(workshopIndex, 1);
  assert.equal(slides.get(workshopIndex).slideId, workshop.slideId);
  assert.equal(workshop.layoutSlide.layoutType, SlideLayoutType.Blank);

  // A clone carries the original slide's shapes and layout into a new slide.
  const copy = slides.addClone(workshop);
  assert.equal(slides.indexOf(copy), 2);
  assert.equal(copy.shapes.get(0).name, 'Workshop label');
  assert.equal(copy.shapes.get(0).shapeType, ShapeType.Ellipse);
  copy.shapes.get(0).textFrame.text = 'Workshop copy';

  slides.reorder(0, workshop);
  slides.remove(copy);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  assert.equal(saved.slides.count, 2);
  assert.equal(saved.slides.get(0).shapes.get(0).name, 'Workshop label');
  assert.equal(saved.slides.get(1).shapes.get(0).name, 'Kickoff label');
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
