---
title: مدیریت اشیاء OLE در ارائه‌ها با استفاده از JavaScript
linktitle: مدیریت OLE
type: docs
weight: 40
url: /fa/nodejs-java/manage-ole/
keywords:
- شیء OLE
- پیوند و جاسازی شیء
- افزودن OLE
- جاسازی OLE
- افزودن شیء
- جاسازی شیء
- افزودن فایل
- جاسازی فایل
- شیء پیوندی
- فایل پیوندی
- تغییر OLE
- نماد OLE
- عنوان OLE
- استخراج OLE
- استخراج شیء
- استخراج فایل
- PowerPoint
- ارائه
- Node.js
- JavaScript
- Aspose.Slides
description: "فایل‌ها را جاسازی کنید، کتاب‌های کار Excel را پیوند دهید، پیش‌نمایش‌های OLE را به‌روز کنید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای Node.js از طریق Java استخراج کنید."
---
## **مقدمه**

Object Linking and Embedding (OLE) به اسلاید PowerPoint اجازه می‌دهد تا شیئی که در برنامه‌ای دیگر ایجاد شده است، مانند نموداری از یک کتاب کار Excel، را شامل شود. یک شیء جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شیء پیوندی به یک فایل خارجی اشاره می‌کند.

PowerPoint می‌تواند شیء را به صورت یک نماد نمایش دهد یا پیش‌نمایشی از محتویات آن نشان دهد. با دوبار کلیک کردن روی شیء، هنگامی که برنامه مرتبط در دسترس باشد، برای ویرایش فعال می‌شود. [Aspose.Slides برای Node.js از طریق Java](https://products.aspose.com/slides/nodejs-java/) هر دو شیء جاسازی‌شده و پیوندی را به عنوان یک [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) نشان می‌دهد.

## **افزودن فریم‌های شیء OLE به اسلایدها**

برای جاسازی یک کتاب کار Excel همراه با نمودار، بایت‌های کتاب کار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) پاس دهید. پسوند نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامه مرتبط را انتخاب کند. در این مثال، [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) کتاب کار را بر روی اسلاید اول قرار می‌دهد و اندازه فریم را طوری تنظیم می‌کند که اسلاید را پوشش دهد.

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

### **افزودن فریم‌های شیء OLE پیوندی**

بارگذاری پیوندی [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) یک شناسه کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کتاب کار Excel را شناسایی می‌کند. این مثال فریمی به اندازه 200 × 150 پوینت را 20 پوینت از لبه‌های بالا و چپ اسلاید اول قرار می‌دهد. کتاب کار باید به مسیر ذخیره‌شده قابل دسترسی باشد تا PowerPoint بتواند آن را باز کند.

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

## **دسترسی به فریم‌های شیء OLE**

از [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) برای خواندن فایل ذخیره‌شده در یک فریم OLE جاسازی‌شده استفاده کنید. این مثال اولین شکل را در اسلاید اول بررسی می‌کند و زمانی که داده‌های جاسازی‌شده موجود باشد، پسوند فایل و شمارش بایت‌ها را چاپ می‌کند.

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

### **دسترسی به ویژگی‌های فریم شیء OLE پیوندی**

برای یک فریم پیوندی، [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) مقدار true برمی‌گرداند و [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) مسیر منبع را شناسایی می‌کند. مثال مسیر ذخیره‌شده را برای اولین شکل در اسلاید اول چاپ می‌کند. یک ارائه PPT همچنین می‌تواند مسیر نسبی را ذخیره کند، که مثال با استفاده از [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) آن را می‌خواند و در صورت وجود چاپ می‌کند.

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

## **تغییر داده‌های شیء OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells برای Java](https://docs.aspose.com/cells/java/) برای ویرایش کتاب کار جاسازی‌شده استفاده می‌کند. فایل JAR Aspose.Cells را به عنوان `aspose-cells.jar` در پوشه کاری قرار دهید تا مثال بتواند قبل از بارگذاری Aspose.Slides آن را به مسیر جستجوی کلاس اضافه کند.
{{% /alert %}}

مثال انتظار دارد یک کتاب کار XLSX جاسازی‌شده در اولین شکل اسلاید اول وجود داشته باشد. کتاب کار را از حافظه باز می‌کند، یک برچسب و سه مقدار را در سلول‌های E1:E4 شیت اول می‌نویسد و کتاب کار را دوباره به حافظه با فرمت XLSX ذخیره می‌کند. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) داده‌های ذخیره‌شده در فریم را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز شدن کتاب کار جاسازی‌شده در دسترس باشند.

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

## **جاسازی انواع فایل دیگر در اسلایدها**

می‌توانید اسناد HTML، PDF و آرشیوه‌های ZIP را نیز جاسازی کنید. این مثال از [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) برای قرار دادن یک سند HTML و یک آرشیو ZIP در فریم‌های جداگانه در اسلاید اول استفاده می‌کند. با فراخوانی [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) با مقدار `true` هر فایل به صورت یک نماد نمایش داده می‌شود که خواننده می‌تواند با دوبار کلیک آن را در برنامه مرتبط باز کند.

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

## **تنظیم انواع فایل برای اشیاء جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل در اسلاید اول قبلاً یک آرشیو ZIP با پسوند نادرست داشته باشد، از [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) برای اصلاح نوع آن استفاده کنید. مثال پسوند کنونی را چاپ می‌کند و همان بایت‌های آرشیو را با پسوند `zip` ذخیره می‌نماید.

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

## **تنظیم تصاویر نماد و عناوین برای اشیاء جاسازی‌شده**

برای سفارشی‌سازی نماد یک شیء جاسازی‌شده، یک تصویر از مجموعه تصاویر ارائه از طریق قالب تصویر برگردانده‌شده توسط [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) اختصاص دهید و عنوان را با [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) تنظیم کنید. این مثال از یک تصویر PNG برای اولین شکل در اسلاید اول استفاده می‌کند و با فراخوانی [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) با مقدار `true` نماد و عنوان را نمایش می‌دهد.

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

## **جلوگیری از تغییر اندازه و جابجایی فریم شیء OLE**

هنگامی که PowerPoint پیش‌نمایش یک شیء پیوندی را تازه‌سازی می‌کند، فریم ممکن است جابجا یا اندازه‌اش تغییر کند. با فراخوانی [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) با مقدار `false` می‌توانید به‌روزرسانی‌های دستی را برای آن لینک درخواست کنید. مثال این تنظیم را بر روی اولین شکل در اسلاید اول اعمال می‌کند وقتی که این شکل یک فریم OLE پیوندی باشد.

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

## **استخراج فایل‌های جاسازی‌شده**

از [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) برای استخراج بایت‌های اصلی و از [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) برای نام‌گذاری خروجی استفاده کنید. این مثال اشکال سطح بالایی در اسلاید اول را اسکن می‌کند، اشیاء پیوندی را نادیده می‌گیرد و هر فایل جاسازی‌شده را در پوشه فعلی می‌نویسد. اندیس شکل فایل‌های دارای همان پسوند را متمایز می‌کند.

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

## **فهرست اشیاء OLE جاسازی‌شده و پیوندی**

متد [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) نوع شیء OLE مرتبط با یک برنامه را شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را شناسایی می‌کند. پسوند فایل جاسازی‌شده مقدار جداگانه‌ای است. تنها ProgID نمی‌تواند فرمت یا اعتبار داده‌های ذخیره‌شده را تأیید کند.

مثال تمام اسلایدهای موجود در `sample.pptx` را اسکن می‌کند و با استفاده از [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) به گروه‌های تو در تو می‌پردازد. برای هر [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) شماره اسلاید، [نام شکل](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName)، [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) و ProgID اصلی را چاپ می‌کند. یک ProgID ناآشنا به همان صورت ذخیره‌شده نمایش داده می‌شود. اگر ProgID خالی باشد، ستون آخر خالی می‌ماند. مثال تنها متادیتا را می‌خواند و هیچ فایلی را استخراج، باز یا فعال نمی‌کند.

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

## **سوالات متداول**

**چه چیزی هنگام خروجی‌گیری یک شیء OLE به PDF یا تصویر ظاهر می‌شود؟**

خروجی نماد یا تصویر پیش‌نمایشی که در اسلاید قابل مشاهده است را نشان می‌دهد. برای کنترل ظاهر آن، پیش‌نمایش سفارشی را پیش از خروجی‌گیری تنظیم کنید. برای شامل کردن فایل جاسازی‌شده به عنوان یک پیوست PDF، [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) را با مقدار `true` فراخوانی کنید. این گزینه به‌طور پیش‌فرض غیرفعال است. نگاه کنید به [حفظ فایل‌های OLE جاسازی‌شده به‌عنوان پیوست‌های PDF](/slides/fa/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**چگونه می‌توانم از تغییرات ناخواسته فریم OLE در PowerPoint جلوگیری کنم؟**

[قفل‌های سطح شکل](/slides/fa/nodejs-java/applying-protection-to-presentation/) را اعمال کنید تا اقداماتی مانند جابجایی یا تغییر اندازه فریم محدود شوند.

**چرا یک شیء Excel پیوندی هنگام باز کردن ارائه جابه‌جا یا اندازه‌اش تغییر می‌کند؟**

PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد بازه کاربرگ پیوندی تازه‌سازی کند. برای حفظ ابعاد ثابت، فریم را به بازه متناسب کنید یا بازه را به فریم ثابت مقیاس‌بندی کنید و پیش‌نمایش متناسبی فراهم کنید. نگاه کنید به [راه‌حل کارآمد برای تغییر اندازه کاربرگ](/slides/fa/nodejs-java/working-solution-for-worksheet-resizing/).

**آیا یک ارائه PPTX می‌تواند مسیر نسبی برای یک شیء OLE پیوندی ذخیره کند؟**

مسیر نسبی فقط در قالب قدیمی PPT در دسترس است. برای PPTX از مسیر کامل استفاده کنید که دریافت‌کنندگان بتوانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.