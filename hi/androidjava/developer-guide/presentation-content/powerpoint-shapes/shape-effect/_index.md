---
title: Android पर प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/androidjava/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- प्रतिबिंब प्रभाव
- ग्लो प्रभाव
- नरम किनारा प्रभाव
- इफ़ेक्ट फ़ॉर्मेट
- PowerPoint
- प्रस्तुति
- Android
- Java
- Aspose.Slides
description: "Aspose.Slides for Android via Java का उपयोग करके उन्नत आकार प्रभावों के साथ अपनी PPT और PPTX फ़ाइलों को बदलें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड्स बनाएं।"
---
## **परिचय**

जबकि PowerPoint में इफ़ेक्ट्स का उपयोग किसी आकार को उजागर करने के लिए किया जा सकता है, वे [भरण](/slides/hi/androidjava/shape-formatting/#gradient-fill) या आउटलाइन से अलग होते हैं। PowerPoint इफ़ेक्ट्स का उपयोग करके आप आकार पर विश्वसनीय प्रतिबिंब बना सकते हैं, आकार की चमक फैला सकते हैं, आदि।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह इफ़ेक्ट्स प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक या अधिक इफ़ेक्ट्स को एक आकार पर लागू कर सकते हैं।

कुछ इफ़ेक्ट्स के संयोजन दूसरों की तुलना में बेहतर दिखते हैं। इस कारण से, PowerPoint **Preset** के तहत विकल्प प्रदान करता है। प्रीसेट विकल्प दो या अधिक इफ़ेक्ट्स के ऐसे संयोजन हैं जिनके अच्छे दिखने के ज्ञात हैं। इस प्रकार, प्रीसेट चुनकर आपको विभिन्न इफ़ेक्ट्स को परीक्षण करने या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) क्लास के तहत प्रॉपर्टीज़ और मेथड्स प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर वही इफ़ेक्ट्स लागू करने की अनुमति देते हैं।

## **छाया प्रभाव लागू करें**

Aspose.Slides for Android via Java बाहरी और आंतरिक छाया दोनों को समर्थन देता है। आप उनके रंग, दिशा, दूरी और ब्लर रेडियस को अपनी प्रस्तुति की डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

बाहरी छाया का उपयोग करके कार्ड या पैनल को स्लाइड पृष्ठभूमि के खिलाफ उजागर किया जा सकता है। छाया आकार के किनारों से बाहर तक विस्तारित होती है, जिससे यह प्रभाव बनता है कि आकार स्लाइड के ऊपर उठाया गया है। रंग, दिशा, दूरी और ब्लर रेडियस को टेम्पलेट की लाइटिंग और स्टाइलिंग के साथ मिलाने के लिए समायोजित करें।

यह Java कोड दिखाता है कि कैसे [बाहरी छाया प्रभाव](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) को एक आयत पर लागू किया जाए:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![छाया प्रभाव](shadow_effect.png)

#### **जब आकार घुमता है तो छाया दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी छाया आकार के साथ घूमती है। विभिन्न रोटेशन वाले आकारों को समान दिशा से प्रकाशित दिखाने के लिए, `false` के साथ [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) कॉल करें और उनके छाया दिशा को समान रखने के लिए [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) का प्रयोग करें।

उदाहरण दो नीले तीर बनाता है जिनकी ग्रे छायाएँ 42 पॉइंट दाईं ओर (0°) ऑफ़सेट हैं। फिर यह स्लाइड को डुप्लिकेट करता है और दोनों तीरों को 90° घड़ी की दिशा में घुमाता है।

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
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

दूसरे स्लाइड में, बायाँ तीर अपनी छाया नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी छाया दाईं ओर डालता है। दोनों छायाओं की कॉन्फ़िगर की गई दिशा 0° ही बनी रहती है।

![PowerPoint रेंडरिंग 90° घूर्णन से पहले और बाद में। दोनों छायाएँ दाईं ओर शुरू होती हैं। घूर्णन के बाद, बाएँ तीर के नीचे छाया आती है और दाएँ तीर के दाईं ओर बनी रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

जब किसी टेम्पलेट की दृश्य शैली को पुन: प्रस्तुत किया जाता है, तो कार्ड या पैनल को अवसादित दिखाने के लिए आंतरिक छाया का उपयोग करें। बाहरी छाया आकार के बाहर तक विस्तारित होती है और इसे उठाया हुआ बनाती है, जबकि आंतरिक छाया किनारों के अंदर की ओर छाया डालती है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--) द्वारा लौटाए गए छाया को कॉन्फ़िगर करें। बड़े ब्लर रेडियस मान अधिक मुलायम किनारे उत्पन्न करते हैं।

यह Java उदाहरण हल्के नीले कार्ड को गहरे ग्रे आंतरिक छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है। छाया की दिशा 225 डिग्री, दूरी 7 पॉइंट, और ब्लर रेडियस 6 पॉइंट है:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![हल्के नीले आयत में आंतरिक छाया](inner_shadow_effect.png)

आंतरिक छाया को हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) को कॉल करें।

### **एक प्रीसेट छाया लागू करें, बदलें और हटाएँ**

[enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) को कॉल करें और [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) का उपयोग करके एक [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए, समान आकार पर प्रीसेट बदलें। छाया हटाने के लिए [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) को कॉल करें, जिससे भराव और आउटलाइन बनी रहती है।

यह उदाहरण एक ही स्लाइड पर चार चरणों को साइड बाय साइड दिखाता है। दोनों छायाएँ 10 पॉइंट ऑफ़सेट हैं। 225° की दिशा पहली छाया को आयत के ऊपर बाएँ रखती है, और 45° की दिशा दूसरी को नीचे दाएँ रखती है।

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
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

| मूल | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![शीर्ष बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![निचला दायाँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **प्रतिबिंब प्रभाव लागू करें**

Aspose.Slides for Android via Java में प्रतिबिंब प्रभाव लागू करने के लिए आप आकारों पर दर्पण‑जैसी प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव प्रस्तुतियों को अधिक पॉलिश और सॉफ़िस्टिकेड लुक देता है। इसे सरल कोड के साथ आसानी से लागू किया जा सकता है, जिससे कई तत्वों पर लगातार डिज़ाइन लागू करना सम्भव हो जाता है।

यह Java कोड दिखाता है कि कैसे [प्रतिबिंब प्रभाव](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) को एक आकार पर लागू किया जाए:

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

### **प्रतिबिंब फेड नियंत्रित करें**

[setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-) और [setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-) यह निर्दिष्ट करते हैं कि फेड कहाँ से शुरू और कहाँ समाप्त होती है, यह ग्रेडिएंट के साथ दूरी के प्रतिशत के रूप में होता है। [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) और [setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) यह निर्धारित करते हैं कि उन स्थितियों पर प्रतिबिंब कितनी अपारदर्शी है। उदाहरण के लिए, 0% और 50% की स्थितियों तथा 80% और 0% की अपारदर्शिता के साथ, प्रतिबिंब 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के आधे रास्ते पर पूरी तरह से पारदर्शी हो जाता है।

[setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-) वह कोण निर्धारित करता है जिस पर प्रतिबिंब आकार से ऑफ़सेट होता है। [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-) वह कोण निर्धारित करता है जिस दिशा में अपारदर्शिता बदलती है। उदाहरण सभी पाँच प्रतिबिंबों को उनके आयतों के नीचे रखता है और उनके स्केल, दूरी और ब्लर को समान रखता है।

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // आरंभ स्थिति (%), अंत स्थिति (%), आरंभ अपारदर्शिता (%), अंत अपारदर्शिता (%), फेड कोण (डिग्री)।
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

![पाँच लेबल वाले आयत एक पंक्त में। पहली चार प्रतिबिंब नीचे की ओर फेड होते हैं और अंतिम दाहिनी ओर फेड होता है।](reflection_fade.png)

चित्र में बाएँ से दाएँ तक पाँच सेटिंग्स दिखायी गई हैं।

- **बेसलाइन।** अपारदर्शिता 80% से 0% तक पूरी ऊँचाई पर घटती है।
- **देर से शुरू।** ऊपरी आधा 80% अपारदर्शिता पर रहता है। फेड आधे रास्ते पर शुरू होती है।
- **जल्दी समाप्त।** प्रतिबिंब आधे रास्ते पर 0% अपारदर्शिता तक पहुँचता है, नीचे वाला आधा पारदर्शी रहता है।
- **विभिन्न अपारदर्शिताएँ।** फेड पूरी ऊँचाई पर होता है, 50% अपारदर्शिता से शुरू होकर 25% पर समाप्त होता है, जिससे नीचे का किनारा दृश्यमान रहता है।
- **क्षैतिज फेड।** अंतिम आयत को बाएँ सबसे बाएँ बेसलाइन से तुलना करें। दोनों प्रतिबिंब 90° पर नीचे ऑफ़सेट हैं। फेड कोण को 90° से 0° पर बदलने से ग्रेडिएंट दाएँ की ओर मुड़ जाता है।

## **ग्लो प्रभाव लागू करें**

Aspose.Slides for Android via Java में किसी आकार पर ग्लो प्रभाव लागू करने के लिए आप आकार के चारों ओर एक नरम, चमकीला चमक जोड़ सकते हैं, रंग और आकार जैसी प्रॉपर्टीज़ समायोजित कर सकते हैं। यह प्रभाव आकारों को उभारता है और आपके स्लाइड्स में आकर्षक दृश्य तत्व जोड़ता है। इसे न्यूनतम कोड के साथ आसानी से लागू किया जा सकता है, जिससे आपकी प्रस्तुतियों की कुल सुंदरता में सुधार होता है।

यह Java कोड दिखाता है कि कैसे [ग्लो प्रभाव](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) को एक आकार पर लागू किया जाए:

```java
import com.aspose.slides.*;
import android.graphics.Color;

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

## **सॉफ़्ट एजेज़ प्रभाव लागू करें**

Aspose.Slides for Android via Java में सॉफ़्ट एजेज़ प्रभाव लागू करने के लिए आप आकार के किनारों के चारों ओर एक स्मूथ, ब्लर संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत दिखावट जोड़ता है, जो उन डिज़ाइनों के लिए उपयुक्त है जिन्हें हल्का, कोमल रूप चाहिए। आप विभिन्न आकारों में वांछित प्रभाव प्राप्त करने के लिए आसानी से रेडियस जैसे पैरामीटर समायोजित कर सकते हैं।

यह Java कोड दिखाता है कि कैसे [सॉफ़्ट एजेज़ प्रभाव](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) को एक आकार पर लागू किया जाए:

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

![सॉफ़्ट एजेज़ प्रभाव](soft_edges_effect.png)

## **ब्लर प्रभाव लागू करें**

Shape blur का उपयोग करके आप आकार की भराव और आउटलाइन को नरम बना सकते हैं, जबकि आकार को संपादन योग्य रखते हैं। shape के इफ़ेक्ट फ़ॉर्मेट पर [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) को कॉल करें। रेडियस पॉइंट में मापा जाता है (1/72 इंच): नकारात्मक मान न रखें, बड़े मान अधिक तेज़ ब्लर देंगे। शून्य रेडियस रखने से कोई बदलाव नहीं होगा।

[getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) सेटिंग प्रभाव की दृश्यमान सीमाओं को नियंत्रित करती है। `false` होने पर, ब्लर मूल पेंटेड सीमाओं के भीतर क्लिप हो जाता है, जिसमें आउटलाइन भी शामिल है। `true` होने पर, ब्लर उन सीमाओं से बाहर तक फैला सकता है। कोई भी सेटिंग आकार की स्थिति या आयाम नहीं बदलती।

नीचे का तुलना वही भराव, आउटलाइन और आकार आयाम पूरे समय रखता है। ऊपर की पंक्ति `grow = false` प्रयोग करती है; नीचे की पंक्ति `grow = true` प्रयोग करती है।

![मूल आयत बनाम 5 और 15 पॉइंट ब्लर रेडियस, grow अक्षम और सक्षम](shape_blur_comparison.png)

यह Java उदाहरण नारंगी आयत को डार्क ब्लू आउटलाइन के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, फिर फिर से [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) को कॉल करके 15‑पॉइंट ब्लर पर अपडेट करता है। दोनों ब्लर की स्थितियों को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) को कॉल करके ब्लर के बिना आकार को सहेजता है।

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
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

Shape blur भराव और आउटलाइन दोनों को एक साथ प्रभावित करता है। सॉफ़्ट एजेज़ प्रभाव आकार के किनारों को फेड करता है, जबकि शैडो ब्लर केवल शैडो को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन इफ़ेक्ट्स इमेज सामग्री पर कार्य करते हैं; यह उदाहरण आकार को इमेज में बदलें बिना सीधे shape के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक shape का [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) मेथड उसका मूल भराव सेटिंग लौटाता है। द्वितीयक भराव जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) को कॉल करें। ओवरले पर लौटाए गए [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) से प्राप्त [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) का उपयोग करके ओवरले रंग सेट करें। इसका [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) मान लेता है जो दो भरावों के संयोजन को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीले आयत को रखता है। यह एक कॉपी पर सॉलिड कोरल ओवरले लागू करता है, फिर अगले कॉपी पर केवल ब्लेंड मोड बदलता है। अंतिम कॉपी पर, [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) ओवरले को हटाता है जिससे मूल भराव दिखाई देता है।

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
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

PowerPoint में `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान रहती है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर नीला](fill_overlay_comparison.png)

## **FAQ**

**क्या मैं एक ही आकार पर कई इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप एक ही आकार पर विभिन्न इफ़ेक्ट्स जैसे छाया, प्रतिबिंब और ग्लो को संयोजित करके अधिक गतिशील दिखावट बना सकते हैं।

**मैं किन आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

आप विभिन्न आकारों पर इफ़ेक्ट्स लागू कर सकते हैं, जिनमें ऑटोशेप, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट आदि शामिल हैं।

**क्या मैं समूहित आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप समूहित आकारों पर इफ़ेक्ट्स लागू कर सकते हैं। प्रभाव पूरी समूह पर लागू होगा।