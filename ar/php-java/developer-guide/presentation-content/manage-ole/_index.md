---
title: إدارة كائنات OLE في العروض التقديمية باستخدام PHP
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/php-java/manage-ole/
keywords:
- كائن OLE
- الربط والتضمين للكائنات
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
- PHP
- Aspose.Slides
description: "تضمين الملفات، ربط مصنفات Excel، تحديث معاينات OLE، واستخراج الملفات المضمّنة من عروض PowerPoint التقديمية باستخدام Aspose.Slides لـ PHP عبر Java."
---
## **المقدمة**

يتيح الربط والتضمين للكيانات (OLE) للشرائح في PowerPoint احتواء كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من مصنف Excel. يقوم الكائن المضمن بتخزين بياناته في العرض التقديمي. يشير الكائن المرتبط إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. يؤدي النقر المزدوج على الكائن إلى تنشيطه للتحرير عندما يكون التطبيق المرتبط متاحًا. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) يمثل كلًا من الكائنات المضمنة والمرتبطة كـ [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **إضافة إطارات كائن OLE إلى الشرائح**

لدمج مصنف Excel يحتوي على مخطط، قم بتمرير بايتات المصنف وامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). يحدد الامتداد نوع الملف بحيث يمكن لـ PowerPoint اختيار التطبيق المرتبط. في هذا المثال، يضع [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) المصنف على الشريحة الأولى ويضبط حجم الإطار لتغطية الشريحة.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $slideSize = $presentation->getSlideSize()->getSize();

    $files = new JavaClass("java.nio.file.Files");
    $workbookFile = new Java("java.io.File", "book.xlsx");
    $workbookBytes = $files->readAllBytes($workbookFile->toPath());
    $data = new OleEmbeddedDataInfo($workbookBytes, "xlsx");
    $slide->getShapes()->addOleObjectFrame(0, 0, $slideSize->getWidth(), $slideSize->getHeight(), $data);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **إضافة إطارات كائن OLE المرتبطة**

الإصدار المرتبط من [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) يأخذ معرف فئة OLE ومسار الملف المصدر. هنا، يحدد `Excel.Sheet.12` مصنف Excel. يضع المثال إطارًا بحجم 200 × 150 نقطة على بعد 20 نقطة من حواف الأعلى واليسار للشريحة الأولى. يجب أن يبقى المصنف قابلًا للوصول في المسار المخزن حتى يتمكن PowerPoint من فتحه.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $workbookPath = realpath("book.xlsx");
    if ($workbookPath === false) {
        echo "Cannot locate book.xlsx." . PHP_EOL;
        return;
    }
    $slide->getShapes()->addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", $workbookPath);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **الوصول إلى إطارات كائن OLE**

استخدم [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) لقراءة الملف المخزن في إطار OLE مضمّن. يفحص هذا المثال الشكل الأول على الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تكون البيانات المضمنة متاحة.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    printf("Embedded file extension: %s, size: %d bytes.\n", $data->getEmbeddedFileExtension(), java_values($array->getLength($bytes)));
} finally {
    $presentation->dispose();
}
```

### **الوصول إلى خصائص إطار كائن OLE المرتبط**

بالنسبة لإطار مرتبط، تُعيد [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) القيمة true وتحدد [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) ملف المصدر. يطبع المثال المسار المخزن للشكل الأول على الشريحة الأولى. يمكن لعرض تقديمي PPT أيضًا تخزين مسار نسبي، حيث يقرأ المثال ذلك باستخدام [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) ويطبع عندما يكون متاحًا.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.ppt");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    echo "Linked file: " . $frame->getLinkPathLong() . PHP_EOL;
    $relativePath = java_values($frame->getLinkPathRelative());
    if ($relativePath !== null && $relativePath !== "") {
        echo "Relative path: " . $relativePath . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **تغيير بيانات كائن OLE**

{{% alert color="info" title="Note" %}}
يستخدم هذا المثال [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) لتحرير المصنف المضمّن.
{{% /alert %}}

يتوقع المثال وجود مصنف XLSX مضمّن في الشكل الأول على الشريحة الأولى. يفتح المصنف من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 على ورقة العمل الأولى، ويحفظ المصنف مرة أخرى في الذاكرة بصيغة XLSX. تُستبدل البيانات المخزنة في الإطار باستخدام [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) بحيث تكون الخلايا المعدلة متاحة عند فتح المصنف المضمّن.

```php
use aspose\cells\FileFormatType;
use aspose\cells\Workbook;
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    $extension = (string) $data->getEmbeddedFileExtension();
    if (!in_array(strtolower($extension), ["xlsx", ".xlsx"], true)) {
        echo "The embedded file is not an XLSX workbook." . PHP_EOL;
        return;
    }

    $input = new Java("java.io.ByteArrayInputStream", $bytes);
    $workbook = new Workbook($input);
    try {
        $cells = $workbook->getWorksheets()->get(0)->getCells();
        $cells->get("E1")->putValue("E");
        $cells->get("E2")->putValue(12);
        $cells->get("E3")->putValue(14);
        $cells->get("E4")->putValue(15);

        $output = new Java("java.io.ByteArrayOutputStream");
        $workbook->save($output, FileFormatType::XLSX);
        $updatedBytes = $output->toByteArray();
        $updatedData = new OleEmbeddedDataInfo($updatedBytes, "xlsx");
        $frame->setEmbeddedData($updatedData);
    } finally {
        $workbook->dispose();
    }

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **دمج أنواع ملفات أخرى في الشرائح**

يمكنك أيضًا دمج مستندات HTML وملفات PDF وأرشيفات ZIP. يستخدم هذا المثال [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. يؤدي استدعاء [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) مع `true` إلى عرض كل ملف كأيقونة يمكن للقارئ النقر المزدوج عليها لفتحها في تطبيق مرتبط.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $files = new JavaClass("java.nio.file.Files");

    $htmlFile = new Java("java.io.File", "sample.html");
    $htmlBytes = $files->readAllBytes($htmlFile->toPath());
    $htmlData = new OleEmbeddedDataInfo($htmlBytes, "html");
    $htmlFrame = $slide->getShapes()->addOleObjectFrame(150, 120, 50, 50, $htmlData);
    $htmlFrame->setObjectIcon(true);

    $zipFile = new Java("java.io.File", "sample.zip");
    $zipBytes = $files->readAllBytes($zipFile->toPath());
    $zipData = new OleEmbeddedDataInfo($zipBytes, "zip");
    $zipFrame = $slide->getShapes()->addOleObjectFrame(150, 220, 50, 50, $zipData);
    $zipFrame->setObjectIcon(true);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **تعيين أنواع الملفات للكائنات المضمّنة**

يصف الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) تنسيق البايتات المقدمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بامتداد `zip`.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    echo "Current embedded file extension: " . $data->getEmbeddedFileExtension() . PHP_EOL;
    $archiveData = new OleEmbeddedDataInfo($bytes, "zip");
    $frame->setEmbeddedData($archiveData);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **تعيين صور الأيقونات والعناوين للكائنات المضمّنة**

لتخصيص أيقونة الكائن المضمّن، قم بتعيين صورة من مجموعة صور العرض التقديمي عبر تنسيق الصورة الذي تعيده [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) وضع التسمية باستخدام [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويستدعي [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) مع `true` لعرض الأيقونة والتسمية.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $files = new JavaClass("java.nio.file.Files");
    $imageFile = new Java("java.io.File", "image.png");
    $imageBytes = $files->readAllBytes($imageFile->toPath());
    $iconImage = $presentation->getImages()->addImage($imageBytes);
    $frame->setObjectIcon(true);
    $frame->getSubstitutePictureFormat()->getPicture()->setImage($iconImage);
    $frame->setSubstitutePictureTitle("Embedded workbook");

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **منع إطار كائن OLE من إعادة التحجيم وإعادة التوضع**

عند تحديث PowerPoint لمعالجة معاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. استدعِ [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) مع `false` لطلب تحديثات يدوية لهذا الارتباط. يطبق المثال هذا الإعداد على الشكل الأول على الشريحة الأولى عندما يكون إطار OLE مرتبطًا.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    $frame->setUpdateAutomatic(false);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **استخراج الملفات المضمّنة**

اقرأ [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) لاستخراج البايتات الأصلية و[getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) لتسمية المخرج. يقوم هذا المثال بمسح الأشكال على المستوى العلوي في الشريحة الأولى، يتخطى الكائنات المرتبطة، ويكتب كل ملف مضمّن إلى الدليل الحالي. يميز فهرس الشكل الملفات التي لها نفس الامتداد.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $extracted = 0;
    $shapeCount = java_values($shapes->size());
    $array = new JavaClass("java.lang.reflect.Array");
    for ($index = 0; $index < $shapeCount; $index++) {
        $frame = $shapes->get_Item($index);
        if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
            continue;
        }

        $data = $frame->getEmbeddedData();
        $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
        if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
            printf("Shape %d contains no embedded file data.\n", $index);
            continue;
        }

        $extension = (string) java_values($data->getEmbeddedFileExtension());
        $suffix = ltrim($extension, ".");
        $fileName = "OLE_object_" . $index . ($suffix === "" ? "" : "." . $suffix);
        $output = new Java("java.io.FileOutputStream", $fileName);
        try {
            $output->write($bytes);
        } finally {
            $output->close();
        }
        $extracted++;
    }

    printf("Extracted %d embedded files.\n", $extracted);
} finally {
    $presentation->dispose();
}
```

## **قائمة الكائنات OLE المضمّنة والمرتبطة**

تحدد طريقة [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) نوع كائن OLE المرتبط بتطبيق. على سبيل المثال، يحدد `Word.Document.12` مستند Word. امتداد الملف المضمّن هو قيمة منفصلة. لا يمكن لـ ProgID وحده تأكيد تنسيق أو صلاحية البيانات المخزنة.

يمسح المثال كل شريحة في `sample.pptx` ويتتبع [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) إلى المجموعات المتداخلة. لكل [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/)، يطبع رقم الشريحة، [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName)، [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink)، وProgID الأصلي. يظهر ProgID غير المألوف كما هو مخزن. يترك ProgID الفارغ العمود الأخير فارغًا. يقرأ المثال فقط البيانات الوصفية، دون استخراج أو فتح أو تنشيط محتوى OLE.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $reportObjects = function ($shapes, $slideNumber) use (&$reportObjects) {
        $shapeCount = java_values($shapes->size());
        for ($i = 0; $i < $shapeCount; $i++) {
            $shape = $shapes->get_Item($i);
            if (java_instanceof($shape, new JavaClass("com.aspose.slides.OleObjectFrame"))) {
                $progId = java_values($shape->getObjectProgId());
                $linked = java_values($shape->isObjectLink());
                printf("%d | %s | %s | %s\n", $slideNumber, $shape->getName(), $linked ? "true" : "false", $progId ?? "");
            } elseif (java_instanceof($shape, new JavaClass("com.aspose.slides.GroupShape"))) {
                $reportObjects($shape->getShapes(), $slideNumber);
            }
        }
    };

    echo "Slide | Shape | IsObjectLink | ObjectProgId" . PHP_EOL;
    $slides = $presentation->getSlides();
    $slideCount = java_values($slides->size());
    for ($i = 0; $i < $slideCount; $i++) {
        $slide = $slides->get_Item($i);
        $reportObjects($slide->getShapes(), java_values($slide->getSlideNumber()));
    }
} finally {
    $presentation->dispose();
}
```

## **الأسئلة المتكررة**

**ماذا يظهر عندما أقوم بتصدير كائن OLE إلى PDF أو صورة؟**  
يعرض التصدير الأيقونة أو صورة المعاينة الظاهرة على الشريحة. للتحكم في ظاهرها، قم بتعيين معاينة مخصصة قبل التصدير. لتضمين الملف المضمّن كمرفق PDF، استدعِ [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) مع `true`. يتم تعطيل هذا الخيار افتراضيًا. راجع [Preserve Embedded OLE Files as PDF Attachments](/slides/ar/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات العرضية على إطار OLE في PowerPoint؟**  
طبق [shape-level locks](/slides/ar/php-java/applying-protection-to-presentation/) لتقييد الإجراءات مثل تحريك الإطار أو تغيير حجمه.

**لماذا يتحرك كائن Excel المرتبط أو يتغير حجمه عند فتح العرض التقديمي؟**  
قد يقوم PowerPoint بتحديث المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على الأبعاد ثابتة، قم بضبط الإطار ليتناسب مع النطاق أو قم بتكبير النطاق إلى إطار ثابت وتوفير معاينة مطابقة. راجع [Working Solution for Worksheet Resizing](/slides/ar/php-java/working-solution-for-worksheet-resizing/).

**هل يمكن لعرض تقديمي PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**  
المسار النسبي متاح فقط في تنسيق PPT القديم. بالنسبة إلى PPTX، استخدم مسارًا كاملاً يمكن للمستلمين الوصول إليه أو دمج الملف في العرض التقديمي.