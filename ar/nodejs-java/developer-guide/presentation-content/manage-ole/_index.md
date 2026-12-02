---
title: إدارة كائنات OLE في العروض التقديمية باستخدام JavaScript
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/nodejs-java/manage-ole/
keywords:
- كائن OLE
- ربط وتضمين الكائنات
- إضافة OLE
- تضمين OLE
- إضافة كائن
- تضمين كائن
- إضافة ملف
- تضمين ملف
- كائن مرتبط
- ملف مرتبط
- تغيير OLE
- أيقونة OLE
- عنوان OLE
- استخراج OLE
- استخراج كائن
- استخراج ملف
- PowerPoint
- عرض تقديمي
- Node.js
- JavaScript
- Aspose.Slides
description: "قم بتضمين الملفات، وربط مصنفات Excel، وتحديث معاينات OLE، واستخراج الملفات المضمّنة من عروض PowerPoint التقديمية باستخدام Aspose.Slides لـ Node.js عبر Java."
---
## **المقدمة**

يسمح الربط والدمج للكائنات (OLE) لشرائح PowerPoint باحتواء كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من مصنف Excel. يقوم الكائن المضمن بتخزين بياناته في العرض التقديمي. يشير الكائن المرتبط إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. يجعل النقر المزدوج على الكائن يفعّله للتحرير عندما يكون التطبيق المرتبط متاحًا. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) يمثل كل من الكائنات المضمنة والمرتبطة كـ [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **إضافة إطارات OLE إلى الشرائح**

لإدراج مصنف Excel يحتوي على مخطط، مرّر بايتات المصنف والامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). يحدد الامتداد نوع الملف بحيث يمكن لـ PowerPoint اختيار التطبيق المرتبط. في هذا المثال، يقوم [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) بوضع المصنف على الشريحة الأولى وتعديل حجم الإطار ليغطي الشريحة.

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

### **إضافة إطارات OLE المرتبطة**

الإصدار المرتبط من [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) يأخذ معرف فئة OLE ومسار الملف المصدر. هنا، يحدد `Excel.Sheet.12` مصنف Excel. يضع المثال إطارًا بمقاس 200 × 150 نقطة على بعد 20 نقطة من الحواف العلوية واليسرى للشريحة الأولى. يجب أن يبقى المصنف متاحًا في المسار المخزن لكي يتمكن PowerPoint من فتحه.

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

## **الوصول إلى إطارات OLE**

استخدم [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) لقراءة الملف المخزن في إطار OLE مضمّن. يفحص هذا المثال الشكل الأول على الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تكون البيانات المضمّنة متاحة.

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

### **الوصول إلى خصائص إطار OLE المرتبط**

بالنسبة لإطار مرتبط، يعيد [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) القيمة true وتحدّد [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) الملف المصدر. يطبع المثال المسار المخزن للشكل الأول على الشريحة الأولى. يمكن لعرض PPT أيضًا تخزين مسار نسبي، والذي يقرؤه المثال باستخدام [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) ويطبعه عندما يكون متاحًا.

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

## **تغيير بيانات كائن OLE**

{{% alert color="info" title="Note" %}}
يستخدم هذا المثال [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) لتحرير المصنف المضمّن. ضع ملف JAR الخاص بـ Aspose.Cells في دليل العمل باسم `aspose-cells.jar` حتى يتمكن المثال من إضافته إلى مسار الفئة قبل تحميل Aspose.Slides.
{{% /alert %}}

يتوقع المثال وجود مصنف XLSX مضمّن في الشكل الأول على الشريحة الأولى. يفتح المصنف من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 في ورقة العمل الأولى، ثم يحفظ المصنف مرة أخرى في الذاكرة بصيغة XLSX. يقوم [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) باستبدال البيانات المخزنة في الإطار بحيث تكون الخلايا المعدلة متاحة عند فتح المصنف المضمن.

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

## **إدراج أنواع ملفات أخرى في الشرائح**

يمكنك أيضًا تضمين مستندات HTML، وملفات PDF، وأرشيفات ZIP. يستخدم هذا المثال [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. عند استدعاء [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) بالقيمة `true` يتم عرض كل ملف كأيقونة يمكن للقارئ النقر المزدوج عليها لفتحها في تطبيق مرتبط.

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

## **تعيين أنواع الملفات للكائنات المضمّنة**

يوصف الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) تنسيق البايتات المقدَّمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بالامتداد `zip`.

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

## **تعيين صور الأيقونة والعناوين للكائنات المضمّنة**

لتخصيص أيقونة كائن مضمّن، اعطِ صورة من مجموعة صور العرض عبر تنسيق الصورة الذي تُعيده [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) وحدد التسمية باستخدام [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويستدعي [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) بالقيمة `true` لعرض الأيقونة والتسمية.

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

## **منع إطار كائن OLE من تغيير حجمه وإعادة وضعه**

عند قيام PowerPoint بتحديث معاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. استدعِ [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) بالقيمة `false` لطلب تحديثات يدوية لذلك الارتباط. يطبق المثال هذا الإعداد على الشكل الأول على الشريحة الأولى عندما يكون إطار OLE مرتبط.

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

## **استخراج الملفات المضمّنة**

اقرأ [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) لاستخراج البايتات الأصلية و [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) لتسمية الناتج. يفحص هذا المثال الأشكال ذات المستوى الأعلى على الشريحة الأولى، يتخطى الكائنات المرتبطة، ويكتب كل ملف مضمّن إلى الدليل الحالي. يميز فهرس الشكل الملفات التي لها نفس الامتداد.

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

## **قائمة الكائنات OLE المضمّنة والمرتبطة**

تُحدِّد طريقة [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) نوع كائن OLE المرتبط بتطبيق ما. على سبيل المثال، يحدد `Word.Document.12` مستند Word. امتداد الملف المضمّن هو قيمة منفصلة. لا يمكن للـ ProgID وحده تأكيد تنسيق أو صلاحية البيانات المخزنة.

يفحص المثال كل شريحة في `sample.pptx` ويتبع [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) إلى المجموعات المتداخلة. لكل [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/)، يطبع رقم الشريحة، و[shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName)، و[isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink)، والـ ProgID الأصلي. يظهر ProgID غير المألوف كما هو مخزن. ProgID الفارغ يترك العمود الأخير فارغًا. يقرأ المثال فقط البيانات الوصفية، دون استخراج أو فتح أو تفعيل محتوى OLE.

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

## **الأسئلة المتكررة**

**ماذا يظهر عند تصدير كائن OLE إلى PDF أو صورة؟**

يعرض التصدير الأيقونة أو صورة المعاينة المرئية على الشريحة. للتحكم في مظهرها، عيّن معاينة مخصصة قبل التصدير. لتضمين الملف المضمّن كمرفق PDF، استدعِ [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) بالقيمة `true`. هذه الخاصية معطّلة بشكل افتراضي. راجع [Preserve Embedded OLE Files as PDF Attachments](/slides/ar/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات العرضية لإطار OLE في PowerPoint؟**

استخدم [shape-level locks](/slides/ar/nodejs-java/applying-protection-to-presentation/) لتقييد الإجراءات مثل نقل الإطار أو تعديل حجمه.

**لماذا يتحرك كائن Excel المرتبط أو يتغير حجمه عند فتح العرض التقديمي؟**

قد يقوم PowerPoint بتحديث المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على ثبات الأبعاد، احرص على ملاءمة الإطار للنطاق أو قُم بملاءمة النطاق لإطار ثابت وقدم معاينة متطابقة. راجع [Working Solution for Worksheet Resizing](/slides/ar/nodejs-java/working-solution-for-worksheet-resizing/).

**هل يمكن لعرض PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**

المسار النسبي متوفر فقط في التنسيق القديم PPT. بالنسبة لـ PPTX، استخدم مسارًا كاملًا يمكن للمستلمين الوصول إليه أو قم بتضمين الملف في العرض التقديمي.