---
title: Getting Started
type: docs
weight: 10
url: /nodejs-java/examples/getting-started/
description: "Install the tested Node.js via Java runtime and create, export, and reopen a sample presentation."
---

[Download the starter project](starter.zip) and extract it into a writable folder.

## Install Node.js and Java

These examples use Node.js 22.24.0 x64, npm 10.9.9, Eclipse Temurin JDK 21.0.10+7 x64, `aspose.slides.via.java` 26.11.0 and its `java` 0.18.0 bridge. The tested hosts are Windows x64 and Ubuntu 24.04 x64.

Set `JAVA_HOME` to the JDK directory. Put its `bin` directory and the selected Node.js directory on `PATH`. Use the 64-bit JDK because the native addon loads the JVM in the Node.js process.

- On Windows, install Python 3.12, Visual Studio Build Tools with the C++ desktop workload and Windows SDK, and the x64 Visual C++ Redistributable. Keep `PATH` short enough for the Windows command interpreter to preserve it during npm lifecycle scripts.
- On Ubuntu 24.04, install `python3`, `build-essential`, `fontconfig`, `libfreetype6` and `fonts-dejavu-core`. Install the fonts your own input uses when fidelity matters.

From the extracted folder, run `npm ci` to verify and install the locked packages from the [npm registry](https://registry.npmjs.org/) and compile the bridge. Keep lifecycle scripts enabled. The compiler may download the matching headers from [nodejs.org](https://nodejs.org/).

Install the [official npm release](https://www.npmjs.com/package/aspose.slides.via.java/v/26.11.0) using the lockfile from the download. The package tarball SHA-256 is `dbe0771e23c46c4f6f30655a10ffded8c987db1f5b6ddc45ab0242f9fa40ae29`. The package supplies `aspose-slides-26.11-nodejs.jar` and configures the classpath when imported.

## Run the starter

Leave `ASPOSE_LICENSE_PATH` unset to evaluate. Evaluation adds a watermark to saved output and can truncate API-returned text. To run in licensed mode, set `ASPOSE_LICENSE_PATH` to the full path to your Aspose.Slides for Node.js via Java license before starting Node.js.

Run `npm start` or `node run-all.js` from the extracted directory. The program creates one slide, saves it as PPTX and PDF, exports a PNG and reopens the PPTX. All three files are under `output/`.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const deckPath = path.join(output, "hello.pptx");
const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const shape = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 40, 40, 500, 80);
    shape.getTextFrame().setText("Hello from Node.js via Java");
    presentation.save(deckPath, slides.SaveFormat.Pptx);
    presentation.save(path.join(output, "hello.pdf"), slides.SaveFormat.Pdf);

    const image = slide.getImage(java.newFloat(1), java.newFloat(1));
    try {
        image.save(path.join(output, "hello.png"), slides.ImageFormat.Png);
    } finally {
        image.dispose();
    }
} finally {
    presentation.dispose();
}

const reopened = new slides.Presentation(deckPath);
try {
    console.log(`Reopened ${reopened.getSlides().size()} slide.`);
} finally {
    reopened.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
process.exit(0);
```

## Troubleshoot setup

- If npm reports a native build error, check the platform's Python and C++ compiler and run `node --version`, `npm --version` and `java -version` in the same shell. Use a fresh directory and reinstall after changing Node.js.
- If loading the addon fails, check that Node.js and the JDK are both x64 and that Windows can load the Visual C++ runtime.
- Set JVM options before importing Aspose.Slides. Start a fresh Node.js process to change the options or classpath. These command-line examples exit after their synchronous writes and disposal because the native bridge keeps an event-loop handle open.
- If fonts are substituted on Linux, use fontconfig to check that the fonts used by the presentation are visible.
- If the SDK rejects a license, check that it is valid for Aspose.Slides for Node.js via Java.

The starter and [Elements examples](/slides/nodejs-java/examples/elements/) do not contact an AI provider. A provider integration requires its own endpoint, model and credentials.
