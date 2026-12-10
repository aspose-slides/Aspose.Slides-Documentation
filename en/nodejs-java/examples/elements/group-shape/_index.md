---
title: Group Shape
type: docs
weight: 170
url: /nodejs-java/examples/elements/group-shape/
keywords:
- code example
- group shape
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Manage grouped shapes in Aspose.Slides for Node.js: create, nest, align, reorder, and style group shapes with examples in PPT, PPTX, and ODP presentations."
---

Examples for creating groups of shapes, accessing them, ungrouping, and removal using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Group Shape**

Create a group containing two basic shapes.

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

    let group = slide.getShapes().addGroupShape();
    group.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, 50, 50);
    group.getShapes().addAutoShape(slides.ShapeType.Ellipse, 60, 0, 50, 50);

    presentation.save(path.join(output, "add-a-group-shape.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a Group Shape**

Retrieve the first group shape from a slide.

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

        let group = slide.getShapes().addGroupShape();
        group.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, 50, 50);
        group.getShapes().addAutoShape(slides.ShapeType.Ellipse, 60, 0, 50, 50);
    }

    let slide = presentation.getSlides().get_Item(0);

    let firstGroup = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IGroupShape")) {
            firstGroup = shape;
            break;
        }
    }
    observed = firstGroup.getShapes().size();

    presentation.save(path.join(output, "access-a-group-shape.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-group-shape.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Group Shape**

Delete a group shape from the slide.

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

        let group = slide.getShapes().addGroupShape();
        group.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, 50, 50);
        group.getShapes().addAutoShape(slides.ShapeType.Ellipse, 60, 0, 50, 50);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assuming the first shape is a group shape.
    slide.getShapes().removeAt(0);

    presentation.save(path.join(output, "remove-a-group-shape.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Ungroup Shapes**

Move shapes out of a group container.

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

        let group = slide.getShapes().addGroupShape();
        group.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, 50, 50);
        group.getShapes().addAutoShape(slides.ShapeType.Ellipse, 60, 0, 50, 50);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assuming the first shape is a group shape.
    let group = slide.getShapes().get_Item(0);

    for (let i = 0; i < group.getShapes().size(); i++) {
        let shape = group.getShapes().get_Item(i);
        // Clone each shape from the group to the slide.
        slide.getShapes().addClone(shape);
    }

    slide.getShapes().remove(group);

    presentation.save(path.join(output, "ungroup-shapes.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
