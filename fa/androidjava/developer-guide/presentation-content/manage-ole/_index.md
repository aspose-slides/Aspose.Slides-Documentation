---
title: "مدیریت اشیای OLE در ارائه‌ها در اندروید"
linktitle: "مدیریت OLE"
type: docs
weight: 40
url: /fa/androidjava/manage-ole/
keywords:
- "شی OLE"
- "پیوند و تعبیه شی"
- "افزودن OLE"
- "تعبیه OLE"
- "افزودن شی"
- "تعبیه شی"
- "افزودن فایل"
- "تعبیه فایل"
- "شی پیوندی"
- "فایل پیوندی"
- "تغییر OLE"
- "آیکون OLE"
- "عنوان OLE"
- "استخراج OLE"
- "استخراج شی"
- "استخراج فایل"
- "PowerPoint"
- "ارائه"
- "اندروید"
- "جاوا"
- "Aspose.Slides"
description: "فایل‌ها را تعبیه کنید، کتاب‌کارهای Excel را پیوند دهید، پیش‌نمایش‌های OLE را به‌روز کنید و فایل‌های تعبیه‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای اندروید از طریق جاوا استخراج کنید."
---
## **مقدمه**

پیونددهی و تعبیه شی (OLE) به یک اسلاید PowerPoint اجازه می‌دهد تا شیئی ایجاد شده در برنامه‌ای دیگر، مانند نمودار از یک کتاب‌کار Excel، را شامل شود. یک شی تعبیه‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شی پیوندی به یک فایل خارجی ارجاع می‌دهد.

PowerPoint می‌تواند شی را به‌صورت یک آیکون نمایش دهد یا پیش‌نمایشی از محتویات آن نشان دهد. دوبار کلیک کردن روی شی هنگام در دسترس بودن برنامه مرتبط، آن را برای ویرایش فعال می‌کند. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) اشیاء تعبیه‌شده و پیوندی را به‌عنوان یک [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/) نشان می‌دهد.

## **افزودن فریم‌های شی OLE به اسلایدها**

برای تعبیه یک کتاب‌کار Excel همراه با یک نمودار، بایت‌های کتاب‌کار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) پاس بدهید. پسوند نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامه مرتبط را انتخاب کند. در این مثال، [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) کتاب‌کار را بر روی اولین اسلاید قرار می‌دهد و اندازه فریم را طوری تنظیم می‌کند که کل اسلاید را پوشش دهد.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;
import com.aspose.slides.android.SizeF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    SizeF slideSize = presentation.getSlideSize().getSize();

    File bookFile = new File("book.xlsx");
    byte[] bytes = new byte[(int) bookFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(bookFile))) {
        input.readFully(bytes);
    }
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **افزودن فریم‌های شی OLE پیوندی**

بارگذاری پیوندی [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) یک شناسه کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کتاب‌کار Excel را شناسایی می‌کند. مثال یک فریم 200 × 150 نقطه‌ای را 20 نقطه از لبه‌های بالا و چپ اولین اسلاید قرار می‌دهد. کتاب‌کار باید در مسیری که ذخیره شده است در دسترس باقی بماند تا PowerPoint بتواند آن را باز کند.

```java
import com.aspose.slides.*;
import java.io.File;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = new File("book.xlsx").getCanonicalPath();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **دسترسی به فریم‌های شی OLE**

از [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) برای خواندن فایلی که در یک فریم OLE تعبیه‌شده ذخیره شده استفاده کنید. این مثال اولین شکل روی اولین اسلاید را بررسی کرده و پسوند فایل و تعداد بایت‌ها را هنگام موجود بودن داده‌های تعبیه‌شده چاپ می‌کند.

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

### **دسترسی به خواص فریم شی OLE پیوندی**

برای یک فریم پیوندی، [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) مقدار true برمی‌گرداند و [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) مسیر منبع را شناسایی می‌کند. مثال مسیر ذخیره‌شده اولین شکل روی اولین اسلاید را چاپ می‌کند. یک ارائه PPT می‌تواند مسیر نسبی را نیز ذخیره کند که مثال با استفاده از [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) می‌خواند و در صورت موجود بودن چاپ می‌کند.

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

## **تغییر داده‌های شی OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) برای ویرایش کتاب‌کار تعبیه‌شده استفاده می‌کند.
{{% /alert %}}

مثال انتظار دارد یک کتاب‌کار XLSX تعبیه‌شده در اولین شکل روی اولین اسلاید وجود داشته باشد. کتاب‌کار را از حافظه باز می‌کند، یک برچسب و سه مقدار را در خانه‌های E1:E4 برگه اول می‌نویسد و کتاب‌کار را به‌صورت دوباره در حافظه با فرمت XLSX ذخیره می‌کند. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) داده‌های ذخیره‌شده در فریم را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز کردن کتاب‌کار تعبیه‌شده در دسترس باشند.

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

## **تعبیه انواع دیگر فایل‌ها در اسلایدها**

می‌توانید اسناد HTML، PDFها و بایگانی‌های ZIP را نیز تعبیه کنید. این مثال از [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) برای قرار دادن یک سند HTML و یک بایگانی ZIP در فریم‌های جداگانه بر روی اولین اسلاید استفاده می‌کند. فراخوانی [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) با مقدار `true` هر فایل را به‌صورت یک آیکون نمایش می‌دهد که خواننده می‌تواند با دوبار کلیک آن را در برنامه مرتبط باز کند.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    File htmlFile = new File("sample.html");
    byte[] htmlBytes = new byte[(int) htmlFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(htmlFile))) {
        input.readFully(htmlBytes);
    }
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    File zipFile = new File("sample.zip");
    byte[] zipBytes = new byte[(int) zipFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(zipFile))) {
        input.readFully(zipBytes);
    }
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **تنظیم انواع فایل برای اشیاء تعبیه‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل روی اولین اسلاید قبلاً یک بایگانی ZIP با پسوند نادرست داشته باشد، از [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) برای اصلاح نوع آن استفاده کنید. مثال پسوند فعلی را چاپ می‌کند و همان بایت‌های بایگانی را با پسوند `zip` ذخیره می‌نماید.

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

## **تنظیم تصاویر آیکون و عناوین برای اشیاء تعبیه‌شده**

برای سفارشی‌سازی آیکون یک شی تعبیه‌شده، تصویری از مجموعه تصاویر ارائه از طریق قالب تصویر بازگردانده‌شده توسط [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) اختصاص دهید و عنوان را با [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) تنظیم کنید. مثال از یک تصویر PNG برای اولین شکل روی اولین اسلاید استفاده می‌کند و با فراخوانی [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) با مقدار `true` آیکون و عنوان را نمایش می‌دهد.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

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

    File imageFile = new File("image.png");
    byte[] imageBytes = new byte[(int) imageFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(imageFile))) {
        input.readFully(imageBytes);
    }
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **جلوگیری از تغییر اندازه و جابجایی فریم شی OLE**

زمانی که PowerPoint پیش‌نمایش یک شی پیوندی را به‌روز می‌کند، فریم ممکن است جابه‌جا یا اندازه‌اش تغییر کند. با فراخوانی [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) مقدار `false` را تنظیم کنید تا به‌روزرسانی‌های دستی برای همان لینک درخواست شود. مثال این تنظیم را بر روی اولین شکل روی اولین اسلاید که یک فریم OLE پیوندی است اعمال می‌کند.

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

## **استخراج فایل‌های تعبیه‌شده**

با خواندن [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) می‌توانید بایت‌های اصلی را استخراج کنید و با استفاده از [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) برای خروجی نام‌گذاری کنید. این مثال شکل‌های سطح بالای اولین اسلاید را اسکن می‌کند، اشیاء پیوندی را نادیده می‌گیرد و هر فایل تعبیه‌شده را در پوشه جاری می‌نویسد. اندیس شکل برای تفکیک فایل‌هایی با همان پسوند کاربرد دارد.

```java
import com.aspose.slides.*;
import java.io.FileOutputStream;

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
        try (FileOutputStream output = new FileOutputStream(fileName)) {
            output.write(bytes);
        }
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **فهرست اشیاء OLE تعبیه‌شده و پیوندی**

متد [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) نوع شی OLE مرتبط با یک برنامه را شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را شناسایی می‌کند. پسوند فایل تعبیه‌شده یک مقدار جداگانه است. تنها ProgID نمی‌تواند فرمت یا اعتبار داده‌های ذخیره‌شده را تأیید کند.

مثال هر اسلاید در `sample.pptx` را اسکن کرده و از طریق [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) به گروه‌های تو در تو می‌پردازد. برای هر [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/) شماره اسلاید، [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--)، [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) و ProgID اصلی را چاپ می‌کند. یک ProgID ناشناخته همان‌طوری که ذخیره شده نمایش داده می‌شود. ProgID خالی باعث می‌شود ستون آخر خالی بماند. مثال فقط متادیتا را می‌خواند و هیچ‌گونه استخراج، باز کردن یا فعال‌سازی محتوای OLE انجام نمی‌دهد.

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

## **پرسش‌های متداول**

**چه چیزی هنگام خروجی گرفتن یک شی OLE به PDF یا تصویر ظاهر می‌شود؟**

خروجی، آیکون یا تصویر پیش‌نمایشی که بر روی اسلاید قابل مشاهده است را نشان می‌دهد. برای کنترل ظاهر آن، پیش‌نمایش سفارشی را قبل از خروجی‌گیری تنظیم کنید. برای افزودن فایل تعبیه‌شده به‌عنوان یک پیوست PDF، [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) را با `true` فراخوانی کنید. این گزینه به‌طور پیش‌فرض غیرفعال است. مراجعه کنید به [Preserve Embedded OLE Files as PDF Attachments](/slides/fa/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**چگونه می‌توانم از تغییرات تصادفی فریم OLE در PowerPoint جلوگیری کنم؟**

[shape-level locks](/slides/fa/androidjava/applying-protection-to-presentation/) را اعمال کنید تا اقدامات مانند جابه‌جایی یا تغییر اندازه فریم محدود شود.

**چرا یک شی Excel پیوندی هنگام باز کردن ارائه جابه‌جا یا اندازه‌اش تغییر می‌کند؟**

PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد محدوده کاربرگ پیوندی به‌روز کند. برای ثابت نگه داشتن ابعاد، فریم را به محدوده متناسب کنید یا محدوده را به فریم ثابت مقیاس‌بندی کنید و پیش‌نمایش متقابلی ارائه دهید. مراجعه کنید به [Working Solution for Worksheet Resizing](/slides/fa/androidjava/working-solution-for-worksheet-resizing/).

**آیا یک ارائه PPTX می‌تواند مسیر نسبی برای یک شی OLE پیوندی ذخیره کند؟**

مسیر نسبی تنها در فرمت قدیمی PPT در دسترس است. برای PPTX، از مسیر کامل استفاده کنید که دریافت‌کنندگان بتوانند به آن دسترسی داشته باشند یا فایل را در ارائه تعبیه کنید.