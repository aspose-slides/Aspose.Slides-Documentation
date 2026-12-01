---
title: Android पर WordArt इफ़ेक्ट्स बनाएं और लागू करें
linktitle: WordArt
type: docs
weight: 110
url: /hi/androidjava/wordart/
keywords:
- WordArt
- WordArt बनाएं
- WordArt टेम्प्लेट
- WordArt इफ़ेक्ट
- शैडो इफ़ेक्ट
- रिफ़्लेक्शन इफ़ेक्ट
- ग्लो इफ़ेक्ट
- WordArt ट्रांसफ़ॉर्मेशन
- 3डी इफ़ेक्ट
- बाहरी शैडो इफ़ेक्ट
- आंतरिक शैडो इफ़ेक्ट
- Android
- Java
- Aspose.Slides
description: "Aspose.Slides for Android via Java में WordArt इफ़ेक्ट्स बनाएं और अनुकूलित करें। यह चरण-दर-चरण मार्गदर्शिका डेवलपर्स को Android पर पेशेवर टेक्स्ट के साथ प्रस्तुतियों को सुधारने में मदद करती है।"
---
## **अवलोकन**

WordArt इफ़ेक्ट्स आपको फ़िल, आउटलाइन, शैडो, रिफ़्लेक्शन, ग्लो, ट्रांसफ़ॉर्मेशन और 3D फ़ॉर्मेटिंग के साथ पाठ को स्टाइल करने की अनुमति देते हैं। यह लेख PowerPoint प्रस्तुतियों में Aspose.Slides for Android via Java का उपयोग करके इन इफ़ेक्ट्स को बनाने और अनुकूलित करने का तरीका बताता है, बिना Microsoft Office स्थापित किए।

## **साधारण WordArt टेम्प्लेट बनाएं और इसे पाठ पर लागू करें**

निम्नलिखित उदाहरण टेक्स्ट, फ़ॉन्ट, पैटर्न फ़िल और आउटलाइन सेट करके एक साधारण WordArt शैली बनाते हैं।

प्रत्येक उदाहरण एक नई प्रस्तुति बनाता है और उसकी पहली स्लाइड में एक आयत जोड़ता है; इनपुट फ़ाइल की आवश्यकता नहीं है। पहला उदाहरण टेक्स्ट को "Aspose.Slides" सेट करता है। आकार की स्थिति और आयाम पॉइंट्स में मापे जाते हैं:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();

    IPortion portion = textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
} finally {
    presentation.dispose();
}
```

फ़ॉन्ट को Arial Black, 36 पॉइंट पर सेट करें ताकि फ़ॉर्मेटिंग अधिक स्पष्ट दिखे:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);
} finally {
    presentation.dispose();
}
```

[SmallGrid](https://reference.aspose.com/slides/androidjava/com.aspose.slides/patternstyle/#SmallGrid) पैटर्न को गहरे नारंगी अग्रभूमि और सफेद पृष्ठभूमि के साथ लागू करें, फिर 1 पॉइंट चौड़ाई की काली टेक्स्ट आउटलाइन जोड़ें:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getFillFormat().setFillType(FillType.Pattern);
    int darkOrange = Color.rgb(255, 140, 0);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(darkOrange);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(Color.WHITE);
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(PatternStyle.SmallGrid);

    portion.getPortionFormat().getLineFormat().setWidth(1);
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(FillType.Solid);
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK);
} finally {
    presentation.dispose();
}
```

परिणामी टेक्स्ट:

![साधारण WordArt टेम्प्लेट](WordArt_template.png)

## **अन्य WordArt इफ़ेक्ट्स लागू करें**

निम्नलिखित उदाहरण दिखाते हैं कि शैडो, रिफ़्लेक्शन, ग्लो, ट्रांसफ़ॉर्मेशन और 3D इफ़ेक्ट्स को टेक्स्ट पर कैसे लागू किया जाए।

### **बाहरी शैडो इफ़ेक्ट लागू करें**

बाहरी शैडो टेक्स्ट के पीछे शैडो डालकर गहराई जोड़ता है। आप इसके रंग, दिशा, दूरी, ब्लर रेडियस, स्केल और स्क्यू को अनुकूलित कर सकते हैं।

यह उदाहरण [enableOuterShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableOuterShadowEffect--) को कॉल करता है और 4‑पॉइंट ब्लर रेडियस, 230‑डिग्री दिशा और 30‑पॉइंट दूरी के साथ काली शैडो सेट करता है। 100 स्केल मान शैडो का आकार बनाए रखते हैं, जबकि क्षैतिज स्क्यू इसे 20‑डिग्री तक झुका देता है। अल्फा ट्रांसफ़ॉर्म इसकी अपारदर्शिता को 32 % पर सेट करता है:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect();
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.BLACK);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.32f);
} finally {
    presentation.dispose();
}
```

परिणामी टेक्स्ट:

![बाहरी शैडो इफ़ेक्ट](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- जब बाहरी और प्रीसेट शैडो को एक साथ उपयोग किया जाता है, तो केवल बाहरी शैडो लागू होती है।
- यदि बाहरी और आंतरिक शैडो को साथ‑साथ उपयोग किया जाता है, तो परिणाम स्वरूप इफ़ेक्ट PowerPoint संस्करण पर निर्भर करता है। उदाहरण के लिए, PowerPoint 2013 में इफ़ेक्ट दो गुना हो जाता है, जबकि PowerPoint 2007 में केवल बाहरी शैडो लागू होती है।
{{% /alert %}}

### **रिफ़्लेक्शन इफ़ेक्ट लागू करें**

रिफ़्लेक्शन टेक्स्ट की एक प्रतिबिंबित प्रतिलिपि बनाता है। उसके स्थान, स्केल, ब्लर और अपारदर्शिता को समायोजित करके उसकी उपस्थिति को नियंत्रित करें।

यह उदाहरण [enableReflectionEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableReflectionEffect--) को कॉल करता है और -100 % स्केल के साथ रिफ़्लेक्शन को वर्टिकली फ़्लिप करता है। यह 0.5‑पॉइंट ब्लर रेडियस और 4.72‑पॉइंट दूरी का उपयोग करता है। अपारदर्शिता 0 % से 60 % स्थिति तक 60 % से 0.9 % तक घटती है:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect();
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(0f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(0.9f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.BottomLeft);
} finally {
    presentation.dispose();
}
```

परिणामी टेक्स्ट:

![रिफ़्लेक्शन इफ़ेक्ट](reflection_effect.png)

ग्रेडिएंट स्थितियों, अपारदर्शिता मानों और फ़ेड एंगलों की दृश्य तुलना के लिए देखें [रिफ़्लेक्शन फ़ेड को नियंत्रित करें](/slides/hi/androidjava/shape-effect/#control-the-reflection-fade)।

### **ग्लो इफ़ेक्ट लागू करें**

ग्लो टेक्स्ट के आसपास एक मुलायम रंगीन आउटलाइन जोड़ता है। रंग, अपारदर्शिता और रेडियस को समायोजित करके इफ़ेक्ट को नियंत्रित करें।

यह उदाहरण [enableGlowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableGlowEffect--) को कॉल करता है और 54 % अपारदर्शिता और 7 पॉइंट रेडियस के साथ लाल ग्लो लागू करता है:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableGlowEffect();
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(Color.RED);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.54f);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7);
} finally {
    presentation.dispose();
}
```

परिणामी टेक्स्ट:

![ग्लो इफ़ेक्ट](glow_effect.png)

### **WordArt ट्रांसफ़ॉर्मेशन लागू करें**

WordArt ट्रांसफ़ॉर्मेशन टेक्स्ट ब्लॉक को मोड़ते, खींचते या वॉर्p करते हैं।

[setTransform](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textframeformat/#setTransform-byte-) को [ArchUpPour](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textshapetype/#ArchUpPour) पर सेट करें ताकि पूरी टेक्स्ट फ्रेम ऊपर की ओर कर्व हो:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");
    textFrame.getTextFrameFormat().setTransform(TextShapeType.ArchUpPour);
} finally {
    presentation.dispose();
}
```

परिणामी टेक्स्ट:

![WordArt ट्रांसफ़ॉर्मेशन](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for Android via Java पूर्वनिर्धारित [ट्रांसफ़ॉर्मेशन प्रकार](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textshapetype/) का सेट प्रदान करता है।
{{% /alert %}}

### **Shapes और टेक्स्ट पर 3D इफ़ेक्ट्स लागू करें**

आप किसी आकार या उसके टेक्स्ट पर 3D इफ़ेक्ट्स लागू कर सकते हैं। बिवेल, एक्सट्रूजन, लाइटिंग और कैमरा सेटिंग्स परिणामस्वरूप उपस्थिति को नियंत्रित करती हैं।

निम्न उदाहरण [ThreeDFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/threedformat/) का उपयोग करके आयत में गोलाकार बिवेल, नारंगी एक्सट्रूजन और गहरे लाल कंटूर जोड़ता है। बिवेल आयाम, एक्सट्रूजन ऊँचाई, कंटूर चौड़ाई और गहराई पॉइंट्स में मापी जाती है। प्लास्टिक सामग्री, Z‑अक्ष के चारों ओर 40 डिग्री घुमाए गए संतुलित लाइटिंग, और पर्सपेक्टिव कैमरा उसकी उपस्थिति निर्धारित करते हैं:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    autoShape.getTextFrame().setText("Aspose.Slides");

    autoShape.getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelBottom().setHeight(10.5);
    autoShape.getThreeDFormat().getBevelBottom().setWidth(10.5);

    autoShape.getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelTop().setHeight(12.5);
    autoShape.getThreeDFormat().getBevelTop().setWidth(11);

    int orange = Color.rgb(255, 165, 0);
    autoShape.getThreeDFormat().getExtrusionColor().setColor(orange);
    autoShape.getThreeDFormat().setExtrusionHeight(6);

    int darkRed = Color.rgb(139, 0, 0);
    autoShape.getThreeDFormat().getContourColor().setColor(darkRed);
    autoShape.getThreeDFormat().setContourWidth(1.5);

    autoShape.getThreeDFormat().setDepth(3);

    autoShape.getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    autoShape.getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    autoShape.getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    autoShape.getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    autoShape.getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

परिणामी आकार:

![shape 3D इफ़ेक्ट](shape_3D_effect.png)

यह उदाहरण समान 3D फ़ॉर्मेटिंग को टेक्स्ट पर [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textframeformat/#getThreeDFormat--) के माध्यम से लागू करता है। छोटे बिवेल अक्षर किनारों को आकार देते हैं, जबकि एक्सट्रूजन और लाइटिंग टेक्स्ट को गहराई प्रदान करती है:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5);

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4);

    int orange = Color.rgb(255, 165, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange);
    textFrame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6);

    int darkRed = Color.rgb(139, 0, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(darkRed);
    textFrame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5);

    textFrame.getTextFrameFormat().getThreeDFormat().setDepth(3);

    textFrame.getTextFrameFormat().getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    textFrame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

परिणामी टेक्स्ट:

![text 3D इफ़ेक्ट](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
टेक्स्ट या उसके आकार पर 3D इफ़ेक्ट्स का अनुप्रयोग—और इन इफ़ेक्ट्स के बीच अन्तर्क्रिया—विशिष्ट नियमों द्वारा नियंत्रित होते हैं। एक दृश्य पर विचार करें जिसमें टेक्स्ट और उसे शामिल करने वाला आकार दोनों हैं। 3D इफ़ेक्ट में ऑब्जेक्ट का 3D प्रतिनिधित्व और वह दृश्य शामिल होता है जिसमें इसे रखा गया है।

- यदि दोनों आकार और टेक्स्ट के लिए एक दृश्य सेट किया गया है, तो आकार का दृश्य प्राथमिकता लेता है और टेक्स्ट का दृश्य अनदेखा किया जाता है।
- यदि आकार का अपना दृश्य नहीं है लेकिन उसका 3D प्रतिनिधित्व है, तो टेक्स्ट का दृश्य उपयोग किया जाता है।
- यदि आकार के पास कोई 3D इफ़ेक्ट नहीं है, तो उसे समतल माना जाता है, और 3D इफ़ेक्ट केवल टेक्स्ट पर लागू होता है।

इन व्यवहारों को [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/androidjava/com.aspose.slides/threedformat/#getLightRig--) और [ThreeDFormat.getCamera](https://reference.aspose.com/slides/androidjava/com.aspose.slides/threedformat/#getCamera--) विधियों द्वारा नियंत्रित किया जाता है।
{{% /alert %}}

टेक्स्ट को समतल और पठनीय रखने के साथ-साथ उसके आकार की 3D फ़ॉर्मेटिंग बनाए रखने के लिए देखें [3D आकार पर टेक्स्ट को समतल रखें](/slides/hi/androidjava/3d-presentation/) जिसमें दोनों सेटिंग्स की तुलना और पूर्ण Java उदाहरण दिया गया है।

## **FAQ**

**क्या मैं विभिन्न फ़ॉन्ट या स्क्रिप्ट (जैसे Arabic, Chinese) के साथ WordArt इफ़ेक्ट्स उपयोग कर सकता हूँ?**

हां, Aspose.Slides for Android via Java यूनिकोड को समर्थन देता है और सभी प्रमुख फ़ॉन्ट और स्क्रिप्ट के साथ काम करता है। शैडो, फ़िल और आउटलाइन जैसे WordArt इफ़ेक्ट्स भाषा की परवाह किए बिना लागू किए जा सकते हैं, हालांकि फ़ॉन्ट उपलब्धता और रेंडरिंग सिस्टम फ़ॉन्ट्स पर निर्भर हो सकती है।

**क्या मैं स्लाइड मास्टर तत्वों पर WordArt इफ़ेक्ट्स लागू कर सकता हूँ?**

हां, आप मास्टर स्लाइड्स पर स्थित आकारों, जैसे शीर्षक प्लेसहोल्डर, फुटर या पृष्ठभूमि टेक्स्ट पर WordArt इफ़ेक्ट्स लागू कर सकते हैं। मास्टर लेआउट में किए गए परिवर्तन सभी संबंधित स्लाइडों में प्रतिबिंबित होंगे।

**क्या WordArt इफ़ेक्ट्स प्रस्तुति फ़ाइल आकार को प्रभावित करते हैं?**

थोड़ा। शैडो, ग्लो और ग्रेडिएंट फ़िल जैसे WordArt इफ़ेक्ट्स फ़ॉर्मेटिंग मेटाडेटा जोड़ने के कारण फ़ाइल आकार को थोड़ा बढ़ा सकते हैं, लेकिन अंतर आमतौर पर नगण्य रहता है।

**क्या मैं प्रस्तुति को सहेजे बिना WordArt इफ़ेक्ट्स का परिणाम पूर्वावलोकन कर सकता हूँ?**

हां, आप [ISlide.getImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/#getImage--) का उपयोग करके WordArt वाले स्लाइड्स को छवियों (जैसे PNG, JPEG) में रेंडर कर सकते हैं, या [IShape.getImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getImage--) का उपयोग करके व्यक्तिगत आकारों को रेंडर कर सकते हैं। इससे आप पूरी प्रस्तुति को सहेजने या निर्यात करने से पहले मेमोरी या स्क्रीन पर परिणाम का पूर्वावलोकन कर सकते हैं।