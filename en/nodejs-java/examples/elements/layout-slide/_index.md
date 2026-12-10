---
title: Layout Slide
type: docs
weight: 20
url: /nodejs-java/examples/elements/layout-slide/
keywords:
- code example
- layout slide
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Master layout slides in Aspose.Slides for Node.js: choose, apply, and customize slide layouts, placeholders, and masters with examples for PPT, PPTX, and ODP presentations."
---

This article demonstrates how to work with **Layout Slides** in Aspose.Slides for Node.js via Java. A layout slide defines the design and formatting inherited by normal slides. You can add, access, clone, and remove layout slides, as well as clean up unused ones to reduce presentation size.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Layout Slide**

Add a custom layout with a text box and apply the layout to two slides.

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
    let masterSlide = presentation.getMasters().get_Item(0);

    // Create a layout slide with a custom layout type and a custom name.
    let layoutType = java.newByte(slides.SlideLayoutType.Custom);
    let layoutSlide = presentation.getLayoutSlides().add(masterSlide, layoutType, "Main layout");
    const shape = layoutSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 20, 20, 300, 50);
    shape.getTextFrame().setText("Layout slide text");
    presentation.getSlides().addEmptySlide(layoutSlide);
    presentation.getSlides().addEmptySlide(layoutSlide);

    presentation.save(path.join(output, "add-a-layout-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

> 💡 **Note 1:** Layout slides act as templates for individual slides. You can define common elements once and reuse them across many slides.

> 💡 **Note 2:** When you add shapes or text to a layout slide, all slides based on that layout will display this shared content automatically.
> The screenshot below shows two slides, each inheriting a text box from the same layout slide.

![Slides Inheriting Layout Content](layout-slide-result.png)

## **Access a Layout Slide**

Layout slides can be accessed by index or by layout type (e.g., `Blank`, `Title`, `SectionHeader`, etc.).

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
    // Access a layout slide by index.
    let firstLayoutSlide = presentation.getLayoutSlides().get_Item(0);

    // Access a layout slide by type.
    let layoutType = java.newByte(slides.SlideLayoutType.Blank);
    let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);
    observed = [firstLayoutSlide !== null, layoutSlide.getLayoutType() === slides.SlideLayoutType.Blank];

    presentation.save(path.join(output, "access-a-layout-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-layout-slide.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Layout Slide**

You can remove a specific layout slide if it's no longer needed.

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
        let masterSlide = presentation.getMasters().get_Item(0);

        // Create a layout slide with a custom layout type and a custom name.
        let layoutType = java.newByte(slides.SlideLayoutType.Custom);
        let layoutSlide = presentation.getLayoutSlides().add(masterSlide, layoutType, "Temporary layout");
    }

    // Get a layout slide by type and remove it.
    let layoutType = java.newByte(slides.SlideLayoutType.Custom);
    let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);
    presentation.getLayoutSlides().remove(layoutSlide);

    presentation.save(path.join(output, "remove-a-layout-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove Unused Layout Slides**

To reduce the presentation size, you may want to remove layout slides that are not used by any normal slides.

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
    const masterSlide = presentation.getMasters().get_Item(0);
    presentation.getLayoutSlides().add(masterSlide, java.newByte(slides.SlideLayoutType.Custom), "Unused layout");
    // Automatically removes all layout slides not referenced by any slide.
    presentation.getLayoutSlides().removeUnused();

    presentation.save(path.join(output, "remove-unused-layout-slides.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Clone a Layout Slide**

You can duplicate a layout slide using the `addClone` method.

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
    // Get an existing layout slide by type.
    let layoutType = java.newByte(slides.SlideLayoutType.Title);
    let layoutSlide = presentation.getLayoutSlides().getByType(layoutType);

    // Clone the layout slide to the end of the layout slide collection.
    let clonedLayoutSlide = presentation.getLayoutSlides().addClone(layoutSlide);
    clonedLayoutSlide.setName("Cloned layout");

    presentation.save(path.join(output, "clone-a-layout-slide.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

> ✅ **Summary:** Layout slides are powerful tools for managing consistent formatting across slides. Aspose.Slides allows full control over creating, managing, and optimizing layout slides.
