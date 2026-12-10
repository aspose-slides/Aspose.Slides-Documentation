---
title: "Getting Started with Examples"
type: docs
weight: 5
url: /nodejs-net/examples/getting-started/
description: "Set up Aspose.Slides for Node.js via .NET and run a project that creates PPTX, PDF and PNG files."
---

Create a one-slide presentation, reopen the saved PPTX and export the same slide to PDF and PNG with Aspose.Slides for Node.js via .NET.

## Tested versions

| Component | Windows x64 | Debian 13 (glibc) x64 |
| --- | --- | --- |
| Node.js | 22.24.0 | 22.24.0 |
| .NET SDK / loaded runtime | 8.0.420 / 8.0.26 | 8.0.427 / 8.0.33 |
| npm package | `aspose.slides.via.net` 24.4.1 | `aspose.slides.via.net` 24.4.1 |
| Bundled Aspose.Slides assembly | 24.4.0.0 | 24.4.0.0 |
| Native bridge override | `edge-js` 26.1.0 | `edge-js` 26.1.0 |

The npm package declares Node.js 20.x. The projects here pin an `edge-js` override for the tested Node.js 22 release. npm can display an `EBADENGINE` warning for that older declaration. The package includes the .NET libraries for each tested platform.

On Windows x64, install the [Microsoft Visual C++ Redistributable (x64)](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) before running the examples. The `edge-js` bridge loads this runtime.

On Debian, install the `python3`, `make`, `g++`, `libgdiplus`, `libfontconfig1`, `fonts-dejavu-core`, `libicu76`, `libssl3t64` and `ca-certificates` packages. The examples use libgdiplus 6.1+dfsg-1.1 for drawing operations, including some PPTX saves. Set `DOTNET_ROOT` and `DOTNET_ROOT_X64` to your .NET installation, include that folder in `PATH` and set `DOTNET_ROLL_FORWARD=Major` for the sample process. Run commands from the extracted folder so the bridge can find the SDK selected by `global.json`.

If the Linux bridge build cannot find Node.js headers, set `npm_config_nodedir` to the matching Node.js installation prefix containing `include/node/node.h`, then run `npm ci` again.

## Install and run

1. [Download the starter project](example.zip) and extract it into a writable directory.
2. Open a terminal in that directory. Check `node --version` and `dotnet --version`, then run `npm ci` to install the pinned dependencies from `package-lock.json`.
3. On Debian, run `node configure-linux-drawing.js` before starting this PDF and PNG example. This modifies the installed package inside the extracted project to enable the legacy `System.Drawing.EnableUnixSupport` switch. PDF and image rendering require this workaround in the tested environment. A `GdipWidenPath` warning may appear in Linux examples because libgdiplus does not implement that drawing operation. Rendering compatibility is limited to the examples verified with this setup.
4. Optionally set `ASPOSE_LICENSE_PATH` to the absolute path of your license file in the terminal session. Leave it unset to run in evaluation mode. Evaluation exports may have a watermark and SDK text getters may return shortened text.
5. Run `node getting-started.js`. Look in `output/` for `hello.pptx`, `hello.pdf` and `hello.png`.

On Windows, extract and build in a short path such as `C:\slides-start`. If `npm ci` reports the MSBuild workload resolver error `MSB4242` while installing `edge-js` from a deeply nested directory, extract the ZIP to a shorter path and retry.

The project creates its own input data. On Windows, if npm cannot find Node or the native bridge, check that the x64 Node.js and .NET SDK directories are on `PATH` in the current terminal. An excessively long `PATH` can prevent npm’s Windows command shell from launching.

## Create, save and reopen the presentation

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { ImageFormat, License, Presentation, SaveFormat, ShapeType } = require('aspose.slides.via.net');

const license = new License();
if (process.env.ASPOSE_LICENSE_PATH) {
  license.setLicense(process.env.ASPOSE_LICENSE_PATH);
  assert.equal(license.isLicensed(), true);
}

const output = 'output';
const deckPath = path.join(output, 'hello.pptx');
const message = 'Hello from Aspose.Slides';
fs.mkdirSync(output, { recursive: true });

const presentation = new Presentation();
try {
  const slide = presentation.slides.get(0);
  const box = slide.shapes.addAutoShape(ShapeType.Rectangle, 30, 30, 450, 120);
  box.name = 'Greeting';
  box.addTextFrame(message);
  presentation.save(deckPath, SaveFormat.Pptx);
  presentation.save(path.join(output, 'hello.pdf'), SaveFormat.Pdf);

  const image = slide.getImageDefault();
  try {
    image.save(path.join(output, 'hello.png'), ImageFormat.Png);
  } finally {
    image.dispose();
  }
} finally {
  presentation.dispose();
}

const saved = new Presentation(deckPath);
try {
  assert.equal(saved.slides.count, 1);
  const box = saved.slides.get(0).shapes.get(0);
  assert.equal(box.name, 'Greeting');
  if (license.isLicensed()) {
    assert.equal(box.textFrame.text, message);
  }
} finally {
  saved.dispose();
}

console.log(`Saved the PPTX, PDF and PNG under ${output}/`);
```
