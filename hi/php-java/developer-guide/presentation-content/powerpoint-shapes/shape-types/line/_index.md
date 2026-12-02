---
title: PHP में प्रस्तुतियों में रेखा आकार जोड़ें
linktitle: रेखा
type: docs
weight: 50
url: /hi/php-java/line/
aliases:
  - /hi/php-java/Line/
keywords:
- रेखा
- रेखा बनाएं
- रेखा जोड़ें
- साधारण रेखा
- रेखा कॉन्फ़िगर करें
- रेखा अनुकूलित करें
- डैश शैली
- एरोहेड
- PowerPoint
- प्रस्तुति
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java का उपयोग करके PHP में PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग और एरोहेड को अनुकूलित करें।"
---
## **अवलोकन**

Aspose.Slides for PHP via Java आपको PowerPoint स्लाइड पर लाइन्स ड्रॉ करने और उन्हें PHP में फ़ॉर्मेट करने की अनुमति देता है। नीचे के उदाहरण एक ही क्षैतिज रेखा का उपयोग करके दर्शाते हैं कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और उसकी स्ट्रोक और एरोहेड्स उसके स्वरूप को कैसे बदलते हैं।

## **सादा रेखा बनाएं**

पहली स्लाइड पर रेखा बनाने के लिए [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) को [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) के साथ उपयोग करें। रेखा बाएँ किनारे से 50 पॉइंट और शीर्ष से 150 पॉइंट की दूरी पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य ऊँचाई इसे क्षैतिज रूप से दाएँ की ओर विस्तार देती है।

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **तीर-आकार की रेखा बनाएं**

[getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) का उपयोग करके रेखा को स्टाइल करें और इसके समाप्त बिंदुओं को स्वतंत्र रूप से सेट करें। इस उदाहरण में, बाएँ सिरे को एक छोटा अण्डाकार चिह्नित करता है और दाएँ सिरे को एक लंबा त्रिकोणीय तीर‑हेड दर्शाता है। मारून रंग की स्ट्रोक 10 पॉइंट चौड़ी है, जिसमें दो पतली स्ट्राइप्स के बीच एक मोटी स्ट्रिप और दोहराने वाला डैश‑डॉट पैटर्न है।

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **एरोहेड चौड़ाइयों की तुलना**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) रेखा की मोटाई को पॉइंट में सेट करता है। हर सिरे पर, एरोहेड शैली आकार तय करती है, लंबाई रेखा के साथ उसके आकार को निर्धारित करती है, और चौड़ाई रेखा के पार उसके आकार को निर्धारित करती है। [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) और [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) क्रमशः [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/) से एक पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `Narrow`, `Medium`, या `Wide`। प्रत्येक सिरे पर आप जिस एरोहेड शैली को फ़ॉर्मेट करना चाहते हैं, उसे चुनें। यदि `None` चुना जाता है, तो उस सिरे पर चौड़ाई का सेटिंग कोई दृश्य प्रभाव नहीं डालता।

यह उदाहरण मध्य‑लंबाई वाले त्रिकोणीय एरोहेड्स के साथ चार 6‑पॉइंट रेखाएँ बनाता है। केवल एरोहेड की चौड़ाइयाँ बदलती हैं। अंतिम रेखा में संकीर्ण शुरूआती एरोहेड को विस्तृत समाप्ति एरोहेड के साथ मिला दिया गया है।

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

ऊपर से नीचे तक, PowerPoint दो संकीर्ण एरोहेड, दो मध्यम एरोहेड, दो विस्तृत एरोहेड और एक संकीर्ण बायाँ एरोहेड जो विस्तृत दायाँ एरोहेड के साथ जोड़ा गया दिखाता है।

![विभिन्न प्रारंभ और समाप्ति एरोहेड चौड़ाइयों के साथ समान मोटाई की चार क्षैतिज रेखाएँ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं कैसे सुनिश्चित करूँ कि जब आकृतियाँ चलते हैं तो रेखा उनसे जुड़ी रहे?**

एक [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) का उपयोग करें और [उसके अंत बिंदुओं को आकृतियों से संलग्न करें](/slides/hi/php-java/connector/). एक साधारण रेखा आकृतियों के चलने पर अपनी जगह बनी रहती है।

**मैं कैसे पढ़ूँ कि जब रेखा थीम सेटिंग्स विरासत में लेती है तो PowerPoint कौन‑सा लाइन फ़ॉर्मेट दिखाता है?**

[प्रभावी गुण](/slides/hi/php-java/shape-effective-properties/) पढ़ें। लाइन फ़ॉर्मेट पर [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) कॉल करके हल किए गए स्ट्रोक सेटिंग्स पढ़ें, फिर हल किए गए फ़िल सेटिंग्स के लिए उसका फ़िल फ़ॉर्मेट पढ़ें।

**क्या मैं उपयोगकर्ताओं को रेखा को स्थानांतरित या आकार बदलने से रोक सकता हूँ?**

हाँ। [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) का उपयोग करके [गतिविधि, आकार परिवर्तन, या दोनों को लॉक करें](/slides/hi/php-java/applying-protection-to-presentation/).