---
title: Python via Java के माध्यम से प्रस्तुतियों में रेखा आकार जोड़ें
linktitle: रेखा
type: docs
weight: 50
url: /hi/python-java/line/
keywords:
- रेखा
- रेखा बनाएं
- रेखा जोड़ें
- साधारण रेखा
- रेखा को कॉन्फ़िगर करें
- रेखा को अनुकूलित करें
- डैश शैली
- तीर सिर
- PowerPoint
- प्रस्तुति
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via Java के साथ Python में PowerPoint स्लाइड्स में क्षैतिज रेखाएं और तीर जोड़ें। रेखा की चौड़ाई, डैश पैटर्न, रंग और तीर सिर को अनुकूलित करें।"
---
## **अवलोकन**

Aspose.Slides for Python via Java आपको PowerPoint स्लाइड्स पर लाइनों को ड्रॉ करने और उन्हें Python में फॉर्मेट करने की सुविधा देता है। नीचे दिए गए उदाहरण एक ही क्षैतिज लाइन का उपयोग करते हैं यह दिखाने के लिए कि उसकी स्थिति और लंबाई कैसे सेट की जाती है और उसकी स्ट्रोक और एरोहेड्स उसकी उपस्थिति को कैसे बदलते हैं।

## **सादा लाइन बनाएं**

पहली स्लाइड पर लाइन ड्रॉ करने के लिए [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) के साथ [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) का उपयोग करें। लाइन बाएं किनारे से 50 पॉइंट और शीर्ष से 150 पॉइंट पर शुरू होती है। 300 पॉइंट की चौड़ाई और शून्य की ऊँचाई इसे क्षैतिज रूप से दाईं ओर फैलाती है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **तीर-आकार वाली लाइन बनाएं**

लाइन को स्टाइल करने और उसके एंडपॉइंट्स को स्वतंत्र रूप से सेट करने के लिए [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) का उपयोग करें। इस उदाहरण में, बाएं अंत को एक छोटा अंडाकार चिह्नित करता है और दाएं अंत को एक लंबा त्रिकोणीय तीर-हेड दिखाता है। मारून स्ट्रोक 10 पॉइंट चौड़ा है, दो पतली पट्टियों के बीच एक मोटी पट्टी और एक दोहराता हुआ डैश-डॉट पैटर्न है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **एरोहेड चौड़ाइयों की तुलना**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) लाइन की मोटाई को पॉइंट्स में सेट करता है। प्रत्येक अंत पर, एरोहेड स्टाइल आकार निर्धारित करता है, लंबाई लाइन के साथ इसकी आकार तय करती है, और चौड़ाई लाइन के परे उसकी आकार तय करती है। [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) और [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) प्रत्येक पूर्वनिर्धारित सापेक्ष आकार लेते हैं [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, या `Wide`। प्रत्येक अंत पर एक दिखाई देने वाला एरोहेड स्टाइल चुनें जिसे आप फॉर्मेट करना चाहते हैं। `None` होने पर, उस अंत पर चौड़ाई सेटिंग का कोई दृश्य प्रभाव नहीं होगा।

यह उदाहरण मध्यम-लंबाई के त्रिकोणीय एरोहेड के साथ चार 6‑पॉइंट लाइनों को बनाता है। केवल एरोहेड की चौड़ाइयां बदलती हैं। अंतिम लाइन एक संकीर्ण प्रारंभिक एरोहेड को विस्तृत समाप्ति एरोहेड के साथ जोड़ती है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

ऊपर से नीचे तक, PowerPoint दो संकीर्ण एरोहेड, दो मध्यम एरोहेड, दो विस्तृत एरोहेड, और एक संकीर्ण बायाँ एरोहेड जो विस्तृत दायाँ एरोहेड के साथ जोड़ा गया है, दिखाता है।

![भिन्न प्रारंभिक और समाप्ति एरोहेड चौड़ाइयों के साथ समान मोटाई वाली चार क्षैतिज रेखाएँ](arrowhead-widths.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**मैं कैसे सुनिश्चित करूँ कि लाइन शैप्स के साथ जुड़ी रहे जब वे हिलें?**  
[Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) और [इसके अंत बिंदुओं को शैप्स से संलग्न करें](/slides/hi/python-java/connector/) का उपयोग करें। एक साधारण लाइन आकारों के हिलने पर अपनी जगह बनी रहती है।

**मैं कैसे पढ़ सकता हूँ वह लाइन फ़ॉर्मेटिंग जो PowerPoint दिखाता है जब लाइन थीम सेटिंग्स को विरासत में प्राप्त करती है?**  
[प्रभावी गुण](/slides/hi/python-java/shape-effective-properties/) पढ़ें। [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) हल किए गए स्ट्रोक सेटिंग्स लौटाता है, जिसमें प्रभावी फ़िल सेटिंग्स भी शामिल हैं।

**क्या मैं उपयोगकर्ताओं को लाइन को हिलाने या आकार बदलने से रोक सकता हूँ?**  
हाँ। [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) का उपयोग करके [हिलाना, आकार बदलना, या दोनों को लॉक करें](/slides/hi/python-java/applying-protection-to-presentation/)।