---
title: OLE Object
type: docs
weight: 210
url: /nodejs-java/examples/elements/ole-object/
keywords:
- code example
- OLE object
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Handle OLE objects in Aspose.Slides for Node.js: insert, link, update, and extract embedded content with JavaScript in PPT, PPTX, and ODP presentations."
---

This article demonstrates embedding a file as an OLE object and updating its data using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add an OLE Object**

Embed a PDF file into a presentation.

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

    let pdfStream = fs.readFileSync(path.join(__dirname, "fixtures", "sample.pdf"));
    let pdfData = java.newArray("byte", Array.from(pdfStream, value => (value << 24) >> 24));
    let dataInfo = new slides.OleEmbeddedDataInfo(pdfData, "pdf");
    let oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);

    presentation.save(path.join(output, "add-an-ole-object.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access an OLE Object**

Retrieve the first OLE object frame on a slide.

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

        let pdfStream = fs.readFileSync(path.join(__dirname, "fixtures", "sample.pdf"));
        let pdfData = java.newArray("byte", Array.from(pdfStream, value => (value << 24) >> 24));
        let dataInfo = new slides.OleEmbeddedDataInfo(pdfData, "pdf");
        let oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);
    }

    let slide = presentation.getSlides().get_Item(0);

    let firstOleFrame = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IOleObjectFrame")) {
            firstOleFrame = shape;
            break;
        }
    }
    observed = Buffer.from(firstOleFrame.getEmbeddedData().getEmbeddedFileData()).equals(fs.readFileSync(path.join(__dirname, 'fixtures', 'sample.pdf')));

    presentation.save(path.join(output, "access-an-ole-object.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-an-ole-object.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove an OLE Object**

Delete an embedded OLE object from the slide.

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

        let pdfStream = fs.readFileSync(path.join(__dirname, "fixtures", "sample.pdf"));
        let pdfData = java.newArray("byte", Array.from(pdfStream, value => (value << 24) >> 24));
        let dataInfo = new slides.OleEmbeddedDataInfo(pdfData, "pdf");
        let oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assuming the first shape is the OLE object frame.
    let oleFrame = slide.getShapes().get_Item(0);

    slide.getShapes().remove(oleFrame);

    presentation.save(path.join(output, "remove-an-ole-object.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Update OLE Object Data**

Replace the data embedded in an existing OLE object.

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

        let pdfStream = fs.readFileSync(path.join(__dirname, "fixtures", "sample.pdf"));
        let pdfData = java.newArray("byte", Array.from(pdfStream, value => (value << 24) >> 24));
        let dataInfo = new slides.OleEmbeddedDataInfo(pdfData, "pdf");
        let oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assuming the first shape is the OLE object frame.
    let oleFrame = slide.getShapes().get_Item(0);

    let dataStream = fs.readFileSync(path.join(__dirname, "fixtures", "picture.png"));
    let newData = java.newArray("byte", Array.from(dataStream, value => (value << 24) >> 24));
    let dataInfo = new slides.OleEmbeddedDataInfo(newData, "png");
    oleFrame.setEmbeddedData(dataInfo);

    presentation.save(path.join(output, "update-ole-object-data.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
