---
title: Java का उपयोग करके प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/java/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- परावर्तन प्रभाव
- चमक प्रभाव
- सॉफ्ट एज प्रभाव
- इफ़ेक्ट फ़ॉर्मेट
- PowerPoint
- प्रस्तुति
- Java
- Aspose.Slides
description: "Aspose.Slides for Java का उपयोग करके उन्नत आकार प्रभावों के साथ अपने PPT और PPTX फ़ाइलों को बदलें—सेकंड में प्रभावशाली, पेशेवर स्लाइड्स बनाएं।"
---
## **परिचय**

PowerPoint में इफ़ेक्ट्स का उपयोग किसी आकार को उभारा करने के लिए किया जा सकता है, लेकिन वे [भरण](/slides/hi/java/shape-formatting/#gradient-fill) या रूपरेखाओं से अलग होते हैं। PowerPoint इफ़ेक्ट्स का उपयोग करके आप आकार पर विश्वसनीय परावर्तन, आकार की चमक फैलाना आदि बना सकते हैं।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह इफ़ेक्ट्स प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक आकार पर एक या अधिक इफ़ेक्ट्स लागू कर सकते हैं।

कुछ इफ़ेक्ट संयोजन अन्य की तुलना में बेहतर दिखते हैं। इसी कारण PowerPoint **Preset** के तहत विकल्प प्रदान करता है। Preset विकल्प दो या अधिक इफ़ेक्ट्स के संयोजन होते हैं जो अच्छे दिखने के लिए जाने जाते हैं। इस प्रकार, एक प्रीसेट चुनकर आपको विभिन्न इफ़ेक्ट्स का परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) वर्ग के तहत गुण और विधियाँ प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर समान इफ़ेक्ट्स लागू करने की अनुमति देती हैं।

## **छाया इफ़ेक्ट लागू करें**

Aspose.Slides for Java आकारों के लिए बाहरी और आंतरिक छायाओं का समर्थन करता है। आप उनके रंग, दिशा, दूरी और धुंधलापन त्रिज्या को अपनी प्रस्तुति के डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

स्लाइड पृष्ठभूमि के विरुद्ध एक कार्ड या पैनल को उभरता दिखाने के लिए बाहरी छाया का उपयोग करें। छाया आकार की किनारों से बाहर तक बढ़ती है, जिससे ऐसा प्रभाव पैदा होता है कि आकार स्लाइड के ऊपर उठाया गया है। अपने टेम्पलेट की प्रकाश व्यवस्था और शैली के साथ मेल खाने के लिए रंग, दिशा, दूरी और धुंधलापन त्रिज्या को समायोजित करें।

यह Java कोड दिखाता है कि कैसे एक आयत पर [बाहरी छाया इफ़ेक्ट](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) लागू किया जाए:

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

![छाया इफ़ेक्ट](shadow_effect.png)

#### **जब आकार घुमता है तो छाया दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, बाहरी छाया आकार के साथ घूमती है। अलग-अलग घूर्णन वाले आकारों को एक ही दिशा से प्रकाशित दिखाने के लिए, `false` के साथ [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) को कॉल करें और [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) का उपयोग करके उनकी छायाओं को समान दिशा दें।

उदाहरण दो नीले तीर बनाता है जिनकी ग्रे छाया 42 पॉइंट दाईं ओर (0°) ऑफ़सेट है। फिर स्लाइड को डुप्लिकेट करके दोनों तीरों को 90° घड़ी की दिशा में घुमाया जाता है।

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

दूसरी स्लाइड में, बायें तीर की छाया नीचे की ओर गिरती है, जबकि दायें तीर की छाया अभी भी दाईं ओर रहती है। कॉन्फ़िगर की गई दिशा दोनों छायाओं के लिए 0° बनी रहती है।

![90° घुमाव से पहले और बाद की PowerPoint रेंडरिंग। दोनों छायाएं दाईं ओर शुरू होती हैं। घुमाव के बाद, छाया बाईं तीर के नीचे और दाईं तीर के दाईं ओर रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

किसी टेम्पलेट की दृश्य शैली को पुनः उत्पन्न करते समय, कार्ड या पैनल को थोड़ा गहरा दिखाने के लिए आंतरिक छाया का उपयोग करें। बाहरी छाया आकार के बाहर तक विस्तारित होती है और उसे उठी हुई दिखाती है, जबकि आंतरिक छाया किनारों के अंदर की ओर शेड देती है।

[enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) को कॉल करें, फिर [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) द्वारा लौटाई गई छाया को कॉन्फ़िगर करें। बड़े ब्लर त्रिज्या मान नरम किनारे उत्पन्न करते हैं।

यह Java उदाहरण हल्के नीले कार्ड पर गहरे ग्रे आंतरिक छाया बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है। छाया की दिशा 225 डिग्री, दूरी 7 पॉइंट, और ब्लर त्रिज्या 6 पॉइंट है:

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

![आंतरिक छाया के साथ हल्का नीला आयत](inner_shadow_effect.png)

आंतरिक छाया को हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) को कॉल करें।

### **प्रीसेट छाया लागू करें, बदलें और हटाएँ**

[enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) को कॉल करें और [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) का उपयोग करके एक [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) चुनें। शैली बदलने के लिए समान आकार पर प्रीसेट बदलें। छाया को हटाने के लिए, [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) को कॉल करें; इससे भरण और रूपरेखा सुरक्षित रहती है।

यह उदाहरण एक स्लाइड पर चार चरणों को बगल बगल दिखाता है। दोनों छायाएं 10 पॉइंट ऑफ़सेट हैं। 225° दिशा पहली छाया को आयत के ऊपर और बाएं तरफ रखती है, और 45° दिशा दूसरी छाया को नीचे और दाएं तरफ रखती है।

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

| मूल | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **परावर्तन इफ़ेक्ट लागू करें**

Aspose.Slides for Java में परावर्तन इफ़ेक्ट लागू करने के लिए, आप आकारों में दर्पण जैसी परावर्तन जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह इफ़ेक्ट आपकी प्रस्तुतियों की सौंदर्यात्मकता को बढ़ाता है, जिससे आकार अधिक कोमल और परिष्कृत दिखते हैं। इसे सरल कोड के साथ आसानी से लागू किया जा सकता है, जिससे कई तत्वों पर निरंतर डिज़ाइन लागू करना तेज़ हो जाता है।

यह Java कोड दिखाता है कि कैसे एक आकार पर [परावर्तन इफ़ेक्ट](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) लागू किया जाए:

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

![परावर्तन इफ़ेक्ट](reflection_effect.png)

## **ग्लो इफ़ेक्ट लागू करें**

Aspose.Slides for Java में किसी आकार पर ग्लो इफ़ेक्ट लागू करने के लिए, आप आकारों के चारों ओर एक कोमल, चमकदार आभा जोड़ सकते हैं, रंग और आकार जैसी प्रोपर्टीज़ समायोजित कर सकते हैं। यह इफ़ेक्ट आकार को उभारा करता है और आपके प्रस्तुतीकरण में एक आकर्षक दृश्य तत्व जोड़ता है। यह न्यूनतम कोड के साथ लागू किया जा सकता है, जिससे स्लाइड्स की कुल आकर्षकता बढ़ती है।

यह Java कोड दिखाता है कि कैसे एक आकार पर [ग्लो इफ़ेक्ट](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) लागू किया जाए:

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

![ग्लो इफ़ेक्ट](glow_effect.png)

## **सॉफ्ट एज इफ़ेक्ट लागू करें**

Aspose.Slides for Java में सॉफ्ट एज इफ़ेक्ट लागू करने के लिए, आप आकार के किनारों के चारों ओर एक स्मूद, धुंधला संक्रमण बना सकते हैं। यह इफ़ेक्ट एक अधिक नरम और सटीक लुक जोड़ता है, जो उन डिज़ाइनों के लिए उपयुक्त है जिनमें कोमल, धीमी किनारी दिखावट चाहिए। आप विभिन्न आकारों में उपयोग के लिए वांछित प्रभाव प्राप्त करने हेतु त्रिज्या जैसे पैरामीटर को आसानी से समायोजित कर सकते हैं।

यह Java कोड दिखाता है कि कैसे एक आकार पर [सॉफ्ट एज इफ़ेक्ट](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) लागू किया जाए:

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

![सॉफ्ट एज इफ़ेक्ट](soft_edges_effect.png)

## **ब्लर इफ़ेक्ट लागू करें**

आकार ब्लर का उपयोग आकार की भराव और रूपरेखा को नरम करने के लिए किया जाता है, जबकि आकार को संपादन योग्य रखा जाता है। आकार के इफ़ेक्ट फ़ॉर्मेट पर [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) को कॉल करें। त्रिज्या पॉइंट में मापी जाती है (1/72 इंच): गैर-नकारात्मक मान उपयोग करें, बड़े मान अधिक तीव्र ब्लर उत्पन्न करते हैं। शून्य त्रिज्या का अर्थ कोई परिवर्तन नहीं है।

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) सेटिंग इफ़ेक्ट की दृश्य सीमाओं को नियंत्रित करती है। `false` होने पर ब्लर मूल पेंट किए गए सीमाओं, जिसमें रूपरेखा भी शामिल है, तक सीमित रहता है। `true` होने पर ब्लर इन सीमाओं से बाहर तक विस्तारित हो सकता है। इन सेटिंग्स से आकार की स्थिति या आयाम नहीं बदलते।

नीचे का तुलना एक ही भराव, रूपरेखा और आकार आयाम का उपयोग करके बनाई गई है। शीर्ष पंक्ति में `grow = false`; नीचे पंक्ति में `grow = true`।

![मूल आयत बनाम 5 और 15 पॉइंट ब्लर त्रिज्या, grow अक्षम और सक्षम](shape_blur_comparison.png)

यह Java उदाहरण एक नारंगी आयत को डार्क ब्लू रूपरेखा के साथ बनाता है, 5 पॉइंट ब्लर लागू करता है, फिर फिर से [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) को कॉल करके 15 पॉइंट ब्लर पर अपडेट करता है। दोनों ब्लर स्थितियों को सहेजता है, फिर [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) को कॉल करके ब्लर बिना संदर्भ के आकार को सहेजता है।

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

आकार ब्लर भराव और रूपरेखा को साथ में प्रभावित करता है। सॉफ्ट एज इफ़ेक्ट आकार की किनारों को फेड करता है, जबकि छाया ब्लर केवल छाया को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन इफ़ेक्ट इमेज सामग्री पर काम करता है; यह उदाहरण आकार को इमेज में बदलें बिना सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक आकार की [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) विधि उसकी आधारभूत भराव सेटिंग्स लौटाती है। दूसरी भराव जोड़ने के लिए [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) को कॉल करें। ओवरले पर लौटाए गए [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) से प्राप्त [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) का उपयोग करके ओवरले का रंग सेट करें। इसका [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) मेथड एक [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) मान लेता है जो दो भरावों के संयोजन को नियंत्रित करता है।

उदाहरण मूल नीले आयत को तुलना के लिए रखता है। एक प्रति पर ठोस कोरल ओवरले लागू करता है, फिर अगली प्रति पर केवल ब्लेंड मोड बदलता है। अंतिम प्रति पर, [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) ओवरले को हटा देता है ताकि आधारभूत भराव दिखे।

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

PowerPoint में `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल से मेल खाता है।

![PowerPoint में चार आयत, बाएं से दाएं: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई इफ़ेक्ट्स लागू कर सकता हूँ?**

हां, आप एक ही आकार पर छाया, परावर्तन, ग्लो आदि विभिन्न इफ़ेक्ट्स को संयोजित कर अधिक गतिशील रूप दे सकते हैं।

**मैं किन आकृतियों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

आप ऑटोशेप, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट और कई अन्य प्रकार की आकृतियों पर इफ़ेक्ट्स लागू कर सकते हैं।

**क्या मैं समूहित आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

हां, आप समूहित आकारों पर इफ़ेक्ट्स लागू कर सकते हैं। इफ़ेक्ट पूरी समूह पर लागू होगा।