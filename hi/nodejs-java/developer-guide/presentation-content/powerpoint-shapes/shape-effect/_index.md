---
title: जावास्क्रिप्ट का उपयोग करके प्रस्तुतियों में आकृति प्रभाव लागू करें
linktitle: आकृति प्रभाव
type: docs
weight: 30
url: /hi/nodejs-java/shape-effect/
keywords:
- आकृति प्रभाव
- छाया प्रभाव
- परावर्तन प्रभाव
- ग्लो प्रभाव
- मुलायम किनारा प्रभाव
- इफ़ेक्ट फ़ॉर्मेट
- PowerPoint
- प्रस्तुति
- Node.js
- जावास्क्रिप्ट
- Aspose.Slides
description: "जावास्क्रिप्ट और Aspose.Slides for Node.js का उपयोग करके उन्नत आकृति प्रभावों के साथ अपने PPT और PPTX फ़ाइलों को बदलें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड्स बनाएं।"
---
## **परिचय**

PowerPoint में इफ़ेक्ट्स का उपयोग किसी आकृति को प्रमुख बनाने के लिए किया जा सकता है, लेकिन ये [भराव](/slides/hi/nodejs-java/shape-formatting/#gradient-fill) या outlines से अलग होते हैं। PowerPoint इफ़ेक्ट्स का उपयोग करके आप आकृति पर विश्वसनीय प्रतिबिंब बना सकते हैं, उसकी चमक फैलाने आदि कर सकते हैं।

![आकृति प्रभाव](shape-effect.png)

PowerPoint आकृतियों पर लागू होने वाले छह इफ़ेक्ट्स प्रदान करता है। आप एक आकृति पर एक या अधिक इफ़ेक्ट्स लागू कर सकते हैं।

कुछ इफ़ेक्ट संयोजन दूसरों से बेहतर दिखते हैं। इसी कारण से, PowerPoint **Preset** के तहत विकल्प प्रदान करता है। Preset विकल्प दो या अधिक इफ़ेक्ट्स के ऐसे संयोजन हैं जो अच्छे दिखने के लिए ज्ञात हैं। इस तरह, प्रीसेट चुनकर आपको विभिन्न इफ़ेक्ट्स को परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/) क्लास के तहत प्रॉपर्टीज़ और मेथड्स प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकृतियों पर समान इफ़ेक्ट्स लागू करने की अनुमति देता है।

## **एक शैडो इफ़ेक्ट लागू करें**

Aspose.Slides for Node.js via Java आकृतियों के लिए बाहरी और आंतरिक शैडो का समर्थन करता है। आप उनके रंग, दिशा, दूरी और ब्लर त्रिज्या को अपने प्रस्तुतिकरण के डिजाइन के अनुरूप अनुकूलित कर सकते हैं।

### **बाहरी शैडो लागू करें**

एक बाहरी शैडो का उपयोग करके कार्ड या पैनल को स्लाइड पृष्ठभूमि की तुलना में प्रमुख बना सकते हैं। शैडो आकृति के किनारों से बाहर तक फैला रहता है, जिससे ऐसा प्रभाव उत्पन्न होता है कि आकृति स्लाइड से ऊपर उठी हुई है। अपनी टेम्पलेट की रोशनी और शैली से मेल खाने के लिए इसका रंग, दिशा, दूरी और ब्लर त्रिज्या समायोजित करें।

यह JavaScript कोड दिखाता है कि कैसे आयत पर [बाहरी शैडो इफ़ेक्ट](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getOuterShadowEffect) लागू किया जाए:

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

![शैडो इफ़ेक्ट](shadow_effect.png)

#### **जब आकृति घुमती है तो शैडो की दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी शैडो आकृति के साथ घुमता है। विभिन्न घुमाव वाली आकृतियों को समान दिशा से प्रकाशित दिखाने के लिए, [setRotateShadowWithShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setRotateShadowWithShape) को `false` के साथ कॉल करें और शैडो को समान दिशा देने के लिए [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setDirection) का उपयोग करें।

उदाहरण दो नीले तीर बनाता है जिनकी ग्रे शैडो 42 पॉइंट दाएँ (0°) ऑफ़सेट है। फिर स्लाइड की प्रति बनाकर दोनों तीरों को 90° घड़ी की दिशा में घुमाया जाता है।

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

दूसरी स्लाइड में, बायाँ तीर अपनी शैडो नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी शैडो दाएँ की ओर डालता है। दोनों शैडो की कॉन्फ़िगर की गई दिशा 0° बनी रहती है।

![PowerPoint रेंडरिंग 90° घूर्णन से पहले और बाद। दोनों शैडो दाईं ओर से शुरू होते हैं। घूर्णन के बाद, शैडो बाएँ तीर के नीचे चला जाता है और दाएँ तीर के दाईं ओर रहता है।](arrow-shadow-rotation.png)

### **आंतरिक शैडो लागू करें**

जब टेम्पलेट की दृश्य शैली को पुनः निर्मित करना हो, तो एक आंतरिक शैडो का उपयोग करके कार्ड या पैनल को दबे हुए (recessed) रूप में दिखाया जा सकता है। एक बाहरी शैडो आकृति के बाहर तक फैला रहता है और उसे उठी हुई दिखाता है, जबकि एक आंतरिक शैडो उसके किनारों के अंदर हिस्से को शेड देता है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableInnerShadowEffect) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getInnerShadowEffect) द्वारा लौटाए गए शैडो को कॉन्फ़िगर करें। बड़ी ब्लर त्रिज्या मान अधिक नरम किनारे उत्पन्न करते हैं।

यह JavaScript उदाहरण हल्के नीले कार्ड पर डार्क ग्रे आंतरिक शैडो बनाता है और उसे PPTX फ़ाइल के रूप में सहेजता है। शैडो की दिशा 225 डिग्री है, दूरी 7 पॉइंट, और ब्लर त्रिज्या 6 पॉइंट है:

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

![हल्का नीला आयत आंतरिक शैडो के साथ](inner_shadow_effect.png)

आंतरिक शैडो को हटाने के लिए, आकृति के effect format पर [disableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableInnerShadowEffect) को कॉल करें।

### **प्रिसेट शैडो लागू करें, बदलें, और हटाएँ**

[enablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enablePresetShadowEffect) को कॉल करें और शैडो प्रकार चुनने के लिए [setPreset](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadow/#setPreset) के साथ कोई [PresetShadowType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए, उसी आकृति पर प्रिसेट को बदलें। शैडो को हटाने और fill व outline को बरकरार रखने के लिए [disablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disablePresetShadowEffect) को कॉल करें।

यह उदाहरण एक स्लाइड पर चार चरणों को एक साथ दिखाता है। दोनों शैडो 10 पॉइंट ऑफ़सेट हैं। 225° दिशा पहला शैडो आयत के ऊपर और बाएँ रखती है, तथा 45° दिशा दूसरा शैडो नीचे और दाएँ रखती है।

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

## **परावर्तन इफ़ेक्ट लागू करें**

Aspose.Slides for Node.js via Java में परावर्तन इफ़ेक्ट लागू करने के लिए आप शैप्स में दर्पण जैसी परावर्तन जोड़ सकते हैं, जिसमें दूरी, पारदर्शिता और आकार जैसे पैरामीटर को समायोजित किया जाता है। यह इफ़ेक्ट आपके प्रस्तुतियों की सौंदर्यशास्त्र को बेहतर बनाता है, जिससे आकृतियों को अधिक पॉलिश्ड और परिष्कृत लुक मिलता है। इसे सरल कोड के साथ आसानी से लागू किया जा सकता है, जिससे कई तत्वों पर तेज़ी से एकसमान डिज़ाइन प्राप्त होता है।

यह JavaScript कोड दिखाता है कि कैसे आकृति पर [परावर्तन इफ़ेक्ट](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getReflectionEffect) लागू किया जाए:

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

![परावर्तन इफ़ेक्ट](reflection_effect.png)

### **परावर्तन फ़ेड को नियंत्रित करें**

[setStartPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartPosAlpha) और [setEndPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndPosAlpha) फ़ेड की शुरुआती और समाप्ति स्थितियों को प्रतिशत में निर्धारित करते हैं। [setStartReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartReflectionOpacity) और [setEndReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndReflectionOpacity) उन स्थितियों पर परावर्तन की अपारदर्शिता को निर्धारित करते हैं। उदाहरण के लिए, 0% और 50% स्थितियों के साथ 80% और 0% अपारदर्शिता के साथ, परावर्तन 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के आधे हिस्से पर पूरी तरह से पारदर्शी हो जाता है।

[setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setDirection) परावर्तन को आकृति से किस दिशा में ऑफ़सेट किया जाए, यह सेट करता है। [setFadeDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setFadeDirection) अपारदर्शिता के परिवर्तन के कोण को सेट करता है। उदाहरण सभी पाँच परावर्तनों को उनके आयतों के नीचे रखता है और स्केल, दूरी तथा ब्लर को समान रखता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, aspose.slides.SlideSizeScaleType.DoNotScale);
    const slide = presentation.getSlides().get_Item(0);

    // प्रारंभ स्थिति (%), समाप्ति स्थिति (%), प्रारंभ अपारदर्शिता (%), समाप्ति अपारदर्शिता (%), फ़ेड कोण (डिग्री)।
    const settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    for (let i = 0; i < settings.length; i++) {
        const fade = settings[i];
        const x = 16 + 144 * i;

        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        const reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![एक पंक्ति में पाँच लेबल वाले आयत। पहले चार परावर्तन नीचे की ओर फ़ेड होते हैं और अंतिम दाएँ की ओर फ़ेड होता है।](reflection_fade.png)

यह चित्र बाएँ से दाएँ तक पाँच सेटिंग्स दिखाता है।

- **बेसलाइन।** अपारदर्शिता 80% से 0% तक परावर्तन की पूरी ऊँचाई में घटती है।
- **बाद की शुरुआत।** ऊपरी आधे हिस्से में 80% अपारदर्शिता बनी रहती है। फ़ेड आधे रास्ते पर शुरू होता है।
- **पहले अंत।** परावर्तन आधे रास्ते पर 0% अपारदर्शिता तक पहुँचती है, जिससे निचला आधा पारदर्शी रहता है।
- **विभिन्न अपारदर्शिताएँ।** फ़ेड पूरी ऊँचाई में फैली होती है, 50% अपारदर्शिता से शुरू होती है और 25% पर समाप्त होती है, जिससे निचला किनारा दिखाई देता है।
- **क्षैतिज फ़ेड।** अंतिम आयत को बाएँ की बेसलाइन से तुलना करें। दोनों परावर्तन 90° नीचे ऑफ़सेट हैं। फ़ेड का कोण 90° से 0° करने पर ग्रेडिएंट दाएँ की ओर बदल जाता है।

## **ग्लो इफ़ेक्ट लागू करें**

Aspose.Slides for Node.js via Java में आकृति पर ग्लो इफ़ेक्ट लागू करने के लिए आप आकृतियों के चारों ओर एक मुलायम, प्रकाशमान आभा जोड़ सकते हैं, जिसमें रंग और आकार जैसी प्रॉपर्टीज़ को समायोजित किया जाता है। यह इफ़ेक्ट आकृतियों को प्रमुख बनाता है और आपके प्रस्तुतिकरण में आकर्षक दृश्य तत्व जोड़ता है। इसे न्यूनतम कोड के साथ आसानी से लागू किया जा सकता है, जिससे स्लाइड्स की समग्र रूप‑रंग में सुधार होता है।

यह JavaScript कोड दिखाता है कि कैसे आकृति पर [glow इफ़ेक्ट](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getGlowEffect) लागू किया जाए:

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

![ग्लो इफ़ेक्ट](glow_effect.png)

## **सॉफ्ट एजेज़ इफ़ेक्ट लागू करें**

Aspose.Slides for Node.js via Java में सॉफ्ट एजेज़ इफ़ेक्ट लागू करके आप आकृति के किनारों के आसपास सुगम, धुंधला संक्रमण बना सकते हैं। यह इफ़ेक्ट अधिक सूक्ष्म और परिष्कृत लुक जोड़ता है, जो उन डिज़ाइनों के लिए उपयुक्त है जिन्हें नरम, हल्की उपस्थिति चाहिए। आप विभिन्न आकृतियों में वांछित प्रभाव प्राप्त करने के लिए त्रिज्या जैसे पैरामीटर को आसानी से समायोजित कर सकते हैं।

यह JavaScript कोड दिखाता है कि कैसे आकृति पर [soft edges इफ़ेक्ट](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getSoftEdgeEffect) लागू किया जाए:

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

![सॉफ्ट एजेज़ इफ़ेक्ट](soft_edges_effect.png)

## **ब्लर इफ़ेक्ट लागू करें**

आकृति ब्लर का उपयोग करके आप आकृति के fill और outline को नरम बना सकते हैं, जबकि आकृति को संपादन योग्य रख सकते हैं। आकृति के effect format पर [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) को कॉल करें। त्रिज्या पॉइंट्स (1/72 इंच) में मापी जाती है: एक गैर‑नकारात्मक मान उपयोग करें, बड़ी मान अधिक तेज़ ब्लर उत्पन्न करते हैं। शून्य त्रिज्या उपस्थिति को अपरिवर्तित रखती है।

[getGrow](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blur/#getGrow) सेटिंग प्रभाव की दृश्य सीमा को नियंत्रित करती है। `false` पर, ब्लर मूल पेंट किये गये सीमा तक क्लिप रहता है, जिसमें outline शामिल है। `true` पर, ब्लर उन सीमाओं से बाहर तक फैल सकता है। इन सेटिंग्स से आकृति की स्थिति या आयाम नहीं बदलते।

नीचे का तुलना समान fill, outline और आकृति आयामों का उपयोग करता है। शीर्ष पंक्ति में `grow = false`; नीचे की पंक्ति में `grow = true`।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर त्रिज्या, grow अक्षम और सक्षम के साथ](shape_blur_comparison.png)

यह JavaScript उदाहरण एक नारंगी आयत को डार्क ब्लू outline के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, फिर फिर से [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) कॉल करके इसे 15‑पॉइंट ब्लर में अपडेट करता है। यह दोनों ब्लर स्थितियों को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableBlurEffect) को कॉल करके ब्लर के बिना आकृति को सहेजता है।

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

आकृति ब्लर fill और outline दोनों को साथ में प्रभावित करता है। सॉफ्ट एजेज़ इफ़ेक्ट आकृति के किनारों को फ़ेड करता है, जबकि शैडो ब्लर केवल शैडो को नरम बनाता है। इमेज ट्रांसफ़ॉर्मेशन इफ़ेक्ट्स इमेज कंटेंट पर काम करते हैं; यह उदाहरण आकृति को इमेज में परिवर्तित किए बिना सीधे उसका effect format पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक आकृति का [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getFillFormat) मेथड उसकी मूल fill सेटिंग्स लौटाता है। द्वितीयक fill जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableFillOverlayEffect) को कॉल करें। [getFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getFillOverlayEffect) द्वारा लौटाए गए ओवरले पर [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#getFillFormat) को कॉल करके ओवरले का रंग सेट करें। इसका [setBlend](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#setBlend) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillblendmode/) मान लेता है जो दो fill को मिलाने के तरीके को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीला आयत रखता है। एक प्रति पर ठोस कोरल ओवरले लागू करता है, फिर अगली प्रति पर केवल blend mode बदलता है। अंतिम प्रति पर, [disableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableFillOverlayEffect) ओवरले को हटाकर मूल fill को दिखाता है।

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

PowerPoint में `Multiply` नीले आयत को गहरा करता है और `Screen` उसे उज्ज्वल करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान दिखती है।

![PowerPoint में चार आयत, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से उज्ज्वल, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकृति पर कई इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप शैडो, परावर्तन और ग्लो जैसे विभिन्न इफ़ेक्ट्स को एक ही आकृति पर संयोजित कर अधिक गतिशील रूप‑रंग बना सकते हैं।

**मैं किन आकृतियों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

आप विभिन्न प्रकार की आकृतियों पर इफ़ेक्ट्स लागू कर सकते हैं, जिसमें ऑटो‑शेप्स, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट और अधिक शामिल हैं।

**क्या मैं समूहित आकृतियों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप समूहित आकृतियों पर इफ़ेक्ट्स लागू कर सकते हैं। इफ़ेक्ट पूरी समूह पर लागू होगा।