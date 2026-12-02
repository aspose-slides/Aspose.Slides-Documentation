---
title: Java में प्रस्तुतियों में रेखा आकार जोड़ें
linktitle: रेखा
type: docs
weight: 50
url: /hi/java/line/
aliases:
  - /hi/java/Line/
keywords:
- रेखा
- रेखा बनाएं
- रेखा जोड़ें
- साधारण रेखा
- रेखा कॉन्फ़िगर करें
- रेखा अनुकूलित करें
- डैश शैली
- तीर सिर
- PowerPoint
- प्रस्तुति
- Java
- Aspose.Slides
description: "Aspose.Slides for Java का उपयोग करके Java में PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग और तीर सिर को अनुकूलित करें।"
---
## **अवलोकन**

Aspose.Slides for Java आपको PowerPoint स्लाइड्स पर लाइनों को ड्रॉ करने और उन्हें Java में फॉर्मेट करने की सुविधा देता है। नीचे के उदाहरण एक ही क्षैतिज रेखा का उपयोग करके दिखाते हैं कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और इसका स्ट्रोक और तीर के सिरों का रूप कैसे बदलता है।

## **सादा रेखा बनाएं**

पहली स्लाइड पर रेखा ड्रॉ करने के लिए [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) को [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) के साथ उपयोग करें। रेखा बायें किनारे से 50 पॉइंट और ऊपर से 150 पॉइंट की दूरी पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य ऊँचाई इसे क्षैतिज रूप से दाईं ओर विस्तार देती है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **तीर‑आकार की रेखा बनाएं**

[getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) का उपयोग करके रेखा की शैली निर्धारित करें और उसके अंत बिंदुओं को स्वतंत्र रूप से सेट करें। इस उदाहरण में, बाएँ छोर पर एक छोटा अंडाकार चिन्ह और दाएँ छोर पर एक लंबा त्रिकोणीय तीर सिर दर्शाया गया है। मैरून रंग का स्ट्रोक 10 पॉइंट चौड़ा है, जिसमें दो पतली पट्टियों के बीच एक मोटी पट्टी और दोहरावदार डैश‑डॉट पैटर्न है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **तीर सिर की चौड़ाइयों की तुलना**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) लाइन की मोटाई को पॉइंट में सेट करता है। प्रत्येक छोर पर, तीर सिर की शैली आकार निर्धारित करती है, लंबाई रेखा के साथ उसके आकार को सेट करती है, और चौड़ाई रेखा के पार उसके आकार को निर्धारित करती है। [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) और [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) प्रत्येक [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) से पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `Narrow`, `Medium`, या `Wide`। आप प्रत्येक छोर पर एक दृश्यमान तीर सिर शैली चुनें जिसे आप फॉर्मेट करना चाहते हैं। `None` के साथ, उस छोर पर चौड़ाई सेटिंग का कोई दृश्यमान प्रभाव नहीं होता।

यह उदाहरण मध्यम‑लंबाई के त्रिकोणीय तीर सिर वाले चार 6‑पॉइंट लाइनों को बनाता है। केवल तीर सिर की चौड़ाई बदली जाती है। अंतिम लाइन एक संकरी प्रारम्भिक तीर सिर को विस्तृत समाप्ति तीर सिर के साथ संयोजित करती है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

ऊपर से नीचे की ओर, PowerPoint दो संकरी तीर सिर, दो मध्यम तीर सिर, दो विस्तृत तीर सिर, तथा एक संकरी बायीं तीर सिर को विस्तृत दायीं तीर सिर के साथ दिखाता है।

![विभिन्न प्रारम्भ और समाप्ति तीर सिर चौड़ाइयों के साथ समान मोटाई वाली चार क्षैतिज रेखाएं](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**जब आकृतियाँ 움직ती हैं तो मैं कैसे सुनिश्चित करूँ कि रेखा उनसे जुड़ी रहे?**

एक [कनेक्टर](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) का उपयोग करें और [उसके अंत बिंदुओं को आकृतियों से जोड़ें](/slides/hi/java/connector/). एक सादा रेखा आकृतियों के 움직ने पर अपनी जगह बनी रहती है।

**जब कोई रेखा थीम सेटिंग्स को विरासत में लेती है तो PowerPoint द्वारा दिखाए गए रेखा फॉर्मेटिंग को मैं कैसे पढ़ूँ?**

इन [प्रभावी गुण](/slides/hi/java/shape-effective-properties/) को पढ़ें। [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) आपको हल किए गए स्ट्रोक सेटिंग्स देता है, और [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) आपको हल किए गए फ़ाइल सेटिंग्स देता है।

**क्या मैं उपयोगकर्ताओं को रेखा को स्थानांतरित या आकार बदलने से रोक सकता हूँ?**

हाँ। [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) का उपयोग करके [गतिविधि, आकार बदलने, या दोनों को लॉक करें](/slides/hi/java/applying-protection-to-presentation/).