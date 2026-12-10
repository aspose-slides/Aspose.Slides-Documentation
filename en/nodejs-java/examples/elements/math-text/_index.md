---
title: Math Text
type: docs
weight: 160
url: /nodejs-java/examples/elements/math-text/
keywords:
- code example
- mathematical text
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Explore Aspose.Slides for Node.js MathematicalText examples: create and format equations, fractions, matrices, and symbols in PPT, PPTX, and ODP presentations."
---

This article demonstrates working with mathematical text shapes and formatting equations using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add Math Text**

Create a math shape containing a fraction and the Pythagorean formula.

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

    // Add a Math shape to the slide.
    let mathShape = slide.getShapes().addMathShape(0, 0, 720, 150);

    // Access the math paragraph.
    let paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
    let textPortion = paragraph.getPortions().get_Item(0);
    let mathParagraph = textPortion.getMathParagraph();

    // Add a simple fraction: x / y.
    let fraction = new slides.MathematicalText("x").divide("y");
    mathParagraph.add(new slides.MathBlock(fraction));

    // Add equation: c² = a² + b².
    let mathBlock = new slides.MathematicalText("c")
            .setSuperscript("2")
            .join("=")
            .join(new slides.MathematicalText("a").setSuperscript("2"))
            .join("+")
            .join(new slides.MathematicalText("b").setSuperscript("2"));
    mathParagraph.add(mathBlock);

    presentation.save(path.join(output, "add-math-text.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access Math Text**

Locate a shape that contains a math paragraph on the slide.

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

        // Add a Math shape to the slide.
        let mathShape = slide.getShapes().addMathShape(0, 0, 720, 150);

        // Access the math paragraph.
        let paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
        let textPortion = paragraph.getPortions().get_Item(0);
        let mathParagraph = textPortion.getMathParagraph();

        // Add a simple fraction: x / y.
        let fraction = new slides.MathematicalText("x").divide("y");
        mathParagraph.add(new slides.MathBlock(fraction));

        // Add equation: c² = a² + b².
        let mathBlock = new slides.MathematicalText("c")
                .setSuperscript("2")
                .join("=")
                .join(new slides.MathematicalText("a").setSuperscript("2"))
                .join("+")
                .join(new slides.MathematicalText("b").setSuperscript("2"));
        mathParagraph.add(mathBlock);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Find the first shape that contains a math paragraph.
    let mathShape = null;
    for (let shapeIndex = 0; shapeIndex < slide.getShapes().size(); shapeIndex++) {
        let shape = slide.getShapes().get_Item(shapeIndex);
        if (java.instanceOf(shape, "com.aspose.slides.IAutoShape")) {
            let autoShape = shape;
            let textFrame = autoShape.getTextFrame();
            if (textFrame != null) {
                let hasMath = false;
                for (let paragraphIndex = 0; paragraphIndex < textFrame.getParagraphs().getCount(); paragraphIndex++) {
                    let paragraph = textFrame.getParagraphs().get_Item(paragraphIndex);
                    for (let portionIndex = 0; portionIndex < paragraph.getPortions().getCount(); portionIndex++) {
                        let portion = paragraph.getPortions().get_Item(portionIndex);
                        if (java.instanceOf(portion, "com.aspose.slides.MathPortion")) {
                            hasMath = true;
                            break;
                        }
                    }
                    if (hasMath) break;
                }
                if (hasMath) {
                    mathShape = autoShape;
                    break;
                }
            }
        }
    }

    if (mathShape != null) {
        let paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
        let textPortion = paragraph.getPortions().get_Item(0);
        let mathParagraph = textPortion.getMathParagraph();
        observed = mathParagraph.getCount();

        // ...
    }

    presentation.save(path.join(output, "access-math-text.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-math-text.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove Math Text**

Delete a math shape from the slide.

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

        // Add a Math shape to the slide.
        let mathShape = slide.getShapes().addMathShape(0, 0, 720, 150);

        // Access the math paragraph.
        let paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
        let textPortion = paragraph.getPortions().get_Item(0);
        let mathParagraph = textPortion.getMathParagraph();

        // Add a simple fraction: x / y.
        let fraction = new slides.MathematicalText("x").divide("y");
        mathParagraph.add(new slides.MathBlock(fraction));

        // Add equation: c² = a² + b².
        let mathBlock = new slides.MathematicalText("c")
                .setSuperscript("2")
                .join("=")
                .join(new slides.MathematicalText("a").setSuperscript("2"))
                .join("+")
                .join(new slides.MathematicalText("b").setSuperscript("2"));
        mathParagraph.add(mathBlock);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assume the first shape is the math shape.
    let mathShape = slide.getShapes().get_Item(0);

    // Remove the math shape.
    slide.getShapes().remove(mathShape);

    presentation.save(path.join(output, "remove-math-text.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Format Math Text**

Set font properties for a math paragraph.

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

        // Add a Math shape to the slide.
        let mathShape = slide.getShapes().addMathShape(0, 0, 720, 150);

        // Access the math paragraph.
        let paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
        let textPortion = paragraph.getPortions().get_Item(0);
        let mathParagraph = textPortion.getMathParagraph();

        // Add a simple fraction: x / y.
        let fraction = new slides.MathematicalText("x").divide("y");
        mathParagraph.add(new slides.MathBlock(fraction));

        // Add equation: c² = a² + b².
        let mathBlock = new slides.MathematicalText("c")
                .setSuperscript("2")
                .join("=")
                .join(new slides.MathematicalText("a").setSuperscript("2"))
                .join("+")
                .join(new slides.MathematicalText("b").setSuperscript("2"));
        mathParagraph.add(mathBlock);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Assume the first shape is the math shape.
    let mathShape = slide.getShapes().get_Item(0);

    let paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);

    // Set the font size for the math paragraph.
    paragraph.getParagraphFormat().getDefaultPortionFormat().setFontHeight(20);

    presentation.save(path.join(output, "format-math-text.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
