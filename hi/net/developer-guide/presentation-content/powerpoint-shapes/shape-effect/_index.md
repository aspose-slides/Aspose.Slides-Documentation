---
title: .NET में प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/net/shape-effect/
keywords:
- आकार प्रभाव
- छाया प्रभाव
- परावर्तन प्रभाव
- चमक प्रभाव
- मुलायम किनारे प्रभाव
- इफ़ेक्ट फ़ॉर्मेट
- PowerPoint
- प्रस्तुति
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET का उपयोग करके अपने PPT और PPTX फ़ाइलों को उन्नत आकार प्रभावों से बदलें-सेकंड में प्रभावशाली, पेशेवर स्लाइड बनाएं।"
---
## **परिचय**

PowerPoint में इफ़ेक्ट्स का उपयोग किसी आकार को प्रमुख बनाने के लिए किया जा सकता है, लेकिन ये [भराव](/slides/hi/net/shape-formatting/#gradient-fill) या outlines से अलग होते हैं। PowerPoint इफ़ेक्ट्स का उपयोग करके आप किसी आकार पर विश्वासयोग्य प्रतिबिंब बना सकते हैं, आकार की चमक फैलाना आदि कर सकते हैं।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह इफ़ेक्ट्स प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक या अधिक इफ़ेक्ट्स को एक आकार पर लागू कर सकते हैं।

कुछ इफ़ेक्ट्स के संयोजन दूसरों की तुलना में बेहतर दिखते हैं। इस कारण से PowerPoint में **Preset** के तहत विकल्प होते हैं। Preset विकल्प मूलतः दो या अधिक इफ़ेक्ट्स के ज्ञात सुन्दर संयोजन होते हैं। इस प्रकार, प्रीसेट चुनने से आपको विभिन्न इफ़ेक्ट्स का परीक्षण या संयोजन करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) क्लास के तहत गुण और मेथड्स प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर समान इफ़ेक्ट्स लागू करने की अनुमति देते हैं।

## **छाया प्रभाव लागू करें**

Aspose.Slides for .NET आकारों के लिए बाहरी और आंतरिक छाया का समर्थन करता है। आप उनके रंग, दिशा, दूरी और ब्लर त्रिज्या को अपनी प्रस्तुति की डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

एक बाहरी छाया का उपयोग करके कार्ड या पैनल को स्लाइड पृष्ठभूमि के मुकाबले प्रमुख बना सकते हैं। छाया आकार के किनारों से परे तक विस्तारित होती है, जिससे ऐसा प्रभाव मिलता है कि आकार स्लाइड के ऊपर उठा हुआ है। रंग, दिशा, दूरी और ब्लर त्रिज्या को टेम्प्लेट की प्रकाश व्यवस्था और शैली के अनुसार समायोजित करें।

यह C# कोड दिखाता है कि कैसे [बाहरी छाया प्रभाव](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) को एक आयत में लागू किया जाए:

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

#### **एक आकार घुमाने पर छाया की दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true` है, इसलिए छाया आकार के साथ घूमती है। विभिन्न घूर्णनों वाले आकारों को समान दिशा से प्रकाशित दिखाने के लिए इस गुण को `false` सेट करें और उनके छायाओं को समान [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) दें।

उदाहरण दो तीर बनाता है जिनकी ग्रे छायाएँ दाईं ओर ( `Direction = 0` ) ऑफ़सेट होती हैं। फिर स्लाइड को डुप्लिकेट करके दोनों तीरों को 90° क्लॉकवाइस घुमा देता है।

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

दूसरी स्लाइड में, बायाँ तीर अपनी छाया नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी छाया दाईं ओर डालता रहता है। दोनों छायाओं की कॉन्फ़िगर की गई दिशा 0° बनी रहती है।

![90° घूर्णन से पहले और बाद में PowerPoint रेंडरिंग। दोनों छायाएँ दाईं ओर शुरू होती हैं। घूर्णन के बाद, बायें तीर के नीचे छाया आती है और दायें तीर के दाईं ओर बनी रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

टेम्प्लेट की दृश्य शैली को पुन: उत्पन्न करते समय, कार्ड या पैनल को प्रतिबिंबित दिखाने के लिए आंतरिक छाया का उपयोग करें। बाहरी छाया आकार के बाहर विस्तारित होती है और इसे उठे हुए दिखाती है, जबकि आंतरिक छाया उसके किनारों के अंदर भाग को शेड करती है।

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) को कॉल करें, फिर [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) को कॉन्फ़िगर करें। बड़े मान मुलायम किनारे उत्पन्न करते हैं।

यह C# उदाहरण हल्के नीले कार्ड को गहरे ग्रे आंतरिक छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है:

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

आंतरिक छाया को हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) को कॉल करें।

### **प्रीसेट छाया लागू करें, बदलें, और हटाएँ**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) को कॉल करें और [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) को नामित [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) पर सेट करें। शैलियों को बदलने के लिए, उसी आकार पर प्रीसेट बदलें। छाया को हटाने और भराव तथा आउटलाइन को बनाए रखने के लिए [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) को कॉल करें।

यह उदाहरण प्रत्येक चरण पर आयत की एक प्रति रखता है। दोनों छायाएँ 10 पॉइंट द्वारा ऑफ़सेट होती हैं। 225° दिशा पहली छाया को आयत के ऊपर और बाईं ओर रखती है, और 45° दिशा दूसरी को नीचे और दाईं ओर रखती है।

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

| मूल | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपरी बायाँ ड्रॉप शैडो](preset_shadow_top_left.png) | ![निचला दायाँ ड्रॉप शैडो](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **परावर्तन प्रभाव लागू करें**

Aspose.Slides for .NET में परावर्तन प्रभाव लागू करने के लिए आप आकारों में एक आयना जैसे प्रतिबिंब को जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर को समायोजित कर सकते हैं। यह प्रभाव आपके प्रस्तुतियों की सौंदर्यशास्त्र को बेहतर बनाता है, जिससे आकार अधिक परिष्कृत दिखते हैं। इसे सरल कोड के साथ लागू करना आसान है, जिससे कई तत्वों में सुसंगत डिज़ाइन जल्दी प्राप्त होता है।

यह C# कोड दिखाता है कि कैसे [परावर्तन प्रभाव](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) को एक आकार में लागू किया जाए:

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

![परावर्तन प्रभाव](reflection_effect.png)

## **चमक प्रभाव लागू करें**

Aspose.Slides for .NET में किसी आकार पर चमक प्रभाव लागू करने के लिए आप आकारों के चारों ओर एक नरम, प्रकाशमान आभा जोड़ सकते हैं, रंग और आकार जैसी विशेषताओं को समायोजित कर सकते हैं। यह प्रभाव आकारों को प्रमुख बनाता है और आपके प्रस्तुति में आकर्षक दृश्य तत्व जोड़ता है। न्यूनतम कोड के साथ इसे लागू करना आसान है, जिससे आपकी स्लाइड्स का समग्र रूप बेहतर होता है।

यह C# कोड दिखाता है कि कैसे [चमक प्रभाव](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) को एक आकार में लागू किया जाए:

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

![चमक प्रभाव](glow_effect.png)

## **मुलायम किनारे प्रभाव लागू करें**

Aspose.Slides for .NET में मुलायम किनारे प्रभाव लागू करने के लिए आप आकार के किनारों के आसपास एक सुगम, धुंधला संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत दिखावट जोड़ता है, जो उन डिज़ाइन के लिए उपयुक्त है जिनमें कोमल, नरम उपस्थिति चाहिए। आप विभिन्न आकारों में वांछित प्रभाव पाने के लिए त्रिज्या जैसे पैरामीटर को आसानी से समायोजित कर सकते हैं।

यह C# कोड दिखाता है कि कैसे [मुलायम किनारे](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) को एक आकार में लागू किया जाए:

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

![मुलायम किनारे प्रभाव](soft_edges_effect.png)

## **ब्लर प्रभाव लागू करें**

आकार ब्लर का उपयोग करके आप आकार के भराव और आउटलाइन को नरम कर सकते हैं, जबकि आकार को संपादन योग्य रखते हैं। आकार के इफ़ेक्ट फ़ॉर्मेट पर [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) को कॉल करें। त्रिज्या पॉइंट्स में मापी जाती है (1/72 इंच): एक गैर-नकारात्मक मान उपयोग करें, बड़े मान अधिक मजबूत ब्लर उत्पन्न करते हैं। शून्य त्रिज्या का अर्थ है कोई परिवर्तन नहीं।

[Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) सेटिंग प्रभाव की दृश्यमान सीमाओं को नियंत्रित करती है। `false` के साथ, ब्लर मूल पेंटेड सीमाओं तक ही सीमित रहता है, जिसमें आउटलाइन भी शामिल है। `true` के साथ, ब्लर उन सीमाओं से परे विस्तार कर सकता है। दोनों सेटिंग्स आकार की स्थिति या आयामों को नहीं बदलतीं।

नीचे का तुलना समान भराव, आउटलाइन और आकार आयामों का उपयोग करती है। शीर्ष पंक्ति `grow = false` प्रयोग करती है; निचली पंक्ति `grow = true` प्रयोग करती है।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर त्रिज्या के साथ, जहाँ Grow निष्क्रिय और सक्रिय है](shape_blur_comparison.png)

यह C# उदाहरण एक नारंगी आयत को गहरे नीले आउटलाइन के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, और फिर फिर से [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) को कॉल करके 15‑पॉइंट ब्लर में अपडेट करता है। यह दोनों ब्लर स्थितियों को सहेजता है, फिर [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) को कॉल करके बिना ब्लर के आकार को सहेजता है।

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

आकार ब्लर भराव और आउटलाइन दोनों को साथ में प्रभावित करता है। मुलायम किनारे प्रभाव आकार के किनारों को फीका करता है, जबकि छाया ब्लर केवल छाया को नरम करता है। चित्र परिवर्तन प्रभाव चित्र सामग्री पर कार्य करते हैं; यह उदाहरण आकार को छवि में परिवर्तित किए बिना सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है।

## **फ़िल ओवरले लागू करें**

एक आकार का [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) उसकी मूल भराव को परिभाषित करता है। दूसरे भराव को जोड़ने के लिए [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) को कॉल करें। ओवरले रंग सेट करने के लिए [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) के [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) का उपयोग करें। उसकी [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) प्रॉपर्टी एक [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) मान लेती है जो दो भरावों के संयोजन को नियंत्रित करती है।

उदाहरण तुलना के लिए मूल नीला आयत रखता है। यह एक कॉपी पर ठोस मूंगा ओवरले लागू करता है, फिर अगले कॉपी पर केवल ब्लेंड मोड बदलता है। अंतिम कॉपी पर, [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) ओवरले को हटाता है ताकि मूल भराव प्रकट हो।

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

PowerPoint में, `Multiply` नीले आयत को गहरा करता है और `Screen` उसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान हो जाता है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं समान आकार पर कई प्रभाव लागू कर सकता हूँ?**

हाँ, आप एक ही आकार पर शैडो, परावर्तन और चमक जैसे विभिन्न प्रभावों को संयोजित करके अधिक गतिशील रूप प्राप्त कर सकते हैं।

**मैं किन आकारों पर प्रभाव लागू कर सकता हूँ?**

आप विभिन्न आकारों पर प्रभाव लागू कर सकते हैं, जिनमें ऑटोशेप, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट, OLE ऑब्जेक्ट और अन्य शामिल हैं।

**क्या मैं समूहबद्ध आकारों पर प्रभाव लागू कर सकता हूँ?**

हाँ, आप समूहबद्ध आकारों पर प्रभाव लागू कर सकते हैं। प्रभाव पूरी समूह पर लागू होगा।