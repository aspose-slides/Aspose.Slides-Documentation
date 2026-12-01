---
title: जावा का उपयोग करके प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/java/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- प्रतिबिंब प्रभाव
- चमक प्रभाव
- नरम किनारे प्रभाव
- प्रभाव प्रारूप
- PowerPoint
- प्रस्तुति
- Java
- Aspose.Slides
description: "Aspose.Slides for Java का उपयोग करके उन्नत आकार प्रभावों के साथ अपनी PPT और PPTX फ़ाइलों को बदलें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड बनाएं."
---
## **परिचय**

PowerPoint में प्रभावों का उपयोग आकार को उजागर करने के लिए किया जा सकता है, लेकिन वे [भरण](/slides/hi/java/shape-formatting/#gradient-fill) या रूपरेखा से अलग होते हैं। PowerPoint प्रभावों का उपयोग करके आप आकार पर विश्वसनीय प्रतिबिंब बना सकते हैं, आकार की चमक फैला सकते हैं, आदि।

![आकृति प्रभाव](shape-effect.png)

PowerPoint छह प्रभाव प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक या अधिक प्रभाव किसी आकार पर लागू कर सकते हैं।

कुछ प्रभाव संयोजन अन्य की तुलना में बेहतर दिखते हैं। इस कारण, PowerPoint **Preset** के तहत विकल्प प्रदान करता है। Preset विकल्प दो या अधिक प्रभावों का ऐसा संयोजन है जो अच्छा माना जाता है। इस प्रकार, एक प्रीसेट चुनकर आपको विभिन्न प्रभावों को परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) क्लास के तहत प्रॉपर्टीज़ और मेथड्स प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर समान प्रभाव लागू करने की अनुमति देते हैं।

## **एक छाया प्रभाव लागू करें**

Aspose.Slides for Java आकारों के लिए बाहरी और आंतरिक छायाएँ समर्थित करता है। आप उनके रंग, दिशा, दूरी और ब्लर रेडियस को अपनी प्रस्तुति डिज़ाइन के अनुरूप कस्टमाइज़ कर सकते हैं।

### **बाहरी छाया लागू करें**

बाहरी छाया का उपयोग करके आप एक कार्ड या पैनल को स्लाइड पृष्ठभूमि के बारे में उजागर बना सकते हैं। छाया आकार की किनारों से बाहर तक विस्तारित होती है, जिससे यह प्रभाव मिलता है कि आकार स्लाइड से ऊपर उठा हुआ है। अपने टेम्पलेट की रोशनी और शैली से मेल खाने के लिए रंग, दिशा, दूरी और ब्लर रेडियस को समायोजित करें।

यह Java कोड दिखाता है कि कैसे [बाहरी छाया प्रभाव](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) को एक आयत पर लागू किया जाए:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![छाया प्रभाव](shadow_effect.png)

#### **जब आकार घुमता है तो छाया की दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी छाया आकार के साथ घुमती है। विभिन्न घूर्णन वाले आकारों को समान दिशा से प्रकाशित दिखाने के लिए, [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) को `false` के साथ कॉल करें और छायाओं को समान दिशा देने के लिए [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) का उपयोग करें।

उदाहरण दो नीले तीर बनाता है जिनकी ग्रे छाया 42 पॉइंट दाईं ओर (0°) स्थानांतरित है। फिर यह स्लाइड को डुप्लिकेट करता है और दोनों तीरों को 90° घड़ी की दिशा में घुमाता है।

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

दूसरी स्लाइड पर, बायाँ तीर अपनी छाया नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी छाया दाईं ओर डालता है। दोनों छायाओं के लिए कॉन्फ़िगर की गई दिशा 0° बनी रहती है।

![90° घुमाव से पहले और बाद में PowerPoint रेंडरिंग। दोनों छायाएँ दाईं ओर शुरू होती हैं। घुमाव के बाद, छाया बाएँ तीर के नीचे जाती है और दाएँ तीर के दाईं ओर रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

जब किसी टेम्पलेट की दृश्य शैली को पुन: प्रस्तुत किया जाता है, तो एक आंतरिक छाया का उपयोग करके कार्ड या पैनल को एक अंतःस्थलीय दिखावट दी जा सकती है। बाहरी छाया आकार के बाहर विस्तारित होकर उसे उठाया हुआ बनाती है, जबकि आंतरिक छाया किनारों के भीतर छायांकित करती है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) द्वारा लौटाए गए छाया को कॉन्फ़िगर करें। बड़े ब्लर रेडियस मान नरम किनारे उत्पन्न करते हैं।

यह Java उदाहरण हल्के नीले कार्ड को गहरी ग्रे आंतरिक छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है। छाया की दिशा 225 डिग्री, दूरी 7 पॉइंट, और ब्लर रेडियस 6 पॉइंट है:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![हल्के नीले आयत पर आंतरिक छाया](inner_shadow_effect.png)

आंतरिक छाया को हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) को कॉल करें।

### **एक प्रीसेट छाया लागू करें, बदलें और हटाएँ**

[enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) को कॉल करें और [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) का उपयोग करके एक [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए, समान आकार पर प्रीसेट को बदलें। छाया को हटाने और भरण व रूपरेखा को संरक्षित रखने के लिए [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) को कॉल करें।

यह उदाहरण एक ही स्लाइड पर चार चरणों को बगल-बगल दिखाता है। दोनों छायाएँ 10 पॉइंट स्थानांतरित हैं। 225° दिशा पहली छाया को आयत के ऊपर और बाएँ स्थित करती है, और 45° दिशा दूसरी छाया को नीचे और दाएँ स्थित करती है।

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| मौलिक | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपर बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![नीचे दाएँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **एक प्रतिबिंब प्रभाव लागू करें**

Aspose.Slides for Java में प्रतिबिंब प्रभाव लागू करने के लिए, आप आकारों पर दर्पण जैसी प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव आपके प्रस्तुतियों की सौंदर्यशास्त्र को बढ़ाता है, आकारों को अधिक परिष्कृत और आकर्षक बनाता है। सरल कोड के साथ इसे लागू करना आसान है, जिससे कई तत्वों पर लगातार डिज़ाइन लागू किया जा सकता है।

यह Java कोड दिखाता है कि कैसे [प्रतिबिंब प्रभाव](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) को एक आकार पर लागू किया जाए:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![प्रतिबिंब प्रभाव](reflection_effect.png)

### **प्रतिबिंब फेड को नियंत्रित करें**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) और [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) यह निर्धारित करते हैं कि फेड कौन से स्थान से शुरू और समाप्त होता है, ग्रेडिएंट के साथ दूरी के प्रतिशत के रूप में। [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) और [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) यह निर्धारित करते हैं कि उन स्थितियों पर प्रतिबिंब कितनी अपारदर्शी है। उदाहरण के लिए, 0% और 50% स्थितियों के साथ क्रमशः 80% और 0% अपारदर्शिता रखने पर, प्रतिबिंब 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के आधे हिस्से पर पूरी तरह पारदर्शी हो जाता है।

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) वह कोण निर्धारित करता है जिससे प्रतिबिंब आकार से ऑफ़सेट होता है। [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) वह कोण सेट करता है जिसके साथ अपारदर्शिता बदलती है। उदाहरण सभी पाँच प्रतिबिंबों को उनके आयतों के नीचे रखता है और उनका स्केल, दूरी और ब्लर समान रखता है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // प्रारंभिक स्थिति (%), समाप्ति स्थिति (%), प्रारंभिक अपारदर्शिता (%), समाप्ति अपारदर्शिता (%), फेड कोण (डिग्री).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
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

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![एक पंक्ति में पाँच लेबल किए गए आयत। पहले चार प्रतिबिंब नीचे की ओर फेड होते हैं और आखिरी दाएँ की ओर फेड होता है।](reflection_fade.png)

चित्र में बाएँ से दाएँ पाँच सेटिंग दिखाए गए हैं।

- **बेसलाइन।** अपारदर्शिता 80% से 0% तक पूरी प्रतिबिंब की ऊँचाई पर घटती है।
- **बाद में शुरू।** ऊपर का आधा भाग 80% अपारदर्शिता पर रहता है। फेड आधे रास्ते से शुरू होता है।
- **पहले समाप्त।** प्रतिबिंब आधे रास्ते पर 0% अपारदर्शिता तक पहुँचता है, नीचे का भाग पारदर्शी रहता है।
- **विभिन्न अपारदर्शिताएँ।** फेड पूरी ऊँचाई को कवर करता है, 50% अपारदर्शिता से शुरू होकर 25% पर समाप्त होता है, जिससे नीचे का किनारा दिखता रहता है।
- **क्षैतिज फेड।** सबसे दाएँ आयत की तुलना बाएँ से पहला आयत (बेसलाइन) से करें। दोनों प्रतिबिंब 90° नीचे ऑफ़सेट हैं। फेड का कोण 90° से 0° करने से ग्रेडिएंट दाएँ की ओर बदल जाता है।

## **एक ग्लो प्रभाव लागू करें**

Aspose.Slides for Java में आकार पर ग्लो प्रभाव लागू करने के लिए, आप आकार के आसपास एक नरम, चमकदार चमक जोड़ सकते हैं, रंग और आकार जैसी प्रॉपर्टीज़ को समायोजित कर सकते हैं। यह प्रभाव आकारों को अधिक प्रमुख बनाता है और आपकी प्रस्तुति में आकर्षक दृश्य तत्व जोड़ता है। न्यूनतम कोड के साथ इसे लागू करना आसान है, जिससे स्लाइड्स का कुल रूप सुधरता है।

यह Java कोड दिखाता है कि कैसे [ग्लो प्रभाव](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) को एक आकार पर लागू किया जाए:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![ग्लो प्रभाव](glow_effect.png)

## **एक सॉफ्ट एजेज़ प्रभाव लागू करें**

Aspose.Slides for Java में सॉफ्ट एजेज़ प्रभाव लागू करने के लिए, आप आकार के किनारों के आसपास एक सुगम, धुंधला संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत दिखावट देता है, उन डिज़ाइनों के लिए उपयुक्त है जिन्हें हल्का, नरम रूप चाहिए। आप आसानी से त्रिज्या जैसे पैरामीटर समायोजित करके विभिन्न आकारों में इच्छित प्रभाव प्राप्त कर सकते हैं।

यह Java कोड दिखाता है कि कैसे [सॉफ्ट एजेज़ प्रभाव](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) को एक आकार पर लागू किया जाए:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![सॉफ्ट एजेज़ प्रभाव](soft_edges_effect.png)

## **एक ब्लर प्रभाव लागू करें**

आकार ब्लर का उपयोग करके आप आकार की भराव और रूपरेखा को नरम कर सकते हैं, जबकि आकार को संपादन योग्य रख सकते हैं। आकार के इफ़ेक्ट फ़ॉर्मेट पर [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) को कॉल करें। रेडियस पॉइंट्स (1/72 इंच) में मापा जाता है: गैर‑नकारात्मक मान उपयोग करें, बड़े मान अधिक तीव्र ब्लर देंगे। शून्य रेडियस रखने पर दिखावट अपरिवर्तित रहती है।

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) सेटिंग प्रभाव की दृश्य सीमाओं को नियंत्रित करती है। `false` के साथ, ब्लर मूल पेंट की गई सीमाओं तक सीमित रहता है, जिसमें रूपरेखा भी शामिल है। `true` के साथ, ब्लर उन सीमाओं से बाहर तक विस्तारित हो सकता है। यह सेटिंग आकार की स्थिति या आयाम नहीं बदलती।

नीचे का तुलना समान भराव, रूपरेखा और आकार के आयामों को पूरे समय रखता है। शीर्ष पंक्ति `grow = false` का उपयोग करती है; निचली पंक्ति `grow = true` का उपयोग करती है।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर रेडियस के साथ, ग्रो निष्क्रिय और सक्रिय स्थितियों में](shape_blur_comparison.png)

यह Java उदाहरण नारंगी आयत को गहरी नीली रूपरेखा के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, फिर फिर से [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) को बुलाकर 15‑पॉइंट ब्लर में अपडेट करता है। दोनों धुंधले अवस्थाओं को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) को कॉल करके ब्लर के बिना आकार को सहेजता है।

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

आकार ब्लर भराव और रूपरेखा को एक साथ प्रभावित करता है। सॉफ्ट एजेज़ प्रभाव आकार के किनारों को फेड करता है, जबकि शैडो ब्लर केवल शैडो को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन प्रभाव इमेज सामग्री पर काम करते हैं; यह उदाहरण आकार को इमेज में बदलने के बिना सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है।

## **एक फ़िल ओवरले लागू करें**

एक आकार का [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) मेथड उसके बेस भराव सेटिंग्स लौटाता है। दूसरी भराव जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) को कॉल करें। ओवरले द्वारा लौटाए गए [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) पर [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) को कॉल करके ओवरले रंग सेट किया जाता है। इसका [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) मान लेता है जो दो भरावों के संयोजन को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीला आयत रखता है। एक कॉपी पर ठोस कोरल ओवरले लागू किया जाता है, फिर अगली कॉपी पर केवल ब्लेंड मोड बदल दिया जाता है। अंतिम कॉपी पर, [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) ओवरले को हटाता है ताकि बेस भराव दिखाई दे।

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint में, `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का करता है। ओवरले हटाए जाने के बाद, अंतिम आयत मूल के समान रहती है।

![PowerPoint में चार आयत, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई प्रभाव लागू कर सकता हूँ?**

हाँ, आप एक ही आकार पर छाया, प्रतिबिंब, ग्लो आदि विभिन्न प्रभावों को संयोजित करके अधिक गतिशील दिखावट बना सकते हैं।

**मैं किन आकारों पर प्रभाव लागू कर सकता हूँ?**

आप विभिन्न आकारों पर प्रभाव लगा सकते हैं, जिनमें ऑटॉशेप्स, चार्ट, टेबल, चित्र, स्मार्टआर्ट ऑब्जेक्ट, OLE ऑब्जेक्ट और अन्य शामिल हैं।

**क्या मैं समूहित आकारों पर प्रभाव लागू कर सकता हूँ?**

हाँ, आप समूहित आकारों पर प्रभाव लगा सकते हैं। प्रभाव पूरी समूह पर लागू होगा।