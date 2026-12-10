---
title: Master Slide
type: docs
weight: 30
url: /nodejs-java/examples/elements/master-slide/
keywords:
- code example
- master slide
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Explore Aspose.Slides for Node.js master slide examples: create, edit, and style masters, placeholders, and themes in PPT, PPTX, and ODP with clear code."
---

Master slides form the top level of the slide inheritance hierarchy in PowerPoint. A **master slide** defines common design elements such as backgrounds, logos, and text formatting. **Layout slides** inherit from master slides, and **normal slides** inherit from layout slides.

This article demonstrates how to create, modify, and manage master slides using Aspose.Slides for Node.js via Java.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Master Slide**

This example shows how to create a new master slide by cloning the default one. It then adds a company name banner to all slides through layout inheritance.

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
    // Clone the default master slide.
    let defaultMasterSlide = presentation.getMasters().get_Item(0);
    let newMasterSlide = presentation.getMasters().addClone(defaultMasterSlide);
    newMasterSlide.setName("Company master");

    let textBoxFillType = java.newByte(slides.FillType.NoFill);

    // Add a banner with company name to the top of the master slide.
    let textBox = newMasterSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, 720, 25);
    textBox.getTextFrame().setText("Company Name");
    textBox.getFillFormat().setFillType(textBoxFillType);

    let paragraphFillType = java.newByte(slides.FillType.Solid);
    let paragraphFillColor = java.getStaticFieldValue("java.awt.Color", "BLACK");

    let paragraph = textBox.getTextFrame().getParagraphs().get_Item(0);
    paragraph.getParagraphFormat().getDefaultPortionFormat().getFillFormat().setFillType(paragraphFillType);
    paragraph.getParagraphFormat().getDefaultPortionFormat().getFillFormat().getSolidFillColor().setColor(paragraphFillColor);

    // Assign the new master slide to a layout slide.
    let layoutSlide = presentation.getLayoutSlides().get_Item(0);
    layoutSlide.setMasterSlide(newMasterSlide);

    // Assign the layout slide to the first slide in the presentation.
    presentation.getSlides().get_Item(0).setLayoutSlide(layoutSlide);

    presentation.save(path.join(output, "add-a-master-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

> 💡 **Note 1:** Master slides provide a way to apply consistent branding or shared design elements across all slides. Any changes made to the master will automatically reflect on dependent layout and normal slides.

> 💡 **Note 2:** Any shapes or formatting added to a master slide are inherited by layout slides and, in turn, all normal slides using those layouts.
> The image below illustrates how a text box added on a master slide is automatically rendered on the final slide.

![Master Inheritance Example](master-slide-banner.png)

## **Access a Master Slide**

You can access master slides using the presentation master collection. Here’s how to retrieve and work with them:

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
    let firstMasterSlide = presentation.getMasters().get_Item(0);

    // Change the background type.
    let backgroundType = java.newByte(slides.BackgroundType.OwnBackground);
    firstMasterSlide.getBackground().setType(backgroundType);
    observed = firstMasterSlide.getBackground().getType() === slides.BackgroundType.OwnBackground;

    presentation.save(path.join(output, "access-a-master-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-master-slide.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Master Slide**

Remove an unused master while retaining the one used by the first slide.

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
    const activeMaster = presentation.getMasters().get_Item(0);
    presentation.getMasters().addClone(activeMaster);
    // Remove a master slide by index.
    presentation.getMasters().removeAt(1);

    // The same master slide can be removed by reference instead:
    // let firstMasterSlide = presentation.getMasters().get_Item(0);
    // presentation.getMasters().remove(firstMasterSlide);

    presentation.save(path.join(output, "remove-a-master-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove Unused Master Slides**

Some presentations contain master slides that are not in use. Removing these slides can help reduce file size.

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
    const activeMaster = presentation.getMasters().get_Item(0);
    presentation.getMasters().addClone(activeMaster);
    // Remove all unused master slides (even those marked as Preserve).
    presentation.getMasters().removeUnused(true);

    presentation.save(path.join(output, "remove-unused-master-slides.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
