---
title: إدارة كائنات OLE في العروض التقديمية على Android
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/androidjava/manage-ole/
keywords:
- كائن OLE
- ربط الكائنات وتضمينها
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
- Android
- Java
- Aspose.Slides
description: "تضمين الملفات، ربط مصنفات Excel، تحديث معاينات OLE، واستخراج الملفات المضمّنة من عروض PowerPoint التقديمية باستخدام Aspose.Slides for Android عبر Java."
---
## **المقدمة**

يسمح ربط الكائنات وتضمينها (OLE) لشريحة PowerPoint باحتواء كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من مصنف Excel. يخزن الكائن المضمّن بياناته في العرض التقديمي. يشير الكائن المرتبط إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. يؤدي النقر المزدوج على الكائن إلى تنشيطه للتعديل عندما يكون التطبيق المرتبط متاحًا. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) يمثل كلًا من الكائنات المضمّنة والمرتبطة كـ [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/).

## **إضافة أطر كائن OLE إلى الشرائح**

لتضمين مصنف Excel يحتوي على مخطط، مرّر بايتات المصنف والامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/). يحدد الامتداد نوع الملف حتى يتمكن PowerPoint من اختيار التطبيق المرتبط. في هذا المثال، يضع [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) المصنف على الشريحة الأولى ويضبط حجم الإطار لتغطية الشريحة.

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

### **إضافة أطر OLE المرتبطة**

الإصدار المرتبط من [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) يأخذ معرف فئة OLE ومسار الملف المصدر. هنا، يحدد `Excel.Sheet.12` مصنف Excel. يضع المثال إطارًا بحجم 200 × 150 نقطة على بعد 20 نقطة من الحواف العليا واليسرى للشريحة الأولى. يجب أن يظل المصنف متاحًا في المسار المخزن ليتمكن PowerPoint من فتحه.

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

## **الوصول إلى أطر OLE**

استخدم [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) لقراءة الملف المخزن في إطار OLE مضمّن. يفحص هذا المثال الشكل الأول على الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تكون البيانات المضمّنة متاحة.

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

بالنسبة لإطار مرتبط، تُعيد [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) القيمة true و[getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) يحدد ملف المصدر. يطبع المثال المسار المخزن للشكل الأول على الشريحة الأولى. يمكن لعروض PPT أيضًا تخزين مسار نسبي، الذي يقرأه المثال باستخدام [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) ويطبعه عندما يكون متاحًا.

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
يستخدم هذا المثال [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) لتحرير المصنف المضمّن.
{{% /alert %}}

يتوقع المثال وجود مصنف XLSX مضمّن في الشكل الأول على الشريحة الأولى. يفتح المصنف من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 في ورقة العمل الأولى، ويحفظ المصنف مرة أخرى في الذاكرة بصيغة XLSX. تقوم [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) باستبدال البيانات المخزنة في الإطار بحيث تكون الخلايا المعدلة متاحة عند فتح المصنف المضمّن.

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

يمكنك أيضًا تضمين مستندات HTML وملفات PDF وأرشيفات ZIP. يستخدم هذا المثال [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. يؤدي استدعاء [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) مع `true` إلى عرض كل ملف كأيقونة يمكن للقارئ النقر المزدوج عليها لفتحها في تطبيق مرتبط.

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

## **تحديد أنواع الملفات للكائنات المضمّنة**

يصف الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) تنسيق البايتات المقدمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بامتداد `zip`.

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

## **تعيين صور الأيقونات والعناوين للكائنات المضمّنة**

لتخصيص أيقونة كائن مضمّن، قم بتعيين صورة من مجموعة صور العرض التقديمي عبر تنسيق الصورة الذي تُعيده [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) واضبط التسمية باستخدام [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويستدعي [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) مع `true` لعرض الأيقونة والتسمية.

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

## **منع تغيير حجم وإعادة تموضع إطار OLE**

عند تجديد PowerPoint لمعاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. استدعِ [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) مع `false` لطلب تحديثات يدوية لهذا الارتباط. يطبق المثال هذا الإعداد على الشكل الأول على الشريحة الأولى عندما يكون إطار OLE مرتبطًا.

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

## **استخراج الملفات المضمّنة**

اقرأ [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) لاستخراج البايتات الأصلية و[getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) لتسمية الإخراج. يفحص هذا المثال الأشكال ذات المستوى الأعلى على الشريحة الأولى، يتجاوز الكائنات المرتبطة، ويكتب كل ملف مضمّن إلى الدليل الحالي. يميز فهرس الشكل الملفات ذات الامتداد نفسه.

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

## **قائمة الكائنات OLE المضمّنة والمرتبطة**

تحدد طريقة [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) نوع كائن OLE المرتبط بتطبيق. على سبيل المثال، يحدد `Word.Document.12` مستند Word. امتداد الملف المضمّن هو قيمة منفصلة. لا يمكن لـ ProgID وحده التأكد من تنسيق أو صحة البيانات المخزنة.

يفحص المثال كل شريحة في `sample.pptx` ويتبع [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) إلى المجموعات المتداخلة. بالنسبة لكل [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/)، يطبع رقم الشريحة، [اسم الشكل](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--)، [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--)، وProgID الأصلي. يظهر ProgID غير المعروف كما هو مخزن. يترك ProgID الفارغ العمود الأخير فارغًا. يقرأ المثال البيانات الوصفية فقط، دون استخراج أو فتح أو تنشيط محتوى OLE.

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

## **FAQ**

**ماذا يظهر عندما أصدر كائن OLE إلى PDF أو صورة؟**

يعرض التصدير الأيقونة أو صورة المعاينة المرئية على الشريحة. للتحكم في مظهرها، اضبط معاينة مخصصة قبل التصدير. لتضمين الملف المضمّن كمرفق PDF، استدعِ [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) مع `true`. هذا الخيار معطل افتراضيًا. راجع [Preserve Embedded OLE Files as PDF Attachments](/slides/ar/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات غير المقصودة لإطار OLE في PowerPoint؟**

طبق [قفل مستوى الشكل](/slides/ar/androidjava/applying-protection-to-presentation/) لتقييد الإجراءات مثل نقل الإطار أو تغيير حجمه.

**لماذا يتحرك كائن Excel المرتبط أو يتغير حجمه عند فتح العرض التقديمي؟**

قد يقوم PowerPoint بتجديد المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على اتساق الأبعاد، اضبط حجم الإطار وفق النطاق أو قم بتحجيم النطاق إلى إطار ثابت ووفر معاينة متطابقة. راجع [Working Solution for Worksheet Resizing](/slides/ar/androidjava/working-solution-for-worksheet-resizing/).

**هل يمكن لعرض PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**

المسار النسبي متاح فقط في تنسيق PPT الأقدم. بالنسبة لـ PPTX، استخدم مسارًا كاملاً يمكن للمستلمين الوصول إليه أو ضمّن الملف في العرض التقديمي.