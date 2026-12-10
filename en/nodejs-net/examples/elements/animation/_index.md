---
title: "Animation"
type: docs
weight: 120
url: /nodejs-net/examples/elements/animation/
description: "Add, read, order and remove PowerPoint shape animations in Node.js via .NET."
---

Animate two shapes so each flies in from the bottom on a separate click. Read the first effect and remove an extra effect before saving.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node animation.js`. The program writes `output/animation.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, EffectSubtype, EffectTriggerType, EffectType, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'animation.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const slide = presentation.slides.get(0);
  const first = slide.shapes.addAutoShape(ShapeType.Rectangle, 20, 40, 125, 70);
  first.name = 'First';
  const second = slide.shapes.addAutoShape(ShapeType.Ellipse, 200, 40, 125, 70);
  second.name = 'Second';

  const sequence = slide.timeline.mainSequence;
  sequence.addEffectShape(first, EffectType.Fly, EffectSubtype.Bottom, EffectTriggerType.OnClick);
  sequence.addEffectShape(second, EffectType.Fly, EffectSubtype.Bottom, EffectTriggerType.OnClick);
  assert.equal(sequence.get(0).targetShape.name, 'First');

  const temporary = sequence.addEffectShape(second, EffectType.Blink, EffectSubtype.None, EffectTriggerType.OnClick);
  sequence.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const sequence = saved.slides.get(0).timeline.mainSequence;
  assert.equal(sequence.count, 2);
  assert.deepEqual([sequence.get(0).targetShape.name, sequence.get(1).targetShape.name], ['First', 'Second']);
  assert.equal(sequence.get(0).type, EffectType.Fly);
  assert.equal(sequence.get(1).type, EffectType.Fly);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
