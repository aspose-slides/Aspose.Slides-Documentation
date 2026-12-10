---
title: Slide
type: docs
weight: 10
url: /nodejs-java/examples/elements/slide/
keywords:
- code example
- slide
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Control slides in Aspose.Slides for Node.js: create, clone, reorder, resize, set backgrounds, and apply transitions for PPT, PPTX, and ODP presentations."
---

This article provides a series of examples that demonstrate how to work with slides using **Aspose.Slides for Node.js via Java**. You’ll learn how to add, access, clone, reorder, and remove slides using the `Presentation` class.

Each example below includes a brief explanation followed by a code snippet in JavaScript.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Slide**

To add a new slide, you must first select a layout. In this example, we use the `Blank` layout and add an empty slide to the presentation.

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
    let layoutType = java.newByte(slides.SlideLayoutType.Blank);
    let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);
    presentation.getSlides().addEmptySlide(layoutSlide);

    presentation.save(path.join(output, "add-a-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

> 💡 **Note:** Each slide layout is derived from a master slide, which defines the overall design and placeholder structure. The image below illustrates how master slides and their associated layouts are organized in PowerPoint.

![Master and Layout Relationship](master-layout-slide.png)

## **Access Slides by Index**

You can access slides using their index. This is useful for iterating through or modifying specific slides.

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
        let layoutType = java.newByte(slides.SlideLayoutType.Blank);
        let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);
        presentation.getSlides().addEmptySlide(layoutSlide);
    }

    // Access a slide by index.
    let firstSlide = presentation.getSlides().get_Item(0);
    observed = [presentation.getSlides().size(), firstSlide.getSlideNumber()];

    presentation.save(path.join(output, "access-slides-by-index.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-slides-by-index.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Clone a Slide**

This example demonstrates how to clone an existing slide. The cloned slide is automatically added to the end of the slide collection.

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
    let firstSlide = presentation.getSlides().get_Item(0);
    firstSlide.getShapes().addAutoShape(slides.ShapeType.Ellipse, 25, 25, 100, 70).setName("Clone source");
    let clonedSlide = presentation.getSlides().addClone(firstSlide);

    presentation.save(path.join(output, "clone-a-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Reorder Slides**

You can change the order of slides by moving one to a new index. In this case, we move a slide to the first position.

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
        let layoutType = java.newByte(slides.SlideLayoutType.Blank);
        let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);
        presentation.getSlides().addEmptySlide(layoutSlide);
    }

    // Reorder slides by moving the second slide to the first position.
    let secondSlide = presentation.getSlides().get_Item(1);
    secondSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 25, 25, 100, 70).setName("Second slide marker");
    presentation.getSlides().reorder(0, secondSlide);

    presentation.save(path.join(output, "reorder-slides.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Slide**

To remove a slide, simply reference it and call `remove`. This example removes the first slide from the "slide.pptx" file created earlier, leaving only the slide that was added.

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
        let layoutType = java.newByte(slides.SlideLayoutType.Blank);
        let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);
        presentation.getSlides().addEmptySlide(layoutSlide);
    }

    let firstSlide = presentation.getSlides().get_Item(0);
    presentation.getSlides().get_Item(1).getShapes().addAutoShape(slides.ShapeType.Rectangle, 25, 25, 100, 70).setName("Remaining slide marker");
    presentation.getSlides().remove(firstSlide);

    presentation.save(path.join(output, "remove-a-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
