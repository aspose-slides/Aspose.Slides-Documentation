---
title: Android पर प्रस्तुतियों में आकार इफ़ेक्ट्स लागू करें
linktitle: आकार इफ़ेक्ट
type: docs
weight: 30
url: /hi/androidjava/shape-effect/
keywords:
- आकार इफ़ेक्ट
- छाया इफ़ेक्ट
- प्रतिबिंब इफ़ेक्ट
- ग्लो इफ़ेक्ट
- नरम किनारे इफ़ेक्ट
- इफ़ेक्ट फ़ॉर्मेट
- PowerPoint
- प्रस्तुति
- Android
- Java
- Aspose.Slides
description: "Aspose.Slides for Android via Java का उपयोग करके अपने PPT और PPTX फ़ाइलों को उन्नत आकार इफ़ेक्ट्स के साथ बदलें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड्स बनाएं।"
---
## **परिचय**

PowerPoint में इफ़ेक्ट्स का उपयोग किसी आकार को प्रमुख बनाने के लिए किया जा सकता है, लेकिन वे [fills](/slides/hi/androidjava/shape-formatting/#gradient-fill) या outlines से अलग होते हैं। PowerPoint इफ़ेक्ट्स का उपयोग करके आप आकार पर विश्वसनीय प्रतिबिंब बना सकते हैं, आकार की चमक फैला सकते हैं, आदि।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह इफ़ेक्ट्स प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक आकार पर एक या अधिक इफ़ेक्ट्स लागू कर सकते हैं।

कुछ इफ़ेक्ट्स के संयोजन अन्य की तुलना में बेहतर दिखते हैं। इसलिए, PowerPoint **Preset** के तहत विकल्प प्रदान करता है। Preset विकल्प दो या अधिक इफ़ेक्ट्स के संयोजन होते हैं जो दिखने में अच्छे माने जाते हैं। इस तरह, एक प्रीसैट चुनकर, आपको विभिन्न इफ़ेक्ट्स को परीक्षण या संयोजित करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) वर्ग के तहत प्रॉपर्टी और मेथड्स प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर समान इफ़ेक्ट्स लागू करने की अनुमति देते हैं।

## **छाया इफ़ेक्ट लागू करें**

Aspose.Slides for Android via Java आकारों के लिए बाहरी और आंतरिक छाया का समर्थन करता है। आप उनके रंग, दिशा, दूरी और ब्लर रेडियस को अपने प्रेज़ेंटेशन की शैली के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

बाहरी छाया का उपयोग करके आप कार्ड या पैनल को स्लाइड पृष्ठभूमि से उभरा दिखा सकते हैं। छाया आकार की किनारों से परे विस्तारित होती है, जिससे ऐसा प्रभाव मिलता है कि आकार स्लाइड के ऊपर उठाया गया है। इसके रंग, दिशा, दूरी और ब्लर रेडियस को टेम्पलेट की प्रकाश और शैली के अनुसार समायोजित करें।

This Java code shows how to apply the [बाहरी छाया इफ़ेक्ट](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) to a rectangle:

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

#### **जब आकार घुमाया जाए तो छाया दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी छाया आकार के साथ घुमती है। विभिन्न घूर्णन वाले आकारों को एक ही दिशा से प्रकाशित दिखाने के लिए, [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) को `false` के साथ कॉल करें और [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) का उपयोग करके उनकी छायाओं को समान दिशा दें।

उदाहरण दो नीले तीर बनाता है जिनके ग्रे छाया 42 पॉइंट दाएँ (0°) ऑफसेट हैं। फिर यह स्लाइड को डुप्लिकेट करता है और दोनों तीरों को 90° घड़ी की दिशा में घुमाता है।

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

दूसरी स्लाइड पर, बाएँ तीर की छाया नीचे की ओर गिरती है, जबकि दाएँ तीर की छाया अभी भी दाएँ की ओर रहती है। दोनों छायाओं के लिए कॉन्फ़िगर की गई दिशा 0° ही रहती है।

![PowerPoint रेंडरिंग 90° घुमाव से पहले और बाद में। दोनों छायाएं शुरू में दाएँ थीं। घुमाव के बाद, बाएँ तीर की छाया नीचे आ जाती है और दाएँ तीर की छाया दाएँ ही रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

जब आप टेम्पलेट की दृश्य शैली को पुनः प्रस्तुत कर रहे हों, तो कार्ड या पैनल को धंसता दिखाने के लिए आंतरिक छाया का उपयोग करें। बाहरी छाया आकार के बाहर विस्तारित होती है और इसे उठे हुए दिखाती है, जबकि आंतरिक छाया उसके किनारों के अंदर शेड करती है।

Call [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--) , फिर [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--) द्वारा लौटाई गई छाया को कॉन्फ़िगर करें। बड़े ब्लर रेडियस मान नरम किनारे उत्पन्न करते हैं।

यह Java उदाहरण हल्के नीले कार्ड को गहरे ग्रे आंतरिक छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है। छाया की दिशा 225 डिग्री है, दूरी 7 पॉइंट, और ब्लर रेडियस 6 पॉइंट है:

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

![आंतरिक छाया सहित हल्का नीला आयत](inner_shadow_effect.png)

आंतरिक छाया को हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) कॉल करें।

### **प्रीसेट छाया लागू करें, बदलें और हटाएँ**

Call [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) और [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) का उपयोग करके एक [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए, समान आकार पर प्रीसेट बदलें। छाया को हटाने और भराव और रूपरेखा को बरकरार रखने के लिए [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) कॉल करें।

यह उदाहरण एक ही स्लाइड पर चार चरणों को बगल बगल दिखाता है। दोनों छायाएँ 10 पॉइंट ऑफसेट हैं। 225° दिशा पहली छाया को आयत के ऊपर और बाएँ रखती है, और 45° दिशा दूसरी को नीचे और दाएँ रखती है।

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
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपरी बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![निचला दाएँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **प्रतिबिंब इफ़ेक्ट लागू करें**

एस्पोज़.Slides for Android via Java में प्रतिबिंब इफ़ेक्ट लागू करने के लिए, आप आकारों में दर्पण जैसी प्रतिबिंब जोड़ सकते हैं, दूरी, ट्रांसपैरेंसी और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह इफ़ेक्ट आपके प्रस्तुतियों की सौंदर्यशास्त्र को बढ़ाता है, आकारों को अधिक परिष्कृत और व्यावसायिक लुक देता है। इसे सरल कोड के साथ आसानी से लागू किया जा सकता है, जिससे कई तत्वों पर तेज़ी से लागू करके सुसंगत डिज़ाइन प्राप्त हो सकता है।

This Java code shows how to apply the [प्रतिबिंब इफ़ेक्ट](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) to a shape:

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

![प्रतिबिंब इफ़ेक्ट](reflection_effect.png)

## **ग्लो इफ़ेक्ट लागू करें**

एस्पोज़.Slides for Android via Java में एक आकार पर ग्लो इफ़ेक्ट लागू करने के लिए, आप आकारों के चारों ओर एक मुलायम, प्रकाशमान आभा जोड़ सकते हैं, रंग और आकार जैसी प्रॉपर्टी समायोजित कर सकते हैं। यह इफ़ेक्ट आकारों को प्रमुख बनाता है और आपके प्रेज़ेंटेशन को आकर्षक, आँखों को पकड़ने वाला दृश्य तत्व देता है। इसे न्यूनतम कोड के साथ आसानी से लागू किया जा सकता है, जिससे आपके स्लाइड्स की समग्र देखावट सुधरती है।

This Java code shows how to apply the [ग्लो इफ़ेक्ट](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) to a shape:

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

![ग्लो इफ़ेक्ट](glow_effect.png)

## **नरम किनारे इफ़ेक्ट लागू करें**

एस्पोज़.Slides for Android via Java में नरम किनारे इफ़ेक्ट लागू करने के लिए, आप आकार के किनारों के चारों ओर एक सुगम, धुंधली ट्रांज़िशन बना सकते हैं। यह इफ़ेक्ट अधिक सूक्ष्म और परिष्कृत लुक देता है, जो डिज़ाइनों के लिए उपयुक्त है जिन्हें कोमल, मुलायम उपस्थिति चाहिए। आप आसानी से रेडियस जैसे पैरामीटर को समायोजित करके विभिन्न आकारों में वांछित इफ़ेक्ट प्राप्त कर सकते हैं।

This Java code shows how to apply the [नरम किनारे इफ़ेक्ट](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) to a shape:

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

![नरम किनारे इफ़ेक्ट](soft_edges_effect.png)

## **ब्लर इफ़ेक्ट लागू करें**

आकार ब्लर का उपयोग करके आप आकार की भराव और रूपरेखा को नरम बना सकते हैं जबकि आकार को संपादन योग्य रखते हैं। आकार के इफ़ेक्ट फ़ॉर्मेट पर [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) कॉल करें। रेडियस पॉइंट में मापा जाता है (1/72 इंच): गैर-ऋणात्मक मान का उपयोग करें, बड़े मान अधिक तेज़ ब्लर उत्पन्न करते हैं। शून्य रेडियस रूप में कोई बदलाव नहीं करता।

[getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) सेटिंग इफ़ेक्ट की दिखाई देने वाली सीमा को नियंत्रित करती है। `false` होने पर, ब्लर मूल पेंटेड सीमा तक ही सीमित रहता है, जिसमें रूपरेखा भी शामिल है। `true` होने पर, ब्लर उन सीमाओं से बाहर भी विस्तारित हो सकता है। इन सेटिंग्स से आकार की स्थिति या आयाम नहीं बदलते।

नीचे दिया गया तुलना समान भराव, रूपरेखा, और आकार आयामों को पूरे में उपयोग करती है। शीर्ष पंक्ति `grow = false` के साथ है; नीचे की पंक्ति `grow = true` के साथ।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर रेडियस के साथ, जहाँ grow निष्क्रिय और सक्रिय है](shape_blur_comparison.png)

यह Java उदाहरण एक नारंगी आयत को डार्क ब्लू रूपरेखा के साथ बनाता है, 5 पॉइंट ब्लर लागू करता है, और फिर इसे 15 पॉइंट ब्लर में अपडेट करता है द्वारा फिर से [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) कॉल करके। यह दोनों ब्लर स्थितियों को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) कॉल करके ब्लर के बिना आकार को सहेजता है।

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

आकार ब्लर भराव और रूपरेखा दोनों को साथ में प्रभावित करता है। नरम किनारे इफ़ेक्ट आकार के किनारों को फेड करता है, जबकि छाया ब्लर केवल छाया को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन इफ़ेक्ट्स इमेज कंटेंट पर काम करते हैं; यह उदाहरण सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है बिना आकार को इमेज में बदलें।

## **फ़िल ओवरले लागू करें**

एक आकार की [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) मेथड उसकी बुनियादी भराव सेटिंग्स लौटाती है। दूसरे भराव को जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) को कॉल करें। ओवरले द्वारा लौटाए गए [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) पर [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) का उपयोग करके ओवरले का रंग सेट करें। इसका [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) मान लेता है जो दो भरावों के संयोजन को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीला आयत रखता है। एक कॉपी में सॉलिड कोरल ओवरले लागू करता है, फिर अगले कॉपी में केवल ब्लेंड मोड बदलता है। अंतिम कॉपी में, [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) ओवरले को हटाकर मूल भराव को दिखाता है।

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

PowerPoint में, `Multiply` नीले आयत को गहरा करता है और `Screen` इसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान हो जाता है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा किया गया, Screen से हल्का किया गया, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई इफ़ेक्ट्स लागू कर सकता हूँ?**

हां, आप एक ही आकार पर विभिन्न इफ़ेक्ट्स, जैसे छाया, प्रतिबिंब, और ग्लो, को संयोजित करके अधिक गतिशील उपस्थिति बना सकते हैं।

**मैं किन आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

आप विभिन्न आकारों पर इफ़ेक्ट्स लागू कर सकते हैं, जिसमें ऑटोशेप्स, चार्ट्स, टेबल्स, चित्र, SmartArt ऑब्जेक्ट्स, OLE ऑब्जेक्ट्स आदि शामिल हैं।

**क्या मैं समूहित आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

हां, आप समूहित आकारों पर इफ़ेक्ट्स लागू कर सकते हैं। इफ़ेक्ट पूरे समूह पर लागू होगा।