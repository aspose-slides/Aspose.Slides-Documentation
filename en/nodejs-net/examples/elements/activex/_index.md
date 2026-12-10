---
title: "ActiveX"
type: docs
weight: 110
url: /nodejs-net/examples/elements/activex/
description: "Add, access, configure and remove a PowerPoint ActiveX control in Node.js via .NET."
---

Add a Windows Media Player ActiveX control to a macro-enabled presentation, configure its properties and remove a second control. The example inspects the saved control and its properties. PowerPoint controls interactive playback according to its security settings.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node activex.js`. The program writes `output/activex.pptm` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, ControlType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'activex.pptm');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const controls = presentation.slides.get(0).controls;
  controls.addControl(ControlType.WindowsMediaPlayer, 50, 50, 150, 50);
  const player = controls.get(0);
  player.properties.add('Caption', 'Click Me');
  player.properties.add('Enabled', 'true');

  const temporary = controls.addControl(ControlType.WindowsMediaPlayer, 250, 50, 150, 50);
  controls.remove(temporary);
  presentation.save(output, SaveFormat.Pptm);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const controls = saved.slides.get(0).controls;
  assert.equal(controls.count, 1);
  const player = controls.get(0);
  assert.equal(player.properties.get('Caption'), 'Click Me');
  assert.equal(player.properties.get('Enabled'), 'true');
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
