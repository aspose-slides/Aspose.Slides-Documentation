---
title: ".NET में प्रस्तुतियों में आकार प्रभाव लागू करें"
linktitle: "आकार प्रभाव"
type: docs
weight: 30
url: /hi/net/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- प्रतिबिंब प्रभाव
- ग्लो प्रभाव
- नरम किनारा प्रभाव
- प्रभाव स्वरूप
- PowerPoint
- प्रस्तुति
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET का उपयोग करके उन्नत आकार प्रभावों के साथ अपनी PPT और PPTX फ़ाइलों को परिवर्तित करें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड्स बनाएं।"
---
## **परिचय**

PowerPoint में प्रभावों का उपयोग किसी आकार को उभारा हुआ बनाने के लिए किया जा सकता है, लेकिन वे [भरण](/slides/hi/net/shape-formatting/#gradient-fill) या रूपरेखाओं से अलग होते हैं। PowerPoint प्रभावों का उपयोग करके आप किसी आकार पर विश्वसनीय प्रतिबिंब, आकार की चमक आदि बना सकते हैं।

![आकृति प्रभाव](shape-effect.png)

PowerPoint छह प्रभाव प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप किसी आकार पर एक या अधिक प्रभाव लागू कर सकते हैं।

कुछ प्रभाव संयोजन दूसरों की तुलना में बेहतर दिखते हैं। इस कारण PowerPoint में **Preset** के तहत विकल्प होते हैं। Preset विकल्प मूलतः दो या अधिक प्रभावों के एक ज्ञात अच्छा संयोजन होते हैं। इस तरह, एक पूर्वनिर्धारित चुनकर आपको अलग-अलग प्रभावों का परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) क्लास के तहत गुण और विधियाँ प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर वही प्रभाव लागू करने की अनुमति देता है।

## **छाया प्रभाव लागू करें**

Aspose.Slides for .NET आकारों के लिए बाहरी और आंतरिक छाया का समर्थन करता है। आप उनका रंग, दिशा, दूरी और ब्लर त्रिज्या अनुकूलित कर सकते हैं ताकि वह आपके प्रस्तुतिकरण के डिज़ाइन से मेल खाए।

### **बाहरी छाया लागू करें**

बाहरी छाया का उपयोग करके आप किसी कार्ड या पैनल को स्लाइड पृष्ठभूमि के खिलाफ उभारा हुआ बना सकते हैं। छाया आकार की किनारों से बाहर तक विस्तारित होती है, जिससे ऐसा प्रभाव मिलता है कि आकार स्लाइड से ऊपर उठा हुआ है। इसके रंग, दिशा, दूरी और ब्लर त्रिज्या को टेम्पलेट की प्रकाश व्यवस्था और शैली के अनुसार समायोजित करें।

यह C# कोड दिखाता है कि कैसे [outer shadow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) को आयत पर लागू किया जाए:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![छाया प्रभाव](shadow_effect.png)

#### **जब कोई आकार घुमाया जाता है तो छाया की दिशा को नियंत्रित करें**

डिफ़ॉल्ट रूप से, [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true` है, इसलिए छाया आकार के साथ घुमती है। विभिन्न घूर्णन वाले आकारों को एक ही दिशा से प्रकाशित दिखाने के लिए, इस गुण को `false` सेट करें और उनकी छाया को समान [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) दें।

उदाहरण दो तीर बनाता है जिनकी ग्रे छाया दाईं ओर ऑफ़सेट है (`Direction = 0`)। फिर यह स्लाइड की प्रतिलिपि बनाता है और दोनों तीरों को 90° घड़ी की सुई की दिशा में घुमा देता है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

दूसरी स्लाइड पर, बायाँ तीर अपनी छाया नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी छाया दाईं ओर रखता है। दोनों छायाओं की कॉन्फ़िगर की गई दिशा 0° बनी रहती है।

![90° घुमाव से पहले और बाद में PowerPoint रेंडरिंग। दोनों छायाएँ दाईं ओर से शुरू होती हैं। घुमाव के बाद, बाएँ तीर की छाया नीचे चली जाती है और दाएँ तीर की छाया दाईं ओर बनी रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

जब आप किसी टेम्पलेट की दृश्य शैली को पुनरुत्पादित कर रहे हों, तो आंतरिक छाया का उपयोग करके कार्ड या पैनल को आकस्मिक दिखा सकते हैं। बाहरी छाया आकार के बाहर विस्तारित होती है और उसे उठे हुए दिखाती है, जबकि आंतरिक छाया किनारों के अंदर के हिस्से को छायांकित करती है।

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) को कॉल करें, फिर [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) को कॉन्फ़िगर करें। बड़े मान मुलायम किनारे उत्पन्न करते हैं।

यह C# उदाहरण हल्के नीले कार्ड को गहरा ग्रे आंतरिक छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![आंतरिक छाया के साथ हल्का नीला आयत](inner_shadow_effect.png)

आंतरिक छाया को हटाने के लिए, आकार के EffectFormat पर [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) को कॉल करें।

### **पूर्व निर्धारित छाया लागू करें, बदलें और हटाएँ**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) को कॉल करें और [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) को किसी नामित [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) पर सेट करें। शैलियों को बदलने के लिए, उसी आकार पर पूर्वनिर्धारित बदलें। छाया को हटाने के लिए, [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) को कॉल करें जबकि भराव और रूपरेखा बनी रहती है।

यह उदाहरण प्रत्येक चरण पर आयत की एक प्रतिलिपि रखता है। दोनों छायाएँ 10 पॉइंट्स द्वारा ऑफ़सेट हैं। 225° की दिशा पहली छाया को आयत के ऊपर और बाईं ओर रखती है, और 45° की दिशा दूसरी को नीचे और दाईं ओर रखती है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| मूल | पहला पूर्वनिर्धारित | दूसरा पूर्वनिर्धारित | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपरी बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![निचला दाएँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **प्रतिबिंब प्रभाव लागू करें**

Aspose.Slides for .NET में प्रतिबिंब प्रभाव लागू करने के लिए आप आकारों पर दर्पण-समान प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव आपके प्रस्तुतियों की सौंदर्यशास्त्र को अधिक परिष्कृत बनाता है। इसे सरल कोड के साथ लागू करना आसान है, जिससे कई तत्वों पर निरंतर डिज़ाइन के लिए जल्दी लागू किया जा सकता है।

यह C# कोड दिखाता है कि कैसे [reflection effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) को आकार पर लागू किया जाए:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![प्रतिबिंब प्रभाव](reflection_effect.png)

### **प्रतिबिंब फ़ेड को नियंत्रित करें**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) और [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) यह निर्धारित करते हैं कि फ़ेड कहाँ शुरू और समाप्त होती है, ग्रेडिएंट के साथ दूरी के प्रतिशत के रूप में। [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) और [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) यह तय करते हैं कि उन स्थितियों पर प्रतिबिंब कितनी अपारदर्शी है। उदाहरण के लिये, 0% और 50% स्थितियों तथा 80% और 0% अपारदर्शिता के साथ, प्रतिबिंब 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के आधे रास्ते पर पूरी तरह पारदर्शी हो जाता है।

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) वह कोण निर्धारित करता है जिससे प्रतिबिंब आकार से ऑफ़सेट होता है। [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) वह कोन निर्धारित करता है जिसमें अपारदर्शिता बदलती है। उदाहरण सभी पाँच प्रतिबिंबों को उनके आयतों के नीचे रखता है और उनका स्केल, दूरी और ब्लर समान रखता है।

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var settings = new (int StartPos, int EndPos, int StartOpacity, int EndOpacity, int FadeAngle)[]
{
    (0, 100, 80, 0, 90),
    (50, 100, 80, 0, 90),
    (0, 50, 80, 0, 90),
    (0, 100, 50, 25, 90),
    (0, 100, 80, 0, 0)
};

for (int i = 0; i < settings.Length; i++)
{
    var fade = settings[i];
    var x = 16 + 144 * i;
    
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
    shape.EffectFormat.EnableReflectionEffect();
    var reflection = shape.EffectFormat.ReflectionEffect;
    reflection.RectangleAlign = RectangleAlignment.Bottom;
    reflection.Direction = 90;
    reflection.Distance = 6;
    reflection.ScaleHorizontal = 100;
    reflection.ScaleVertical = -100;
    reflection.BlurRadius = 0;
    reflection.StartPosAlpha = fade.StartPos;
    reflection.EndPosAlpha = fade.EndPos;
    reflection.StartReflectionOpacity = fade.StartOpacity;
    reflection.EndReflectionOpacity = fade.EndOpacity;
    reflection.FadeDirection = fade.FadeAngle;
}

presentation.Save("reflection_fade.pptx", SaveFormat.Pptx);
```

![एक पंक्ति में पाँच लेबल वाले आयत। पहले चार प्रतिबिंब नीचे की ओर फ़ेड होते हैं और अंतिम दाईं ओर फ़ेड होता है।](reflection_fade.png)

यह चित्र बाएँ से दाएँ तक के पाँच सेटिंग्स को दर्शाता है।

- **बेसलाइन.** अपारदर्शिता 80% से 0% तक पूरी ऊँचाई पर घटती है।  
- **बाद में शुरू.** ऊपर का आधा हिस्सा 80% अपारदर्शिता पर रहता है। फ़ेड आधे रास्ते से शुरू होता है।  
- **जल्दी समाप्त.** प्रतिबिंब आधे रास्ते पर 0% अपारदर्शिता तक पहुँचता है, जिससे निचला आधा पारदर्शी रह जाता है।  
- **विभिन्न अपारदर्शिताएँ.** फ़ेड पूरी ऊँचाई को कवर करता है, 50% अपारदर्शिता से शुरू होकर 25% पर समाप्त होता है, इसलिए नीचे का किनारा दिखाई देता है।  
- **क्षैतिज फ़ेड.** सबसे बाएँ आयत के बेसलाइन से तुलना करें। दोनों प्रतिबिंब 90° पर नीचे ऑफ़सेट हैं। फ़ेड का कोण 90° से 0° करने से ग्रेडिएंट दाईं ओर मोड़ जाता है।

## **ग्लो प्रभाव लागू करें**

Aspose.Slides for .NET में आप आकार के आसपास एक नरम, चमकदार आभा जोड़ सकते हैं, रंग और आकार जैसे गुण समायोजित करके। यह प्रभाव आकारों को उभारता है और आपके प्रस्तुतिकरण में आकर्षक दृश्य तत्व जोड़ता है। इसे न्यूनतम कोड के साथ लागू करना आसान है, जिससे आपकी स्लाइड्स की समग्र रूपरेखा सुधरती है।

यह C# कोड दिखाता है कि कैसे [ग्लो प्रभाव](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) को आकार पर लागू किया जाए:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![ग्लो प्रभाव](glow_effect.png)

## **नरम किनारे प्रभाव लागू करें**

Aspose.Slides for .NET में आप आकार के किनारों के आसपास एक सुगम, धुंधला संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत दिखावट जोड़ता है, जो उन डिज़ाइनों के लिए उपयुक्त है जिन्हें हल्के, मुलायम रूप की आवश्यकता होती है। आप विभिन्न आकारों में वांछित प्रभाव प्राप्त करने के लिए त्रिज्या जैसे पैरामीटर आसानी से समायोजित कर सकते हैं।

यह C# कोड दिखाता है कि कैसे [नरम किनारों](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) को आकार पर लागू किया जाए:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![नरम किनारे प्रभाव](soft_edges_effect.png)

## **ब्लर प्रभाव लागू करें**

शेप ब्लर का उपयोग करके आप आकार की भराव और रूपरेखा को मुलायम बना सकते हैं जबकि आकार संपादन योग्य रहता है। आकार के EffectFormat पर [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) को कॉल करें। त्रिज्या पॉइंट्स में मापी जाती है (1/72 इंच): गैर-नकारात्मक मान उपयोग करें, बड़े मान अधिक तेज़ ब्लर देते हैं। शून्य त्रिज्या आकार को अपरिवर्तित छोड़ती है।

[Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) सेटिंग प्रभाव की दृश्य सीमाओं को नियंत्रित करती है। `false` होने पर ब्लर मूल पेंट की सीमाओं तक ही सीमित रहता है, जिसमें रूपरेखा भी शामिल है। `true` होने पर ब्लर उन सीमाओं से बाहर भी फैल सकता है। दोनों सेटिंग्स आकार की स्थिति या आयामों को बदलती नहीं हैं।

नीचे का तुलना एक ही भराव, रूपरेखा और आकार आयामों का उपयोग करता है। ऊपर की पंक्ति में `grow = false` है; नीचे की पंक्ति में `grow = true`।

![मूल आयत की तुलना 5 और 15 पॉइंट्स ब्लर त्रिज्या, grow अक्षम और सक्षम के साथ](shape_blur_comparison.png)

यह C# उदाहरण नारंगी आयत को गहरी नीली रूपरेखा के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, फिर फिर से [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) को कॉल करके 15‑पॉइंट ब्लर पर अपडेट करता है। यह दोनों धुंधले अवस्थाएँ सहेजता है, फिर [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) को कॉल करके ब्लर के बिना आकार को सहेजता है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

शेप ब्लर भराव और रूपरेखा दोनों को प्रभावित करता है। नरम किनारे प्रभाव आकार के किनारों को धुंधला करता है, जबकि शैडो ब्लर केवल शैडो को मुलायम बनाता है। छवि रूपांतरण प्रभाव छवि सामग्री पर काम करते हैं; यह उदाहरण आकार को छवि में परिवर्तित किए बिना सीधे उसके EffectFormat पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक आकार का [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) उसकी आधारभूत भराव को परिभाषित करता है। दूसरे भराव को जोड़ने के लिए [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) को कॉल करें। [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) के [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) को ओवरले रंग सेट करने के लिए उपयोग करें। इसका [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) प्रॉपर्टी एक [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) मान लेता है जो दो भरावों के सम्मिलन को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीले आयत को रखता है। एक प्रतिलिपि पर ठोस कोरल ओवरले लागू करता है, फिर अगली प्रतिलिपि पर केवल ब्लेंड मोड बदलता है। अंतिम प्रतिलिपि पर, [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) ओवरले को हटाता है जिससे आधारभूत भराव पुनः प्रदर्शित होता है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

PowerPoint में `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान रहती है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे جانے वाले प्रश्न**

**क्या मैं एक ही आकार पर कई प्रभाव लागू कर सकता हूँ?**

हां, आप एक ही आकार पर छाया, प्रतिबिंब और ग्लो जैसे विभिन्न प्रभावों को संयोजित करके अधिक गतिशील दृश्यमान बनावट बना सकते हैं।

**मैं किन आकारों पर प्रभाव लागू कर सकता हूँ?**

आप विभिन्न आकारों पर प्रभाव लागू कर सकते हैं, जिसमें ऑटोशेप, चार्ट, तालिका, चित्र, स्मार्टआर्ट ऑब्जेक्ट, OLE ऑब्जेक्ट और अधिक शामिल हैं।

**क्या मैं समूहित आकारों पर प्रभाव लागू कर सकता हूँ?**

हां, आप समूहित आकारों पर प्रभाव लागू कर सकते हैं। प्रभाव पूरे समूह पर लागू होगा।