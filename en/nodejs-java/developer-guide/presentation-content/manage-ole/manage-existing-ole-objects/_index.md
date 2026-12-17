---
title: Manage Existing OLE Objects in Presentations Using JavaScript
linktitle: Manage Existing OLE Objects
type: docs
weight: 20
url: /nodejs-java/manage-existing-ole-objects/
keywords:
- OLE object
- embedded file
- linked object
- link path
- update OLE data
- extract embedded files
- list OLE objects
- ProgID
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Use Aspose.Slides for Node.js via Java to inspect OLE objects in PowerPoint, read link paths, update embedded workbooks, extract files, and list objects by ProgID."
---

## **Overview**

An embedded OLE object stores a file in the presentation. A linked OLE object stores a path to an external file. To find out which objects a presentation contains and where they appear, [list the OLE objects](#list-embedded-and-linked-ole-objects) before editing or extracting files.

To create a sample presentation, follow the steps in [Add and Configure OLE Objects](/slides/nodejs-java/add-ole-objects/).

## **Access OLE Object Frames**

Use [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) to read the file stored in an embedded OLE frame. This example inspects the first shape on the first slide and prints the file extension and byte count when embedded data is available.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log(`Embedded file extension: ${data.getEmbeddedFileExtension()}, size: ${bytes.length} bytes.`);
} finally {
    presentation.dispose();
}
```

### **Access Linked OLE Object Frame Properties**

For a linked frame, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) returns true and [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifies the source file. The example prints the stored path for the first shape on the first slide. A PPT presentation can also store a relative path, which the example reads with [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) and prints when available.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.ppt");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    console.log("Linked file:", frame.getLinkPathLong());
    const relativePath = frame.getLinkPathRelative();
    if (relativePath) {
        console.log("Relative path:", relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **Change OLE Object Data**

{{% alert color="info" title="Note" %}}

This example uses [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) to edit the embedded workbook. Place the Aspose.Cells JAR in the working directory as `aspose-cells.jar` so the example can add it to the classpath before loading Aspose.Slides.

{{% /alert %}}

The example expects an embedded XLSX workbook in the first shape on the first slide. It opens the workbook from memory, writes a label and three values to cells E1:E4 on the first worksheet, and saves the workbook back to memory in XLSX format. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) replaces the data stored in the frame so the edited cells are available when the embedded workbook is opened.

```javascript
const java = require("java");
const path = require("path");
java.classpath.push(path.resolve("aspose-cells.jar"));
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    const extension = data.getEmbeddedFileExtension();
    if (!/^\.?xlsx$/i.test(extension)) {
        console.log("The embedded file is not an XLSX workbook.");
        return;
    }

    const workbookBytes = java.newArray("byte", Array.from(bytes));
    const input = java.newInstanceSync("java.io.ByteArrayInputStream", workbookBytes);
    const workbook = java.newInstanceSync("com.aspose.cells.Workbook", input);
    try {
        const cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        const output = java.newInstanceSync("java.io.ByteArrayOutputStream");
        const xlsx = java.getStaticFieldValue("com.aspose.cells.SaveFormat", "XLSX");
        workbook.save(output, xlsx);
        const updatedBytes = java.newArray("byte", Array.from(output.toByteArray()));
        const updatedData = new slides.OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Extract Embedded Files**

Read [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) to extract the original bytes and [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) to name the output. This example scans the top-level shapes on the first slide, skips linked objects, and writes each embedded file to the current directory. The shape index distinguishes files with the same extension.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    let extracted = 0;
    for (let index = 0; index < shapes.size(); index++) {
        const frame = shapes.get_Item(index);
        if (!java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
            continue;
        }

        const data = frame.getEmbeddedData();
        const bytes = data && data.getEmbeddedFileData();
        if (!bytes || bytes.length === 0) {
            console.log(`Shape ${index} contains no embedded file data.`);
            continue;
        }

        const extension = data.getEmbeddedFileExtension() || "";
        const suffix = extension.replace(/^\.+/, "");
        const fileName = "OLE_object_" + index + (suffix ? "." + suffix : "");
        fs.writeFileSync(fileName, Buffer.from(bytes));
        extracted++;
    }

    console.log(`Extracted ${extracted} embedded files.`);
} finally {
    presentation.dispose();
}
```

## **List Embedded and Linked OLE Objects**

The [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) method identifies the OLE object type associated with an application. For example, `Word.Document.12` identifies a Word document. The embedded file extension is a separate value. The ProgID alone cannot confirm the format or validity of the stored data.

The example scans every slide in `sample.pptx` and follows [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) into nested groups. For each [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), it prints the slide number, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink), and the original ProgID. An unfamiliar ProgID appears as stored. An empty ProgID leaves the last column blank. The example reads only metadata, without extracting, opening, or activating the OLE content.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    function reportObjects(shapes, slideNumber) {
        for (let index = 0; index < shapes.size(); index++) {
            const shape = shapes.get_Item(index);
            if (java.instanceOf(shape, "com.aspose.slides.OleObjectFrame")) {
                const progId = shape.getObjectProgId() || "";
                console.log(`${slideNumber} | ${shape.getName()} | ${shape.isObjectLink()} | ${progId}`);
            } else if (java.instanceOf(shape, "com.aspose.slides.GroupShape")) {
                reportObjects(shape.getShapes(), slideNumber);
            }
        }
    }

    console.log("Slide | Shape | IsObjectLink | ObjectProgId");
    const slideCollection = presentation.getSlides();
    for (let index = 0; index < slideCollection.size(); index++) {
        const slide = slideCollection.get_Item(index);
        reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Can a PPTX presentation store a relative path for a linked OLE object?**

The relative path is available only in the older PPT format. For PPTX, use a full path that recipients can access or embed the file in the presentation.
