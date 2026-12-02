---
title: जावास्क्रिप्ट में प्रस्तुतियों में रेखा आकार जोड़ें
linktitle: रेखा
type: docs
weight: 50
url: /hi/nodejs-java/line/
keywords:
- रेखा
- रेखा बनाएं
- रेखा जोड़ें
- सादा रेखा
- रेखा विन्यस्त करें
- रेखा अनुकूलित करें
- डैश शैली
- तीर सिर
- PowerPoint
- प्रस्तुति
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java का उपयोग करके जावास्क्रिप्ट में PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग और तीर सिर को अनुकूलित करें।"
---
## **अवलोकन**

Aspose.Slides for Node.js via Java आपको PowerPoint स्लाइड्स पर लाइनों को ड्रॉ करने और उन्हें JavaScript में फ़ॉर्मेट करने की सुविधा देता है। नीचे दिए गए उदाहरण एक ही क्षैतिज रेखा का उपयोग करते हैं यह दिखाने के लिए कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और उसके स्ट्रोक और तीर‑सिर कैसे उसकी उपस्थिति को बदलते हैं।

## **एक साधारण रेखा बनाएं**

पहली स्लाइड पर रेखा खींचने के लिए [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) के साथ [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) का उपयोग करें। रेखा बाएँ किनारे से 50 पॉइंट और शीर्ष से 150 पॉइंट पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य ऊँचाई इसे क्षैतिज रूप से दाईं ओर विस्तारित करती है।

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **तीर‑आकार की रेखा बनाएं**

रेखा को स्टाइल करने और उसके अंत बिंदुओं को स्वतंत्र रूप से सेट करने के लिए [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) का उपयोग करें। इस उदाहरण में, बाएँ सिरे को एक छोटा ओवल चिह्नित करता है और दाएँ सिरे को एक लंबा त्रिकोणीय तीर‑सिर इंगित करता है। मैरून स्ट्रोक की चौड़ाई 10 पॉइंट है, जिसमें दो पतली धारियों के बीच एक मोटी धारी और पुनरावर्ती डैश‑डॉट पैटर्न है।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **तीर‑सिर की चौड़ाइयों की तुलना**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) रेखा की मोटाई पॉइंट में सेट करता है। प्रत्येक सिरे पर, तीर‑सिर का शैली आकार निर्धारित करती है, लंबाई रेखा के साथ उसके आकार को सेट करती है, और चौड़ाई रेखा के पार उसके आकार को सेट करती है। [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) और [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) प्रत्येक [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/) से एक पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `Narrow`, `Medium`, या `Wide`। आप जिस प्रत्येक सिरे पर फ़ॉर्मेट करना चाहते हैं, वहाँ एक दिखाई देने वाला तीर‑सिर शैली चुनें। `None` के साथ, चौड़ाई सेटिंग का उस सिरे पर कोई दृश्य प्रभाव नहीं पड़ता।

यह उदाहरण चार 6‑पॉइंट की रेखाएँ मध्यम‑लंबाई के त्रिकोणीय तीर‑सिरों के साथ खींचता है। केवल तीर‑सिर की चौड़ाइयाँ बदलती हैं। अंतिम रेखा एक संकुचित प्रारम्भिक तीर‑सिर को विस्तृत अंत तीर‑सिर के साथ संयोजित करती है।

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

ऊपर से नीचे की ओर, PowerPoint दो संकुचित तीर‑सिर, दो मध्यम तीर‑सिर, दो विस्तृत तीर‑सिर, और एक संकुचित बाएँ तीर‑सिर को विस्तृत दाएँ तीर‑सिर के साथ दर्शाता है।

![विभिन्न प्रारम्भ और अंत तीर‑सिर चौड़ाइयों के साथ समान मोटाई वाली चार क्षैतिज रेखाएँ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं कैसे सुनिश्चित करूँ कि एक रेखा आकृतियों के साथ जुड़ी रहे जब वे स्थानांतरित हों?**

[Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) और [आकृतियों के साथ इसके अंत बिंदुओं को संलग्न करें](/slides/hi/nodejs-java/connector/) का उपयोग करें। एक साधारण रेखा आकृतियों के चलते रहने पर भी अपनी जगह पर रहती है।

**मैं कैसे पढ़ सकता हूँ वह लाइन फॉर्मेटिंग जो PowerPoint दिखाता है जब एक लाइन थीम सेटिंग्स विरासत में लेती है?**

[प्रभावी गुण](/slides/hi/nodejs-java/shape-effective-properties/) पढ़ें। [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) आपको हल किए गए स्ट्रोक सेटिंग्स देता है, और `LineFillFormatEffectiveData` आपको हल किए गए भराव सेटिंग्स देता है।

**क्या मैं उपयोगकर्ताओं को किसी रेखा को स्थानांतरित या आकार बदलने से रोक सकता हूँ?**

हाँ। [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) का उपयोग करके [गति, आकार बदलना, या दोनों को लॉक करें](/slides/hi/nodejs-java/applying-protection-to-presentation/)।