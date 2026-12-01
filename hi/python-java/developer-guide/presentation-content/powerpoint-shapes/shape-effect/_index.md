---
title: Python via Java का उपयोग करके प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/python-java/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- परावर्तन प्रभाव
- ग्लो प्रभाव
- नरम किनारा प्रभाव
- प्रभाव स्वरूप
- PowerPoint
- प्रस्तुति
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java का उपयोग करके उन्नत आकार प्रभावों के साथ अपने PPT और PPTX फ़ाइलों को परिवर्तित करें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड बनाएं।"
---
## **परिचय**

जबकि PowerPoint में प्रभावों का उपयोग किसी आकार को प्रमुख बनाने के लिए किया जा सकता है, वे [भरण](/slides/hi/python-java/shape-formatting/#gradient-fill) या outlines से अलग हैं। PowerPoint प्रभावों का उपयोग करके आप किसी आकार पर विश्वसनीय प्रतिबिंब बना सकते हैं, आकार की चमक फैलाने आदि।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह प्रभाव प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप किसी आकार पर एक या अधिक प्रभाव लागू कर सकते हैं।

कुछ प्रभाव संयोजन अन्य की तुलना में बेहतर दिखते हैं। इस कारण से, PowerPoint **Preset** के तहत विकल्प प्रदान करता है। Preset विकल्प दो या अधिक प्रभावों के उन संयोजनों को कहते हैं जो देखे जाने पर अच्छे लगते हैं। इस प्रकार, एक प्रीसैट चुनकर आपको विभिन्न प्रभावों को आज़माने या मिलाने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) क्लास के तहत प्रॉपर्टीज़ और मेथड्स प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर समान प्रभाव लागू करने की अनुमति देता है।

## **छाया प्रभाव लागू करें**

Aspose.Slides for Python via Java आकारों के लिए बाहरी और भीतरी छाया का समर्थन करता है। आप उनके रंग, दिशा, दूरी और ब्लर त्रिज्या को अपनी प्रस्तुति के डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

एक बाहरी छाया का उपयोग करके कार्ड या पैनल को स्लाइड पृष्ठभूमि के खिलाफ प्रमुख बनाएँ। छाया आकार की किनारों से बाहर तक फैली होती है, जिससे ऐसा प्रतीत होता है कि आकार स्लाइड से उठाकर रखा गया है। इसके रंग, दिशा, दूरी और ब्लर त्रिज्या को टेम्पलेट की रोशनी और शैली के अनुसार समायोजित करें।

यह Python कोड दिखाता है कि कैसे [बाहरी छाया प्रभाव](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) को आयत पर लागू किया जाए:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![छाया प्रभाव](shadow_effect.png)

#### **जब कोई आकार घुमता है तो छाया दिशा को नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी छाया आकार के साथ घुमती है। विभिन्न घूर्णन वाले आकारों को एक ही दिशा से प्रकाशित दिखाने के लिए, `False` के साथ [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) को कॉल करें और उनके छायाओं को समान दिशा देने के लिये [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) का उपयोग करें।

उदाहरण दो नीले तीर बनाता है जिनकी ग्रे छाया 42 पॉइंट दाएँ (0°) पर स्थित है। इसके बाद स्लाइड को डुप्लिकेट किया जाता है और दोनों तीरों को 90° क्लॉकवाइज़ घुमाया जाता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

दूसरी स्लाइड पर, बायें तीर की छाया नीचे की ओर गिरती है, जबकि दाएँ तीर की छाया अभी भी दाएँ की ओर रहती है। दोनों छायाओं की कॉन्फ़िगर्ड दिशा 0° ही रहती है।

![90° घूर्णन से पहले और बाद में PowerPoint रेंडरिंग। दोनों छायाएँ दाएँ से शुरू होती हैं। घूर्णन के बाद, बायें तीर के नीचे छाया आती है और दाएँ तीर के दाएँ बनी रहती है।](arrow-shadow-rotation.png)

### **भीतर की छाया लागू करें**

जब आप किसी टेम्पलेट के दृश्य स्टाइल को दोहराते हैं, तो कार्ड या पैनल को गहरी दिखाने के लिए भीतरी छाया का उपयोग करें। बाहरी छाया आकार के बाहर तक फैलती है और उठी हुई दिखती है, जबकि भीतरी छाया उसके किनारों के अंदर की ओर छायाएँ बनाती है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) द्वारा लौटाए गए छाया को कॉन्फ़़िगर करें। बड़ी ब्लर त्रिज्या मान अधिक मुलायम किनारे बनाते हैं।

यह Python उदाहरण एक हल्के नीले कार्ड को गहरे ग्रे भीतरी छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है। छाया दिशा 225 डिग्री, दूरी 7 पॉइंट, और ब्लर त्रिज्या 6 पॉइंट है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![भीतर की छाया के साथ हल्का नीला आयत](inner_shadow_effect.png)

भीतर की छाया हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) को कॉल करें।

### **एक प्रीसैट छाया लागू करें, बदलें, और हटाएँ**

[enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) को कॉल करें, फिर [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) का उपयोग करके एक [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए, समान आकार पर प्रीसैट को बदलें। छाया को हटाने हेतु [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) को कॉल करें, जिससे भरण और रूपरेखा बरकरार रहेगी।

उदाहरण प्रत्येक चरण में आयत को क्लोन करता है ताकि आप एक ही स्लाइड पर चारों स्थितियों की तुलना बगल‑बगल कर सकें। दोनों छायाएँ 10 पॉइंट से ऑफ़सेट हैं। 225° दिशा पहली छाया को आयत के ऊपर‑बाएँ रखती है। 45° दिशा दूसरी छाया को नीचे‑दाएँ रखती है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| मूल | पहला प्रीसैट | दूसरा प्रीसैट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपरी बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![निचला दायाँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **परावर्तन प्रभाव लागू करें**

Aspose.Slides for Python via Java में परावर्तन प्रभाव लागू करने के लिये आप आकारों पर प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव आपके प्रस्तुतियों को अधिक परिष्कृत और आकर्षक बनाता है। सरल कोड के साथ इसे लागू करना आसान है, जिससे कई तत्वों पर स्थिर डिजाइन जल्दी से लागू हो सकता है।

यह Python कोड दिखाता है कि कैसे [परावर्तन प्रभाव](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) को आकार पर लागू किया जाए:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![परावर्तन प्रभाव](reflection_effect.png)

### **परावर्तन फेड को नियंत्रित करें**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) और [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) यह निर्दिष्ट करते हैं कि फेड कहाँ से शुरू और समाप्त होती है, ग्रेडिएंट की दूरी के प्रतिशत के रूप में। [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) और [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) यह निर्धारित करते हैं कि उन स्थितियों पर परावर्तन कितना अपारदर्शी है। उदाहरण के लिये, 0% और 50% स्थितियों और क्रमशः 80% तथा 0% अपारदर्शिता के साथ, परावर्तन 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के मध्य में पूरी तरह पारदर्शी हो जाता है।

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) वह कोण निर्धारित करता है जिससे परावर्तन आकार से ऑफ़सेट होता है। [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) वह कोण निर्धारित करता है जिस दिशा में अपारदर्शिता बदलती है। उदाहरण सभी पाँच परावर्तन को उनके आयतों के नीचे रखता है तथा स्केल, दूरी और ब्लर को समान रखता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # प्रारंभ स्थिति (%), समाप्ति स्थिति (%), प्रारंभ अपारदर्शिता (%), समाप्ति अपारदर्शिता (%), फेड कोण (डिग्री)।
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![एक पंक्ति में पाँच लेबल वाले आयत। पहले चार परावर्तन नीचे की ओर फेड होते हैं और अंतिम दाएँ की ओर फेड होता है।](reflection_fade.png)

चित्र में बाएँ से दाएँ तक पाँच सेटिंग दिखाए गए हैं।

- **बेसलाइन.** अपारदर्शिता 80% से 0% तक पूरी परावर्तन की ऊँचाई पर घटती है।
- **बाद में शुरू.** ऊपर का आधा भाग 80% अपारदर्शिता पर बना रहता है। फेड मध्य में शुरू होती है।
- **पहले समाप्त.** परावर्तन आधी ऊँचाई पर 0% अपारदर्शिता प्राप्त करता है, नीचे का भाग पारदर्शी हो जाता है।
- **विभिन्न अपारदर्शिताएँ.** फेड पूरी ऊँचाई पर फैलती है, 50% अपारदर्शिता से शुरू होते हुए 25% पर समाप्त होती है, इसलिए निचला किनारा दृश्यमान रहता है।
- **क्षैतिज फेड.** अंतिम आयत को बाएँ सबसे बारीक बेसलाइन से तुलना करें। दोनों परावर्तन 90° नीचे की दिशा में ऑफ़सेट हैं। फेड का कोण 90° से 0° करने पर ग्रेडिएंट दाएँ की ओर बदल जाता है।

## **ग्लो प्रभाव लागू करें**

Aspose.Slides for Python via Java में किसी आकार पर ग्लो प्रभाव लागू करने के लिये आप आकारों के चारों ओर एक नरम, चमकीला प्रकाश जोड़ सकते हैं, रंग और आकार जैसी प्रॉपर्टीज़ को समायोजित कर सकते हैं। यह प्रभाव आकारों को प्रमुख बनाता है और आपके प्रस्तुतियों में आकर्षक दृश्य तत्व जोड़ता है। न्यूनतम कोड के साथ इसे लागू करना आसान है, जिससे आपकी स्लाइड्स का समग्र स्वरूप बेहतर होता है।

यह Python कोड दिखाता है कि कैसे [ग्लो प्रभाव](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) को आकार पर लागू किया जाए:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![ग्लो प्रभाव](glow_effect.png)

## **सॉफ्ट एजेस प्रभाव लागू करें**

Aspose.Slides for Python via Java में सॉफ्ट एजेस प्रभाव लागू करने से आप किसी आकार की किनारों के आसपास एक मुलायम, धुंधला संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत लुक देता है, ऐसा डिज़ाइन जो हल्की, नरम उपस्थिति की आवश्यकता रखता है, उसके लिये आदर्श है। आप विभिन्न आकारों में इच्छित प्रभाव प्राप्त करने के लिये त्रिज्या जैसे पैरामीटर को आसानी से समायोजित कर सकते हैं।

यह Python कोड दिखाता है कि कैसे [सॉफ्ट एजेस प्रभाव](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) को आकार पर लागू किया जाए:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![सॉफ्ट एजेस प्रभाव](soft_edges_effect.png)

## **ब्लर प्रभाव लागू करें**

आकार ब्लर का उपयोग करके आप आकार की भरावट और रूपरेखा को नरम कर सकते हैं जबकि आकार को संपादन योग्य बनाए रखते हैं। आकार के इफ़ेक्ट फ़ॉर्मेट पर [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) को कॉल करें। त्रिज्या पॉइंट में मापी जाती है (1/72 इंच): एक गैर‑नकारात्मक मान उपयोग करें, बड़ी मान अधिक तीव्र ब्लर देती हैं। शून्य त्रिज्या रहने पर दिखावट अपरिवर्तित रहती है।

[getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) सेटिंग प्रभाव की दृश्य सीमाओं को नियंत्रित करती है। `False` होने पर ब्लर मूल पेंट की सीमाओं (रूपरेखा सहित) तक सीमित रहता है। `True` होने पर ब्लर इन सीमाओं से बाहर तक बढ़ सकता है। दोनों सेटिंग्स आकार की स्थिति या आयामों को नहीं बदलतीं।

नीचे दिखाए गए तुलना में पूरे समय समान भरावट, रूपरेखा और आकार आयाम रखे गए हैं। शीर्ष पंक्ति में `grow = False` उपयोग किया गया है; नीचे की पंक्ति में `grow = True`।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर त्रिज्या, grow अक्षम और सक्षम के साथ](shape_blur_comparison.png)

यह Python उदाहरण एक नारंगी आयत को गहरी नीली रूपरेखा के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, फिर वही आयत को फिर से [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) कॉल करके 15‑पॉइंट ब्लर में अपडेट करता है। दोनों ब्लर स्थितियों को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) को कॉल करके ब्लर‑रहित आकार को सहेजता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

आकार ब्लर भरावट और रूपरेखा दोनों को एक साथ प्रभावित करता है। सॉफ्ट एजेस प्रभाव आकार के किनारों को फेड करता है, जबकि छाया ब्लर केवल छाया को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन प्रभाव इमेज कंटेंट पर कार्य करते हैं; यह उदाहरण आकार को इमेज में बदलें बिना सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक आकार की [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) मेथड उसके बेस फिल सेटिंग्स लौटाती है। द्वितीयक फिल जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) को कॉल करें। ओवरले को प्राप्त करने के लिये [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) को कॉल करके प्राप्त ओवरले पर [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) का प्रयोग करके ओवरले का रंग सेट करें। उसका [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) मान लेता है जो दो फ़िल्स के संयोजन को नियंत्रित करता है।

उदाहरण तुलना के लिये मूल नीला आयत रखता है। एक कॉपी पर ठोस कोरल ओवरले लागू किया जाता है, फिर अगले कॉपी पर केवल ब्लेंड मोड बदला जाता है। अंतिम कॉपी पर [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) ओवरले को हटाता है जिससे बेस फिल प्रदर्शित हो जाता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

PowerPoint में, `Multiply` नीले आयत को गहरा करता है और `Screen` उसे उज्ज्वल बनाता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान दिखती है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से उज्ज्वल, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई प्रभाव लगा सकता हूँ?**

हाँ, आप एक ही आकार पर शैडो, परावर्तन और ग्लो जैसे विभिन्न प्रभावों को मिलाकर अधिक गतिशील रूप‑रचना बना सकते हैं।

**मैं किन आकारों पर प्रभाव लगा सकता हूँ?**

आप विभिन्न प्रकार के आकारों पर प्रभाव लगा सकते हैं, जिनमें ऑटॉशेप, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट आदि शामिल हैं।

**क्या मैं समूहबद्ध आकारों पर भी प्रभाव लगा सकता हूँ?**

हाँ, आप समूहबद्ध आकारों पर प्रभाव लगा सकते हैं। प्रभाव पूरे समूह पर लागू होगा।