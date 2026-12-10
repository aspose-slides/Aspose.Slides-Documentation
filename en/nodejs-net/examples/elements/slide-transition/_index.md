---
title: "Slide Transition"
type: docs
weight: 80
url: /nodejs-net/examples/elements/slide-transition/
description: "Set, read and remove PowerPoint slide transitions and configure automatic advance using Node.js via .NET."
---

Set a Fade transition on the first slide and configure a two-second automatic advance. Add a Push transition to the second slide and then clear it.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node slide-transition.js`. The program writes `output/slide-transition.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, SlideLayoutType, TransitionType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'slide-transition.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const first = presentation.slides.get(0);
  const blank = presentation.layoutSlides.getByType(SlideLayoutType.Blank);
  const second = presentation.slides.addEmptySlide(blank);

  const transition = first.slideShowTransition;
  transition.type = TransitionType.Fade;
  assert.equal(first.slideShowTransition.type, TransitionType.Fade);
  transition.advanceAfter = true;
  transition.advanceAfterTime = 2000;
  transition.advanceOnClick = true;

  second.slideShowTransition.type = TransitionType.Push;
  assert.equal(second.slideShowTransition.type, TransitionType.Push);
  second.slideShowTransition.type = TransitionType.None;
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const transition = saved.slides.get(0).slideShowTransition;
  assert.equal(transition.type, TransitionType.Fade);
  assert.equal(transition.advanceAfter, true);
  assert.equal(transition.advanceAfterTime, 2000);
  assert.equal(saved.slides.get(1).slideShowTransition.type, TransitionType.None);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
