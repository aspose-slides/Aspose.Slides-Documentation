---
title: एंड्रॉइड पर प्रस्तुतियों में लाइन आकार जोड़ें
linktitle: लाइन
type: docs
weight: 50
url: /hi/androidjava/line/
aliases:
  - /hi/androidjava/Line/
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
- Android
- Java
- Aspose.Slides
description: "एंड्रॉइड पर Aspose.Slides for Android via Java के साथ PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग, और तीर‑सिर को अनुकूलित करें।"
---
## **परिचय**

Aspose.Slides for Android via Java आपको PowerPoint स्लाइड्स पर रेखाएँ खींचने और उन्हें Java में स्वरूपित करने की अनुमति देता है। नीचे के उदाहरण एक ही क्षैतिज रेखा का उपयोग करते हैं यह दिखाने के लिए कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और उसकी स्ट्रोक और तीर‑सिरों से उसका रूप कैसे बदलता है।

## **एक साधारण रेखा बनाएं**

Use [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) with [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) to draw a line on the first slide. The line starts 50 points from the left edge and 150 points from the top. A width of 300 points and a height of zero make it extend horizontally to the right.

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

## **तीर‑आकार वाली रेखा बनाएं**

Use [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) to style the line and set its endpoints independently. In this example, a short oval marks the left end and a long triangular arrowhead points to the right. The maroon stroke is 10 points wide, with a thick stripe between two thin stripes and a repeating dash-dot pattern.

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

## **तीर‑सिर की चौड़ाई की तुलना करें**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) रेखा की मोटाई को बिंदुओं में सेट करता है। प्रत्येक छोर पर, तीर‑सिर शैली आकार निर्धारित करती है, लंबाई रेखा के साथ उसका आकार तय करती है, और चौड़ाई रेखा के पार उसका आकार तय करती है। [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) और [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) प्रत्येक [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/) से एक पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `Narrow`, `Medium`, या `Wide`। प्रत्येक छोर पर आप जिस तीर‑सिर शैली को स्वरूपित करना चाहते हैं उसे चुनें। `None` के साथ, उस छोर पर चौड़ाई सेटिंग का कोई दिखने वाला प्रभाव नहीं होता।

यह उदाहरण चार 6‑बिंदु रेखाएँ बनाता है जिनमें मध्यम‑लंबाई के त्रिकोणीय तीर‑सिर होते हैं। केवल तीर‑सिर की चौड़ाइयाँ बदलती हैं। अंतिम रेखा शुरूआती संकरी तीर‑सिर को समाप्ति चौड़ी तीर‑सिर के साथ जोड़ती है।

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

ऊपर से नीचे तक, PowerPoint दो संकरी तीर‑सिर, दो मध्यम तीर‑सिर, दो चौड़ी तीर‑सिर, और एक संकरी बाएँ तीर‑सिर के साथ चौड़ी दाएँ तीर‑सिर दिखाता है।

![विभिन्न प्रारम्भ और समाप्ति तीर‑सिर चौडाइयों वाली समान मोटाई की चार क्षैतिज रेखाएँ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं कैसे सुनिश्चित करूँ कि रेखा आकृतियों से जुड़ी रहे जब वे हिलें?**

Use a [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) and [attach its endpoints to the shapes](/slides/hi/androidjava/connector/). A plain line stays in place when the shapes move.

**मैं कैसे पढ़ूँ वह रेखा फ़ॉर्मेटिंग जो PowerPoint दिखाता है जब रेखा थीम सेटिंग्स को विरासत में लेती है?**

Read the [effective properties](/slides/hi/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) gives you the resolved stroke settings, and [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) gives you the resolved fill settings.

**क्या मैं उपयोगकर्ताओं को रेखा को स्थानांतरित या आकार बदलने से रोक सकता हूँ?**

Yes. Use [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) to [lock movement, resizing, or both](/slides/hi/androidjava/applying-protection-to-presentation/).