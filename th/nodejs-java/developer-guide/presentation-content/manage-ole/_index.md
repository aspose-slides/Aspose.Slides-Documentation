---
title: จัดการวัตถุ OLE ในการนำเสนอโดยใช้ JavaScript
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/nodejs-java/manage-ole/
keywords:
- วัตถุ OLE
- การเชื่อมโยงและฝังวัตถุ
- เพิ่ม OLE
- ฝัง OLE
- เพิ่มวัตถุ
- ฝันวัตถุ
- เพิ่มไฟล์
- ฝังไฟล์
- วัตถุที่เชื่อมโยง
- ไฟล์ที่เชื่อมโยง
- เปลี่ยน OLE
- ไอคอน OLE
- ชื่อ OLE
- สกัด OLE
- สกัดวัตถุ
- สกัดไฟล์
- PowerPoint
- การนำเสนอ
- Node.js
- JavaScript
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงเวิร์กบุ๊ค Excel, อัปเดตภาพตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากการนำเสนอ PowerPoint ด้วย Aspose.Slides สำหรับ Node.js ผ่าน Java."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุวัตถุที่สร้างจากแอปพลิเคชันอื่นได้ เช่น แผนภูมิจากไฟล์ Excel workbook วัตถุที่ฝังไว้จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนวัตถุที่เชื่อมโยงจะอ้างอิงไฟล์ภายนอก

PowerPoint สามารถแสดงวัตถุเป็นไอคอนหรือแสดงภาพตัวอย่างของเนื้อหา การดับเบิล‑คลิกที่วัตถุจะเปิดใช้งานเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) แทนวัตถุฝังและเชื่อมโยงทั้งสองประเภทด้วย [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/)

## **เพิ่ม OLE Object Frame ลงในสไลด์**

เพื่อฝัง Excel workbook ที่มีแผนภูมิ ให้ส่งไบต์ของ workbook และส่วนขยาย `xlsx` ไปยัง [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). ส่วนขยายระบุประเภทไฟล์เพื่อให้ PowerPoint เลือกแอปพลิเคชันที่สัมพันธ์กัน ในตัวอย่างนี้ [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) วาง workbook บนสไลด์แรกและปรับขนาดเฟรมให้ครอบคลุมสไลด์

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const slideSize = presentation.getSlideSize().getSize();

    const workbookBuffer = fs.readFileSync("book.xlsx");
    const workbookBytes = java.newArray("byte", Array.from(new Int8Array(workbookBuffer)));
    const data = new slides.OleEmbeddedDataInfo(workbookBytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **เพิ่ม OLE Object Frame ที่เชื่อมโยง**

เวอร์ชันเชื่อมโยงของ [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) รับตัวระบุคลาส OLE และเส้นทางไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุ Excel workbook ตัวอย่างวางเฟรมขนาด 200 × 150 point ห่างจากขอบบนและซ้าย 20 point ของสไลด์แรก workbook ต้องยังคงเข้าถึงได้ที่เส้นทางที่เก็บไว้เพื่อให้ PowerPoint เปิดได้

```javascript
const slides = require("aspose.slides.via.java");
const path = require("path");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const workbookPath = path.resolve("book.xlsx");
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **เข้าถึง OLE Object Frame**

ใช้ [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) เพื่ออ่านไฟล์ที่เก็บใน OLE frame ที่ฝัง ตัวอย่างนี้ตรวจสอบ shape แรกบนสไลด์แรกและพิมพ์ส่วนขยายไฟล์และจำนวนไบต์เมื่อมีข้อมูลฝังอยู่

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

### **เข้าถึงคุณสมบัติของ OLE Object Frame ที่เชื่อมโยง**

สำหรับเฟรมที่เชื่อมโยง, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) จะคืนค่า true และ [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) ระบุไฟล์ต้นทาง ตัวอย่างพิมพ์เส้นทางที่เก็บไว้สำหรับ shape แรกบนสไลด์แรก PPT presentation ยังสามารถเก็บเส้นทางแบบ relative ได้ ซึ่งตัวอย่างนี้อ่านด้วย [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) และพิมพ์เมื่อมีค่า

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

## **เปลี่ยนข้อมูลของ OLE Object**

{{% alert color="info" title="Note" %}}

ตัวอย่างนี้ใช้ [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) เพื่อแก้ไข workbook ที่ฝังไว้ ให้วางไฟล์ JAR ของ Aspose.Cells ในไดเรกทอรีทำงานเป็น `aspose-cells.jar` เพื่อให้ตัวอย่างสามารถเพิ่มเข้าไปใน classpath ก่อนโหลด Aspose.Slides

{{% /alert %}}

ตัวอย่างคาดว่า workbook XLSX ที่ฝังอยู่จะอยู่ใน shape แรกบนสไลด์แรก มันเปิด workbook จากหน่วยความจำ เขียนป้ายและค่าสามค่าไปยังเซลล์ E1:E4 บน worksheet แรก และบันทึก workbook กลับสู่หน่วยความจำในรูปแบบ XLSX [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) จะทดแทนข้อมูลที่เก็บในเฟรมเพื่อให้เซลล์ที่แก้ไขแล้วพร้อมใช้งานเมื่อเปิด workbook ที่ฝัง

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

## **ฝังไฟล์ประเภทอื่นในสไลด์**

คุณสามารถฝังเอกสาร HTML, PDF, และไฟล์ ZIP ได้ ตัวอย่างนี้ใช้ [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) เพื่อวางเอกสาร HTML และไฟล์ ZIP แยกกันในเฟรมบนสไลด์แรก การเรียก [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) พร้อมค่า `true` จะแสดงแต่ละไฟล์เป็นไอคอนที่ผู้อ่านสามารถดับเบิล‑คลิกเพื่อเปิดในแอปพลิเคชันที่สัมพันธ์

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const htmlBuffer = fs.readFileSync("sample.html");
    const htmlBytes = java.newArray("byte", Array.from(new Int8Array(htmlBuffer)));
    const htmlData = new slides.OleEmbeddedDataInfo(htmlBytes, "html");
    const htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    const zipBuffer = fs.readFileSync("sample.zip");
    const zipBytes = java.newArray("byte", Array.from(new Int8Array(zipBuffer)));
    const zipData = new slides.OleEmbeddedDataInfo(zipBytes, "zip");
    const zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **กำหนดประเภทไฟล์สำหรับวัตถุที่ฝัง**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) บรรยายรูปแบบของไบต์ที่ส่งให้ หาก shape แรกบนสไลด์แรกมีไฟล์ ZIP ที่มีส่วนขยายไม่ถูกต้อง ให้ใช้ [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) เพื่อแก้ไขประเภท ตัวอย่างพิมพ์ส่วนขยายปัจจุบันและบันทึกไบต์ของ archive เดียวกันด้วยส่วนขยาย `zip`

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

    console.log("Current embedded file extension:", data.getEmbeddedFileExtension());
    const archiveBytes = java.newArray("byte", Array.from(bytes));
    const archiveData = new slides.OleEmbeddedDataInfo(archiveBytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **กำหนดรูปภาพไอคอนและชื่อเรื่องสำหรับวัตถุที่ฝัง**

เพื่อปรับแต่งไอคอนของวัตถุที่ฝัง ให้กำหนดรูปภาพจากคอลเลกชันภาพของงานนำเสนอผ่าน picture format ที่คืนจาก [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) แล้วตั้งคำบรรยายด้วย [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) ตัวอย่างใช้ภาพ PNG สำหรับ shape แรกบนสไลด์แรกและเรียก [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) พร้อมค่า `true` เพื่อแสดงไอคอนและคำบรรยาย

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const imageBuffer = fs.readFileSync("image.png");
    const imageBytes = java.newArray("byte", Array.from(new Int8Array(imageBuffer)));
    const iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **ป้องกันไม่ให้ OLE Object Frame ถูกปรับขนาดหรือย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชภาพตัวอย่างของวัตถุที่เชื่อมโยง เฟรมอาจเคลื่อนย้ายหรือเปลี่ยนขนาด เรียก [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) พร้อมค่า `false` เพื่อขออัปเดตแบบมือสำหรับลิงก์นั้น ตัวอย่างตั้งค่านี้กับ shape แรกบนสไลด์แรกเมื่อเป็นเฟรม OLE ที่เชื่อมโยง

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **สกัดไฟล์ที่ฝังไว้**

อ่าน [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) เพื่อสกัดไบต์เดิมและ [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) เพื่อกำหนดชื่อไฟล์เอาต์พุต ตัวอย่างสแกน shape ระดับบนของสไลด์แรก ข้ามวัตถุที่เชื่อมโยงและเขียนไฟล์ที่ฝังแต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนี shape แยกไฟล์ที่มีส่วนขยายเดียวกันออกจากกัน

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

## **รายการ OLE Object ที่ฝังและเชื่อมโยง**

เมธอด [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) ระบุประเภท OLE object ที่เชื่อมโยงกับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุไฟล์ Word document ส่วนส่วนขยายไฟล์ที่ฝังเป็นค่าที่แยกออกจากกัน ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความสมบูรณ์ของข้อมูลที่เก็บได้

ตัวอย่างสแกนสไลด์ทุกแผ่นใน `sample.pptx` และทำตาม [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) ไปยังกลุ่มที่ซ้อนกัน สำหรับแต่ละ [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) จะพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ว่างจะทำให้คอลัมน์สุดท้ายว่างเปล่า ตัวอย่างอ่านเฉพาะเมตาดาต้าโดยไม่สกัด, เปิด หรือเปิดใช้งานเนื้อหา OLE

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

**เมื่อฉันส่งออก OLE object ไปเป็น PDF หรือรูปภาพ จะปรากฏอะไร?**

การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่มองเห็นบนสไลด์ เพื่อควบคุมการแสดงผล ให้ตั้งค่าตัวอย่างล่วงหน้าก่อนส่งออก หากต้องการแนบไฟล์ที่ฝังเป็นไฟล์แนบ PDF ให้เรียก [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) พร้อมค่า `true` ตัวเลือกนี้ปิดใช้งานโดยค่าเริ่มต้น ดูรายละเอียดที่ [Preserve Embedded OLE Files as PDF Attachments](/slides/th/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)

**ฉันจะป้องกันไม่ให้เฟรม OLE ใน PowerPoint ถูกเปลี่ยนแปลงโดยไม่ได้ตั้งใจได้อย่างไร?**

ใช้ [shape-level locks](/slides/th/nodejs-java/applying-protection-to-presentation/) เพื่อจำกัดการกระทำ เช่น การย้ายหรือปรับขนาดเฟรม

**ทำไมวัตถุ Excel ที่เชื่อมโยงถึงเคลื่อนย้ายหรือเปลี่ยนขนาดเมื่อเปิดงานนำเสนอ?**

PowerPoint อาจรีเฟรชภาพตัวอย่างโดยใช้ขนาดของช่วง worksheet ที่เชื่อมโยง เพื่อให้ขนาดคงที่ ให้ปรับเฟรมให้พอดีกับช่วงหรือสเกลช่วงให้พอดีกับเฟรมคงที่และให้ภาพตัวอย่างที่ตรงกัน ดูที่ [Working Solution for Worksheet Resizing](/slides/th/nodejs-java/working-solution-for-worksheet-resizing/)

**PPTX presentation สามารถเก็บเส้นทางแบบ relative สำหรับ OLE object ที่เชื่อมโยงได้หรือไม่?**

เส้นทางแบบ relative มีเฉพาะในรูปแบบ PPT เก่า สำหรับ PPTX ให้ใช้เส้นทางเต็มที่ผู้รับสามารถเข้าถึงได้ หรือฝังไฟล์ในงานนำเสนอ.