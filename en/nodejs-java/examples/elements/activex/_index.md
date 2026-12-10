---
title: ActiveX
type: docs
weight: 200
url: /nodejs-java/examples/elements/activex/
keywords:
- code example
- ActiveX
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "See Aspose.Slides for Node.js ActiveX examples: insert, configure, and control ActiveX objects in PPT and PPTX presentations with clear JavaScript code."
---

This article demonstrates how to add, access, remove, and configure ActiveX controls in a presentation using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`. These examples inspect control data in PPTM. PowerPoint needs a compatible environment to use the control.

## **Add an ActiveX Control**

Add a new ActiveX control to a slide.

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

const presentation = new slides.Presentation();
try {
    let slide = presentation.getSlides().get_Item(0);

    // Add a new ActiveX control.
    let control = slide.getControls().addControl(slides.ControlType.WindowsMediaPlayer, 50, 50, 100, 50);
    control.getProperties().set_Item("autoStart", "false");

    presentation.save(path.join(output, "add-an-activex-control.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access an ActiveX Control**

Read the control name and its auto-start property.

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

let observed;
const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);

        // Add a new ActiveX control.
        let control = slide.getControls().addControl(slides.ControlType.WindowsMediaPlayer, 50, 50, 100, 50);
        control.getProperties().set_Item("autoStart", "false");
    }

    let slide = presentation.getSlides().get_Item(0);

    if (slide.getControls().size() > 0) {
        // Access the first ActiveX control.
        let control = slide.getControls().get_Item(0);

        observed = [control.getName(), control.getProperties().get_Item("autoStart")];
    }

    presentation.save(path.join(output, "access-an-activex-control.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-an-activex-control.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove an ActiveX Control**

Delete an existing ActiveX control from the slide.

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

const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);

        // Add a new ActiveX control.
        let control = slide.getControls().addControl(slides.ControlType.WindowsMediaPlayer, 50, 50, 100, 50);
        control.getProperties().set_Item("autoStart", "false");
    }

    let slide = presentation.getSlides().get_Item(0);

    if (slide.getControls().size() > 0) {
        // Remove the first ActiveX control.
        slide.getControls().removeAt(0);
    }

    presentation.save(path.join(output, "remove-an-activex-control.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Set ActiveX Properties**

Turn off automatic playback and hide the player's controls.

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

const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);

        // Add a new ActiveX control.
        let control = slide.getControls().addControl(slides.ControlType.WindowsMediaPlayer, 50, 50, 100, 50);
        control.getProperties().set_Item("autoStart", "false");
    }

    let slide = presentation.getSlides().get_Item(0);

    if (slide.getControls().size() > 0) {
        let control = slide.getControls().get_Item(0);

        control.getProperties().set_Item("autoStart", "false");
        control.getProperties().set_Item("uiMode", "none");
    }

    presentation.save(path.join(output, "set-activex-properties.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
