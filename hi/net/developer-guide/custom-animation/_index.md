---
title: ".NET में कस्टम एनीमेशन व्यवहार बनाएं और संशोधित करें"
linktitle: "कस्टम एनीमेशन"
type: docs
weight: 151
url: /hi/net/custom-animation/
keywords:
- "कस्टम एनीमेशन"
- "एनीमेशन व्यवहार"
- "मोशन पाथ"
- "PowerPoint"
- "प्रस्तुति"
- ".NET"
- "C#"
- "Aspose.Slides"
description: "Aspose.Slides for .NET के साथ PowerPoint प्रस्तुतियों में कस्टम एनीमेशन व्यवहार और संपादन योग्य मोशन पाथ बनाएं, निरीक्षण करें और संशोधित करें।"
---
## **अवलोकन**

कस्टम एनीमेशन व्यवहार आपको एनीमेशन प्रभाव के भीतर व्यक्तिगत संचालन को नियंत्रित करने की अनुमति देते हैं, जैसे रंग बदलना, आकार को घुमाना, या एक संपादन योग्य मोशन पाथ का अनुसरण करना। यह गाइड दिखाता है कि कैसे व्यवहार बनाएं और संयोजित करें, उनके समय निर्धारण को कॉन्फ़िगर करें, मौजूदा एनीमेशन की जाँच और संशोधित करें, और यह सत्यापित करें कि उनके गुण सहेजने और प्रस्तुति को पुनः खोलने के बाद भी बने रहते हैं।

पहले से परिभाषित प्रभाव और क्लिक ट्रिगर के लिए, देखें [आकार एनीमेशन](/slides/hi/net/shape-animation/)।

## **एनीमेशन मॉडल को समझें**

एक एनीमेशन इस प्रकार व्यवस्थित है **Timeline → Sequence → Effect → Behaviors**:

- स्लाइड की [टाइमलाइन](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) में उसका मुख्य अनुक्रम और इंटरैक्टिव अनुक्रम होते हैं।
- एक [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) में प्रभाव होते हैं, जो संभावित रूप से विभिन्न आकारों को लक्षित करते हैं।
- एक [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) लक्ष्य आकार, प्रीसेट, उपप्रकार, और प्रभाव समय निर्धारित करता है।
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) में उन संचालन को सम्मिलित किया जाता है जो प्रभाव को लागू करते हैं: रंग बदलना, स्थानांतरित करना, घुमाना, गुण सेट करना, आदि।

## **व्यक्तिगत व्यवहार बनाएं**

[ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) को बुलाकर एक प्रभाव बनाएं और उसकी [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) संग्रह तक पहुंचें। एक प्रीसेट इस संग्रह को स्वचालित रूप से भर सकता है। प्रीसेट का विस्तार करते समय उसके संचालन रखें, या जानबूझकर उन्हें बदलते समय [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) का उपयोग करें।

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) नीचे दिखाए गए आठ व्यवहार प्रकार बनाता है। मोशन को [Build a Motion Path](#build-a-motion-path) में कवर किया गया है। प्रत्येक निर्माण उदाहरण एक पूर्ण प्रोग्राम है; बाद के संपादन उदाहरण यह बताते हैं कि वे किस आउटपुट फ़ाइल का उपयोग करते हैं।

### **Rotation**

एक घुमाव बनाने के लिए [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) का उपयोग करें। [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) डिग्री में सापेक्ष कोण निर्दिष्ट करता है; [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) और [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) अंत बिंदुओं को निर्धारित करते हैं।

उदाहरण एक Spin प्रभाव से शुरू होता है, उसके प्रीसेट संचालन को एक घुमाव व्यवहार से बदलता है, और उस संचालन को दो सेकंड की अवधि देता है। 90 डिग्री का सापेक्ष कोण आकार की शुरुआती अभिविन्यास से एक चौथाई मोड़ दर्शाता है, इसलिए स्पष्ट शुरुआती कोण की आवश्यकता नहीं है।

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` में एक आकार और एक घुमाव व्यवहार होता है। नीचे दी गई संग्रह, समय निर्धारण, और घुमाव-संपादन उदाहरण इस फ़ाइल का उपयोग करते हैं।

### **Scale**

[X/Y प्रतिशत] के साथ [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) का उपयोग करें: [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) और [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) प्रारंभिक और अंतिम आकार का वर्णन करते हैं, जबकि [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) सापेक्ष परिवर्तन बताता है। यहाँ, 100 का अर्थ मूल आकार है।

उदाहरण दोनों आयामों को 100% से 125% तक दो सेकंड में बढ़ाता है। समान क्षैतिज और लंबवत प्रतिशत रखने से आकार की अनुपात बनाए रहते हैं; अलग-अलग प्रतिशत एक आयाम को दूसरे से अधिक खींच देंगे।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Color**

[From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) और [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) भराव रंगों के बीच PowerPoint किस प्रकार इंटरपोलेट करता है, इसे [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/) से चुनें। [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) लाल, हरा, और नीला चैनल इंटरपोलेट करता है। HSL ह्यू, सैचुरेशन, और लाइटनेस का उपयोग करता है। HSL के लिए, [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) ह्यू व्हील के चारों ओर [घड़ी की दिशा या उल्टी दिशा](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) चुनता है। दोनों दिशाएँ शुरूआती रंग से अंत रंग तक चलती हैं जबकि आकार अपनी जगह पर रहता है।

उदाहरण [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) का उपयोग करके तीन आयतों की भराव को लाल से नीला तक एनीमेट करता है। सभी तीन साथ में शुरू होते हैं और छह सेकंड तक चलते हैं।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

`color-spaces.pptx` को PowerPoint में खोलें और स्लाइड शो शुरू करने के लिए **F5** दबाएं। संक्रमण के मध्य में भराव को देखें। RGB आयत गहरे बैंगनी से गुजरती है, घड़ी की दिशा वाला HSL आयत हरे से, और उल्टी दिशा वाला HSL आयत चमकदार मैजेंटा से गुजरता है।

![तीन आयतें PowerPoint में लाल से नीला बदलते हुए क्रमशः गहरे बैंगनी, हरे और मैजेंटा के माध्यम से।](color-spaces.gif)

### **Filter**

एक वाइप चुनने के लिए [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) का उपयोग करें। [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/), और [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) क्रमशः फ़िल्टर, दिशा, और आकार को प्रदर्शित या छिपाने को निर्दिष्ट करते हैं।

यह उदाहरण दो सेकंड के वाइپ को कॉन्फ़िगर करता है जो दाईं दिशा के उपप्रकार का उपयोग करके आकार को प्रदर्शित करता है। फ़िल्टर सेटिंग्स प्रभाव के भीतर व्यवहार से संबंधित हैं, इसलिए उन्हें प्रीसेट के मूल संचालन हटाए जाने के बाद कॉन्फ़िगर किया जाता है।

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Property**

अपारदर्शिता को एनीमेट करने के लिए [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) का उपयोग करें। [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/), और [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) स्ट्रिंग्स हैं जो [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) और [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/) द्वारा व्याख्यायित होती हैं। सभी तीन को एक साथ सेट करने के बजाय अंत बिंदु या सापेक्ष ऑफ़सेट चुनें।

यहाँ चयनित गुण अपारदर्शिता है, और संख्यात्मक स्ट्रिंग्स 25% अपारदर्शिता से पूर्ण अपारदर्शिता तक परिवर्तन दर्शाती हैं। रैखिक इंटरपोलेशन इन मानों के बीच क्रमिक परिवर्तन को दर्शाता है। इस उदाहरण को किसी अन्य गुण पर लागू करते समय उपयुक्त मान प्रकार और अंत बिंदु मान चुनें।

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Set**

[CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) का उपयोग करके [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/) के माध्यम से दृश्यमानता निर्धारित करें। सेट व्यवहार अंत बिंदुओं के बीच इंटरपोलेट नहीं करता।

उदाहरण दृश्यमानता गुण को चुनता है और व्यवहार चलने पर स्ट्रिंग `visible` असाइन करता है। इस न्यूनतम प्रस्तुति में आयत पहले से ही दृश्यमान है, इसलिए असाइनमेंट से केवल स्पष्ट दृश्य परिवर्तन नहीं हो सकता। यह ऑपरेशन बड़े प्रभाव के हिस्से के रूप में उपयोगी है जो आकार को छिपाने या दिखाने को भी नियंत्रित करता है।

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Command**

[CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) का उपयोग करें और [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/), तथा [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/) को कॉन्फ़िगर करें। कार्य निर्देशिका में `sample.wav` नामक WAV रिकॉर्डिंग रखें। यह उदाहरण इसे [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) के साथ एम्बेड करता है और ऑडियो फ़्रेम पर प्ले कमांड जोड़ता है।

ऑडियो फ़्रेम प्रभाव का लक्ष्य और कमांड का लक्ष्य दोनों है। यह प्ले अनुरोध को एम्बेडेड रिकॉर्डिंग से जोड़ता है; केवल कमांड स्ट्रिंग यह नहीं बताती कि कौन सा मीडिया ऑब्जेक्ट नियंत्रित किया जाना है। प्रभाव को स्लाइड शो के दौरान क्लिक पर शुरू होने के लिए कॉन्फ़िगर किया गया है।

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

सहेजने से कमांड `command.pptx` में संग्रहीत होता है; यह रिकॉर्डिंग नहीं चलाता। पुनः चलाने के लिए ऐसा स्लाइड शो प्लेयर चाहिए जो कमांड और उसके मीडिया लक्ष्य को समर्थन करता हो।

## **व्यवहार संग्रह का प्रबंधन**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) में [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/), और [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/) का समर्थन है। यह उदाहरण `rotation.pptx` खोलता है, स्केल जोड़ता है, उसे घुमाव से पहले रखता है, और घुमाव को हटाता है। एक ही वस्तु को हटाने और फिर पुनः सम्मिलित करने से उसकी संग्रहीत स्थिति बदलती है, लेकिन प्रतिलिपि नहीं बनती।

संपादन क्रम संग्रह को rotation–scale से scale–rotation, फिर केवल scale में बदलता है। सूचकांक वर्तमान संग्रह को संदर्भित करते हैं, इसलिए हटाने में पुनः क्रमबद्ध होने के बाद घुमाव का नया सूचकांक उपयोग होता है। अंतिम गणना पुष्टि करती है कि कौन सा व्यवहार सहेजा जाएगा।

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

आउटपुट `ScaleEffect` है: केवल स्केलिंग बची है। संग्रह क्रम स्वयं व्यवहारों को क्रमशः चलाने का शेड्यूल नहीं बनाता। सभी संचालन को बदलने पर ही संग्रह साफ़ करें।

## **व्यवहार समय निर्धारण कॉन्फ़िगर करें**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) स्वतंत्र रूप से [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/) को उजागर करता है, जबकि [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/) प्रभाव समय को शेड्यूल करता है। प्रभाव समय समावेशी प्रभाव को शेड्यूल करता है; व्यवहार समय उसके भीतर की ऑपरेशन को दर्शाता है।

### **अवधि, विलंब, पुनरावृत्ति और त्वरण सेट करें**

`rotation.pptx` खोलें और सेकंड में [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) तथा [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) सेट करें, फिर [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/) कॉन्फ़िगर करें। [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) और [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) अवधि के अंश होते हैं; उनका योग अधिकतम 1 रखें।

इनपुट फ़ाइल वह है जो घुमाव उदाहरण में बनाई गई थी, जहाँ पहला व्यवहार घुमाव है। यह उदाहरण केवल उसी व्यवहार के समय को बदलता है; उसका 90‑डिग्री कोण अपरिवर्तित रहता है। कोण और समय को अलग रखने से गति को पुनः निर्मित किए बिना समायोजित करना आसान हो जाता है।

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

व्यवहार दो सेकंड की अवधि, आधा सेकंड विलंब, और 3 की पुनरावृत्ति गिनती का उपयोग करता है। उसकी अवधि का पहला और आखिरी 20 % त्वरण और मंदन के लिए उपयोग किया जाता है।

अन्य पुनरावृत्ति नीतियों में [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/), और [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/) शामिल हैं; सभी को एक साथ सक्रिय करने के बजाय एक नीति चुनें। [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) अग्रिम पास के बाद एनीमेशन को पीछे की ओर चलाता है। त्वरण और मंदन निरंतर परिवर्तन पर लागू होते हैं, न कि असतत असाइनमेंट या कमांड पर।

## **एक मोशन पाथ बनाएं**

[CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) का उपयोग करके मोशन बनाएं। इसके [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/), और [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) प्रतिशत‑आधारित निर्देशांक या ऑफ़सेट को दर्शाते हैं। संपादन योग्य मार्ग के लिए, एक [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) बनाएं और उसे [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/) को असाइन करें। [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) पाथ कमांड को संग्रहीत करता है।

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) ऑपरेशन चुनता है:

| कमांड | बिंदु | अर्थ |
| --- | --- | --- |
| MoveTo | One | शुरुआती स्थिति निर्धारित करता है। |
| LineTo | One | सीधी रेखा के अंत बिंदु तक चलता है। |
| CurveTo | Three | दो नियंत्रण बिंदुओं और एक अंत बिंदु द्वारा परिभाषित क्यूबिक वक्र का अनुसरण करता है। |
| CloseLoop | None | शुरुआती स्थिति पर लौटता है। |
| End | None | पाथ समाप्त करता है। |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) बिंदु‑संपादन विशेषताओं का वर्णन करता है, जैसे कॉर्नर या स्मूद बिंदु। यह कमांड प्रकार को प्रतिस्थापित नहीं करता। नीचे के कर्व उदाहरण के लिए कर्व बिंदु प्रकार और सीधी रेखा के लिए कॉर्नर बिंदु प्रकार का उपयोग करें।

पाथ निर्देशांक स्लाइड आयामों के सापेक्ष सामान्यीकृत होते हैं: X विस्थापन 0.25 स्लाइड की चौड़ाई के एक चौथे हिस्से को दर्शाता है, 0.25 पॉइंट नहीं। Y धनात्मक नीचे की ओर चलता है। निरपेक्ष कमांड पाथ निर्देशांक प्रणाली में स्थितियों को निर्दिष्ट करते हैं; सापेक्ष कमांड वर्तमान स्थिति से ऑफ़सेट दर्शाते हैं। यह [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/) से अलग है, जो पाथ के संदर्भ फ्रेम को चुनता है, और [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/) से आकार के स्थानांतरित होने पर पाथ कैसे चलता है, नियंत्रित होता है।

### **सीधा पाथ बनाएं**

एक शुरूआती बिंदु, एक सीधी रेखा, और एक अंत कमांड के साथ मोशन व्यवहार बनाएं। [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) कमांड प्रकार, उसके बिंदु, बिंदु प्रकार, और सापेक्ष‑निर्देशांक फ़्लैग लेता है।

शुरूआती कमांड (0, 0) स्थापित करता है, और रेखा (0.25, 0) पर समाप्त होती है, जिससे पाथ स्लाइड चौड़ाई के एक चौथे भाग की क्षैतिज विस्थापन प्राप्त करता है। अंत कमांड में कोई बिंदु नहीं होते। पाथ असाइन करने के बाद, मोशन व्यवहार को प्रभाव में जोड़ने से वह आयत के साथ जुड़ जाता है।

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` में तीन पाथ कमांड वाला एक मोशन व्यवहार है। नीचे के फ़ाइल‑संपादन उदाहरण इस ज्ञात संरचना का उपयोग करते हैं।

### **निरपेक्ष और सापेक्ष निर्देशांक की तुलना करें**

इन दो पाथ वस्तुओं का मार्ग समान है। निरपेक्ष कमांड (0.3, 0.1) पर समाप्त होता है; सापेक्ष कमांड (0.1, 0.1) को वर्तमान स्थिति (0.2, 0) में जोड़ता है, जिससे अंत बिंदु (0.3, 0.1) मिलता है।

दोनों पाथ एक ही स्थिति से शुरू होते हैं। सापेक्ष रेखा के लिए, वर्तमान स्थिति में X और Y ऑफ़सेट जोड़कर अंत बिंदु प्राप्त करें; निरपेक्ष रेखा के लिए, अंत बिंदु सीधे पढ़ें। फ़्लैग को बिना निर्देशांक परिवर्तित किए बदलने से अलग मार्ग वर्णित होगा।

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

किसी भी पाथ को मोशन व्यवहार में असाइन करके प्रस्तुति में उपयोग करें। अंतिम बूलियन तर्क उस कमांड के लिए सापेक्ष निर्देशांक चुनता है।

<!-- visual-explanation:custom-animation:start -->
[![समतुल्य मार्ग .2,0 से शुरू होते हैं और .3,.1 पर समाप्त होते हैं, चाहे निरपेक्ष अंत बिंदु हो या सापेक्ष .1,.1 ऑफ़सेट।](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*दोनों पाथ कमांड (0.3, 0.1) पर समाप्त होते हैं। निरपेक्ष कमांड वह अंत बिंदु निर्दिष्ट करता है; सापेक्ष कमांड वर्तमान स्थिति (0.2, 0) में (0.1, 0.1) जोड़ता है। चित्र पाथ‑निर्देशांक अंकगणित को दर्शाते हैं, न कि स्लाइड पिक्सल माप को।*
<!-- visual-explanation:custom-animation:end -->

### **रेखा को वक्र से बदलें**

`motion.pptx` खोलें और उसकी रेखा कमांड को क्यूबिक वक्र से बदलें। पहले दो नियंत्रण बिंदु दें, फिर अंत बिंदु।

शुरूआती स्थिति पूर्ववर्ती कमांड से प्राप्त होती है। पहले दो बिंदु वक्र को आकार देते हैं, तीसरा उसका लक्ष्य है; वे क्रमागत लक्ष्य नहीं हैं। कमांड प्रकार, बिंदु‑संपादन प्रकार, और बिंदु सरणी को साथ‑साथ अपडेट करने से सेगमेंट नई ज्यामिति के साथ सुसंगत रहता है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

`curve.pptx` में पाथ अभी भी तीन कमांड रखता है; मध्य कमांड अब वक्र को परिभाषित करता है।

## **सहेजे गए पाथ की जाँच और संपादन करें**

प्रत्येक [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) में [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/), और [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/) प्रदर्शित होते हैं। नीचे के उदाहरण `motion.pptx` के ज्ञात तीन‑कमांड पाथ का उपयोग करते हैं। अनियमित इनपुट के लिए, प्रभाव खोजें और संपादन से पहले कमांड प्रकार और बिंदु गिनती जाँचें।

### **कमांड और निर्देशांक पढ़ें**

पाथ को बदले बिना पढ़ें। अंत और बंद‑लूप कमांड को बिंदु नहीं चाहिए, इसलिए एक शून्य बिंदु सरणी की संभावना रखें।

आउटपुट प्रत्येक कमांड को उसके सापेक्ष‑निर्देशांक फ़्लैग के साथ जोड़ता है, फिर उसके बिंदु सूचीबद्ध करता है। इससे परिवर्तन के पहले आप अंत बिंदु और ऑफ़सेट में अंतर पहचान सकते हैं। वक्र में तीन बिंदु होंगे, जबकि इस फ़ाइल में सीधी रेखा में केवल एक बिंदु होगा।

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

सूची में एक शुरुआती बिंदु, (0.25, 0) पर समाप्त निरपेक्ष रेखा, और एक अंत कमांड है।

### **अंत बिंदु बदलें**

`motion.pptx` खोलें और रेखा के बिंदु सरणी को बदलकर उसके अंत बिंदु को समायोजित करें।

इनपुट फ़ाइल में, सूचकांक 0 शुरुआती कमांड है और सूचकांक 1 रेखा है। रेखा के एकल बिंदु को बदलने से उसका गंतव्य बदल जाता है, जबकि कमांड प्रकार, समय, या संग्रह में उसकी स्थिति नहीं बदलती। चूँकि कमांड निरपेक्ष निर्देशांक उपयोग करता है, नया जोड़ा गया जोड़ा एक स्थिति निर्दिष्ट करता है, न कि जोड़ा गया ऑफ़सेट।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

`motion-endpoint.pptx` में रेखा (0.4, 0.1) पर समाप्त होती है; मूल फ़ाइल अपरिवर्तित रहती है।

### **सेगमेंट बदलें**

[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) और [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) का उपयोग करके `motion.pptx` में रेखा को बदलें। सम्मिलन से पुरानी रेखा सूचकांक 2 पर स्थानांतरित हो जाती है।

यह कमांड ऑब्जेक्ट को बदलने को दर्शाता है, न कि मौजूदा निर्देशांक को संपादित करने को। सम्मिलन के बाद, संग्रह में अस्थायी रूप से शुरुआती कमांड, नई रेखा, पुरानी रेखा, और अंत कमांड होते हैं। सूचकांक 2 को हटाने से पुरानी रेखा हट जाती है और नई मार्ग बनी रहती है।

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

सहेजा गया पाथ अभी भी तीन कमांड रखता है, नई रेखा (0.2, 0.1) पर समाप्त होती है और अंत कमांड आखिरी में रहता है।

## **मौजूदा व्यवहार को संशोधित और सत्यापित करें**

जब व्यवहार का सूचकांक ज्ञात न हो, तो प्रकार द्वारा चयन करें। यह उदाहरण `rotation.pptx` खोलता है, उसका [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/) खोजता है, कोण बदलता है, और पुनः खोलने के बाद सहेजा गया मान जांचता है।

प्रकार जाँच लूप को उन व्यवहारों को छोड़ने देती है जो घुमाव नहीं हैं। दूसरा लोड फ़ाइल को अलग प्रस्तुति वस्तु में पढ़ता है, इसलिए तुलना सहेजे गए डेटा को जांचती है, न कि स्मृति में मौजूद मान को। यह उदाहरण अभी भी मानता है कि ज्ञात प्रभाव मुख्य अनुक्रम में पहला है; प्रकार द्वारा व्यवहार चुनना हर प्रस्तुति में सही प्रभाव नहीं ढूँढ़ता।

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

आउटपुट `Rotation preserved: True` है। अन्य व्यवहारों पर समान प्रकार‑जाँच पैटर्न लागू करें। संपूर्ण संरक्षण जांच के लिए लक्ष्य आकार, प्रभाव, व्यवहार प्रकार और क्रम, समय, और पाथ कमांड की तुलना करें। फ्लोटिंग‑पॉइंट मानों के लिए संख्यात्मक सहनशीलता उपयोग करें। अज्ञात एनीमेशन लेआउट वाली प्रस्तुति के लिए, मुख्य और इंटरैक्टिव अनुक्रमों के पारगमन के लिये देखें [Read Shape Animations](/slides/hi/net/shape-animation/#read-shape-animations)।

## **व्यवहार क्रम, प्रीसेट और प्लेबैक**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) में क्रम प्रभाव की संचालन की संग्रहीत क्रम है। यह एक प्लेलिस्ट नहीं है जहाँ प्रत्येक व्यवहार स्वचालित रूप से पूर्ववर्ती के समाप्त होने की प्रतीक्षा करता है। समय निर्धारण और समावेशी प्रभाव शेड्यूल निर्धारित करता है। व्यवहार ओवरलैप हो सकते हैं, और समान गुण पर संचालन [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) और [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/) के माध्यम से एक‑दूसरे को प्रभावित कर सकते हैं। केवल संग्रह क्रम बदलने से “स्थलांतरित, फिर घुमाव” शेड्यूल नहीं बनता; जैसा कि [Shape Animation](/slides/hi/net/shape-animation/) में बताया गया है, स्पष्ट समय निर्धारण या अलग‑अलग प्रभाव का उपयोग करें।

प्रभाव का [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) और [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) उसके प्रीसेट का वर्णन करते हैं। वे संपादित व्यवहार वृक्ष का पूरा विवरण नहीं देते। प्रीसेट और उपप्रकार को व्यवहारों को कस्टमाइज़ करने से पहले चुनें: प्रीसेट बदलने से संग्रह पुनः निर्मित हो सकता है और आपके कस्टम संचालन हट सकते हैं। उदाहरण के लिए, एक कस्टम Spin प्रभाव को Fade में बदलने से उसका घुमाव व्यवहार सेट और फ़िल्टर व्यवहारों से बदल सकता है। प्रीसेट या उपप्रकार बदलने के बाद संग्रह को फिर से जांचें। प्रीसेट व्यवहार को साफ़ करने से दृश्यमानता या प्रारम्भिक संचालन हट सकते हैं, जिन्हें प्रीसेट को चाहिए। उदाहरण स्पष्ट रूप से दृश्यमान आकार का उपयोग करते हैं और व्यवहारों को बदलते हैं; वे हर प्रीसेट की पूरी कार्यान्वयन को पुनः निर्मित नहीं करते।

## **फ़ॉर्मेट संगतता**

संरक्षित व्यवहार वृक्ष सभी दर्शक या निर्यात रेंडरर में समान प्लेबैक की गारंटी नहीं देता। सहेजे गए डेटा और रेंडर आउटपुट को अलग‑अलग जांचें।

| फ़ॉर्मेट या आउटपुट | क्या जांचना है |
| --- | --- |
| PPTX | इन उदाहरणों के प्राथमिक फ़ॉर्मेट के रूप में उपयोग करें। पुनः खोलें और संपादन योग्य व्यवहार वृक्ष की जाँच करें, फिर इच्छित PowerPoint संस्करण में प्लेबैक देखें। |
| PPT | पुराना बाइनरी प्रतिनिधित्व PPTX से भिन्न हो सकता है। अलग‑अलग सहेज‑और‑पुनः‑खोल चक्र और प्लेबैक का परीक्षण करें; सफल PPTX आउटपुट से सभी कस्टम संयोजन का समर्थन नहीं निष्कर्ष निकालें। |
| PDF, PNG, JPEG, और अन्य स्थिर स्लाइड छवियां | स्थिर स्लाइड प्रतिनिधित्व रखती हैं, न कि प्लेबैक योग्य व्यवहार समय‑रेखा या अंतिम एनीमेशन फ्रेम। |
| [HTML5](/slides/hi/net/export-to-html5/) | निर्यात विकल्पों में आकार एनीमेशन सक्षम होने पर समर्थित एनीमेशन चलाई जा सकती हैं। ब्राउज़र में कस्टम संयोजनों का परीक्षण करें। |
| [Animated GIF](/slides/hi/net/convert-powerpoint-to-animated-gif/) | रेंडर किए गए फ्रेम संग्रहीत करता है, न कि संपादन योग्य व्यवहार या क्लिक‑ट्रिगर इंटरैक्शन। वास्तविक rendered motion जांचें। |
| [Video](/slides/hi/net/convert-powerpoint-to-video/) | एनीमेशन फ्रेम रेंडर करता है और उन्हें वीडियो में एन्कोड करता है। समर्थन सीमित है रेंडरर के [supported animations and effects](/slides/hi/net/convert-powerpoint-to-video/#supported-animations-and-effects) तक; कमांड और इंटरैक्टिव इवेंट संपादन योग्य समय‑रेखा नहीं बनते। |

## **FAQ**

**मेरे प्रभाव में व्यवहार क्यों मौजूद हैं जबकि मैंने कुछ नहीं जोड़ा?**

एक पूर्वनिर्धारित प्रभाव बनाते समय उसकी अंतर्निहित संचालन बन सकते हैं। उन्हें विस्तार करने या उनके व्यवहारों को बदलने का निर्णय लेने से पहले देखें।

**क्या व्यवहार को शुरू में ले जाने से वह पहले चलेगा?**

ज़रूर नहीं। संग्रह क्रम समय निर्धारण का विकल्प नहीं है। विलंब, अवधि, और समान गुण पर संचालन के बीच इंटरैक्शन की जांच करें।

**एक End कमांड के पास बिंदु क्यों नहीं होते?**

यह पाथ के अंत को दर्शाता है और कोई निर्देशांक नहीं चाहिए। फ़ाइल से पाथ पढ़ते समय शून्य बिंदु सरणी की जाँच करें।

**क्या सफल राउंड‑ट्रिप प्लेबैक की पुष्टि करने के लिए पर्याप्त है?**

नहीं। पुनः खोलने से केवल जांचे गए गुणों का संरक्षण साबित होता है। स्लाइड शो प्लेयर या एनीमेटेड एक्सपोर्ट को अलग‑अलग परीक्षण करें ताकि दृश्य व्यवहार की पुष्टि हो सके।