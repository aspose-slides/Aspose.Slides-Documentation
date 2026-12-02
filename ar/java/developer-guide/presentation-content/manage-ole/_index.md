---
title: إدارة كائنات OLE في العروض التقديمية باستخدام Java
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/java/manage-ole/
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
- Java
- Aspose.Slides
description: "تضمين الملفات، ربط دفاتر عمل Excel، تحديث معاينات OLE، واستخراج الملفات المدمجة من عروض PowerPoint التقديمية باستخدام Aspose.Slides للـ Java."
---
## **المقدمة**

ربط وتضمين الكائنات (OLE) يسمح لشريحة PowerPoint أن تحتوي على كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من مصنف Excel. الكائن المضمن يخزن بياناته في العرض التقديمي. الكائن المرتبط يشير إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. النقر المزدوج على الكائن ينشط تحريره عندما يكون التطبيق المرتبط متاحًا. [Aspose.Slides ل Java](https://products.aspose.com/slides/java/) يمثل كلًا من الكائنات المضمنة والمرتبطة كـ [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **إضافة إطارات كائن OLE إلى الشرائح**

لدمج مصنف Excel مع مخطط، مرّر بايتات المصنف وامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). يحدد الامتداد نوع الملف حتى يتمكن PowerPoint من اختيار التطبيق المرتبط. في هذا المثال، [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) يضع المصنف على الشريحة الأولى ويضبط حجم الإطار ليغطي الشريحة.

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

### **إضافة إطارات OLE المرتبطة**

الإصدار المرتبط من [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) يأخذ معرف فئة OLE ومسار الملف المصدر. هنا، `Excel.Sheet.12` يحدد مصنف Excel. يضع المثال إطارًا بحجم 200 × 150 نقطة على مسافة 20 نقطة من الحواف العلوية واليسرى للشريحة الأولى. يجب أن يظل المصنف قابلًا للوصول عبر المسار المخزن حتى يتمكن PowerPoint من فتحه.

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

## **الوصول إلى إطارات كائن OLE**

استخدم [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) لقراءة الملف المخزن في إطار OLE مدمج. يفحص هذا المثال الشكل الأول على الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تتوافر البيانات المدمجة.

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

### **الوصول إلى خصائص إطار OLE المرتبط**

بالنسبة لإطار مرتبط، تُعيد [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) القيمة صواب و[getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) يحدد ملف المصدر. يطبع المثال المسار المخزن للشكل الأول على الشريحة الأولى. يمكن لعرض PPT أيضًا تخزين مسار نسبي، والذي يقرأه المثال عبر [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) ويطبعه عندما يكون متاحًا.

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

## **تغيير بيانات كائن OLE**

{{% alert color="info" title="Note" %}}
يستخدم هذا المثال [Aspose.Cells ل Java](https://docs.aspose.com/cells/java/) لتحرير المصنف المدمج.
{{% /alert %}}

يتوقع المثال وجود مصنف XLSX مدمج في الشكل الأول على الشريحة الأولى. يفتح المصنف من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 على ورقة العمل الأولى، ثم يحفظ المصنف مرة أخرى في الذاكرة بصيغة XLSX. تقوم [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) باستبدال البيانات المخزنة في الإطار بحيث تكون الخلايا المعدلة متاحة عند فتح المصنف المدمج.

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

## **تضمين أنواع ملفات أخرى في الشرائح**

يمكنك أيضًا تضمين مستندات HTML، ملفات PDF، وأرشيفات ZIP. يستخدم هذا المثال [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. استدعاء [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) مع `true` يعرض كل ملف كأيقونة يمكن للقارئ النقر المزدوج عليها لفتحها في التطبيق المرتبط.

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

## **تحديد أنواع الملفات للكائنات المدمجة**

يوضح الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) تنسيق البايتات المقدمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بامتداد `zip`.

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

## **تعيين صور الأيقونة والعناوين للكائنات المدمجة**

لتخصيص أيقونة كائن مدمج، عيّن صورة من مجموعة صور العرض عبر تنسيق الصورة الذي تُعيده [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) وضع التسمية باستخدام [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويستدعي [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) مع `true` لعرض الأيقونة والتسمية.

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

## **منع إطار OLE من إعادة الحجم وإعادة التموضع**

عند قيام PowerPoint بتحديث معاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. استدعِ [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) مع `false` لطلب تحديثات يدوية لهذا الرابط. يطبق المثال هذا الإعداد على الشكل الأول على الشريحة الأولى عندما يكون إطار OLE مرتبطًا.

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

## **استخراج الملفات المدمجة**

اقرأ [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) لاستخراج البايتات الأصلية و[getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) لتسمية الناتج. يقوم هذا المثال بمسح الأشكال ذات المستوى الأعلى على الشريحة الأولى، يتخطى الكائنات المرتبطة، ويكتب كل ملف مدمج إلى الدليل الحالي. يميز فهرس الشكل الملفات ذات الامتداد نفسه.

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

## **قائمة الكائنات OLE المدمجة والمرتبطة**

طريقة [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) تحدد نوع كائن OLE المرتبط بتطبيق. على سبيل المثال، `Word.Document.12` يحدد مستند Word. امتداد الملف المدمج هو قيمة منفصلة. لا يمكن لـ ProgID وحده تأكيد تنسيق أو صحة البيانات المخزنة.

يقوم المثال بمسح كل شريحة في `sample.pptx` ويتابع [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) إلى المجموعات المتداخلة. لكل [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/)، يطبع رقم الشريحة، [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--)، [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--)، وProgID الأصلي. يظهر ProgID غير المألوف كما هو مخزن. ProgID الفارغ يترك العمود الأخير فارغًا. يقرأ المثال فقط البيانات الوصفية، دون استخراج أو فتح أو تنشيط محتوى OLE.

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

## **الأسئلة الشائعة**

**ما الذي يظهر عندما أقوم بتصدير كائن OLE إلى PDF أو صورة؟**

يعرض التصدير الأيقونة أو صورة المعاينة الظاهرة على الشريحة. للتحكم في مظهرها، عيّن معاينة مخصصة قبل التصدير. لتضمين الملف المدمج كمرفق PDF، استدعِ [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) مع `true`. هذا الخيار معطل بشكل افتراضي. انظر [الحفاظ على ملفات OLE المدمجة كمرفقات PDF](/slides/ar/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات العرضية لإطار OLE في PowerPoint؟**

طبق [قفل مستوى الشكل](/slides/ar/java/applying-protection-to-presentation/) لتقييد الإجراءات مثل نقل الإطار أو تغيير حجمه.

**لماذا يتحرك كائن Excel المرتبط أو يتغير حجمه عندما أفتح العرض التقديمي؟**

قد يقوم PowerPoint بتحديث المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على الأبعاد ثابتة، اضبط الإطار ليتناسب مع النطاق أو قم بتحجيم النطاق إلى إطار ثابت وقدم معاينة مطابقة. راجع [حل عملي لإعادة حجم ورقة العمل](/slides/ar/java/working-solution-for-worksheet-resizing/).

**هل يمكن لعرض PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**

المسار النسبي متاح فقط في تنسيق PPT القديم. بالنسبة لـ PPTX، استخدم مسارًا كاملاً يمكن للمستلمين الوصول إليه أو قم بتضمين الملف في العرض.