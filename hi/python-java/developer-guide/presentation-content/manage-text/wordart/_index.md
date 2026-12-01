---
title: Python के माध्यम से Java में WordArt प्रभाव बनाएं और लागू करें
linktitle: WordArt
type: docs
weight: 110
url: /hi/python-java/wordart/
keywords:
- WordArt
- WordArt बनाएं
- WordArt टेम्प्लेट
- WordArt प्रभाव
- छाया प्रभाव
- परावर्तन प्रभाव
- चमक प्रभाव
- WordArt रूपांतरण
- 3D प्रभाव
- बाहरी छाया प्रभाव
- आंतरिक छाया प्रभाव
- PowerPoint
- प्रस्तुति
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java में WordArt प्रभाव बनाएं और अनुकूलित करें। यह चरण-दर-चरण मार्गदर्शिका डेवलपर्स को Python via Java में पेशेवर टेक्स्ट के साथ प्रस्तुतियों को बेहतर बनाने में मदद करती है।"
---
## **सारांश**

WordArt प्रभाव आपको पाठ को भराव, रूपरेखा, छायाएँ, प्रतिबिंब, चमक, रूपांतरण और 3D स्वरूपण के साथ स्टाइल करने देते हैं। यह लेख PowerPoint प्रस्तुतियों में Aspose.Slides for Python via Java का उपयोग करके, बिना Microsoft Office स्थापित किए, इन प्रभावों को बनाने और अनुकूलित करने के तरीके को समझाता है।

## **एक सरल WordArt टेम्प्लेट बनाएं और इसे पाठ पर लागू करें**

निम्न उदाहरण टेक्स्ट, फ़ॉन्ट, पैटर्न फ़िल और रूपरेखा सेट करके एक सरल WordArt शैली बनाते हैं।

प्रत्येक उदाहरण एक नई प्रस्तुति बनाता है और उसकी पहली स्लाइड में एक आयत जोड़ता है; कोई इनपुट फ़ाइल आवश्यक नहीं है। पहला उदाहरण टेक्स्ट को "Aspose.Slides" पर सेट करता है। आकार की स्थिति और आयाम पॉइंट में मापे जाते हैं:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)
    text_frame = auto_shape.getTextFrame()

    portion = text_frame.getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
finally:
    presentation.dispose()
```

फ़ॉन्ट को Arial Black, 36 पॉइंट पर सेट करके स्वरूपण को अधिक स्पष्ट बनाएं:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)
finally:
    presentation.dispose()
```

[SmallGrid](https://reference.aspose.com/slides/python-java/aspose.slides/patternstyle/#SmallGrid) पैटर्न को गहरे नारंगी फ़ोरग्राउंड और सफ़ेद बैकग्राउंड के साथ लागू करें, फिर 1 पॉइंट चौड़ाई वाली काली टेक्स्ट आउटलाइन जोड़ें:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, FontData, PatternStyle, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getFillFormat().setFillType(FillType.Pattern)
    dark_orange = Color(255, 140, 0)
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(dark_orange)
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(Color.WHITE)
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(PatternStyle.SmallGrid)

    portion.getPortionFormat().getLineFormat().setWidth(1)
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(FillType.Solid)
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK)
finally:
    presentation.dispose()
```

परिणामस्वरूप टेक्स्ट:

![सरल WordArt टेम्प्लेट](WordArt_template.png)

## **अन्य WordArt प्रभाव लागू करें**

निम्न उदाहरण दर्शाते हैं कि कैसे छायाएँ, प्रतिबिंब, चमक, रूपांतरण और 3D प्रभाव पाठ पर लागू किए जाएँ।

### **बाहरी छाया प्रभाव लागू करें**

बाहरी छाया पाठ के पीछे छाया रखकर गहराई जोड़ती है। आप इसका रंग, दिशा, दूरी, ब्लर त्रिज्या, स्केल और स्क्यून कस्टमाइज़ कर सकते हैं।

यह उदाहरण [enableOuterShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableOuterShadowEffect) को कॉल करता है और 4‑पॉइंट ब्लर त्रिज्या, 230‑डिग्री दिशा और 30‑पॉइंट दूरी वाली काली छाया सेट करता है। स्केल मान 100 छाया के आकार को बरकरार रखते हैं, जबकि क्षैतिज स्क्यून इसे 20‑डिग्री झुकाता है। अल्फा ट्रांसफ़ॉर्म इसकी अपारदर्शिता को 32 % पर सेट करता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ColorTransformOperation, FontData, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect()
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.BLACK)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0)
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.32)
finally:
    presentation.dispose()
```

परिणामस्वरूप टेक्स्ट:

![बाहरी छाया प्रभाव](outer_shadow_effect.png)

{{% alert color="info" title="नोट" %}}
- जब बाहरी और प्रीसेट छायाएँ साथ में उपयोग की जाती हैं, तो केवल बाहरी छाया लागू होती है।
- यदि बाहरी और आंतरिक छायाएँ एक साथ उपयोग की जाती हैं, तो प्रभाव का परिणाम PowerPoint संस्करण पर निर्भर करता है। उदाहरण के लिए, PowerPoint 2013 में प्रभाव दो गुना हो जाता है, जबकि PowerPoint 2007 में केवल बाहरी छाया लागू होती है।
{{% /alert %}}

### **परावर्तन प्रभाव लागू करें**

परावर्तन पाठ की एक प्रतिबिंबित प्रति बनाता है। स्थिति, स्केल, ब्लर और अपारदर्शिता को समायोजित करके आप इसकी उपस्थिति नियंत्रित कर सकते हैं।

यह उदाहरण [enableReflectionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableReflectionEffect) को कॉल करता है और -100 % स्केल के साथ परावर्तन को लंबवत फ्लिप करता है। यह 0.5‑पॉइंट ब्लर त्रिज्या और 4.72‑पॉइंट दूरी का उपयोग करता है। अपारदर्शिता 60 % से 0.9 % तक घटती है जब परावर्तन की स्थिति 0 % से 60 % तक होती है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, RectangleAlignment, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect()
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(0)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(60)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(60)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(0.9)
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.BottomLeft)
finally:
    presentation.dispose()
```

परिणामस्वरूप टेक्स्ट:

![परावर्तन प्रभाव](reflection_effect.png)

ग्रेडिएंट स्थितियों, अपारदर्शिता मानों और फेड एंगल की दृश्य तुलना के लिए देखें [Control the Reflection Fade](/slides/hi/python-java/shape-effect/#control-the-reflection-fade)।

### **चमक प्रभाव लागू करें**

चमक पाठ के चारों ओर एक मुलायम रंगीन रूपरेखा जोड़ती है। प्रभाव को नियंत्रित करने के लिए आप इसका रंग, अपारदर्शिता और त्रिज्या समायोजित कर सकते हैं।

यह उदाहरण [enableGlowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableGlowEffect) को कॉल करता है और 54 % अपारदर्शिता तथा 7 पॉइंट त्रिज्या के साथ लाल चमक लागू करता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ColorTransformOperation, FontData, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    portion = auto_shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.setText("Aspose.Slides")
    font = FontData("Arial Black")
    portion.getPortionFormat().setLatinFont(font)
    portion.getPortionFormat().setFontHeight(36)

    portion.getPortionFormat().getEffectFormat().enableGlowEffect()
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(Color.RED)
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.54)
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7)
finally:
    presentation.dispose()
```

परिणामस्वरूप टेक्स्ट:

![चमक प्रभाव](glow_effect.png)

### **WordArt रूपांतरण लागू करें**

WordArt रूपांतरण पाठ के ब्लॉक को मोड़ते, खींचते या विकृत करते हैं।

[setTransform](https://reference.aspose.com/slides/python-java/aspose.slides/textframeformat/#setTransform) को [ArchUpPour](https://reference.aspose.com/slides/python-java/aspose.slides/textshapetype/#ArchUpPour) पर सेट करें ताकि पूरे टेक्स्ट फ्रेम को ऊपर की ओर मोड़ा जा सके:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, ShapeType, TextShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)

    text_frame = auto_shape.getTextFrame()
    text_frame.setText("Aspose.Slides")
    text_frame.getTextFrameFormat().setTransform(TextShapeType.ArchUpPour)
finally:
    presentation.dispose()
```

परिणामस्वरूप टेक्स्ट:

![WordArt रूपांतरण](transform_effect.png)

{{% alert color="info" title="नोट" %}}
Aspose.Slides for Python via Java पूर्वनिर्धारित [transformation types](https://reference.aspose.com/slides/python-java/aspose.slides/textshapetype/) प्रदान करता है।
{{% /alert %}}

### **आकार और पाठ पर 3D प्रभाव लागू करें**

आप आकार या उसके पाठ पर 3D प्रभाव लागू कर सकते हैं। बीवल, एक्सट्रूज़न, लाइटिंग और कैमरा सेटिंग्स परिणामस्वरूप दृश्य को नियंत्रित करते हैं।

निम्न उदाहरण [ThreeDFormat](https://reference.aspose.com/slides/python-java/aspose.slides/threedformat/) का उपयोग करके आयत में गोलाकार बीवेल, नारंगी एक्सट्रूज़न और गहरा लाल कंटूर जोड़ता है। बीवल आयाम, एक्सट्रूज़न ऊँचाई, कंटूर चौड़ाई और गहराई पॉइंट में मापी जाती है। प्लास्टिक सामग्री, Z‑अक्ष के चारों ओर 40‑डिग्री घुमाई गई संतुलित लाइटिंग और परिप्रेक्षित कैमरा इसकी उपस्थिति निर्धारित करते हैं:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BevelPresetType, CameraPresetType, LightRigPresetType, LightingDirection, MaterialPresetType, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)
    auto_shape.getTextFrame().setText("Aspose.Slides")

    auto_shape.getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle)
    auto_shape.getThreeDFormat().getBevelBottom().setHeight(10.5)
    auto_shape.getThreeDFormat().getBevelBottom().setWidth(10.5)

    auto_shape.getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle)
    auto_shape.getThreeDFormat().getBevelTop().setHeight(12.5)
    auto_shape.getThreeDFormat().getBevelTop().setWidth(11)

    orange = Color(255, 165, 0)
    auto_shape.getThreeDFormat().getExtrusionColor().setColor(orange)
    auto_shape.getThreeDFormat().setExtrusionHeight(6)

    dark_red = Color(139, 0, 0)
    auto_shape.getThreeDFormat().getContourColor().setColor(dark_red)
    auto_shape.getThreeDFormat().setContourWidth(1.5)

    auto_shape.getThreeDFormat().setDepth(3)

    auto_shape.getThreeDFormat().setMaterial(MaterialPresetType.Plastic)

    auto_shape.getThreeDFormat().getLightRig().setDirection(LightingDirection.Top)
    auto_shape.getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced)
    auto_shape.getThreeDFormat().getLightRig().setRotation(0, 0, 40)

    auto_shape.getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing)
finally:
    presentation.dispose()
```

परिणामस्वरूप आकार:

![आकार 3D प्रभाव](shape_3D_effect.png)

यह उदाहरण [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/python-java/aspose.slides/textframeformat/#getThreeDFormat) के माध्यम से पाठ पर समान 3D स्वरूपण लागू करता है। छोटे बीवेल अक्षर किनारों को आकार देते हैं, जबकि एक्सट्रूज़न और लाइटिंग पाठ को गहराई देती हैं:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BevelPresetType, CameraPresetType, LightRigPresetType, LightingDirection, MaterialPresetType, Presentation, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    auto_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200)
    text_frame = auto_shape.getTextFrame()
    text_frame.setText("Aspose.Slides")

    text_frame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5)

    text_frame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4)
    text_frame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4)

    orange = Color(255, 165, 0)
    text_frame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange)
    text_frame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6)

    dark_red = Color(139, 0, 0)
    text_frame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(dark_red)
    text_frame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5)

    text_frame.getTextFrameFormat().getThreeDFormat().setDepth(3)

    text_frame.getTextFrameFormat().getThreeDFormat().setMaterial(MaterialPresetType.Plastic)

    text_frame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(LightingDirection.Top)
    text_frame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced)
    text_frame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40)

    text_frame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing)
finally:
    presentation.dispose()
```

परिणामस्वरूप टेक्स्ट:

![पाठ 3D प्रभाव](text_3D_effect.png)

{{% alert color="info" title="नोट" %}}
पाठ या उनके आकार पर 3D प्रभावों का प्रयोग—और इन प्रभावों के बीच अंतःक्रिया—विशिष्ट नियमों द्वारा नियंत्रित होती है। एक दृश्य को विचार करें जिसमें पाठ और उसका शामिल आकार दोनों हों। 3D प्रभाव में वस्तु का 3D प्रतिनिधित्व और वह दृश्य शामिल होता है जिसमें इसे रखा गया है।

- यदि दोनों आकार और पाठ के लिए दृश्य सेट किया गया है, तो आकार का दृश्य प्राथमिकता लेता है और पाठ का दृश्य अनदेखा किया जाता है।
- यदि आकार का अपना दृश्य नहीं है लेकिन उसका 3D प्रतिनिधित्व है, तो पाठ का दृश्य उपयोग किया जाता है।
- यदि आकार का कोई 3D प्रभाव नहीं है, तो इसे सपाट माना जाता है, और 3D प्रभाव केवल पाठ पर लागू होता है।

इन व्यवहारों का संबंध [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/python-java/aspose.slides/threedformat/#getLightRig) और [ThreeDFormat.getCamera](https://reference.aspose.com/slides/python-java/aspose.slides/threedformat/#getCamera) विधियों से है।
{{% /alert %}}

पाठ को सपाट और पठनीय रखने तथा उसकी आकार की 3D स्वरूपण को बनाए रखने के लिए देखें [Keep Text Flat on a 3D Shape](/slides/hi/python-java/3d-presentation/) जहाँ दोनों सेटिंग्स की तुलना और एक पूरा Python उदाहरण उपलब्ध है।

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं WordArt प्रभाव विभिन्न फ़ॉन्ट्स या लिपियों (उदा., अरबी, चीनी) के साथ उपयोग कर सकता हूँ?**

हाँ, Aspose.Slides for Python via Java Unicode का समर्थन करता है और सभी प्रमुख फ़ॉन्ट्स तथा लिपियों के साथ काम करता है। छाया, भराव, रूपरेखा जैसी WordArt प्रभाव भाषा की परवाह किए बिना लागू किए जा सकते हैं, हालांकि फ़ॉन्ट की उपलब्धता और रेंडरिंग सिस्टम फ़ॉन्ट्स पर निर्भर कर सकती है।

**क्या मैं स्लाइड मास्टर तत्वों पर WordArt प्रभाव लागू कर सकता हूँ?**

हाँ, आप मास्टर स्लाइड के आकारों, जैसे शीर्षक प्लेसहोल्डर, फुटर या बैकग्राउंड टेक्स्ट, पर WordArt प्रभाव लागू कर सकते हैं। मास्टर लेआउट में किए गए परिवर्तन सभी सम्बंधित स्लाइडों में परिलक्षित होंगे।

**क्या WordArt प्रभाव प्रस्तुति फ़ाइल के आकार को प्रभावित करते हैं?**

थोड़ा बहुत। छाया, चमक और ग्रेडिएंट भराव जैसी WordArt प्रभाव स्वरूपण मेटाडाटा जोड़ने के कारण फ़ाइल आकार को हल्का बढ़ा सकते हैं, परन्तु अंतर सामान्यतः नगण्य रहता है।

**क्या मैं प्रस्तुति को सहेजे बिना WordArt प्रभाव का परिणाम प्रीव्यू कर सकता हूँ?**

हाँ, आप [Slide.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#getImage) का उपयोग करके WordArt वाली स्लाइड्स को PNG, JPEG आदि में रेंडर कर सकते हैं, या [Shape.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getImage) से व्यक्तिगत आकारों को छवि के रूप में निकाल सकते हैं। इससे आप पूर्ण प्रस्तुति को सहेजे या निर्यात किए बिना मेमोरी या स्क्रीन पर परिणाम देख सकते हैं।