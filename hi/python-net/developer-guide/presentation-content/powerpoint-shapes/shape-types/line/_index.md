---
title: Python में प्रस्तुतियों में लाइन आकार जोड़ें
linktitle: लाइन
type: docs
weight: 50
url: /hi/python-net/line/
keywords:
- रेखा
- रेखा बनाएं
- रेखा जोड़ें
- सादा रेखा
- रेखा कॉन्फ़िगर करें
- रेखा को अनुकूलित करें
- डैश शैली
- तीर टिप
- PowerPoint
- प्रस्तुति
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET के साथ Python में PowerPoint स्लाइड्स में क्षैतिज रेखाएँ और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग, और तीर टिप को अनुकूलित करें।"
---
## **समीक्षा**

Aspose.Slides for Python via .NET आपको PowerPoint स्लाइड्स पर रेखाएँ ड्रॉ करने और उन्हें Python में फ़ॉर्मेट करने देता है। नीचे के उदाहरण एक ही क्षैतिज रेखा का उपयोग यह दिखाने के लिए करते हैं कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और उसकी स्ट्रोक और तीर के सिरों से उसकी उपस्थिति कैसे बदलती है।

## **सादा रेखा बनाएँ**

पहली स्लाइड पर रेखा ड्रॉ करने के लिए [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) को [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) के साथ उपयोग करें। रेखा बाएँ किनारे से 50 पॉइंट और शीर्ष से 150 पॉइंट पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य ऊँचाई इसे क्षैतिज रूप से दाएँ की ओर बढ़ाती है।

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **तीर-आकार वाली रेखा बनाएं**

रेखा को शैली देने और उसके अंत बिंदुओं को स्वतंत्र रूप से सेट करने के लिए [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) का उपयोग करें। इस उदाहरण में, एक छोटा अंडाकार बाएँ छोर को चिह्नित करता है और एक लंबा त्रिकोणीय तीर दाएँ की ओर इशारा करता है। गहरा लाल स्ट्रोक 10 पॉइंट चौड़ा है, दो पतली स्ट्राइप के बीच एक मोटी स्ट्राइप और दोहरावदार डैश‑डॉट पैटर्न है।

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **तीर के सिर की चौड़ाई की तुलना**

[चौड़ाई](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) रेखा की मोटाई पॉइंट में निर्धारित करता है। प्रत्येक छोर पर, तीर के सिर की शैली आकार तय करती है, लंबाई रेखा के साथ इसका आकार निर्धारित करती है, और चौड़ाई रेखा के पार इसका आकार सेट करती है। [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) और [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) दोनों [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/) से पूर्वनिर्धारित सापेक्ष आकार लेते हैं: `NARROW`, `MEDIUM`, या `WIDE`। प्रत्येक छोर पर आप जिस दृश्यमान तीर के सिर की शैली को फ़ॉर्मेट करना चाहते हैं, उसे चुनें। `NONE` के साथ, चौड़ाई सेटिंग का उस छोर पर कोई दृश्यमान प्रभाव नहीं पड़ता।

यह उदाहरण चार 6‑पॉइंट रेखाएँ बनाता है जिनमें मध्य‑लंबाई के त्रिकोणीय तीर के सिर हैं। केवल तीर के सिर की चौड़ाई बदलती है। अंतिम रेखा एक संकीर्ण आरम्भिक तीर के सिर को विस्तृत समाप्ति तीर के सिर के साथ मिलाती है।

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

ऊपर से नीचे की ओर, PowerPoint दो संकीर्ण तीर के सिर, दो मध्यम तीर के सिर, दो विस्तृत तीर के सिर, और एक संकीर्ण बायाँ तीर के सिर जो विस्तृत दायाँ तीर के सिर के साथ जोड़ा गया है, दिखाता है।

![समान मोटाई वाली चार क्षैतिज रेखाएँ विभिन्न प्रारंभ और समाप्ति तीर के सिर की चौड़ाई के साथ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं रेखा को आकारों से जुड़ा कैसे रख सकता हूँ जब वे स्थानांतरित हों?**

एक [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) और [उसे आकारों से जोड़ें](/slides/hi/python-net/connector/) का उपयोग करें। एक साधारण रेखा आकारों के स्थानांतरित होने पर भी अपनी जगह बनी रहती है।

**जब रेखा थीम सेटिंग्स विरासत में लेती है तो PowerPoint द्वारा प्रदर्शित रेखा फ़ॉर्मेटिंग को मैं कैसे पढ़ सकता हूँ?**

[प्रभावी गुण](/slides/hi/python-net/shape-effective-properties/) पढ़ें। [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) आपको हल किए गए स्ट्रोक सेटिंग्स देता है, और [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) आपको हल किए गए भराव सेटिंग्स देता है।

**क्या मैं उपयोगकर्ताओं को रेखा को ले जाने या आकार बदलने से रोक सकता हूँ?**

हाँ। [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) का उपयोग करके [चलन, आकार बदलना या दोनों को लॉक करें](/slides/hi/python-net/applying-protection-to-presentation/)।