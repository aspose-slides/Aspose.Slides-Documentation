---
title: Header Footer
type: docs
weight: 220
url: /nodejs-java/examples/elements/header-footer/
keywords:
- code example
- header
- footer
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Control slide headers and footers with Aspose.Slides for Node.js: add dates, slide numbers, and custom text in PPT, PPTX, and ODP with JavaScript examples."
---

This article demonstrates how to add footers and update date and time placeholders using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Footer**

Add text to the footer area of a slide and make it visible.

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

    // Make the placeholder visible first - setting the text on a hidden
    // footer has no effect.
    slide.getHeaderFooterManager().setFooterVisibility(true);
    slide.getHeaderFooterManager().setFooterText("My footer");

    presentation.save(path.join(output, "add-a-footer.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Update Date and Time**

Make the date and time placeholder visible, then set a fixed date string.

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

        // Make the placeholder visible first - setting the text on a hidden
        // footer has no effect.
        slide.getHeaderFooterManager().setFooterVisibility(true);
        slide.getHeaderFooterManager().setFooterText("My footer");
    }

    let slide = presentation.getSlides().get_Item(0);

    // Make the placeholder visible first - setting the text on a hidden
    // date and time placeholder has no effect.
    slide.getHeaderFooterManager().setDateTimeVisibility(true);
    slide.getHeaderFooterManager().setDateTimeText("2024-01-01");

    presentation.save(path.join(output, "update-date-and-time.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
