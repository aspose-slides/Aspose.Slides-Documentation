---
title: Slide Transition
type: docs
weight: 110
url: /nodejs-java/examples/elements/slide-transition/
keywords:
- code example
- slide transition
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Master slide transitions in Aspose.Slides for Node.js: add, customize, and sequence effects and durations with examples for PPT, PPTX, and ODP presentations."
---

This article demonstrates applying slide transition effects and timings with **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Slide Transition**

Apply a fade transition effect to the first slide.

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

    // Apply a fade transition.
    slide.getSlideShowTransition().setType(slides.TransitionType.Fade);

    presentation.save(path.join(output, "add-a-slide-transition.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a Slide Transition**

Read the transition type currently assigned to a slide.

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

        // Apply a fade transition.
        slide.getSlideShowTransition().setType(slides.TransitionType.Fade);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Access the transition type.
    let type = slide.getSlideShowTransition().getType();
    observed = type === slides.TransitionType.Fade;

    presentation.save(path.join(output, "access-a-slide-transition.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-slide-transition.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Slide Transition**

Clear any transition effect by setting the type to `None`.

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

        // Apply a fade transition.
        slide.getSlideShowTransition().setType(slides.TransitionType.Fade);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Remove transition by setting none.
    slide.getSlideShowTransition().setType(slides.TransitionType.None);

    presentation.save(path.join(output, "remove-a-slide-transition.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Set Transition Duration**

Configure a Fade transition to advance automatically after 2,000 milliseconds or on click.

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

        // Apply a fade transition.
        slide.getSlideShowTransition().setType(slides.TransitionType.Fade);
    }

    let slide = presentation.getSlides().get_Item(0);

    slide.getSlideShowTransition().setAdvanceOnClick(true);
    slide.getSlideShowTransition().setType(slides.TransitionType.Fade);
    slide.getSlideShowTransition().setAdvanceAfter(true);
    slide.getSlideShowTransition().setAdvanceAfterTime(2000); // in milliseconds.

    presentation.save(path.join(output, "set-transition-duration.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
