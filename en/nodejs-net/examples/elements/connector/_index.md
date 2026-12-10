---
title: "Connector"
type: docs
weight: 20
url: /nodejs-net/examples/elements/connector/
description: "Add, retrieve, remove and connect PowerPoint connectors in Node.js via .NET."
---

Attach a bent connector to two shapes and call reroute to choose their connection sites. The saved deck keeps the Route connector and removes a temporary one.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node connector.js`. The program writes `output/connector.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, Connector, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'connector.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const shapes = presentation.slides.get(0).shapes;
  const start = shapes.addAutoShape(ShapeType.Rectangle, 20, 20, 80, 50);
  start.name = 'Start';
  const end = shapes.addAutoShape(ShapeType.Rectangle, 220, 140, 80, 50);
  end.name = 'Finish';

  shapes.addConnector(ShapeType.BentConnector2, 100, 70, 120, 70).name = 'Route';
  const route = shapes.get(2);
  assert.ok(route instanceof Connector);
  route.startShapeConnectedTo = start;
  route.endShapeConnectedTo = end;
  route.reroute();

  const temporary = shapes.addConnector(ShapeType.BentConnector2, 100, 50, 120, 40);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const connectors = Array.from({ length: shapes.count }, (_, index) => shapes.get(index))
    .filter(shape => shape instanceof Connector);
  assert.equal(connectors.length, 1);
  assert.equal(connectors[0].startShapeConnectedTo.name, 'Start');
  assert.equal(connectors[0].endShapeConnectedTo.name, 'Finish');
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
