---
title: Picture
type: docs
weight: 50
url: /nodejs-java/examples/elements/picture/
keywords:
- code example
- picture
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Work with pictures in Aspose.Slides for Node.js: insert, crop, compress, recolor, and export images with examples for PPT, PPTX, and ODP presentations."
---

This article demonstrates how to insert and access pictures using **Aspose.Slides for Node.js via Java**. The examples below read an image from a file, place it on a slide, and then retrieve it.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Picture**

Embed the bundled PNG by opening it as a Java input stream.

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
    const slide = presentation.getSlides().get_Item(0);
    const stream = java.newInstanceSync("java.io.FileInputStream", path.join(__dirname, "fixtures", "picture.png"));
    try {
        const image = presentation.getImages().addImage(stream);
        slide.getShapes().addPictureFrame(
            slides.ShapeType.Rectangle, 50, 50, image.getWidth(), image.getHeight(), image);
    } finally {
        stream.close();
    }

    presentation.save(path.join(output, "add-a-picture.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a Picture**

This example ensures a slide contains a picture frame and then accesses the first one it finds.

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
        const slide = presentation.getSlides().get_Item(0);
        const stream = java.newInstanceSync("java.io.FileInputStream", path.join(__dirname, "fixtures", "picture.png"));
        try {
            const image = presentation.getImages().addImage(stream);
            slide.getShapes().addPictureFrame(
                slides.ShapeType.Rectangle, 50, 50, image.getWidth(), image.getHeight(), image);
        } finally {
            stream.close();
        }
    }

    let slide = presentation.getSlides().get_Item(0);

    let pictureFrame = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IPictureFrame")) {
            pictureFrame = shape;
            break;
        }
    }
    observed = [pictureFrame.getWidth(), pictureFrame.getHeight()];

    presentation.save(path.join(output, "access-a-picture.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-picture.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
