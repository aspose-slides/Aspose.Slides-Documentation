---
title: Animation
type: docs
weight: 100
url: /nodejs-java/examples/elements/animation/
keywords:
- code example
- animation
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Explore Aspose.Slides for Node.js animation examples: add, sequence, and customize effects and transitions with JavaScript for PPT, PPTX, and ODP presentations."
---

This article demonstrates how to create simple animations and manage their sequence using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add an Animation**

Create a rectangle shape and apply a fade effect triggered on click.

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

    let shape = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 50, 100, 100);

    // Fade effect.
    slide.getTimeline().getMainSequence().addEffect(
        shape, slides.EffectType.Fade, slides.EffectSubtype.None, slides.EffectTriggerType.OnClick);

    presentation.save(path.join(output, "add-an-animation.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access an Animation**

Retrieve the first animation effect from the slide timeline.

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

        let shape = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 50, 100, 100);

        // Fade effect.
        slide.getTimeline().getMainSequence().addEffect(
            shape, slides.EffectType.Fade, slides.EffectSubtype.None, slides.EffectTriggerType.OnClick);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Access the first animation effect.
    let effect = slide.getTimeline().getMainSequence().get_Item(0);
    observed = effect.getType() === slides.EffectType.Fade;

    presentation.save(path.join(output, "access-an-animation.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-an-animation.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove an Animation**

Remove an animation effect from the sequence.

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

        let shape = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 50, 100, 100);

        // Fade effect.
        slide.getTimeline().getMainSequence().addEffect(
            shape, slides.EffectType.Fade, slides.EffectSubtype.None, slides.EffectTriggerType.OnClick);
    }

    let slide = presentation.getSlides().get_Item(0);

    if (slide.getTimeline().getMainSequence().getCount() > 0) {
        // Remove the first effect.
        slide.getTimeline().getMainSequence().removeAt(0);
    }

    presentation.save(path.join(output, "remove-an-animation.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Sequence Animations**

Add multiple effects and demonstrate the order in which animations occur.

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

    let shape1 = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 50, 100, 100);
    let shape2 = slide.getShapes().addAutoShape(slides.ShapeType.Ellipse, 200, 50, 100, 100);

    let sequence = slide.getTimeline().getMainSequence();
    sequence.addEffect(
        shape1, slides.EffectType.Fly, slides.EffectSubtype.Bottom, slides.EffectTriggerType.OnClick);
    sequence.addEffect(
        shape2, slides.EffectType.Fly, slides.EffectSubtype.Bottom, slides.EffectTriggerType.OnClick);

    presentation.save(path.join(output, "sequence-animations.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
