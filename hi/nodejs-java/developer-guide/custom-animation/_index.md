---
title: जावास्क्रिप्ट में कस्टम एनीमेशन व्यवहार बनाएं और संशोधित करें
linktitle: कस्टम एनीमेशन
type: docs
weight: 151
url: /hi/nodejs-java/custom-animation/
keywords:
- कस्टम एनीमेशन
- एनीमेशन व्यवहार
- गति पथ
- PowerPoint
- प्रस्तुति
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js के माध्यम से जावास्क्रिप्ट में PowerPoint प्रस्तुतियों में कस्टम एनीमेशन व्यवहार और संपादन योग्य मोशन पाथ बनाएं, निरीक्षण करें और संशोधित करें।"
---
## **अवलोकन**

कस्टम एनीमेशन व्यवहार आपको एनीमेशन इफ़ेक्ट के भीतर व्यक्तिगत ऑपरेशन्स को नियंत्रित करने देते हैं, जैसे रंग बदलना, आकार घुमाना, या संपादन योग्य मोशन पाथ का अनुसरण करना। यह गाइड बताता है कि व्यवहारों को कैसे बनाएं और मिलाएं, उनका टाइमिंग कैसे कॉन्फ़िगर करें, मौजूदा एनीमेशन को कैसे निरीक्षण और संशोधित करें, और यह सत्यापित करें कि उनके गुण सहेजे जाने और प्रस्तुति को पुनः खोलने पर भी बने रहें।

पूर्वनिर्धारित इफ़ेक्ट और क्लिक ट्रिगर के लिए देखें [शेप एनीमेशन](/slides/hi/nodejs-java/shape-animation/)।

## **एनीमेशन मॉडल को समझें**

एक एनीमेशन को **Timeline → Sequence → Effect → Behaviors** के रूप में व्यवस्थित किया जाता है:

- [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) मेथड स्लाइड टाइमलाइन लौटाता है, जिसमें उसका मुख्य अनुक्रम और इंटरैक्टिव अनुक्रम होते हैं।
- एक [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) में इफ़ेक्ट्स होते हैं, जो विभिन्न आकारों को लक्षित कर सकते हैं।
- एक [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) लक्ष्य आकार, प्रीसेट, उपप्रकार, और इफ़ेक्ट टाइमिंग को पहचानता है।
- [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) द्वारा लौटाए गए संग्रह में वह ऑपरेशन्स होते हैं जो इफ़ेक्ट को लागू करते हैं: रंग बदलना, स्थानांतरित करना, घुमाना, गुण सेट करना, आदि।

## **व्यक्तिगत व्यवहार बनाएं**

एक इफ़ेक्ट बनाने और [getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) संग्रह तक पहुँचने के लिए [Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) को कॉल करें। एक प्रीसेट इस संग्रह को स्वतः भर सकता है। प्रीसेट को विस्तारित करते समय उसके ऑपरेशनों को रखें, या जब जानबूझकर बदलना हो तो [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) का उपयोग करें।

[BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) नीचे दिखाए गए आठ व्यवहार प्रकार बनाता है। मोशन को [Build a Motion Path](#build-a-motion-path) में कवर किया गया है। प्रत्येक स्निपेट अपने मॉड्यूल आयात शामिल करता है और `aspose.slides.via.java` और `java` पैकेज स्थापित होने पर Node.js स्क्रिप्ट के रूप में चलाया जा सकता है। फ़ाइल‑सृजन उदाहरणों को उन उदाहरणों से पहले चलाएँ जो उनके आउटपुट को पढ़ते हैं। बाद के संपादन उदाहरण बताते हैं कि कौन‑सी आउटपुट फ़ाइल वे उपयोग करते हैं।

### **घुमाव**

[createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) का उपयोग करके घुमाव बनाएँ। [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) डिग्री में सापेक्ष कोण निर्दिष्ट करता है; [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) और [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) अंत बिंदु निर्धारित करते हैं।

यह उदाहरण एक Spin इफ़ेक्ट से शुरू होता है, उसके प्रीसेट ऑपरेशन्स को एक घुमाव व्यवहार से बदलता है, और उस ऑपरेशन की अवधि दो सेकंड रखता है। 90 डिग्री का सापेक्ष कोण आकार की प्रारंभिक अभिविन्यास से एक चौथाई घुमाव दर्शाता है, इसलिए स्पष्ट प्रारंभिक कोण की आवश्यकता नहीं है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` में एक आकार और एक घुमाव व्यवहार है। नीचे दिए गए संग्रह, टाइमिंग, और घुमाव‑संपादन उदाहरण इस फ़ाइल का उपयोग करेंगे।

### **स्केल**

[X/Y प्रतिशत] के साथ [createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) का उपयोग करें: [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) और [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) प्रारंभिक और अंतिम आकार का वर्णन करते हैं, जबकि [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) सापेक्ष परिवर्तन बताता है। यहाँ, 100 मूल आकार को दर्शाता है।

उदाहरण दोनों आयामों को 100 % से 125 % तक दो सेकंड में बढ़ाता है। समान क्षैतिज और लंबवत प्रतिशत रखने से आकार के अनुपात बने रहते हैं; अलग‑अलग प्रतिशत रखने से एक आयाम अधिक फैल जाएगा।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **रंग**

[ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace) के साथ तय करें कि PowerPoint [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) और [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) भराव रंगों के बीच कैसे इंटरपोलेट करे। [ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) लाल, हरा, और नीला चैनल इंटरपोलेट करता है। HSL ह्यू, संतृप्ति, और लाइटनेस का उपयोग करता है। HSL के लिए, [ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection) ह्यू व्हील के चारों ओर [घड़ीwise या प्रतिघड़ीwise](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) पथ चुनता है। दोनों दिशाएँ प्रारंभिक रंग से अंतिम रंग तक चलती हैं जबकि आकार अपनी जगह बना रहता है।

उदाहरण [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) का उपयोग करके तीन आयतों के भराव को लाल से नीले तक एनीमेट करता है। सभी तीन एक साथ शुरू होते हैं और छह सेकंड चलते हैं।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`color-spaces.pptx` को PowerPoint में खोलें और स्लाइडशो शुरू करने के लिए **F5** दबाएँ। संक्रमण के मध्य में भरावों को देखें। RGB आयत गहरे बैंगनी से गुज़रती है, घड़ीwise HSL आयत हरे से, और प्रतिघड़ीwise HSL आयत चमकीले मैजेंटा से गुजरती है।

![तीन आयतें जो PowerPoint में क्रमशः गहरे बैंगनी, हरे और मैजेंटा के माध्यम से लाल से नीले में बदलती हैं।](color-spaces.gif)

### **फ़िल्टर**

[createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) का उपयोग करके एक वाइप चुनें। [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype), और [getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) क्रमशः फ़िल्टर, दिशा, और आकार को उजागर या छिपाने को निर्दिष्ट करते हैं।

यह उदाहरण दो‑सेकंड का वाइप कॉन्फ़िगर करता है जो दाएँ‑दिशा उपप्रकार के साथ आकार को उजागर करता है। फ़िल्टर सेटिंग्स इफ़ेक्ट के भीतर व्यवहार से जुड़ी होती हैं, इसलिए प्रीसेट के मूल ऑपरेशन्स को हटाने के बाद इन्हें कॉन्फ़िगर किया जाता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **गुण**

[createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) का उपयोग करके अपार्शरता (opacity) को एनीमेट करें। [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo), और [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) स्ट्रिंग्स हैं जिन्हें [getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) और [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode) द्वारा व्याख्यायित किया जाता है। सभी तीन को सामुदायिक रूप से सेट करने की बजाय अंत बिंदु या सापेक्ष ऑफ़सेट चुनें।

यहाँ चयनित गुण अपार्शरता है, और संख्यात्मक स्ट्रिंग्स 25 % अपार्शरता से पूरी अपार्शरता तक परिवर्तन दर्शाती हैं। रैखिक इंटरपोलेशन इन मूल्यों के बीच क्रमिक परिवर्तन को दर्शाता है। जब इस उदाहरण को किसी अन्य गुण के लिए अनुकूलित कर रहे हों, तो उस गुण के अनुसार उपयुक्त मान प्रकार और अंत बिंदु मान चुनें।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **सेट**

[getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo) के माध्यम से दृश्यता (visibility) को असाइन करने के लिए [createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) का उपयोग करें। सेट व्यवहार अंत बिंदुओं के बीच इंटरपोलेट नहीं करता।

उदाहरण दृश्यता गुण चुनता है और व्यवहार चलने पर स्ट्रिंग `visible` असाइन करता है। इस न्यूनतम प्रस्तुति में आयत पहले से ही दृश्यमान है, इसलिए यह असाइनमेंट अकेले कोई स्पष्ट दृश्य परिवर्तन नहीं दिखा सकता। यह ऑपरेशन बड़े इफ़ेक्ट के हिस्से के रूप में उपयोगी है जो यह भी नियंत्रित करता है कि कब आकार छिपे या दिखाई दे।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **कमांड**

[createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) का उपयोग करें और [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString), और [getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget) को कॉन्फ़िगर करें। कार्यात्मक निर्देशिका में `sample.wav` नामक WAV रिकॉर्डिंग रखें। यह उदाहरण इसे [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) के साथ एंबेड करता है और ऑडियो फ़्रेम पर प्ले कमांड संलग्न करता है।

ऑडियो फ़्रेम इफ़ेक्ट का लक्ष्य और कमांड का लक्ष्य दोनों है। यह प्ले अनुरोध को एंबेडेड रिकॉर्डिंग से जोड़ता है; केवल कमांड स्ट्रिंग यह नहीं बताती कि किस मीडिया ऑब्जेक्ट को नियंत्रित करना है। इफ़ेक्ट स्लाइडशो के दौरान क्लिक पर शुरू होने के लिए कॉन्फ़िगर किया गया है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

सहेजने से कमांड `command.pptx` में संग्रहित हो जाता है; यह रिकॉर्डिंग नहीं चलाता। प्लेबैक के लिए ऐसा स्लाइडशो प्लेयर चाहिए जो कमांड और उसकी मीडिया लक्ष्य को सपोर्ट करता हो।

## **व्यवहार संग्रह प्रबंधित करें**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) में [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove), और [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt) समर्थित हैं। यह उदाहरण `rotation.pptx` खोलता है, स्केलिंग जोड़ता है, इसे घुमाव से पहले रखता है, और घुमाव को हटाता है। हटाना और वही वस्तु पुनः सम्मिलित करना उसकी संग्रहीत स्थिति बदल देता है बिना प्रति बनाए।

संपादन क्रम संग्रह को rotation–scale से scale–rotation में, फिर केवल scale में बदल देता है। इंडेक्स वर्तमान संग्रह को दर्शाते हैं, इसलिए हटाने का उपयोग घुमाव के नए इंडेक्स पर किया जाता है। अंतिम गणना दर्शाती है कि कौन‑सा व्यवहार सहेजा जाएगा।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

आउटपुट `ScaleEffect` है: केवल स्केलिंग शेष रहती है। संग्रह क्रम स्वयं व्यवहारों को क्रमवार चलाने का निर्धारण नहीं करता। सभी ऑपरेशन्स को बदलने पर ही संग्रह को साफ़ करें।

## **व्यवहार टाइमिंग कॉन्फ़िगर करें**

[Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming) [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/) को उजागर करता है, जो [Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming) से स्वतंत्र है। इफ़ेक्ट टाइमिंग पूरे इफ़ेक्ट को शेड्यूल करती है; व्यवहार टाइमिंग उसके भीतर की ऑपरेशन को वर्णित करती है।

### **अवधि, देरी, दोहराव, और त्वरण सेट करें**

`rotation.pptx` खोलें और अवधि ([getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration)) तथा ट्रिगर देरी ([getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime)) को सेकंड में सेट करें, फिर [setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount) द्वारा दोहराव गिनती कॉन्फ़िगर करें। [getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) और [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) अवधि के अंश होते हैं; उनका योग अधिकतम 1 रखें।

इनपुट फ़ाइल वह है जो घुमाव उदाहरण में बनाई गई थी, जहाँ पहला व्यवहार एक घुमाव है। यह उदाहरण केवल उस व्यवहार की टाइमिंग बदलता है; उसका 90‑डिग्री कोना अपरिवर्तित रहता है। कोन और टाइमिंग को अलग‑अलग रखना गति को बिना एनीमेशन फिर से बनाये समायोजित करना आसान बनाता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

व्यवहार दो‑सेकंड की अवधि, आधा‑सेकंड की देरी, और 3 की दोहराव गिनती रखता है। उसकी अवधि के पहले और आखिरी 20 % क्रमशः त्वरण और मंदन के लिए उपयोग होते हैं।

अन्य दोहराव नीतियों में [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide), और [getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick) शामिल हैं; सभी को एक साथ सक्षम करने की बजाय एक नीति चुनें। [getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) आगे‑पास के बाद एनीमेशन को उल्टे क्रम में चलाता है। त्वरण और मंदन निरन्तर परिवर्तन पर लागू होते हैं, न कि विविक्त असाइनमेंट या कमांड पर।

## **मोशन पाथ बनाएं**

[createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) का उपयोग करके मोशन बनाएँ। इसके [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo), और [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) प्रतिशत‑आधारित निर्देशांक या ऑफ़सेट को वर्णित करते हैं। संपादन योग्य मार्ग के लिये, एक [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) बनाएँ और उसे [MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath) के साथ असाइन करें। [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) पाथ कमांड को संग्रहीत करता है।

[MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) ऑपरेशन चुनता है:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | प्रारंभिक स्थिति सेट करें। |
| LineTo | One | सीधी रेखा के अंत बिंदु तक ले जाएँ। |
| CurveTo | Three | दो नियंत्रण बिंदुओं और एक अंत बिंदु द्वारा परिभाषित क्यूबिक कर्व का अनुसरण करें। |
| CloseLoop | None | प्रारंभिक स्थिति पर वापस लौटें। |
| End | None | पाथ समाप्त करें। |

[MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) बिंदु‑संपादन विशेषताओं को वर्णित करता है, जैसे कोना या स्मूद बिंदु। यह कमांड प्रकार को प्रतिस्थापित नहीं करता। नीचे के कर्व उदाहरण के लिये कर्व पॉइंट टाइप और सीधी रेखा सेगमेंट के लिये कोना पॉइंट टाइप उपयोग करें।

पाथ निर्देशांक स्लाइड आयामों के अनुरूप सामान्यीकृत होते हैं: X में 0.25 का विस्थापन स्लाइड चौड़ाई का एक चौथाई दर्शाता है, न कि 0.25 पॉइंट। सकारात्मक Y नीचे की ओर जाता है। एब्सोल्यूट कमांड पाथ कोऑर्डिनेट सिस्टम में स्थितियों को निर्दिष्ट करते हैं; रिलेेटिव कमांड वर्तमान स्थिति के सापेक्ष ऑफ़सेट निर्दिष्ट करते हैं। यह [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin) से अलग है, जो पाथ के रेफरेंस फ्रेम को चुनता है, और [getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode), जो आकार के स्थानांतरण पर पाथ के चलने को नियंत्रित करता है।

### **सीधा पथ बनाएं**

एक मोशन व्यवहार बनाएँ जिसमें प्रारंभिक बिंदु, एक सीधा सेगमेंट, और एक एंड कमांड हो। [MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) कमांड प्रकार, उसके बिंदु, बिंदु प्रकार, और सापेक्ष‑कोऑर्डिनेट फ़्लैग लेता है।

प्रारंभिक कमांड (0, 0) स्थापित करता है, और रेखा (0.25, 0) पर समाप्त होती है, जिससे पाथ स्लाइड चौड़ाई के एक चौथाई क्षैतिज विस्थापन बनाता है। समाप्ति कमांड में कोई बिंदु नहीं होते। पाथ असाइन करने के बाद, मोशन व्यवहार को इफ़ेक्ट में जोड़ने से वह आयत से जुड़ जाता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` में तीन पाथ कमांड वाला एक मोशन व्यवहार है। नीचे के फ़ाइल‑संपादन उदाहरण इस ज्ञात संरचना का उपयोग करेंगे।

### **एब्सोल्यूट और रिलेेटिव निर्देशांक की तुलना करें**

ये दो पाथ ऑब्जेक्ट एक ही मार्ग वर्णित करते हैं। एब्सोल्यूट कमांड (0.3, 0.1) पर समाप्त होता है; रिलेेटिव कमांड वर्तमान स्थिति (0.2, 0) में (0.1, 0.1) जोड़ता है।

दोनों पाथ एक ही प्रारंभिक स्थिति से शुरू होते हैं। रिलेेटिव रेखा के लिये, वर्तमान स्थिति में X और Y ऑफ़सेट जोड़ कर अंत बिंदु प्राप्त करें; एब्सोल्यूट रेखा के लिये, सीधे अंत बिंदु पढ़ें। फ़्लैग बदलने से बिना निर्देशांक परिवर्तन के अलग मार्ग वर्णित हो जाएगा।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

किसी भी पाथ को मोशन व्यवहार में असाइन करें और प्रस्तुति में उपयोग करें। अंतिम बूलियन तर्क उस कमांड के लिये रिलेेटिव निर्देशांक चुनता है।

### **रेखा को कर्व से बदलें**

`motion.pptx` खोलें और उसकी रेखा कमांड को क्यूबिक कर्व से बदलें। पहले दो नियंत्रण बिंदु दें, फिर अंत बिंदु।

प्रारंभिक स्थिति पूर्ववर्ती कमांड द्वारा प्रदान की गई है। पहला दो बिंदु कर्व को आकार देते हैं, जबकि तीसरा उसका गंतव्य है; वे क्रमागत गंतव्य नहीं हैं। कमांड प्रकार, बिंदु‑संपादन प्रकार, और बिंदु सरणी को एक साथ अपडेट करने से नया जिओमेट्री सुसंगत रहता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`curve.pptx` में पाथ अभी भी तीन कमांड रखता है; उसका मध्य कमांड अब कर्व को परिभाषित करता है।

<!-- visual-explanation:custom-animation:start -->
[![ऑरेंज सीधी रेखा .25,0 पर समाप्त होती है; उसकी ब्लू क्यूबिक प्रतिस्थापना दो लेबल वाली कंट्रोल पॉइंट्स का उपयोग करती है और .3,.1 पर समाप्त होती है।](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*मूल रेखा (0.25, 0) पर समाप्त होती है। उसकी क्यूबिक प्रतिस्थापना नियंत्रण बिंदु (0.1, 0) और (0.2, 0.1) का उपयोग करती है, फिर (0.3, 0.1) पर समाप्त होती है। पूर्ववर्ती कमांड प्रारंभ प्रदान करता है; नियंत्रण बिंदु क्रमागत गंतव्य नहीं होते।*
<!-- visual-explanation:custom-animation:end -->

## **संचित पाथ का निरीक्षण और संपादन करें**

प्रत्येक [MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType), और [isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative) को उजागर करता है। नीचे के उदाहरण `motion.pptx` में ज्ञात तीन‑कमांड पाथ का उपयोग करते हैं। 任意 इनपुट के लिये, प्रभाव को ढूँढें और संपादन से पहले कमांड प्रकार और बिंदु गणना की जाँच करें।

### **कमांड और निर्देशांक पढ़ें**

पाथ को बिना बदले पढ़ें। एंड और क्लोज‑लूप कमांड को बिंदुओं की आवश्यकता नहीं होती, इसलिए null बिंदु सरणी की अनुमति रखें।

आउटपुट प्रत्येक संख्यात्मक कमांड प्रकार को उसके रिलेेटिव‑कोऑर्डिनेट फ़्लैग के साथ जोड़ता है, फिर उसके बिंदुओं को सूचीबद्ध करता है। यह आपको बिंदु को संशोधित करने से पहले अंत बिंदु और ऑफ़सेट में अंतर करने देता है। कर्व तीन बिंदु सूचीबद्ध करेगा, जबकि इस फ़ाइल की सीधी रेखा केवल एक बिंदु दिखाएगी।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

सूची में एक प्रारम्भिक बिंदु, (0.25, 0) पर समाप्त होने वाली एब्सोल्यूट रेखा, और एक एंड कमांड शामिल है।

### **एक अंत बिंदु बदलें**

`motion.pptx` खोलें और रेखा के बिंदु सरणी को बदलकर उसके अंत बिंदु को स्थानांतरित करें।

इनपुट फ़ाइल में, इंडेक्स 0 प्रारम्भिक कमांड है और इंडेक्स 1 रेखा है। रेखा के एकल बिंदु को बदलने से उसकी गंतव्य बदलती है जबकि कमांड प्रकार, टाइमिंग, या संग्रह में उसकी स्थिति नहीं बदलती। चूँकि कमांड एब्सोल्यूट निर्देशांक उपयोग करता है, नया युग्म स्थिति को दर्शाता है न कि अतिरिक्त ऑफ़सेट।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion-endpoint.pptx` में रेखा (0.4, 0.1) पर समाप्त होती है; मूल फ़ाइल अपरिवर्तित रहती है।

### **एक सेगमेंट बदलें**

[insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) और [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) का उपयोग करके `motion.pptx` में रेखा को बदलें। सम्मिलन पुराने रेखा को इंडेक्स 2 पर शिफ्ट करता है।

यह कमांड ऑब्जेक्ट को बदलने का प्रदर्शन है, न कि मौजूदा निर्देशांक को संपादित करने का। सम्मिलन के बाद, संग्रह अस्थायी रूप से प्रारम्भिक कमांड, नई रेखा, पुरानी रेखा, और एंड कमांड रखता है। इंडेक्स 2 को हटाने से पुरानी रेखा हट जाती है और नई मार्ग स्थान पर रहता है।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

सहेजा गया पाथ अब भी तीन कमांड रखता है, नई रेखा (0.2, 0.1) पर समाप्त होती है और एंड कमांड अंतिम में रहता है।

## **मौजूदा व्यवहार को संशोधित और सत्यापित करें**

जब व्यवहार का इंडेक्स अज्ञात हो, तो प्रकार द्वारा चयन करें। यह उदाहरण `rotation.pptx` खोलता है, उसका [RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/) ढूँढता है, कोण बदलता है, और पुनः खोलने के बाद सहेजे गये मान की जाँच करता है।

प्रकार जाँच लूप को उन व्यवहारों को छोड़ने देती है जो घुमाव नहीं हैं। दूसरा लोड फ़ाइल को अलग प्रस्तुति ऑब्जेक्ट में पढ़ता है, इसलिए तुलना स्थायी डेटा को जाँचती है न कि मेमोरी में मौजूद मान को। यह उदाहरण अभी भी मानता है कि ज्ञात इफ़ेक्ट मुख्य अनुक्रम में पहला है; प्रकार द्वारा व्यवहार चुनना कोई भी प्रस्तुति में सही प्रभाव नहीं ढूँढता।

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

आउटपुट `Rotation preserved: true` है। समान प्रकार‑जाँच पैटर्न को अन्य व्यवहारों पर लागू करें। पूर्ण संरक्षण जाँच के लिये लक्ष्य आकार, इफ़ेक्ट, व्यवहार प्रकार और क्रम, टाइमिंग, तथा पाथ कमांड की तुलना करें। फ्लोटिंग‑पॉइंट मानों के लिये संख्यात्मक सहनशीलता का प्रयोग करें। अज्ञात एनीमेशन लेआउट वाली प्रस्तुति के लिये देखें [Read Shape Animations](/slides/hi/nodejs-java/shape-animation/#read-shape-animations) मुख्य और इंटरैक्टिव अनुक्रमों के प्रसरण हेतु।

## **व्यवहार क्रम, प्रीसेट, और प्लेबैक**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) में क्रम इफ़ेक्ट के ऑपरेशन्स का संग्रहीत क्रम है। यह प्लेलिस्ट नहीं है जिसमें प्रत्येक व्यवहार स्वचालित रूप से पूर्ववर्ती का इंतज़ार करता है। टाइमिंग और एन्क्लोज़िंग इफ़ेक्ट शेड्यूलिंग निर्धारित करते हैं। व्यवहार ओवरलैप हो सकते हैं, और समान गुण पर ऑपरेशन्स [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) और [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate) के माध्यम से परस्पर प्रभाव डाल सकते हैं। केवल संग्रह क्रम बदलने से “move, then rotate” निर्धारित नहीं होता; जैसा कि [Shape Animation](/slides/hi/nodejs-java/shape-animation/) में बताया गया है, स्पष्ट टाइमिंग या अलग‑अलग इफ़ेक्ट का प्रयोग करें।

इफ़ेक्ट का [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) और [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) उसका प्रीसेट वर्णित करता है। ये संपादित व्यवहार‑ट्री का पूर्ण विवरण नहीं हैं। प्रीसेट और उपप्रकार चुनें, फिर व्यवहारों को अनुकूलित करें: प्रीसेट बदलने से संग्रह फिर से बन सकता है और आपके कस्टम ऑपरेशन्स हट सकते हैं। उदाहरण के लिए, कस्टम Spin इफ़ेक्ट को Fade में बदलने से उसका घुमाव व्यवहार सेट और फ़िल्टर व्यवहारों से बदल सकता है। प्रीसेट या उपप्रकार बदलने के बाद संग्रह को फिर से देखें। प्रीसेट व्यवहारों को साफ़ करने से दृश्यता या इनिशियलाइज़ेशन ऑपरेशन्स हट सकते हैं जो प्रीसेट को आवश्यक होते हैं। उदाहरण जानबूझकर दृश्यमान आकारों का उपयोग करते हैं और व्यवहारों को बदलते हैं; वे हर प्रीसेट के कार्यान्वयन को पुनः निर्मित नहीं करते।

## **फ़ॉर्मेट संगतता**

एक संरक्षित व्यवहार ट्री सभी व्यूअरों या एक्सपोर्ट रेंडरर्स में समान प्लेबैक की गारंटी नहीं देता। सहेजे गए डेटा और रेंडर किया गया आउटपुट अलग‑अलग जाँचें।

| फ़ॉर्मेट या आउटपुट | सत्यापित करने के लिए |
| --- | --- |
| PPTX | इन उदाहरणों के लिए प्राथमिक फ़ॉर्मेट के रूप में उपयोग करें। इसे फिर से खोलें ताकि संपादन योग्य व्यवहार ट्री की पुष्टि हो सके, फिर इच्छित PowerPoint संस्करण में प्लेबैक जाँचें। |
| PPT | लेगेसी बाइनरी प्रतिनिधित्व PPTX से अलग हो सकता है। अलग‑अलग सहेज‑और‑खोल चक्र और प्लेबैक का परीक्षण करें; सफल PPTX आउटपुट से सभी कस्टम संयोजनों के समर्थन का निष्कर्ष न निकालें। |
| PDF, PNG, JPEG, और अन्य स्थैतिक स्लाइड इमेज | स्थैतिक स्लाइड प्रतिनिधित्व होते हैं, न कि चलने योग्य व्यवहार समयरेखा या अंतिम एनीमेशन फ्रेम। |
| [HTML5](/slides/hi/nodejs-java/export-to-html5/) | जब निर्यात विकल्पों में शैप एनीमेशन सक्षम हो तो समर्थित एनीमेशन चलाए जा सकते हैं। ब्राउज़र में कस्टम संयोजनों का परीक्षण करें। |
| [Animated GIF](/slides/hi/nodejs-java/convert-powerpoint-to-animated-gif/) | रेंडर किए गए फ्रेम संग्रहीत करता है, न कि संपादन योग्य व्यवहार या क्लिक‑ट्रिगर इंटरैक्शन। वास्तविक रेंडर किए गए मोशन की जाँच करें। |
| [Video](/slides/hi/nodejs-java/convert-powerpoint-to-video/) | एनीमेशन फ्रेम रेंडर करता है और उन्हें वीडियो के रूप में एन्कोड करता है। समर्थन सीमित है रेंडरर के [supported animations and effects](/slides/hi/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects) तक; कमांड और इंटरैक्टिव इवेंट संपादन योग्य टाइमलाइन नहीं बनते। |

## **FAQs**

**मेरे इफ़ेक्ट में मेरे द्वारा कोई व्यवहार जोड़ने से पहले ही व्यवहार क्यों होते हैं?**

प्रीडिफ़ाइन्ड इफ़ेक्ट बनाने से उसके अंतर्निहित ऑपरेशन्स बन सकते हैं। उन्हें विस्तारित करने या उनके व्यवहारों को बदलने से पहले निरीक्षण करें।

**क्या व्यवहार को शुरू में ले जाने से वह पहले चलेगा?**

ज़रूरी नहीं। संग्रह क्रम टाइमिंग का विकल्प नहीं है। देरी, अवधि, और समान गुण पर ऑपरेशन्स के बीच अंतःक्रिया जाँचें।

**एंड कमांड में बिंदु क्यों नहीं होते?**

यह पाथ के अंत को दर्शाता है और उसे निर्देशांक की आवश्यकता नहीं होती। फ़ाइल से पाथ पढ़ते समय null बिंदु सरणी की जाँच करें।

**क्या सफल राउंड‑ट्रिप प्लेबैक की पुष्टि के लिये पर्याप्त है?**

नहीं। पुनः खोलने से आप जाँचते हैं कि आपने जिन गुणों की जाँच की, वे संरक्षित हैं। दृश्य व्यवहार की पुष्टि के लिये स्लाइडशो प्लेयर या एनीमेटेड एक्सपोर्ट का अलग‑अलग परीक्षण आवश्यक है।