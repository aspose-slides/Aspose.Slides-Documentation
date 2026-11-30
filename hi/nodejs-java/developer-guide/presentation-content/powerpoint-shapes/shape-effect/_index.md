---
title: JavaScript का उपयोग करके प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/nodejs-java/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- प्रतिबिंब प्रभाव
- चमक प्रभाव
- नरम किनारा प्रभाव
- प्रभाव स्वरूप
- PowerPoint
- प्रस्तुति
- Node.js
- JavaScript
- Aspose.Slides
description: "JavaScript और Aspose.Slides for Node.js का उपयोग करके उन्नत आकार प्रभावों के साथ अपनी PPT और PPTX फ़ाइलों को बदलें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड बनाएँ।"
---
## **परिचय**

जबकि PowerPoint में प्रभावों का उपयोग किसी आकार को प्रमुख बनाने के लिए किया जा सकता है, वे [भरण](/slides/hi/nodejs-java/shape-formatting/#gradient-fill) या [रूपरेखा] से अलग होते हैं। PowerPoint प्रभावों का उपयोग करके आप आकार पर आश्वस्त करने वाले प्रतिबिंब बना सकते हैं, आकार की चमक फैल सकती है, आदि।

![आकार प्रभाव](shape-effect.png)

PowerPoint उन छह प्रभावों को प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक या अधिक प्रभावों को एक आकार पर लागू कर सकते हैं।

कुछ प्रभाव संयोजन दूसरों की तुलना में बेहतर दिखते हैं। इसी कारण PowerPoint **Preset** के तहत विकल्प प्रदान करता है। Preset विकल्प दो या अधिक प्रभावों के ऐसे संयोजन हैं जो दिखने में अच्छे माने जाते हैं। इस तरह, एक प्रीसेट चुनने से आपको विभिन्न प्रभावों को परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides द्वारा [EffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/) क्लास के तहत प्रदान की गई प्रॉपर्टीज़ और मेथड्स आपको PowerPoint प्रस्तुति में आकारों पर समान प्रभाव लागू करने की सुविधा देती हैं।

## **एक शैडो प्रभाव लागू करें**

Aspose.Slides for Node.js via Java आकारों के लिए बाहरी और भीतरी शैडो का समर्थन करता है। आप उनके रंग, दिशा, दूरी और ब्लर त्रिज्या को अपनी प्रस्तुति के डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी शैडो लागू करें**

एक कार्ड या पैनल को स्लाइड पृष्ठभूमि के विरुद्ध प्रमुख बनाने के लिए बाहरी शैडो का उपयोग करें। शैडो आकार के किनारों से बाहर तक विस्तारित होती है, जिससे यह प्रतीत होता है कि आकार स्लाइड के ऊपर उठ रहा है। अपनी टेम्पलेट की प्रकाश व्यवस्था और शैली से मेल खाने के लिए इसका रंग, दिशा, दूरी और ब्लर त्रिज्या समायोजित करें।

यह JavaScript कोड दिखाता है कि कैसे एक आयत पर [बाहरी शैडो प्रभाव](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getOuterShadowEffect) लागू किया जाए:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 169, 169, 169);
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(color);
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![शैडो प्रभाव](shadow_effect.png)

#### **आकार घुमाने पर शैडो दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी शैडो आकार के साथ घुमा होता है। विभिन्न घूर्णन वाले आकारों को समान दिशा से प्रकाशित दिखाने के लिए, `false` के साथ [setRotateShadowWithShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setRotateShadowWithShape) को कॉल करें और शैडो को समान दिशा देने के लिए [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setDirection) का उपयोग करें।

उदाहरण दो नीले तीर बनाता है जिनके ग्रे शैडो 42 पॉइंट दाईं ओर (0°) ऑफ़सेट हैं। फिर स्लाइड को डुप्लिकेट करके दोनों तीरों को 90° घड़ीwise घुमाया जाता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const before = presentation.getSlides().get_Item(0);
    
    const left = before.getShapes().addAutoShape(aspose.slides.ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    left.getFillFormat().getSolidFillColor().setColor(fillColor);
    left.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    left.getEffectFormat().enableOuterShadowEffect();
    const shadow = left.getEffectFormat().getOuterShadowEffect();
    const shadowColor = java.getStaticFieldValue("java.awt.Color", "GRAY");
    shadow.getShadowColor().setColor(shadowColor);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    const right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    const after = presentation.getSlides().addClone(before);
    const arrows = after.getShapes();
    for (let i = 0; i < arrows.size(); i++) {
        arrows.get_Item(i).setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

दूसरी स्लाइड पर, बायां तीर नीचे की ओर शैडो डालता है, जबकि दायां तीर अभी भी दाईं ओर शैडो डालता है। दोनों शैडो की कॉन्फ़िगर की गई दिशा 0° बनी रहती है।

![PowerPoint रेंडरिंग 90° घुमाव से पहले और बाद में। दोनों शैडो दाईं ओर शुरू होते हैं। घुमाव के बाद, शैडो बाएँ तीर के नीचे चला जाता है और दाएँ तीर के दाईं ओर बना रहता है।](arrow-shadow-rotation.png)

### **भीतरी शैडो लागू करें**

किसी टेम्पलेट की दृश्य शैली को पुन: उत्पन्न करने के लिए, एक कार्ड या पैनल को क्षपीय रूप देने हेतु भीतरी शैडो का उपयोग करें। बाहरी शैडो आकार के बाहर विस्तारित होती है और उसे उठे हुए जैसी दिखाती है, जबकि भीतरी शैडो उसके किनारों के अंदर छाया डालती है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableInnerShadowEffect) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getInnerShadowEffect) द्वारा लौटाए गए शैडो को कॉन्फ़िगर करें। बड़ी ब्लर त्रिज्या मूल्य नरम किनारे उत्पन्न करती है।

यह JavaScript उदाहरण एक हल्के नीले कार्ड पर गहरे ग्रे भीतरी शैडो बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है। शैडो दिशा 225 डिग्री, दूरी 7 पॉइंट, और ब्लर त्रिज्या 6 पॉइंट है:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 173, 216, 230);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    shape.getEffectFormat().enableInnerShadowEffect();
    const shadow = shape.getEffectFormat().getInnerShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 105, 105, 105);
    shadow.getShadowColor().setColor(color);
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![भीतरी शैडो वाला हल्का नीला आयत](inner_shadow_effect.png)

भीतरी शैडो हटाने के लिए, आकार के effect format पर [disableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableInnerShadowEffect) को कॉल करें।

### **एक प्रीसेट शैडो लागू, बदलें और हटाएँ**

[enablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enablePresetShadowEffect) को कॉल करें और [setPreset](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadow/#setPreset) का उपयोग करके एक [PresetShadowType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए उसी आकार पर प्रीसेट बदलें। शैडो को हटाने के लिए, जबकि भरण और रूपरेखा बरकरार रहे, [disablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disablePresetShadowEffect) को कॉल करें।

यह उदाहरण एक ही स्लाइड पर चार चरणों को एक साथ दिखाता है। दोनों शैडो 10 पॉइंट ऑफ़सेट हैं। 225° की दिशा पहला शैडो आयत के ऊपर और बाएँ रखती है, और 45° की दिशा दूसरा शैडो नीचे और दाएँ रखती है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, aspose.slides.SlideSizeScaleType.DoNotScale);
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const shape = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    const shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(aspose.slides.PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(aspose.slides.PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| मूल | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई शैडो नहीं](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई शैडो नहीं](preset_shadow_removed.png) |

## **एक प्रतिबिंब प्रभाव लागू करें**

Aspose.Slides for Node.js via Java में प्रतिबिंब प्रभाव लागू करने के लिए आप आकारों पर एक दर्पण जैसी परावर्तन जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव आपके प्रस्तुतियों की सौंदर्यशास्त्र को बढ़ाता है, आकारों को अधिक परिष्कृत लुक देता है। यह सरल कोड से आसानी से लागू किया जा सकता है, जिससे कई तत्वों पर समान डिजाइन तेज़ी से लागू हो जाता है।

यह JavaScript कोड दिखाता है कि कैसे एक आकार पर [प्रतिबिंब प्रभाव](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getReflectionEffect) लागू किया जाए:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![प्रतिबिंब प्रभाव](reflection_effect.png)

## **एक चमक (ग्लो) प्रभाव लागू करें**

Aspose.Slides for Node.js via Java में आकार पर चमक प्रभाव लागू करने के लिए आप आकारों के चारों ओर एक नरम, चमकीली परिघटना जोड़ सकते हैं, रंग और आकार जैसी प्रॉपर्टीज़ को समायोजित कर सकते हैं। यह प्रभाव आकारों को प्रमुख बनाता है और आपके प्रस्तुति में आकर्षक दृश्य जोड़ता है। न्यूनतम कोड के साथ यह आसानी से लागू किया जा सकता है, जिससे स्लाइड्स की समग्र लुक बेहतर बनती है।

यह JavaScript कोड दिखाता है कि कैसे एक आकार पर [ग्लो प्रभाव](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getGlowEffect) लागू किया जाए:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    const color = java.getStaticFieldValue("java.awt.Color", "MAGENTA");
    shape.getEffectFormat().getGlowEffect().getColor().setColor(color);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![ग्लो प्रभाव](glow_effect.png)

## **एक सॉफ़्ट एजेज प्रभाव लागू करें**

Aspose.Slides for Node.js via Java में सॉफ़्ट एजेज प्रभाव लागू करने के लिए आप आकार के किनारों के चारों ओर एक चिकनी, धुंधली संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत लुक देता है, उन डिज़ाइन के लिए उपयुक्त है जिन्हें हल्का, मुलायम स्वर चाहिए। आप आसानी से त्रिज्या जैसे पैरामीटर को समायोजित करके विभिन्न आकारों पर वांछित प्रभाव प्राप्त कर सकते हैं।

यह JavaScript कोड दिखाता है कि कैसे एक आकार पर [सॉफ़्ट एजेज प्रभाव](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getSoftEdgeEffect) लागू किया जाए:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![सॉफ़्ट एजेज प्रभाव](soft_edges_effect.png)

## **एक ब्लर प्रभाव लागू करें**

आकार ब्लर का उपयोग करके आकार की भरण और रूपरेखा को नरम किया जा सकता है जबकि आकार को संपादन योग्य रखा जाता है। आकार के effect format पर [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) को कॉल करें। त्रिज्या पॉइंट (1/72 इंच) में मापी जाती है: गैर-नकारात्मक मान उपयोग करें, बड़ी मान अधिक मजबूत ब्लर उत्पन्न करते हैं। शून्य त्रिज्या से दिखावट अपरिवर्तित रहती है।

[getGrow](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blur/#getGrow) सेटिंग प्रभाव की दृश्यमान सीमाओं को नियंत्रित करती है। `false` होने पर ब्लर को मूल पेंट किए गए सीमाओं, जिसमें रूपरेखा भी शामिल है, तक सीमित किया जाता है। `true` होने पर ब्लर उन सीमाओं से बाहर तक विस्तार कर सकता है। इन सेटिंग्स में से कोई भी आकार की स्थिति या आयाम को नहीं बदलता।

नीचे का तुलना समान भरण, रूपरेखा और आकार आयामों का उपयोग करता है। शीर्ष पंक्ति में `grow = false`; नीचे की पंक्ति में `grow = true` है।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर त्रिज्या, grow अक्षम और सक्षम स्थितियों के साथ](shape_blur_comparison.png)

यह JavaScript उदाहरण एक नारंगी आयत बनाता है जिसमें गहरा नीला रूपरेखा है, 5‑पॉइंट ब्लर लागू करता है, फिर [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) को पुनः कॉल करके 15‑पॉइंट ब्लर पर अपडेट करता है। यह दोनों ब्लर स्थितियों को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableBlurEffect) को कॉल करके बिना ब्लर के आकार को सहेजता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 255, 165, 0);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

आकार ब्लर भरण और रूपरेखा दोनों को साथ में प्रभावित करता है। सॉफ़्ट एजेज प्रभाव आकार के किनारों को धुंधला करता है, जबकि शैडो ब्लर केवल शैडो को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन प्रभाव छवि सामग्री पर कार्य करता है; यह उदाहरण shape के effect format पर सीधे ब्लर लागू करता है बिना आकार को छवि में परिवर्तित किए।

## **एक फ़िल ओवरले लागू करें**

एक shape का [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getFillFormat) मेथड उसकी मूल फ़िल सेटिंग्स लौटाता है। दूसरे फ़िल को जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableFillOverlayEffect) को कॉल करें। ओवरले के लिए [getFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getFillOverlayEffect) द्वारा प्राप्त किए गए ओवरले पर [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#getFillFormat) को कॉल करके ओवरले का रंग सेट करें। उसका [setBlend](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#setBlend) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillblendmode/) मान लेता है जो दो फ़िलों को मिलाने के तरीके को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीले आयत को रखता है। यह एक कॉपी पर ठोस कोरल ओवरले लागू करता है, फिर अगली कॉपी पर केवल ब्लेंड मोड बदलता है। अंतिम कॉपी पर, [disableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableFillOverlayEffect) ओवरले को हटा देता है जिससे मूल फ़िल फिर से प्रकट हो जाता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const original = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const baseColor = java.newInstanceSync("java.awt.Color", 80, 140, 200);
    original.getFillFormat().getSolidFillColor().setColor(baseColor);
    original.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    const multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    const overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const overlayColor = java.newInstanceSync("java.awt.Color", 200, 100, 80);
    overlay.getFillFormat().getSolidFillColor().setColor(overlayColor);
    overlay.setBlend(aspose.slides.FillBlendMode.Multiply);

    const screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(aspose.slides.FillBlendMode.Screen);

    const removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint में, `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का। ओवरले हटाने के बाद, अंतिम आयत मूल के समान रहती है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई प्रभाव लागू कर सकता हूँ?**

हाँ, आप एक ही आकार पर शैडो, प्रतिबिंब और चमक जैसे विभिन्न प्रभावों को मिलाकर अधिक गतिशील रूप बना सकते हैं।

**मैं किन आकारों पर प्रभाव लागू कर सकता हूँ?**

आप विभिन्न आकारों पर प्रभाव लागू कर सकते हैं, जिनमें ऑटोशेप्स, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट और अन्य शामिल हैं।

**क्या मैं समूहित आकारों पर प्रभाव लागू कर सकता हूँ?**

हाँ, आप समूहित आकारों पर प्रभाव लागू कर सकते हैं। प्रभाव पूरे समूह पर लागू होगा।