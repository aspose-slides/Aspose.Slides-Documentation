---
title: จัดการวัตถุ OLE ในงานนำเสนอโดยใช้ PHP
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/php-java/manage-ole/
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
- งานนำเสนอ
- PHP
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงเวิร์กบุ๊ก Excel, ปรับปรุงตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากงานนำเสนอ PowerPoint ด้วย Aspose.Slides สำหรับ PHP ผ่าน Java."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุวัตถุที่สร้างจากแอปพลิเคชันอื่น เช่น แผนภูมิจากเวิร์กบุ๊ก Excel วัตถุที่ฝังไว้จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนวัตถุที่เชื่อมโยงจะอ้างอิงถึงไฟล์ภายนอก

PowerPoint สามารถแสดงวัตถุเป็นไอคอนหรือแสดงตัวอย่างของเนื้อหาได้ การคลิกสองครั้งบนวัตถุจะเปิดใช้งานเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน

[Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) แสดงวัตถุที่ฝังและที่เชื่อมโยงเป็น [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **เพิ่มเฟรม OLE Object ไปยังสไลด์**

เพื่อฝังเวิร์กบุ๊ก Excel ที่มีแผนภูมิ ให้ส่งไบต์ของเวิร์กบุ๊กและส่วนขยาย `xlsx` ไปยัง [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). ส่วนขยายจะระบุประเภทไฟล์เพื่อให้ PowerPoint สามารถเลือกแอปพลิเคชันที่สัมพันธ์ได้ ในตัวอย่างนี้ [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) จะวางเวิร์กบุ๊กบนสไลด์แรกและปรับขนาดเฟรมให้ครอบคลุมสไลด์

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

### **เพิ่มเฟรม OLE Object ที่เชื่อมโยง**

รุ่นที่เชื่อมโยงของ [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) รับตัวระบุตัวตนของคลาส OLE และเส้นทางไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุเวิร์กบุ๊ก Excel ตัวอย่างนี้วางเฟรมขนาด 200 × 150 จุด ห่างจากขอบบนและซ้ายของสไลด์แรก 20 จุด เวิร์กบุ๊กต้องสามารถเข้าถึงได้ที่เส้นทางที่เก็บไว้เพื่อให้ PowerPoint เปิดได้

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

## **เข้าถึงเฟรม OLE Object**

ใช้ [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) เพื่ออ่านไฟล์ที่เก็บในเฟรม OLE ที่ฝัง ตัวอย่างนี้ตรวจสอบรูปร่างแรกบนสไลด์แรกและพิมพ์ส่วนขยายไฟล์และจำนวนไบต์เมื่อมีข้อมูลที่ฝังอยู่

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

### **เข้าถึงคุณสมบัติของเฟรม OLE Object ที่เชื่อมโยง**

สำหรับเฟรมที่เชื่อมโยง [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) จะคืนค่า true และ [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) ระบุไฟล์ต้นทาง ตัวอย่างพิมพ์เส้นทางที่เก็บไว้สำหรับรูปร่างแรกบนสไลด์แรก PPT สามารถเก็บเส้นทางแบบสัมพันธ์ได้ ซึ่งตัวอย่างจะอ่านด้วย [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) และพิมพ์เมื่อมีค่า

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

## **เปลี่ยนข้อมูล OLE Object**

{{% alert color="info" title="Note" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) เพื่อแก้ไขเวิร์กบุ๊กที่ฝังไว้
{{% /alert %}}

ตัวอย่างนี้คาดหวังว่าจะมีเวิร์กบุ๊ก XLSX ที่ฝังอยู่ในรูปร่างแรกบนสไลด์แรก มันเปิดเวิร์กบุ๊กจากหน่วยความจำ เขียนป้ายและค่าสามค่าไปยังเซลล์ E1:E4 ในแผ่นงานแรก แล้วบันทึกเวิร์กบุ๊กกลับไปยังหน่วยความจำในรูปแบบ XLSX [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) จะทดแทนข้อมูลที่เก็บในเฟรมเพื่อให้เซลล์ที่แก้ไขพร้อมใช้งานเมื่อเปิดเวิร์กบุ๊กที่ฝัง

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

## **ฝังไฟล์ประเภทอื่นในสไลด์**

คุณยังสามารถฝังเอกสาร HTML, PDF และไฟล์ ZIP ตัวอย่างนี้ใช้ [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) เพื่อนำเอกสาร HTML และไฟล์ ZIP ไปวางในเฟรมแยกกันบนสไลด์แรก การเรียก [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) ด้วยค่า `true` จะแสดงไฟล์แต่ละไฟล์เป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดในแอปพลิเคชันที่สัมพันธ์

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

## **ตั้งค่าชนิดไฟล์สำหรับวัตถุที่ฝัง**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) ระบุรูปแบบของไบต์ที่ให้ หากรูปร่างแรกบนสไลด์แรกมีไฟล์ ZIP ที่มีส่วนขยายไม่ถูกต้อง ให้ใช้ [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) เพื่อแก้ไขประเภทของไฟล์ ตัวอย่างจะแสดงส่วนขยายปัจจุบันและบันทึกไบต์ของไฟล์ ZIP เดิมด้วยส่วนขยาย `zip`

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

## **ตั้งค่าภาพไอคอนและชื่อเรื่องสำหรับวัตถุที่ฝัง**

เพื่อปรับไอคอนของวัตถุที่ฝัง ให้กำหนดภาพจากคอลเลกชันรูปภาพของงานนำเสนอผ่านรูปแบบภาพที่คืนโดย [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) และตั้งชื่อภาพด้วย [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). ตัวอย่างนี้ใช้ภาพ PNG สำหรับรูปร่างแรกบนสไลด์แรกและเรียก [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) ด้วยค่า `true` เพื่อแสดงไอคอนและชื่อเรื่อง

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

## **ป้องกันไม่ให้เฟรม OLE Object ถูกปรับขนาดและย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชตัวอย่างของวัตถุที่เชื่อมโยง เฟรมอาจย้ายตำแหน่งหรือเปลี่ยนขนาด เรียก [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) ด้วยค่า `false` เพื่อขอการอัปเดตแบบแมนนวลสำหรับลิงก์นั้น ตัวอย่างนี้ตั้งค่าดังกล่าวให้กับรูปร่างแรกบนสไลด์แรกเมื่อเป็นเฟรม OLE ที่เชื่อมโยง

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

## **สกัดไฟล์ที่ฝัง**

อ่าน [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) เพื่อสกัดไบต์ต้นฉบับและ [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) เพื่อกำหนดชื่อไฟล์ผลลัพธ์ ตัวอย่างนี้สแกนรูปร่างระดับบนบนสไลด์แรก ข้ามวัตถุที่เชื่อมโยง และเขียนไฟล์ที่ฝังแต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนีรูปร่างใช้แยกไฟล์ที่มีส่วนขยายเดียวกัน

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

## **รายการ OLE Objects ที่ฝังและเชื่อมโยง**

เมธอด [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) ระบุประเภทของวัตถุ OLE ที่สัมพันธ์กับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word ส่วนขยายของไฟล์ที่ฝังเป็นค่าที่แยกจากกัน ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่เก็บได้

ตัวอย่างนี้สแกนทุกสไลด์ใน `sample.pptx` และตาม [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) เข้าไปในกลุ่มซ้อนกัน สำหรับแต่ละ [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), จะพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ที่ว่างจะปล่อยคอลัมน์สุดท้ายเป็นค่าว่าง ตัวอย่างนี้อ่านเฉพาะเมตาดาต้าโดยไม่สกัด, ไม่เปิด, หรือไม่เปิดใช้งานเนื้อหา OLE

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

## **คำถามที่พบบ่อย**

**อะไรที่แสดงเมื่อฉันส่งออก OLE object เป็น PDF หรือรูปภาพ?**

การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่มองเห็นบนสไลด์ เพื่อควบคุมการแสดงผล ให้ตั้งค่าตัวอย่างแบบกำหนดเองก่อนส่งออก หากต้องการใส่ไฟล์ที่ฝังเป็นไฟล์แนบ PDF ให้เรียก [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) ด้วยค่า `true` ตัวเลือกนี้จะปิดใช้งานโดยค่าเริ่มต้น ดู [Preserve Embedded OLE Files as PDF Attachments](/slides/th/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**ฉันจะป้องกันการเปลี่ยนแปลงโดยบังเอิญของเฟรม OLE ใน PowerPoint ได้อย่างไร?**

ใช้ [shape-level locks](/slides/th/php-java/applying-protection-to-presentation/) เพื่ จำกัดการกระทำ เช่น การย้ายหรือการปรับขนาดของเฟรม

**ทำไมวัตถุ Excel ที่เชื่อมโยงจึงย้ายตำแหน่งหรือเปลี่ยนขนาดเมื่อฉันเปิดงานนำเสนอ?**

PowerPoint อาจรีเฟรชตัวอย่างโดยใช้ขนาดของช่วงแผ่นงาน Excel ที่เชื่อมโยง เพื่อให้ขนาดคงที่ให้ปรับเฟรมให้พอดีกับช่วงหรือปรับสเกลช่วงให้เป็นเฟรมคงที่และกำหนดตัวอย่างที่ตรงกัน ดู [Working Solution for Worksheet Resizing](/slides/th/php-java/working-solution-for-worksheet-resizing/).

**งานนำเสนอ PPTX สามารถเก็บเส้นทางสัมพันธ์สำหรับ OLE object ที่เชื่อมโยงได้หรือไม่?**

เส้นทางสัมพันธ์มีให้ใช้เฉพาะในรูปแบบ PPT เก่า สำหรับ PPTX ให้ใช้เส้นทางเต็มที่ผู้รับสามารถเข้าถึงได้หรือฝังไฟล์ลงในงานนำเสนอ