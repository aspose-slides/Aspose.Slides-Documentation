---
title: Section
type: docs
weight: 90
url: /nodejs-java/examples/elements/section/
keywords:
- code example
- section
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Manage slide sections in Aspose.Slides for Node.js via Java: create, rename, reorder, and group slides with JavaScript examples for PPT, PPTX, and ODP."
---

Examples for managing presentation sections—add, access, remove, and rename them programmatically using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Section**

Create a section that starts at a specific slide.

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

    // Specify the slide that marks the beginning of the section.
    presentation.getSections().addSection("New Section", slide);

    presentation.save(path.join(output, "add-a-section.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a Section**

Read section information from a presentation.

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

        // Specify the slide that marks the beginning of the section.
        presentation.getSections().addSection("New Section", slide);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Access a section by index.
    let section = presentation.getSections().get_Item(0);
    let sectionName = section.getName();
    observed = sectionName;

    presentation.save(path.join(output, "access-a-section.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-section.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Section**

Delete a previously added section.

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

        // Specify the slide that marks the beginning of the section.
        presentation.getSections().addSection("New Section", slide);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Remove the first section.
    let section = presentation.getSections().get_Item(0);
    presentation.getSections().removeSection(section);

    presentation.save(path.join(output, "remove-a-section.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Rename a Section**

Change the name of an existing section.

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

        // Specify the slide that marks the beginning of the section.
        presentation.getSections().addSection("New Section", slide);
    }

    let slide = presentation.getSlides().get_Item(0);

    let section = presentation.getSections().get_Item(0);
    section.setName("New Name");

    presentation.save(path.join(output, "rename-a-section.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
