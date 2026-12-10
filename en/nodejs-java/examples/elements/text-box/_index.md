---
title: Text Box
type: docs
weight: 40
url: /nodejs-java/examples/elements/text-box/
keywords:
- code example
- textbox
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Work with text boxes in Aspose.Slides for Node.js: add, format, align, wrap, autofit, and style text using JavaScript for PPT, PPTX, and ODP presentations."
---

In Aspose.Slides, a **text box** is represented by an `AutoShape`. Nearly any shape can contain text, but a typical text box has no fill or border and displays only text.

This guide explains how to add, access, and remove text boxes programmatically.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Text Box**

A text box is simply an `AutoShape` with no fill or border and some formatted text. Here's how to create one:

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

    // Create a rectangle shape (defaults to filled with border and no text).
    let textBox = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 75, 150, 100);

    // Remove fill and border to make it look like a typical text box.
    let boxFillType = java.newByte(slides.FillType.NoFill);
    textBox.getFillFormat().setFillType(boxFillType);
    textBox.getLineFormat().getFillFormat().setFillType(boxFillType);

    // Set text formatting.
    let paragraph = textBox.getTextFrame().getParagraphs().get_Item(0);
    let textFormat = paragraph.getParagraphFormat().getDefaultPortionFormat();
    let textFillType = java.newByte(slides.FillType.Solid);
    let textFillColor = java.getStaticFieldValue("java.awt.Color", "BLACK");
    textFormat.getFillFormat().setFillType(textFillType);
    textFormat.getFillFormat().getSolidFillColor().setColor(textFillColor);

    // Assign the actual text content.
    textBox.getTextFrame().setText("Slide notes");

    presentation.save(path.join(output, "add-a-text-box.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

> 💡 **Note:** Any `AutoShape` that contains a non-empty `TextFrame` can function as a text box.

## **Access a Text Box**

Find the first AutoShape with nonempty text in the slide's shape collection and print its name.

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
        slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 390, 75, 150, 100);
        const summary = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 220, 75, 150, 100);
        summary.getTextFrame().setText("Quarterly summary");
        summary.setName("Summary box");

        // Create a rectangle shape (defaults to filled with border and no text).
        let textBox = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 75, 150, 100);

        // Remove fill and border to make it look like a typical text box.
        let boxFillType = java.newByte(slides.FillType.NoFill);
        textBox.getFillFormat().setFillType(boxFillType);
        textBox.getLineFormat().getFillFormat().setFillType(boxFillType);

        // Set text formatting.
        let paragraph = textBox.getTextFrame().getParagraphs().get_Item(0);
        let textFormat = paragraph.getParagraphFormat().getDefaultPortionFormat();
        let textFillType = java.newByte(slides.FillType.Solid);
        let textFillColor = java.getStaticFieldValue("java.awt.Color", "BLACK");
        textFormat.getFillFormat().setFillType(textFillType);
        textFormat.getFillFormat().getSolidFillColor().setColor(textFillColor);

        // Assign the actual text content.
        textBox.getTextFrame().setText("Slide notes");
        textBox.setName("Notes box");
    }

    let slide = presentation.getSlides().get_Item(0);

    let firstTextBox = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IAutoShape") &&
            shape.getTextFrame()?.getText()?.trim()) {
            firstTextBox = shape;
            break;
        }
    }
    observed = firstTextBox?.getName() ?? null;

    presentation.save(path.join(output, "access-a-text-box.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-text-box.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove Text Boxes by Content**

Delete all text boxes on the first slide whose text contains the keyword `tag`.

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

        // Create a rectangle shape (defaults to filled with border and no text).
        let textBox = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 75, 150, 100);

        // Remove fill and border to make it look like a typical text box.
        let boxFillType = java.newByte(slides.FillType.NoFill);
        textBox.getFillFormat().setFillType(boxFillType);
        textBox.getLineFormat().getFillFormat().setFillType(boxFillType);

        // Set text formatting.
        let paragraph = textBox.getTextFrame().getParagraphs().get_Item(0);
        let textFormat = paragraph.getParagraphFormat().getDefaultPortionFormat();
        let textFillType = java.newByte(slides.FillType.Solid);
        let textFillColor = java.getStaticFieldValue("java.awt.Color", "BLACK");
        textFormat.getFillFormat().setFillType(textFillType);
        textFormat.getFillFormat().getSolidFillColor().setColor(textFillColor);

        // Assign the actual text content.
        textBox.getTextFrame().setText("A tag to remove");
        const summary = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 220, 75, 150, 100);
        summary.getTextFrame().setText("Quarterly summary");
    }

    let slide = presentation.getSlides().get_Item(0);

    const keyword = "tag";
    let shapesToRemove = [];
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IAutoShape")) {
            let autoShape = shape;
            if (autoShape.getTextFrame()?.getText()?.includes(keyword)) {
                shapesToRemove.push(shape);
            }
        }
    }

    for (let i = 0; i < shapesToRemove.length; i++) {
        slide.getShapes().remove(shapesToRemove[i]);
    }

    presentation.save(path.join(output, "remove-text-boxes-by-content.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

> 💡 **Tip:** Always create a copy of the shape collection before modifying it during iteration to avoid collection modification errors.
