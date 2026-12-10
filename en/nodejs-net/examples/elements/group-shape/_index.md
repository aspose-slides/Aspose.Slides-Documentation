---
title: "Group Shape"
type: docs
weight: 30
url: /nodejs-net/examples/elements/group-shape/
description: "Create and access grouped PowerPoint shapes, copy group members and remove a group in Node.js via .NET."
---

Keep one group containing a rectangle and an ellipse. Move a shape out of a second group by cloning it onto the slide before removing that group.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node group-shape.js`. The program writes `output/group-shape.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, GroupShape, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'group-shape.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const shapes = presentation.slides.get(0).shapes;
  const group = shapes.addGroupShape();
  group.name = 'Badges';
  group.shapes.addAutoShape(ShapeType.Rectangle, 30, 30, 100, 90);
  group.shapes.addAutoShape(ShapeType.Ellipse, 150, 30, 100, 90);
  const badges = shapes.get(0);
  assert.ok(badges instanceof GroupShape);
  assert.equal(badges.shapes.count, 2);

  // Clone a member into the slide before removing its temporary group.
  const temporary = shapes.addGroupShape();
  const label = temporary.shapes.addAutoShape(ShapeType.Rectangle, 30, 150, 100, 60);
  label.name = 'Standalone label';
  shapes.addClone(label);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const items = Array.from({ length: shapes.count }, (_, index) => shapes.get(index));
  const groups = items.filter(shape => shape instanceof GroupShape);
  assert.equal(groups.length, 1);
  assert.equal(groups[0].shapes.count, 2);
  assert.ok(items.some(shape => shape.name === 'Standalone label'));
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
