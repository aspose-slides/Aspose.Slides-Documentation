---
title: مدیریت اشیاء OLE در ارائه‌ها با استفاده از PHP
linktitle: مدیریت OLE
type: docs
weight: 40
url: /fa/php-java/manage-ole/
keywords:
- شیء OLE
- پیوند و جاسازی شیء
- افزودن OLE
- جاسازی OLE
- افزودن شیء
- جاسازی شیء
- افزودن فایل
- جاسازی فایل
- شیء پیوندیده
- فایل پیوندیده
- تغییر OLE
- نماد OLE
- عنوان OLE
- استخراج OLE
- استخراج شیء
- استخراج فایل
- PowerPoint
- ارائه
- PHP
- Aspose.Slides
description: فایل‌ها را جاسازی کنید، کاربرگ‌های Excel را پیوند دهید، پیش‌نمایش‌های OLE را به‌روزرسانی کنید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای PHP از طریق Java استخراج کنید.
---
## **معرفی**

Object Linking and Embedding (OLE) امکان گنجاندن شیئی که در برنامه دیگری ایجاد شده است، مانند نمودار از یک کاربرگ Excel را می‌دهد. یک شیء جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شیء پیوندیده به یک فایل خارجی اشاره می‌کند.

PowerPoint می‌تواند شیء را به‌عنوان یک نماد نمایش دهد یا پیش‌نمایشی از محتویات آن نشان دهد. دوبار کلیک کردن روی شیء آن را برای ویرایش فعال می‌کند زمانی که برنامه مرتبط در دسترس باشد. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) هر دو شیء جاسازی‌شده و پیوندیده را به‌عنوان یک [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) نشان می‌دهد.

## **افزودن فریم‌های شیء OLE به اسلایدها**

برای جاسازی یک کاربرگ Excel با نمودار، بایت‌های کاربرگ و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) پاس می‌دهید. پسوند نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامه مرتبط را انتخاب کند. در این مثال، [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) کاربرگ را در اسلاید اول قرار می‌دهد و اندازه فریم را طوری تنظیم می‌کند که تمام اسلاید را پوشش دهد.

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

### **افزودن فریم‌های شیء OLE پیوندیده**

بارگذاری پیوندیدهٔ [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) یک شناسه کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کاربرگ Excel را شناسایی می‌کند. مثال یک فریم به اندازهٔ 200 × 150 پوینت را 20 پوینت از لبهٔ بالایی و چپ اسلاید اول قرار می‌دهد. کاربرگ باید در مسیر ذخیره شده در دسترس بماند تا PowerPoint بتواند آن را باز کند.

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

## **دسترسی به فریم‌های شیء OLE**

از [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) برای خواندن فایلی که در فریم OLE جاسازی‌شده ذخیره شده است استفاده کنید. این مثال اولین شکل در اسلاید اول را بررسی می‌کند و پسوند فایل و تعداد بایت را زمانی که دادهٔ جاسازی‌شده موجود باشد چاپ می‌کند.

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

### **دسترسی به ویژگی‌های فریم شیء OLE پیوندیده**

برای یک فریم پیوندیده، [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) مقدار true برمی‌گرداند و [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) فایل منبع را شناسایی می‌کند. مثال مسیر ذخیره شده را برای اولین شکل در اسلاید اول چاپ می‌کند. یک ارائهٔ PPT می‌تواند مسیر نسبی را نیز ذخیره کند؛ این مسیر توسط مثال با استفاده از [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) خوانده می‌شود و زمانی که موجود باشد چاپ می‌شود.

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

## **تغییر داده‌های شیء OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) برای ویرایش کاربرگ جاسازی‌شده استفاده می‌کند.
{{% /alert %}}

این مثال انتظار دارد یک کاربرگ XLSX جاسازی‌شده در اولین شکل اسلاید اول باشد. کاربرگ را از حافظه باز می‌کند، یک برچسب و سه مقدار را در سلول‌های E1:E4 شیت اول می‌نویسد و کاربرگ را دوباره به حافظه در قالب XLSX ذخیره می‌کند. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) داده‌های ذخیره‌شده در فریم را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز شدن کاربرگ جاسازی‌شده در دسترس باشند.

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

## **جاسازی انواع فایل دیگر در اسلایدها**

شما می‌توانید اسناد HTML، PDFها و بایگانی‌های ZIP را نیز جاسازی کنید. این مثال از [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) برای قرار دادن یک سند HTML و یک بایگانی ZIP در فریم‌های جداگانه در اسلاید اول استفاده می‌کند. فراخوانی [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) با مقدار `true` هر فایل را به‌عنوان یک نماد نمایش می‌دهد که خواننده می‌تواند با دوبار کلیک آن را در برنامهٔ مرتبط باز کند.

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

## **تنظیم نوع فایل برای اشیاء جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل در اسلاید اول پیشاپیش یک بایگانی ZIP با پسوند نادرست داشته باشد، از [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) برای اصلاح نوع آن استفاده کنید. مثال پسوند فعلی را چاپ می‌کند و همان بایت‌های بایگانی را با پسوند `zip` ذخیره می‌کند.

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

## **تنظیم تصاویر نماد و عنوان‌ها برای اشیاء جاسازی‌شده**

برای سفارشی‌سازی نماد یک شیء جاسازی‌شده، یک تصویر از مجموعهٔ تصاویر ارائه را از طریق فرمت تصویر برگشت‌خورده توسط [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) اختصاص دهید و عنوان را با [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) تنظیم کنید. مثال از یک تصویر PNG برای اولین شکل در اسلاید اول استفاده می‌کند و با فراخوانی [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) با مقدار `true` نماد و عنوان را نمایش می‌دهد.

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

## **جلوگیری از تغییر اندازه و موقعیت فریم شیء OLE**

زمانی که PowerPoint پیش‌نمایش یک شیء پیوندیده را تازه می‌کند، فریم ممکن است جابه‌جا یا اندازه‌اش تغییر کند. با فراخوانی [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) با مقدار `false` می‌توانید به‌روزرسانی دستی برای آن پیوند درخواست کنید. مثال این تنظیم را برای اولین شکل در اسلاید اول اعمال می‌کند وقتی که یک فریم OLE پیوندیده باشد.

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

## **استخراج فایل‌های جاسازی‌شده**

با خواندن [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) بایت‌های اصلی را استخراج کنید و با [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) برای خروجی نام بگیرید. این مثال شکل‌های سطح بالای اسلاید اول را اسکن می‌کند، اشیاء پیوندیده را نادیده می‌گیرد و هر فایل جاسازی‌شده را در دایرکتوری فعلی می‌نویسد. اندیس شکل فایل‌ها با همان پسوند را متمایز می‌کند.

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

## **فهرست کردن اشیاء OLE جاسازی‌شده و پیوندیده**

متد [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) نوع شیء OLE مرتبط با یک برنامه را شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را شناسایی می‌کند. پسوند فایل جاسازی‌شده مقدار جداگانه‌ای است. تنها ProgID نمی‌تواند قالب یا اعتبار داده‌های ذخیره‌شده را تأیید کند.

مثال تمام اسلایدهای موجود در `sample.pptx` را اسکن می‌کند و با دنبال کردن [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) به گروه‌های تو در تو می‌رود. برای هر [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/)، شماره اسلاید، [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName)، [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) و ProgID اصلی را چاپ می‌کند. یک ProgID ناشناخته همان‌طور که ذخیره شده نمایش داده می‌شود. یک ProgID خالی ستون آخر را خالی می‌گذارد. مثال فقط اطلاعات متادیتا را می‌خواند، بدون استخراج، باز کردن یا فعال‌سازی محتوای OLE.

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

## **سوالات متداول**

**چه چیزی هنگام صادرات یک شیء OLE به PDF یا تصویر نمایش داده می‌شود؟**

خروجی نماد یا تصویر پیش‌نمایشی که روی اسلاید قابل مشاهده است را نشان می‌دهد. برای کنترل ظاهر آن، قبل از صادرات یک پیش‌نمایش سفارشی تنظیم کنید. برای شامل کردن فایل جاسازی‌شده به‌عنوان پیوست PDF، [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) را با مقدار `true` فراخوانی کنید. این گزینه به‌صورت پیش‌فرض غیرفعال است. به [حفظ فایل‌های OLE جاسازی‌شده به عنوان پیوست PDF](/slides/fa/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) مراجعه کنید.

**چگونه می‌توانم از تغییرات ناخواسته فریم OLE در PowerPoint جلوگیری کنم؟**

از [قفل‌های سطح شکل](/slides/fa/php-java/applying-protection-to-presentation/) استفاده کنید تا اعمالی مانند جابه‌جایی یا تغییر اندازه فریم محدود شوند.

**چرا یک شیء Excel پیوندیده هنگام باز کردن ارائه جابه‌جا یا اندازه‌اش تغییر می‌کند؟**

PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد محدودهٔ کاربرگ پیوندیده تازه کند. برای ثابت نگه داشتن ابعاد، فریم را به محدوده سازگار کنید یا محدوده را به یک فریم ثابت مقیاس‌بندی کنید و پیش‌نمایش متناسبی فراهم کنید. به [راه‌حل کارآمد برای تغییر اندازه کاربرگ](/slides/fa/php-java/working-solution-for-worksheet-resizing/) مراجعه کنید.

**آیا یک ارائهٔ PPTX می‌تواند مسیر نسبی برای یک شیء OLE پیوندیده ذخیره کند؟**

مسیر نسبی فقط در قالب قدیمی PPT موجود است. برای PPTX، از مسیر کامل استفاده کنید که دریافت‌کنندگان می‌توانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.