---
title: PHP का उपयोग करके प्रस्तुति में OLE वस्तुओं का प्रबंधन करें
linktitle: OLE प्रबंधित करें
type: docs
weight: 40
url: /hi/php-java/manage-ole/
keywords:
- OLE ऑब्जेक्ट
- ऑब्जेक्ट लिंकिंग और एम्बेडिंग
- OLE जोड़ें
- OLE एम्बेड करें
- ऑब्जेक्ट जोड़ें
- ऑब्जेक्ट एम्बेड करें
- फ़ाइल जोड़ें
- फ़ाइल एम्बेड करें
- लिंक्ड ऑब्जेक्ट
- लिंक्ड फ़ाइल
- OLE बदलें
- OLE आइकन
- OLE शीर्षक
- OLE निकालें
- ऑब्जेक्ट निकालें
- फ़ाइल निकालें
- PowerPoint
- प्रस्तुति
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java के साथ फ़ाइलें एम्बेड करें, Excel वर्कबुक्स को लिंक करें, OLE प्रीव्यू को अपडेट करें, और PowerPoint प्रस्तुतियों से एम्बेडेड फ़ाइलें निकालें।"
---
## **परिचय**

Object Linking and Embedding (OLE) PowerPoint स्लाइड को किसी अन्य एप्लिकेशन में बनाए गए ऑब्जेक्ट को शामिल करने की अनुमति देता है, जैसे कि Excel वर्कबुक से बना चार्ट। एम्बेडेड ऑब्जेक्ट अपने डेटा को प्रस्तुति में संग्रहीत करता है। लिंक्ड ऑब्जेक्ट एक बाहरी फ़ाइल को संदर्भित करता है।

PowerPoint ऑब्जेक्ट को आइकन के रूप में प्रदर्शित कर सकता है या उसकी सामग्री का पूर्वावलोकन दिखा सकता है। ऑब्जेक्ट पर दो बार क्लिक करने पर, यदि संबंधित एप्लिकेशन उपलब्ध है, तो इसे संपादन के लिए सक्रिय कर देता है। [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) दोनों एम्बेडेड और लिंक्ड ऑब्जेक्ट्स को एक [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) के रूप में दर्शाता है।

## **स्लाइड में OLE ऑब्जेक्ट फ्रेम जोड़ें**

एक चार्ट के साथ Excel वर्कबुक को एम्बेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्सटेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) में पास करें। एक्सटेंशन फ़ाइल प्रकार को पहचानता है ताकि PowerPoint संबंधित एप्लिकेशन को चुन सके। इस उदाहरण में, [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) वर्कबुक को पहली स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवर करने के लिये सेट करता है।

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

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम जोड़ें**

[addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) का लिंक्ड ओवरलोड OLE क्लास आइडेंटिफ़ायर और स्रोत फ़ाइल के पथ को लेता है। यहाँ `Excel.Sheet.12` एक Excel वर्कबुक को पहचानता है। यह उदाहरण पहली स्लाइड के शीर्ष और बाएँ किनारों से 20 पॉइंट की दूरी पर 200 × 150‑पॉइंट फ्रेम रखता है। PowerPoint को खोलने के लिये वर्कबुक को संग्रहित पथ पर उपलब्ध रहना चाहिए।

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

## **OLE ऑब्जेक्ट फ्रेम तक पहुंचें**

[getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) का उपयोग एम्बेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ने के लिये करें। यह उदाहरण पहली स्लाइड पर पहली शेप की जाँच करता है और जब एम्बेडेड डेटा उपलब्ध हो तो फ़ाइल एक्सटेंशन और बाइट काउंट प्रिंट करता है।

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

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुण पहुंचें**

लिंक्ड फ्रेम के लिये, [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) `true` लौटाता है और [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) स्रोत फ़ाइल को पहचानता है। उदाहरण पहली स्लाइड पर पहली शेप के लिए संग्रहित पथ को प्रिंट करता है। PPT प्रस्तुति एक सापेक्ष पथ भी संग्रहीत कर सकती है, जिसे उदाहरण [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) से पढ़ता है और उपलब्ध होने पर प्रिंट करता है।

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

## **OLE ऑब्जेक्ट डेटा बदलें**

{{% alert color="info" title="Note" %}}
यह उदाहरण एम्बेडेड वर्कबुक को संपादित करने के लिये [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) का उपयोग करता है।
{{% /alert %}}

उदाहरण पहली स्लाइड पर पहली शेप में एक एम्बेडेड XLSX वर्कबुक की अपेक्षा करता है। यह वर्कबुक को मेमोरी से खोलता है, पहली वर्कशीट के सेल E1:E4 में एक लेबल और तीन मान लिखता है, और वर्कबुक को फिर से मेमोरी में XLSX फ़ॉर्मेट में सहेजता है। [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) फ्रेम में संग्रहीत डेटा को बदल देता है ताकि संपादित सेल्स एम्बेडेड वर्कबुक खोलने पर उपलब्ध हों।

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

## **स्लाइड में अन्य फ़ाइल प्रकार एम्बेड करें**

आप HTML दस्तावेज़, PDF और ZIP आर्काइव भी एम्बेड कर सकते हैं। यह उदाहरण [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) का उपयोग करके पहली स्लाइड पर अलग‑अलग फ्रेम में एक HTML दस्तावेज़ और एक ZIP आर्काइव रखता है। `true` के साथ [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) को कॉल करने से प्रत्येक फ़ाइल एक आइकन के रूप में दिखाई देती है जिसे पाठक दो बार क्लिक करके संबंधित एप्लिकेशन में खोल सकता है।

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

## **एम्बेडेड ऑब्जेक्ट्स के लिए फ़ाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) में दिया गया एक्सटेंशन प्रदान किए गए बाइट्स के फ़ॉर्मेट को वर्णित करता है। यदि पहली स्लाइड पर पहली शेप पहले से ही एक गलत एक्सटेंशन वाला ZIP आर्काइव रखती है, तो [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) का उपयोग करके उसके प्रकार को सुधारें। उदाहरण वर्तमान एक्सटेंशन को प्रिंट करता है और वही आर्काइव बाइट्स `zip` एक्सटेंशन के साथ सहेजता है।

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

## **एम्बेडेड ऑब्जेक्ट्स के लिए आइकन छवियां और शीर्षक सेट करें**

एक एम्बेडेड ऑब्जेक्ट के आइकन को कस्टमाइज़ करने के लिये, प्रस्तुति की इमेज कलेक्शन से एक छवि को [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) द्वारा लौटाए गए पिक्चर फ़ॉर्मेट में असाइन करें और [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) के साथ कैप्शन सेट करें। उदाहरण पहली स्लाइड पर पहली शेप के लिये एक PNG छवि का उपयोग करता है और `true` के साथ [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) को कॉल करके आइकन और कैप्शन दिखाता है।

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

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और पुनर्स्थापित करने से रोकें**

जब PowerPoint लिंक्ड ऑब्जेक्ट का प्रीव्यू रिफ्रेश करता है, तो फ्रेम स्थानांतरित या आकार बदल सकता है। उस लिंक के लिये मैनुअल अपडेट का अनुरोध करने हेतु [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) को `false` के साथ कॉल करें। उदाहरण इस सेटिंग को पहली स्लाइड पर पहली शेप पर लागू करता है जब वह एक लिंक्ड OLE फ्रेम होती है।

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

## **एम्बेडेड फ़ाइलें निकालें**

[getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) को पढ़कर मूल बाइट्स को निकालें और [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) से आउटपुट का नाम दें। यह उदाहरण पहली स्लाइड पर टॉप‑लेवल शेप्स को स्कैन करता है, लिंक्ड ऑब्जेक्ट्स को छोड़ता है, और प्रत्येक एम्बेडेड फ़ाइल को वर्तमान डायरेक्टरी में लिखता है। शेप इंडेक्स समान एक्सटेंशन वाली फ़ाइलों को अलग करता है।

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

## **एम्बेडेड और लिंक्ड OLE ऑब्जेक्ट्स की सूची**

[getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) मेथड संबंधित एप्लिकेशन के साथ जुड़ी OLE ऑब्जेक्ट प्रकार को पहचानता है। उदाहरण के लिये, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एम्बेडेड फ़ाइल एक्सटेंशन एक अलग मान है। ProgID अकेले ही संग्रहीत डेटा के फ़ॉर्मेट या वैधता की पुष्टि नहीं कर सकता।

उदाहरण `sample.pptx` में हर स्लाइड को स्कैन करता है और [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) के माध्यम से नेस्टेड ग्रुप्स में जाता है। प्रत्येक [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) के लिये यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) और मूल ProgID को प्रिंट करता है। अपरिचित ProgID जैसा है वैसा ही दिखाया जाता है। खाली ProgID होने पर अंतिम कॉलम खाली रहता है। उदाहरण केवल मेटाडेटा पढ़ता है, बिना OLE कंटेंट को निकालें, खोलें या सक्रिय किए।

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

## **अक्सर पूछे जाने वाले प्रश्न**

**जब मैं OLE ऑब्जेक्ट को PDF या छवि में निर्यात करता हूँ तो क्या दिखाई देता है?**

निर्यात में स्लाइड पर दिखाई देने वाला आइकन या प्रीव्यू छवि दिखाया जाता है। उसकी उपस्थिति को नियंत्रित करने के लिये निर्यात से पहले एक कस्टम प्रीव्यू सेट करें। एम्बेडेड फ़ाइल को PDF अटैचमेंट के रूप में शामिल करने के लिये, [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) को `true` के साथ कॉल करें। यह विकल्प डिफ़ॉल्ट रूप से बंद होता है। देखें [Preserve Embedded OLE Files as PDF Attachments](/slides/hi/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)।

**PowerPoint में OLE फ्रेम में आकस्मिक परिवर्तन को कैसे रोक सकता हूँ?**

फ़्रेम को स्थानांतरित या आकार बदलने जैसी क्रियाओं को प्रतिबंधित करने के लिये [shape-level locks](/slides/hi/php-java/applying-protection-to-presentation/) लागू करें।

**जब मैं प्रस्तुति खोलता हूँ तो लिंक्ड Excel ऑब्जेक्ट क्यों स्थानांतरित या आकार बदलता है?**

PowerPoint लिंक्डवर्कशीट रेंज के आयामों का उपयोग करके प्रीव्यू रिफ्रेश कर सकता है। आयामों को स्थिर रखने के लिये फ्रेम को रेंज के अनुसार फिट करें या रेंज को एक स्थिर फ्रेम में स्केल करें और एक समान प्रीव्यू प्रदान करें। देखें [Working Solution for Worksheet Resizing](/slides/hi/php-java/working-solution-for-worksheet-resizing/)।

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिये सापेक्ष पथ संग्रहीत कर सकती है?**

सापेक्ष पथ केवल पुराने PPT फ़ॉर्मेट में उपलब्ध है। PPTX के लिये पूर्ण पथ का उपयोग करें जिसे प्राप्तकर्ता पहुंच सकें या फ़ाइल को प्रस्तुति में एम्बेड करें।