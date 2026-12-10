---
title: VBA Macro
type: docs
weight: 150
url: /nodejs-java/examples/elements/vba-macro/
keywords:
- code example
- VBA
- macro
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Automate presentations with Aspose.Slides for Node.js via Java: create, import, and secure VBA macros in PPT, PPTX, and ODP using clear JavaScript examples."
---

This article demonstrates how to add, access, and remove VBA macros using **Aspose.Slides for Node.js via Java**.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`. The examples edit VBA project data without running VBA.

## **Add a VBA Macro**

Create a presentation with a VBA project and a simple macro module.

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
    presentation.setVbaProject(new slides.VbaProject());

    const macroModule = presentation.getVbaProject().getModules().addEmptyModule("Module");
    macroModule.setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");

    presentation.save(path.join(output, "add-a-vba-macro.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a VBA Macro**

Retrieve the first module from the VBA project.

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
        presentation.setVbaProject(new slides.VbaProject());

        const macroModule = presentation.getVbaProject().getModules().addEmptyModule("Module");
        macroModule.setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");
    }

    // Assuming the presentation has at least one VBA module.
    let firstModule = presentation.getVbaProject().getModules().get_Item(0);
    observed = firstModule.getName();

    presentation.save(path.join(output, "access-a-vba-macro.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-vba-macro.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a VBA Macro**

Delete a module from the VBA project.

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
        presentation.setVbaProject(new slides.VbaProject());

        const macroModule = presentation.getVbaProject().getModules().addEmptyModule("Module");
        macroModule.setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");
    }

    // Assuming the presentation has at least one VBA module.
    let firstModule = presentation.getVbaProject().getModules().get_Item(0);

    presentation.getVbaProject().getModules().remove(firstModule);

    presentation.save(path.join(output, "remove-a-vba-macro.pptm"), slides.SaveFormat.Pptm);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
