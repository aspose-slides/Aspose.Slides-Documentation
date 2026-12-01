---
title: .NET में WordArt इफ़ेक्ट्स बनाएं और लागू करें
linktitle: WordArt
type: docs
weight: 110
url: /hi/net/wordart/
keywords:
- WordArt
- WordArt बनाएं
- WordArt टेम्पलेट
- WordArt इफ़ेक्ट
- शैडो इफ़ेक्ट
- रिफ्लेक्शन इफ़ेक्ट
- ग्लो इफ़ेक्ट
- WordArt ट्रांसफ़ॉर्मेशन
- 3D इफ़ेक्ट
- बाहरी शैडो इफ़ेक्ट
- आंतरिक शैडो इफ़ेक्ट
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET में WordArt इफ़ेक्ट्स बनाएं और अनुकूलित करें। यह चरण-दर-चरण मार्गदर्शिका डेवलपर्स को C# में पेशेवर टेक्स्ट के साथ प्रस्तुतियों को बेहतर बनाने में मदद करती है।"
---
## **परिचय**

WordArt इफ़ेक्ट्स आपको टेक्स्ट को फ़िल्स, आउटलाइन, शैडोज़, रिफ्लेक्शन, ग्लो, ट्रांसफ़ॉर्मेशन, और 3D फ़ॉर्मैटिंग के साथ स्टाइल करने देते हैं। यह लेख बताता है कि Aspose.Slides for .NET का उपयोग करके, बिना Microsoft Office स्थापित किए, PowerPoint प्रस्तुतियों में इन इफ़ेक्ट्स को कैसे बनाया और कस्टमाइज़ किया जाए।

## **सादा WordArt टेम्पलेट बनाएँ और इसे टेक्स्ट पर लागू करें**

निम्न उदाहरण टेक्स्ट, फ़ॉन्ट, पैटर्न फ़िल और आउटलाइन सेट करके एक सादा WordArt शैली बनाते हैं।

हर उदाहरण नई प्रस्तुति बनाता है और उसकी पहली स्लाइड पर एक आयत जोड़ता है; कोई इनपुट फ़ाइल आवश्यक नहीं है। पहला उदाहरण टेक्स्ट को **Aspose.Slides** पर सेट करता है। आकार का स्थान और माप बिंदुओं में मापा जाता है:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;

var portion = textFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
```

फ़ॉर्मेटिंग को अधिक स्पष्ट करने के लिए फ़ॉन्ट को Arial Black, 36 पॉइंट पर सेट करें:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;
```

डार्क ऑरेंज फ़ोरग्राउंड और सफ़ेद बैकग्राउंड के साथ एक [SmallGrid](https://reference.aspose.com/slides/net/aspose.slides/patternstyle/) पैटर्न लागू करें, फिर 1 पॉइंट चौड़ाई के साथ काली टेक्स्ट आउटलाइन जोड़ें:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.FillFormat.FillType = FillType.Pattern;
portion.PortionFormat.FillFormat.PatternFormat.ForeColor.Color = Color.DarkOrange;
portion.PortionFormat.FillFormat.PatternFormat.BackColor.Color = Color.White;
portion.PortionFormat.FillFormat.PatternFormat.PatternStyle = PatternStyle.SmallGrid;

portion.PortionFormat.LineFormat.Width = 1;
portion.PortionFormat.LineFormat.FillFormat.FillType = FillType.Solid;
portion.PortionFormat.LineFormat.FillFormat.SolidFillColor.Color = Color.Black;
```

परिणामस्वरूप टेक्स्ट:

![सादा WordArt टेम्पलेट](WordArt_template.png)

## **अन्य WordArt इफ़ेक्ट्स लागू करें**

निम्न उदाहरण दिखाते हैं कि टेक्स्ट पर शैडोज़, रिफ्लेक्शन, ग्लो, ट्रांसफ़ॉर्मेशन और 3D इफ़ेक्ट्स कैसे लागू किए जा सकते हैं।

### **बाहरी शैडो इफ़ेक्ट लागू करें**

एक बाहरी शैडो टेक्स्ट के पीछे शैडो रखकर गहराई जोड़ती है। आप इसका रंग, दिशा, दूरी, ब्लर रेडियस, स्केल और स्क्यू कस्टमाइज़ कर सकते हैं।

यह उदाहरण [EnableOuterShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableoutershadoweffect/) को कॉल करता है और 4‑पॉइंट ब्लर रेडियस, 230‑डिग्री दिशा और 30‑पॉइंट दूरी के साथ काली शैडो सेट करता है। 100 का स्केल मान शैडो का आकार बनाए रखता है, जबकि हॉरिज़ॉन्टल स्क्यू इसे 20 डिग्री मोड़ता है। अल्फा ट्रांसफ़ॉर्म इसकी अपारदर्शिता को 32 % पर सेट करता है:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableOuterShadowEffect();
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.Black;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleVertical = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.BlurRadius = 4;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Direction = 230;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Distance = 30;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewHorizontal = 20;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewVertical = 0;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.32f);
```

परिणामस्वरूप टेक्स्ट:

![बाहरी छाया प्रभाव](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- जब बाहरी और प्रीसेट शैडो एक साथ उपयोग किए जाते हैं, तो केवल बाहरी शैडो लागू होता है।
- यदि बाहरी और आंतरिक शैडो एक साथ उपयोग किए जाते हैं, तो परिणामस्वरूप इफ़ेक्ट PowerPoint संस्करण पर निर्भर करता है। उदाहरण के लिए, PowerPoint 2013 में इफ़ेक्ट दो गुना हो जाता है, जबकि PowerPoint 2007 में केवल बाहरी शैडो लागू होता है।
{{% /alert %}}

### **रिफ्लेक्शन इफ़ेक्ट लागू करें**

रिफ्लेक्शन टेक्स्ट की एक प्रतिबिंबित कॉपी बनाता है। उसकी स्थिति, स्केल, ब्लर और अपारदर्शिता को समायोजित करके आप दिखावट को नियंत्रित कर सकते हैं।

यह उदाहरण [EnableReflectionEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablereflectioneffect/) को कॉल करता है और -100 % स्केल के साथ रिफ्लेक्शन को वर्टिकली फ़्लिप करता है। यह 0.5‑पॉइंट ब्लर रेडियस और 4.72‑पॉइंट दूरी का उपयोग करता है। अपारदर्शिता 0 % से 60 % की स्थितियों के बीच 60 % से 0.9 % तक घटती है:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableReflectionEffect();
portion.PortionFormat.EffectFormat.ReflectionEffect.BlurRadius = 0.5;
portion.PortionFormat.EffectFormat.ReflectionEffect.Distance = 4.72;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartPosAlpha = 0f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndPosAlpha = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.Direction = 90;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleVertical = -100;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartReflectionOpacity = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndReflectionOpacity = 0.9f;
portion.PortionFormat.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.BottomLeft;
```

परिणामस्वरूप टेक्स्ट:

![रिफ्लेक्शन प्रभाव](reflection_effect.png)

ग्रेडिएंट स्थितियों, अपारदर्शिता मानों और फेड एंगलों की दृश्य तुलना के लिए, देखें [रिफ्लेक्शन फेड को नियंत्रित करें](/slides/hi/net/shape-effect/#control-the-reflection-fade)।

### **ग्लो इफ़ेक्ट लागू करें**

ग्लो टेक्स्ट के चारों ओर एक नरम रंगीन आउटलाइन जोड़ता है। उसका रंग, अपारदर्शिता और रेडियस समायोजित करके आप इफ़ेक्ट को नियंत्रित कर सकते हैं।

यह उदाहरण [EnableGlowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablegloweffect/) को कॉल करता है और 54 % अपारदर्शिता और 7 पॉइंट रेडियस के साथ लाल ग्लो लागू करता है:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableGlowEffect();
portion.PortionFormat.EffectFormat.GlowEffect.Color.Color = System.Drawing.Color.Red;
portion.PortionFormat.EffectFormat.GlowEffect.Color.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.54f);
portion.PortionFormat.EffectFormat.GlowEffect.Radius = 7;
```

परिणामस्वरूप टेक्स्ट:

![ग्लो प्रभाव](glow_effect.png)

### **WordArt ट्रांसफ़ॉर्मेशन लागू करें**

WordArt ट्रांसफ़ॉर्मेशन टेक्स्ट ब्लॉक को मोड़ते, खींचते या वॉर्प करते हैं।

[Transform](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/transform/) को [ArchUpPour](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) पर सेट करके पूरे टेक्स्ट फ्रेम को ऊपर की ओर घटा सकते हैं:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";
textFrame.TextFrameFormat.Transform = TextShapeType.ArchUpPour;
```

परिणामस्वरूप टेक्स्ट:

![WordArt ट्रांसफ़ॉर्मेशन](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for .NET पूर्वनिर्धारित [ट्रांसफ़ॉर्मेशन प्रकार](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) प्रदान करता है।
{{% /alert %}}

### **Shapes और टेक्स्ट पर 3D इफ़ेक्ट्स लागू करें**

आप एक आकार या उसके टेक्स्ट पर 3D इफ़ेक्ट्स लागू कर सकते हैं। बीवल, एक्सट्रुज़न, लाइटिंग और कैमरा सेटिंग्स परिणामस्वरूप दिखावट को नियंत्रित करते हैं।

निम्न उदाहरण [ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/threedformat/) का उपयोग करके आयत पर गोलाकार बीवल, ऑरेंज एक्सट्रुज़न और डार्क रेड कंटूर जोड़ता है। बीवल आयाम, एक्सट्रुज़न ऊँचाई, कंटूर चौड़ाई और गहराई बिंदुओं में मापी जाती हैं। प्लास्टिक सामग्री, Z‑अक्ष के चारों ओर 40 डिग्री घुमाई गई संतुलित लाइटिंग और पर्सपेक्टिव कैमरा उसकी दिखावट को निर्धारित करते हैं:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
autoShape.TextFrame.Text = "Aspose.Slides";

autoShape.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelBottom.Height = 10.5;
autoShape.ThreeDFormat.BevelBottom.Width = 10.5;

autoShape.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelTop.Height = 12.5;
autoShape.ThreeDFormat.BevelTop.Width = 11;

autoShape.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
autoShape.ThreeDFormat.ExtrusionHeight = 6;

autoShape.ThreeDFormat.ContourColor.Color = Color.DarkRed;
autoShape.ThreeDFormat.ContourWidth = 1.5;

autoShape.ThreeDFormat.Depth = 3;

autoShape.ThreeDFormat.Material = MaterialPresetType.Plastic;

autoShape.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
autoShape.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
autoShape.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

autoShape.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

![आकार 3D प्रभाव](shape_3D_effect.png)

यह उदाहरण [TextFrameFormat.ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/threedformat/) के माध्यम से टेक्स्ट पर समान 3D फ़ॉर्मैटिंग लागू करता है। छोटे बीवल अक्षर किनारों को आकार देते हैं, जबकि एक्सट्रुज़न और लाइटिंग टेक्स्ट को गहराई देती है:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";

textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Height = 3.5;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Width = 3.5;

textFrame.TextFrameFormat.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Height = 4;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Width = 4;

textFrame.TextFrameFormat.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
textFrame.TextFrameFormat.ThreeDFormat.ExtrusionHeight = 6;

textFrame.TextFrameFormat.ThreeDFormat.ContourColor.Color = Color.DarkRed;
textFrame.TextFrameFormat.ThreeDFormat.ContourWidth = 1.5;

textFrame.TextFrameFormat.ThreeDFormat.Depth = 3;

textFrame.TextFrameFormat.ThreeDFormat.Material = MaterialPresetType.Plastic;

textFrame.TextFrameFormat.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

textFrame.TextFrameFormat.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

![टेक्स्ट 3D प्रभाव](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
टेक्स्ट या उनके आकार पर 3D इफ़ेक्ट्स का अनुप्रयोग—और इन इफ़ेक्ट्स के बीच अंतःक्रिया—विशिष्ट नियमों द्वारा नियंत्रित होते हैं। एक दृश्य पर विचार करें जिसमें टेक्स्ट और उसे सम्मिलित करने वाला आकार दोनों शामिल हों। एक 3D इफ़ेक्ट में वस्तु का 3D प्रतिनिधित्व और वह दृश्य जिसमें वह रखा गया है, शामिल होते हैं।

- यदि दोनों आकार और टेक्स्ट के लिए दृश्य सेट किया गया है, तो आकार का दृश्य प्राथमिकता लेता है और टेक्स्ट का दृश्य अनदेखा किया जाता है।
- यदि आकार के पास अपना स्वयं का दृश्य नहीं है लेकिन उसका 3D प्रतिनिधित्व है, तो टेक्स्ट का दृश्य उपयोग किया जाता है।
- यदि आकार में कोई 3D इफ़ेक्ट नहीं है, तो उसे फ्लैट माना जाता है, और 3D इफ़ेक्ट केवल टेक्स्ट पर लागू होता है।

These behaviors relate to the [ThreeDFormat.LightRig](https://reference.aspose.com/slides/net/aspose.slides/threedformat/lightrig/) and [ThreeDFormat.Camera](https://reference.aspose.com/slides/net/aspose.slides/threedformat/camera/) properties.
{{% /alert %}}

टेक्स्ट को फ्लैट और पढ़ने योग्य रखने के साथ-साथ उसके आकार की 3D फ़ॉर्मैटिंग को बनाए रखने के लिए, दोनों सेटिंग्स की तुलना और एक पूर्ण C# उदाहरण देखें [3D आकार पर टेक्स्ट को फ्लैट रखें](/slides/hi/net/3d-presentation/)।

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं विभिन्न फ़ॉन्ट्स या स्क्रिप्ट्स (जैसे, अरबी, चीनी) के साथ WordArt इफ़ेक्ट्स उपयोग कर सकता हूँ?**

हाँ, Aspose.Slides for .NET यूनिकोड को सपोर्ट करता है और सभी प्रमुख फ़ॉन्ट्स एवं स्क्रिप्ट्स के साथ काम करता है। शैडो, फ़िल, आउटलाइन जैसे WordArt इफ़ेक्ट्स भाषा के बावजूद लागू किए जा सकते हैं, हालांकि फ़ॉन्ट उपलब्धता और रेंडरिंग सिस्टम फ़ॉन्ट पर निर्भर हो सकती है।

**क्या मैं स्लाइड मास्टर तत्वों पर WordArt इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप मास्टर स्लाइड पर मौजूद आकारों, जैसे शीर्षक प्लेसहोल्डर, फुटर या बैकग्राउंड टेक्स्ट, पर WordArt इफ़ेक्ट्स लागू कर सकते हैं। मास्टर लेआउट में किए गए परिवर्तन सभी संबंधित स्लाइडों में प्रतिबिंबित होंगे।

**क्या WordArt इफ़ेक्ट्स प्रस्तुति फ़ाइल आकार को प्रभावित करते हैं?**

थोड़ा। शैडो, ग्लो और ग्रेडिएंट फ़िल जैसे इफ़ेक्ट्स फ़ॉर्मेटिंग मेटाडेटा जोड़ने के कारण फ़ाइल आकार में हल्का बढ़ोतरी कर सकते हैं, लेकिन अंतर आमतौर पर नगण्य रहता है।

**क्या मैं प्रस्तुति को सहेजे बिना WordArt इफ़ेक्ट्स का परिणाम प्रीव्यू कर सकता हूँ?**

हाँ, आप [ISlide.GetImage](https://reference.aspose.com/slides/net/aspose.slides/islide/getimage/) के द्वारा WordArt वाले स्लाइड को छवि (जैसे PNG, JPEG) में रेंडर कर सकते हैं, या [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) का उपयोग करके व्यक्तिगत आकार को रेंडर कर सकते हैं। यह आपको पूरी प्रस्तुति को सहेजने या निर्यात करने से पहले मेमोरी या स्क्रीन पर परिणाम का प्रीव्यू देखने की सुविधा देता है।