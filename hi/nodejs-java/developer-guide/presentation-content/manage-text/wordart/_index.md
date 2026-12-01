---
title: Node.js में WordArt इफ़ेक्ट्स बनाएं और लागू करें
linktitle: WordArt
type: docs
weight: 110
url: /hi/nodejs-java/wordart/
keywords:
- WordArt
- WordArt बनाएं
- WordArt टेम्प्लेट
- WordArt इफ़ेक्ट
- शैडो इफ़ेक्ट
- रिफ्लेक्शन इफ़ेक्ट
- ग्लो इफ़ेक्ट
- WordArt ट्रांसफ़ॉर्मेशन
- 3D इफ़ेक्ट
- आउटर शैडो इफ़ेक्ट
- इन्नर शैडो इफ़ेक्ट
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java में WordArt इफ़ेक्ट्स बनाएं और अनुकूलित करें। यह चरण-दर-चरण मार्गदर्शिका विकासकर्ताओं को Node.js में पेशेवर टेक्स्ट के साथ प्रस्तुतियों को बेहतर बनाने में मदद करती है।"
---
## **अवलोकन**

WordArt इफ़ेक्ट्स आपको टेक्स्ट को फ़िल्स, outlines, shadows, reflections, glow, transformations, और 3D फ़ॉर्मेटिंग के साथ स्टाइल करने की अनुमति देते हैं। यह लेख PowerPoint प्रस्तुतियों में Aspose.Slides for Node.js via Java का उपयोग करके, बिना Microsoft Office स्थापित किए, इन इफ़ेक्ट्स को बनाना और अनुकूलित करना समझाता है।

## **एक सरल WordArt टेम्पलेट बनाएं और इसे टेक्स्ट पर लागू करें**

निम्नलिखित उदाहरण टेक्स्ट, फ़ॉन्ट, पैटर्न फ़िल और outline सेट करके एक सरल WordArt शैली बनाते हैं।

प्रत्येक उदाहरण एक नई प्रस्तुति बनाता है और उसकी पहली स्लाइड में एक आयत जोड़ता है; कोई इनपुट फ़ाइल आवश्यक नहीं है। पहला उदाहरण टेक्स्ट को "Aspose.Slides" सेट करता है। आकार की स्थिति और आयाम पॉइंट्स में मापे जाते हैं:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);
    const textFrame = autoShape.getTextFrame();

    const portion = textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
} finally {
    presentation.dispose();
}
```

फ़ॉर्मेटिंग को अधिक स्पष्ट करने के लिए फ़ॉन्ट को Arial Black, 36 पॉइंट्स पर सेट करें:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);

    const portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    const font = new aspose.slides.FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);
} finally {
    presentation.dispose();
}
```

एक [SmallGrid](https://reference.aspose.com/slides/nodejs-java/aspose.slides/patternstyle/#SmallGrid) पैटर्न को डार्क ऑरेंज फ़ोरग्राउंड और सफ़ेद बैकग्राउंड के साथ लागू करें, फिर एक काले टेक्स्ट outline को 1 पॉइंट की चौड़ाई के साथ जोड़ें:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);

    const portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    const font = new aspose.slides.FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Pattern));
    const darkOrange = java.newInstanceSync("java.awt.Color", 255, 140, 0);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(darkOrange);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(java.getStaticFieldValue("java.awt.Color", "WHITE"));
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(java.newByte(aspose.slides.PatternStyle.SmallGrid));

    portion.getPortionFormat().getLineFormat().setWidth(1);
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(java.getStaticFieldValue("java.awt.Color", "BLACK"));
} finally {
    presentation.dispose();
}
```

परिणामस्वरुप टेक्स्ट:

![सरल WordArt टेम्पलेट](WordArt_template.png)

## **अन्य WordArt इफ़ेक्ट्स लागू करें**

निम्नलिखित उदाहरण दर्शाते हैं कि टेक्स्ट पर shadows, reflections, glow, transformations, और 3D इफ़ेक्ट्स कैसे लागू किए जाएँ।

### **बाहरी शैडो इफ़ेक्ट्स लागू करें**

एक outer shadow टेक्स्ट के पीछे शैडो रखकर गहराई जोड़ता है। आप इसका रंग, दिशा, दूरी, ब्लर radius, स्केल, और skew को अनुकूलित कर सकते हैं।

यह उदाहरण [enableOuterShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableOuterShadowEffect) को कॉल करता है और 4‑पॉइंट ब्लर radius, 230‑डिग्री दिशा, और 30‑पॉइंट दूरी के साथ एक काला शैडो सेट करता है। 100 के स्केल मान शैडो का आकार बनाए रखते हैं, जबकि क्षैतिज skew इसे 20 डिग्री झुकाता है। अल्फ़ा ट्रांसफ़ॉर्म इसकी अपारदर्शिता को 32% बनाता है:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);

    const portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    const font = new aspose.slides.FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect();
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(java.getStaticFieldValue("java.awt.Color", "BLACK"));
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(aspose.slides.ColorTransformOperation.SetAlpha, java.newFloat(0.32));
} finally {
    presentation.dispose();
}
```

परिणामस्वरुप टेक्स्ट:

![बाहरी शैडो इफ़ेक्ट](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}

- जब outer और preset शैडो एक साथ उपयोग किए जाते हैं, तो केवल outer शैडो लागू होता है।
- यदि outer और inner शैडो एक साथ उपयोग किए जाएँ, तो परिणामस्वरूप इफ़ेक्ट PowerPoint संस्करण पर निर्भर करता है। उदाहरण के लिए, PowerPoint 2013 में इफ़ेक्ट दो गुना हो जाता है, जबकि PowerPoint 2007 में केवल outer शैडो लागू होता है।

{{% /alert %}}

### **रिफ्लेक्शन इफ़ेक्ट्स लागू करें**

एक reflection टेक्स्ट की दर्पण जैसी प्रतिलिपि बनाता है। उसकी स्थिति, स्केल, ब्लर, और अपारदर्शिता को समायोजित करके उसकी उपस्थिति को नियंत्रित किया जा सकता है।

यह उदाहरण [enableReflectionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableReflectionEffect) को कॉल करता है और -100% स्केल के साथ reflection को लंबवत फ़्लिप करता है। यह 0.5‑पॉइंट ब्लर radius और 4.72‑पॉइंट दूरी का उपयोग करता है। अपारदर्शिता 60% से 0.9% तक घटती है, जो positions 0% और 60% के बीच reflection पर लागू होती है:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);

    const portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    const font = new aspose.slides.FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect();
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(java.newFloat(0));
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(java.newFloat(60));
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(java.newFloat(60));
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(java.newFloat(0.9));
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.BottomLeft));
} finally {
    presentation.dispose();
}
```

![रिफ्लेक्शन इफ़ेक्ट](reflection_effect.png)

ग्रेडिएंट स्थितियों, अपारदर्शिता मानों, और फ़ेड एंगल्स की दृश्य तुलना के लिए देखें [रिफ्लेक्शन फ़ेड को नियंत्रित करें](/slides/hi/nodejs-java/shape-effect/#control-the-reflection-fade).

### **ग्लो इफ़ेक्ट्स लागू करें**

एक glow टेक्स्ट के चारों ओर एक नरम रंगीन outline जोड़ता है। इफ़ेक्ट को नियंत्रित करने के लिए उसके रंग, अपारदर्शिता, और radius को समायोजित करें।

यह उदाहरण [enableGlowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableGlowEffect) को कॉल करता है और 54% अपारदर्शिता और 7 पॉइंट्स radius वाले लाल glow को लागू करता है:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);

    const portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    const font = new aspose.slides.FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableGlowEffect();
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(aspose.slides.ColorTransformOperation.SetAlpha, java.newFloat(0.54));
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7);
} finally {
    presentation.dispose();
}
```

![ग्लो इफ़ेक्ट](glow_effect.png)

### **WordArt ट्रांसफ़ॉर्मेशन लागू करें**

WordArt ट्रांसफ़ॉर्मेशन टेक्स्ट ब्लॉक को मोड़ते, खींचते या विकृत करते हैं।

पूरा टेक्स्ट फ़्रेम ऊपर की ओर घुमाने के लिए [setTransform](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframeformat/#setTransform) को [ArchUpPour](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textshapetype/#ArchUpPour) पर सेट करें:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);

    const textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");
    textFrame.getTextFrameFormat().setTransform(java.newByte(aspose.slides.TextShapeType.ArchUpPour));
} finally {
    presentation.dispose();
}
```

![WordArt ट्रांसफ़ॉर्मेशन](transform_effect.png)

{{% alert color="info" title="Note" %}}

Aspose.Slides for Node.js via Java पूर्वनिर्धारित [ट्रांसफ़ॉर्मेशन प्रकार](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textshapetype/) प्रदान करता है।

{{% /alert %}}

### **आकार और टेक्स्ट पर 3D इफ़ेक्ट्स लागू करें**

आप एक shape या उसके टेक्स्ट पर 3D इफ़ेक्ट्स लागू कर सकते हैं। बीवेल्स, एक्सट्रूज़न, लाइटिंग, और कैमरा सेटिंग्स परिणामस्वरुप उपस्थिति को नियंत्रित करती हैं।

निम्नलिखित उदाहरण [ThreeDFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/threedformat/) का उपयोग करके आयत में गोलाकार बीवेल्स, नारंगी एक्सट्रूज़न, और डार्क रेड कंटूर जोड़ता है। बीवेल आयाम, एक्सट्रूज़न ऊँचाई, कंटूर चौड़ाई, और गहराई पॉइंट्स में मापी जाती है। प्लास्टिक सामग्री, Z अक्ष के चारों ओर 40 डिग्री घुमाया गया संतुलित लाइटिंग, और एक पर्सपेक्टिव कैमरा उसकी उपस्थिति को परिभाषित करते हैं:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);
    autoShape.getTextFrame().setText("Aspose.Slides");

    autoShape.getThreeDFormat().getBevelBottom().setBevelType(aspose.slides.BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelBottom().setHeight(10.5);
    autoShape.getThreeDFormat().getBevelBottom().setWidth(10.5);

    autoShape.getThreeDFormat().getBevelTop().setBevelType(aspose.slides.BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelTop().setHeight(12.5);
    autoShape.getThreeDFormat().getBevelTop().setWidth(11);

    const orange = java.newInstanceSync("java.awt.Color", 255, 165, 0);
    autoShape.getThreeDFormat().getExtrusionColor().setColor(orange);
    autoShape.getThreeDFormat().setExtrusionHeight(6);

    const darkRed = java.newInstanceSync("java.awt.Color", 139, 0, 0);
    autoShape.getThreeDFormat().getContourColor().setColor(darkRed);
    autoShape.getThreeDFormat().setContourWidth(1.5);

    autoShape.getThreeDFormat().setDepth(3);

    autoShape.getThreeDFormat().setMaterial(aspose.slides.MaterialPresetType.Plastic);

    autoShape.getThreeDFormat().getLightRig().setDirection(aspose.slides.LightingDirection.Top);
    autoShape.getThreeDFormat().getLightRig().setLightType(aspose.slides.LightRigPresetType.Balanced);
    autoShape.getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    autoShape.getThreeDFormat().getCamera().setCameraType(aspose.slides.CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

![shape 3D इफ़ेक्ट](shape_3D_effect.png)

यह उदाहरण [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframeformat/#getThreeDFormat) के माध्यम से टेक्स्ट पर समान 3D फ़ॉर्मेटिंग लागू करता है। छोटे बीवेल्स अक्षर किनारों को आकार देते हैं, जबकि एक्सट्रूज़न और लाइटिंग टेक्स्ट को गहराई प्रदान करती हैं:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const autoShape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 200);
    const textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(aspose.slides.BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5);

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(aspose.slides.BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4);

    const orange = java.newInstanceSync("java.awt.Color", 255, 165, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange);
    textFrame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6);

    const darkRed = java.newInstanceSync("java.awt.Color", 139, 0, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(darkRed);
    textFrame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5);

    textFrame.getTextFrameFormat().getThreeDFormat().setDepth(3);

    textFrame.getTextFrameFormat().getThreeDFormat().setMaterial(aspose.slides.MaterialPresetType.Plastic);

    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(aspose.slides.LightingDirection.Top);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(aspose.slides.LightRigPresetType.Balanced);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    textFrame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(aspose.slides.CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

![टेक्स्ट 3D इफ़ेक्ट](text_3D_effect.png)

{{% alert color="info" title="Note" %}}

टेक्स्ट या उनके shapes पर 3D इफ़ेक्ट्स का अनुप्रयोग—और इन इफ़ेक्ट्स के बीच अंतःक्रिया—विशिष्ट नियमों द्वारा शासित होती है। उन दोनों को शामिल करने वाले एक दृश्य की कल्पना करें जिसमें टेक्स्ट और उसे सम्मिलित करने वाला shape है। एक 3D इफ़ेक्ट ऑब्जेक्ट के 3D प्रतिनिधित्व और उस दृश्य को शामिल करता है जिसमें वह रखा गया है।

- यदि shape और टेक्स्ट दोनों के लिए एक scene सेट किया गया है, तो shape का scene प्राथमिकता लेता है और टेक्स्ट का scene अनुपालन नहीं किया जाता।
- यदि shape का अपना scene नहीं है लेकिन उसका 3D प्रतिनिधित्व है, तो टेक्स्ट का scene उपयोग किया जाता है।
- यदि shape में कोई भी 3D इफ़ेक्ट नहीं है, तो उसे फ्लैट माना जाता है, और 3D इफ़ेक्ट केवल टेक्स्ट पर लागू होता है।

ये व्यवहार [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/nodejs-java/aspose.slides/threedformat/#getLightRig) और [ThreeDFormat.getCamera](https://reference.aspose.com/slides/nodejs-java/aspose.slides/threedformat/#getCamera) विधियों से संबंधित हैं।

{{% /alert %}}

टेक्स्ट को फ्लैट और पठनीय रखकर उसके shape के 3D फ़ॉर्मेटिंग को बनाए रखने के लिए, दोनों सेटिंग्स की तुलना और पूर्ण JavaScript उदाहरण के लिए देखें [3D Shape पर टेक्स्ट को फ्लैट रखें](/slides/hi/nodejs-java/3d-presentation/)।

## **प्रश्नोत्तर**

**क्या मैं WordArt इफ़ेक्ट्स को विभिन्न फ़ॉन्ट्स या स्क्रिप्ट्स (जैसे, Arabic, Chinese) के साथ उपयोग कर सकता हूँ?**

हाँ, Aspose.Slides for Node.js via Java Unicode का समर्थन करता है और सभी प्रमुख फ़ॉन्ट्स और स्क्रिप्ट्स के साथ काम करता है। WordArt इफ़ेक्ट्स जैसे शैडो, फ़िल, और outline भाषा की परवाह किए बिना लागू किए जा सकते हैं, हालांकि फ़ॉन्ट की उपलब्धता और रेंडरिंग सिस्टम फ़ॉन्ट्स पर निर्भर हो सकती है।

**क्या मैं स्लाइड मास्टर तत्वों पर WordArt इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप मास्टर स्लाइड्स पर शैप्स, जैसे टाइटल प्लेहोल्डर्स, फुटर्स, या बैकग्राउंड टेक्स्ट, पर WordArt इफ़ेक्ट्स लागू कर सकते हैं। मास्टर लेआउट में किए गए परिवर्तन सभी संबंधित स्लाइड्स में परिलक्षित होंगे।

**क्या WordArt इफ़ेक्ट्स प्रस्तुति फ़ाइल आकार को प्रभावित करते हैं?**

थोड़ी मात्रा में। शैडो, ग्लो, और ग्रेडिएंट फ़िल जैसे WordArt इफ़ेक्ट्स फ़ॉर्मेटिंग मेटाडेटा जोड़ने के कारण फ़ाइल आकार को हल्का बढ़ा सकते हैं, लेकिन अंतर आमतौर पर नगण्य होता है।

**क्या मैं WordArt इफ़ेक्ट्स का परिणाम बिना प्रस्तुति को सहेजे पूर्वावलोकन कर सकता हूँ?**

हाँ, आप WordArt वाले स्लाइड्स को छवियों (जैसे PNG, JPEG) में रेंडर कर सकते हैं [Slide.getImage](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/#getImage) का उपयोग करके, या व्यक्तिगत शैप्स को रेंडर कर सकते हैं [Shape.getImage](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getImage) से। इससे आप पूर्ण प्रस्तुति को सहेजे या निर्यात करने से पहले मेमोरी या स्क्रीन पर परिणाम का पूर्वावलोकन कर सकते हैं।