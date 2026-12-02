---
title: مدیریت اشیاء OLE در ارائه‌ها با جاوا
linktitle: مدیریت OLE
type: docs
weight: 40
url: /fa/java/manage-ole/
keywords:
- شیء OLE
- پیوند و جاسازی شیء
- اضافه کردن OLE
- جاسازی OLE
- اضافه کردن شیء
- جاسازی شیء
- اضافه کردن فایل
- جاسازی فایل
- شیء لینک‌شده
- فایل لینک‌شده
- تغییر OLE
- نماد OLE
- عنوان OLE
- استخراج OLE
- استخراج شیء
- استخراج فایل
- PowerPoint
- ارائه
- Java
- Aspose.Slides
description: "فایل‌ها را جاسازی کنید، کتابکارهای اکسل را لینک کنید، پیش‌نمایش‌های OLE را به‌روز نمایید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای جاوا استخراج کنید."
---
## **مقدمه**

Object Linking and Embedding (OLE) به اسلاید پاورپوینت اجازه می‌دهد یک شیء ایجاد شده در برنامه‌ای دیگر، مانند یک نمودار از یک کتابکار اکسل، را در خود داشته باشد. یک شیء جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شیء لینک‌شده به یک فایل خارجی اشاره می‌کند.

PowerPoint می‌تواند شیء را به‌صورت نماد نمایش دهد یا پیش‌نمایش محتویات آن را نشان دهد. دو بار کلیک کردن روی شیء آن را برای ویرایش فعال می‌کند وقتی برنامهٔ مرتبط در دسترس باشد. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) هر دو شیء جاسازی‌شده و لینک‌شده را به‌صورت یک [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/) نمایش می‌دهد.

## **افزودن فریم‌های شیء OLE به اسلایدها**

برای جاسازی یک کتابکار اکسل همراه با نمودار، بایت‌های کتابکار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) منتقل کنید. پسوند، نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامهٔ مرتبط را انتخاب کند. در این مثال، [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) کتابکار را بر روی اولین اسلاید قرار می‌دهد و سایز فریم را طوری تنظیم می‌کند که اسلاید را پوشش دهد.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **افزودن فریم‌های شیء OLE لینک‌شده**

بارگذاری (overload) لینک‌شدهٔ [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) یک شناسهٔ کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کتابکار اکسل را شناسایی می‌کند. این مثال فریم 200×150 پوینتی را 20 پوینت از لبهٔ بالایی و چپ اولین اسلاید قرار می‌دهد. کتابکار باید در مسیر ذخیره‌شده در دسترس بماند تا PowerPoint بتواند آن را باز کند.

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **دسترسی به فریم‌های شیء OLE**

از [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) برای خواندن فایل ذخیره‌شده در یک فریم OLE جاسازی‌شده استفاده کنید. این مثال اولین شکل روی اولین اسلاید را بررسی می‌کند و پسوند فایل و تعداد بایت‌ها را زمانی که دادهٔ جاسازی‌شده موجود باشد چاپ می‌کند.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.printf("Embedded file extension: %s, size: %d bytes.%n", data.getEmbeddedFileExtension(), bytes.length);
} finally {
    presentation.dispose();
}
```

### **دسترسی به ویژگی‌های فریم شیء OLE لینک‌شده**

برای یک فریم لینک‌شده، [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) مقدار true برمی‌گرداند و [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) فایل منبع را شناسایی می‌کند. این مثال مسیر ذخیره‌شده را برای اولین شکل روی اولین اسلاید چاپ می‌کند. یک ارائهٔ PPT می‌تواند مسیر نسبی نیز ذخیره کند؛ که این مثال با استفاده از [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) آن را می‌خواند و زمانی که موجود باشد چاپ می‌کند.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.ppt");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    System.out.println("Linked file: " + frame.getLinkPathLong());
    String relativePath = frame.getLinkPathRelative();
    if (relativePath != null && !relativePath.isEmpty()) {
        System.out.println("Relative path: " + relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **تغییر داده‌های شیء OLE**

{{% alert color="info" title="Note" %}}این مثال از [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) برای ویرایش کتابکار جاسازی‌شده استفاده می‌کند.{{% /alert %}}

این مثال انتظار دارد یک کتابکار XLSX جاسازی‌شده در اولین شکل روی اولین اسلاید باشد. کتابکار را از حافظه باز می‌کند، یک برچسب و سه مقدار را در سلول‌های E1:E4 برگهٔ اول می‌نویسد و کتابکار را دوباره در حافظه به فرمت XLSX ذخیره می‌کند. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) داده‌های ذخیره‌شده در فریم را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز شدن کتابکار جاسازی‌شده در دسترس باشند.

```java
import com.aspose.slides.*;
import com.aspose.cells.Cells;
import com.aspose.cells.Workbook;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import com.aspose.cells.FileFormatType;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    String extension = data.getEmbeddedFileExtension();
    if (!"xlsx".equalsIgnoreCase(extension) && !".xlsx".equalsIgnoreCase(extension)) {
        System.out.println("The embedded file is not an XLSX workbook.");
        return;
    }

    ByteArrayInputStream input = new ByteArrayInputStream(bytes);
    Workbook workbook = new Workbook(input);
    try {
        Cells cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        ByteArrayOutputStream output = new ByteArrayOutputStream();
        workbook.save(output, FileFormatType.XLSX);
        byte[] updatedBytes = output.toByteArray();
        OleEmbeddedDataInfo updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **جاسازی انواع فایل دیگر در اسلایدها**

همچنین می‌توانید اسناد HTML، PDFها و بایگانی‌های ZIP را جاسازی کنید. این مثال از [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) برای قرار دادن یک سند HTML و یک بایگانی ZIP در فریم‌های جداگانه بر روی اولین اسلاید استفاده می‌کند. فراخوانی [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) با مقدار `true` هر فایل را به‌صورت نماد نمایش می‌دهد که خواننده می‌تواند با دوبار کلیک آن را در برنامهٔ مرتبط باز کند.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **تنظیم انواع فایل برای اشیاء جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل روی اولین اسلاید پیشاپیش حاوی بایگانی ZIP با پسوند نادرست باشد، از [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) برای اصلاح نوع آن استفاده کنید. این مثال پسوند فعلی را چاپ می‌کند و همان بایت‌های بایگانی را با پسوند `zip` ذخیره می‌کند.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.println("Current embedded file extension: " + data.getEmbeddedFileExtension());
    OleEmbeddedDataInfo archiveData = new OleEmbeddedDataInfo(bytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **تنظیم تصاویر نماد و عناوین برای اشیاء جاسازی‌شده**

برای سفارشی‌سازی نماد یک شیء جاسازی‌شده، تصویری را از مجموعهٔ تصاویر ارائه از طریق قالب تصویر بازگردانده‌شده توسط [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) اختصاص دهید و عنوان را با [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) تنظیم کنید. این مثال از یک تصویر PNG برای اولین شکل روی اولین اسلاید استفاده می‌کند و با فراخوانی [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) با مقدار `true` نماد و عنوان را نمایش می‌دهد.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **جلوگیری از تغییر اندازه و جابجایی فریم شیء OLE**

زمانی که PowerPoint پیش‌نمایش یک شیء لینک‌شده را به‌روز می‌کند، فریم ممکن است جابجا شود یا اندازه‌اش تغییر کند. با صدا زدن [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) با مقدار `false` می‌توانید به‌روزرسانی دستی برای آن لینک درخواست کنید. این مثال این تنظیم را برای اولین شکل روی اولین اسلاید زمانی که یک فریم OLE لینک‌شده باشد اعمال می‌کند.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **استخراج فایل‌های جاسازی‌شده**

[getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) را بخوانید تا بایت‌های اصلی استخراج شوند و از [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) برای نام‌گذاری خروجی استفاده کنید. این مثال اشکال سطح‑بالا روی اولین اسلاید را اسکن می‌کند، اشیاء لینک‌شده را نادیده می‌گیرد و هر فایل جاسازی‌شده را در دایرکتوری کنونی می‌نویسد. شاخص شکل فایل‌هایی با همان پسوند را متمایز می‌کند.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    int extracted = 0;
    for (int index = 0; index < shapes.size(); index++) {
        IShape shape = shapes.get_Item(index);
        if (!(shape instanceof IOleObjectFrame)) {
            continue;
        }
        IOleObjectFrame frame = (IOleObjectFrame) shape;
        if (frame.isObjectLink()) {
            continue;
        }

        IOleEmbeddedDataInfo data = frame.getEmbeddedData();
        byte[] bytes = data == null ? null : data.getEmbeddedFileData();
        if (bytes == null || bytes.length == 0) {
            System.out.printf("Shape %d contains no embedded file data.%n", index);
            continue;
        }

        String extension = data.getEmbeddedFileExtension();
        String suffix = extension == null ? "" : extension.replaceFirst("^\\.+", "");
        String fileName = "OLE_object_" + index + (suffix.isEmpty() ? "" : "." + suffix);
        Files.write(Paths.get(fileName), bytes);
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **فهرست اشیاء OLE جاسازی‌شده و لینک‌شده**

متد [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) نوع شیء OLE مرتبط با یک برنامه را شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را شناسایی می‌کند. پسوند فایل جاسازی‌شده مقدار جداگانه‌ای است. تنها ProgID نمی‌تواند قالب یا صحت داده‌های ذخیره‌شده را تأیید کند.

این مثال تمام اسلایدهای موجود در `sample.pptx` را اسکن می‌کند و به‌وسیلهٔ [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) به گروه‌های تو در تو می‌پردازد. برای هر [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/)، شماره اسلاید، [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--)، [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) و ProgID اصلی را چاپ می‌کند. ProgID ناشناخته همان‌گونه که ذخیره شده ظاهر می‌شود. ProgID خالی ستون آخر را خالی می‌گذارد. این مثال تنها متاداده‌ها را می‌خواند، بدون استخراج، بازکردن یا فعال‌سازی محتوای OLE.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    class ObjectReporter {
        void reportObjects(IShapeCollection shapes, int slideNumber) {
            for (IShape shape : shapes) {
                if (shape instanceof IOleObjectFrame) {
                    IOleObjectFrame frame = (IOleObjectFrame) shape;
                    String progId = frame.getObjectProgId();
                    System.out.printf("%d | %s | %b | %s%n", slideNumber, shape.getName(), frame.isObjectLink(), progId == null ? "" : progId);
                } else if (shape instanceof IGroupShape) {
                    IGroupShape group = (IGroupShape) shape;
                    reportObjects(group.getShapes(), slideNumber);
                }
            }
        }
    }

    System.out.println("Slide | Shape | IsObjectLink | ObjectProgId");
    ObjectReporter reporter = new ObjectReporter();
    for (ISlide slide : presentation.getSlides()) {
        reporter.reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **سوالات متداول**

**چه چیزی هنگام خروجی‌گیری یک شیء OLE به PDF یا تصویر ظاهر می‌شود؟**

خروجی نماد یا تصویر پیش‌نمایشی که در اسلاید قابل مشاهده است را نشان می‌دهد. برای کنترل ظاهر آن، پیش‌نمایش سفارشی را قبل از خروجی‌گیری تنظیم کنید. برای گنجاندن فایل جاسازی‌شده به‌عنوان پیوست PDF، [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) را با مقدار `true` صدا بزنید. این گزینه به‌صورت پیش‌فرض غیرفعال است. به [Preserve Embedded OLE Files as PDF Attachments](/slides/fa/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) مراجعه کنید.

**چگونه می‌توانم از تغییرات تصادفی فریم OLE در PowerPoint جلوگیری کنم؟**

برای محدود کردن اقداماتی مانند جابجایی یا تغییر اندازه فریم، [shape-level locks](/slides/fa/java/applying-protection-to-presentation/) را اعمال کنید.

**چرا یک شیء Excel لینک‌شده هنگام باز کردن ارائه حرکت می‌کند یا اندازه‌اش تغییر می‌یابد؟**

PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد بازهٔ کاربرگ لینک‌شده به‌روز کند. برای ثابت نگه داشتن ابعاد، فریم را با بازه تطبیق دهید یا بازه را به فریم ثابت مقیاس‌بندی کنید و پیش‌نمایش مطابق ارائه دهید. به [Working Solution for Worksheet Resizing](/slides/fa/java/working-solution-for-worksheet-resizing/) مراجعه کنید.

**آیا یک ارائهٔ PPTX می‌تواند مسیر نسبی برای یک شیء OLE لینک‌شده ذخیره کند؟**

مسیر نسبی فقط در فرمت PPT قدیمی موجود است. برای PPTX، از مسیر کامل استفاده کنید که دریافت‌کنندگان بتوانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.