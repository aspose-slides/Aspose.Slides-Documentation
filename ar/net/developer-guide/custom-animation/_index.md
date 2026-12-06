---
title: إنشاء وتعديل سلوكيات الرسوم المتحركة المخصصة في .NET
linktitle: الرسوم المتحركة المخصصة
type: docs
weight: 151
url: /ar/net/custom-animation/
keywords:
- الرسوم المتحركة المخصصة
- سلوك الرسوم المتحركة
- مسار الحركة
- PowerPoint
- العرض التقديمي
- .NET
- C#
- Aspose.Slides
description: "إنشاء وفحص وتعديل سلوكيات الرسوم المتحركة المخصصة ومسارات الحركة القابلة للتحرير في عروض PowerPoint التقديمية باستخدام Aspose.Slides لـ .NET."
---
## **نظرة عامة**

تسمح سلوكيات الرسوم المتحركة المخصصة لك بالتحكم في عمليات فردية داخل تأثير الرسوم المتحركة، مثل تغيير اللون، تدوير الشكل، أو اتباع مسار حركة قابل للتحرير. يوضح هذا الدليل كيفية إنشاء السلوكيات ودمجها، تكوين توقيتها، فحص الرسوم المتحركة الموجودة وتعديلها، والتحقق من أن خصائصها تبقى محفوظة بعد حفظ وإعادة فتح العرض التقديمي.

للتأثيرات المحددة مسبقًا ومؤشرات النقر، راجع [رسوم متحركة للأشكال](/slides/ar/net/shape-animation/).

## **فهم نموذج الرسوم المتحركة**

يتم تنظيم الرسوم المتحركة كالتالي **Timeline → Sequence → Effect → Behaviors**:

- يحتوي شريحة الـ[Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) على سلسلته الرئيسية والسلاسل التفاعلية.
- يحتوي الـ[ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) على تأثيرات قد تستهدف أشكالًا مختلفة.
- يحدد الـ[IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) الشكل المستهدف، الإعداد المسبق، النوع الفرعي، وتوقيت التأثير.
- يحتوي الـ[IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) على العمليات التي تنفذ التأثير: تغيير اللون، الحركة، الدوران، ضبط خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) لإنشاء تأثير والوصول إلى مجموعة [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) الخاصة به. يمكن لإعداد مسبق أن يملأ هذه المجموعة تلقائيًا. احتفظ بعملياتها عند توسيع الإعداد المسبق، أو استخدم [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) عند استبدالها عمدًا.

يُنشئ [IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) الأنواع الثمانية للسلوك الموضحة أدناه. يتم تغطية الحركة في [Build a Motion Path](#build-a-motion-path). كل مثال إنشاء هو برنامج كامل؛ أمثلة التحرير اللاحقة توضح ملف الإخراج الذي تُستخدمه.

### **دوران**

استخدم [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) لإنشاء دوران. يحدد [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) زاوية نسبة بالدرجات؛ يحدد [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) و[To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) نقطتي النهاية.

يبدأ المثال بتأثير Spin، يستبدل عمليات الإعداد المسبق بسلوك دوران واحد، ويعطي هذا السلوك مدة ثانيتين. تعبر زاوية نسبة قدرها 90 درجة عن ربع دورة من توجيه الشكل الابتدائي، لذا لا حاجة لتحديد زاوية بدء صريحة.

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

`rotation.pptx` يحتوي على شكل واحد وسلوك دوران واحد. تُستخدم المجموعة، التوقيت، وأمثلة تحرير الدوران أدناه هذا الملف.

### **تحجيم**

استخدم [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) مع نسب X/Y: يصف [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) و[To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) الحجم الابتدائي والنهائي، بينما يصف [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) تغييرًا نسبيًا. هنا، 100 تعني الحجم الأصلي.

ينمو المثال كلا البعدين من 100% إلى 125% خلال ثانيتين. يظل الحفاظ على نسب أفقية ورأسية متساوية يضمن بقاء أبعاد الشكل متناسبة؛ النسب المختلفة ستمدد أحد البعدين أكثر من الآخر.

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

### **لون**

اختر طريقة تدمج PowerPoint بين ألوان التعبئة [From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) و[To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) باستخدام [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/). يدمج [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) القنوات الحمراء والخضراء والزرقاء. يستخدم HSL اللون، التشبع، والسطوع. بالنسبة إلى HSL، يحدد [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) المسار [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) حول عجلة اللون. كلا الاتجاهين ينتقلان من اللون الابتدائي إلى اللون النهائي بينما يبقى الشكل في مكانه.

يستخدم المثال [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) لتحريك تعبئة ثلاثة مستطيلات من الأحمر إلى الأزرق. يبدأ الثلاثة معًا ويدوم كل منهم ست ثوانٍ.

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

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لبدء عرض الشرائح. راقب التعبئات في منتصف الانتقال. يمر المستطيل RGB عبر الأرجواني الداكن، والمستطيل HSL باتجاه عقارب الساعة عبر الأخضر، والمستطيل HSL باتجاه عكس عقارب الساعة عبر الماجنتا الفاتحة.

![مستطيلات ثلاث تغير لونها من الأحمر إلى الأزرق في PowerPoint عبر الأرجواني الداكن، الأخضر، والماجنتا على التوالي.](color-spaces.gif)

### **تصفية**

استخدم [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) لاختيار مسح. يحدد [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/)، [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/)، و[Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) الفلتر، الاتجاه، وما إذا كان يتم كشف أو إخفاء الشكل.

يضبط هذا المثال مسحًا مدته ثانيتان يكشف الشكل باستخدام نوع فرعي باتجاه اليمين. تنتمي إعدادات الفلتر إلى السلوك داخل التأثير، لذا يتم تكوينها بعد إزالة عمليات الإعداد المسبق الأصلية.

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

### **خاصية**

استخدم [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) لتحريك الإعتام. تُفسَّر السلاسل [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/)، [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/)، و[By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) كقِيَم نصية باستخدام [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) و[CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/). اختر نقطتي النهاية أو إزاحة نسبية بدلاً من ضبط الثلاثة جميعًا عشوائيًا.

في هذا المثال السمة المختارة هي الإعتام، وتمثل السلاسل الرقمية تغييرًا من 25% إلى الإعتام الكامل. يصف الاستيفاء الخطي تغيرًا تدريجيًا بين تلك القيم. عند تطبيق هذا المثال على سمة أخرى، اختر نوع قيمة وقيم نقاط نهائية مناسبة لتلك السمة.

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

### **تعيين**

استخدم [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) لتعيين الرؤية عبر [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/). لا تقوم سلوك التعيين بالاستيفاء بين نقاط النهاية.

يختار المثال سمة الرؤية ويعين السلسلة `visible` عند تشغيل السلوك. المستطيل مرئي بالفعل في هذا العرض التقديمي البسيط، لذا قد لا ينتج عن التعيين تغييرًا بصريًا واضحًا بحد ذاته. يُعد هذا النوع من العمليات مفيدًا كجزء من تأثير أكبر يتحكم أيضًا في متى يصبح الشكل مخفيًا أو مرئيًا.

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

### **أمر**

استخدم [CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) وقم بتكوين [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/)، [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/)، و[ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/). ضع تسجيل WAV يُدعى `sample.wav` في دليل العمل. يدمج هذا المثال التسجيل باستخدام [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) ويُرفق أمر تشغيل لإطار الصوت.

يكون إطار الصوت هو هدف التأثير وهدف الأمر معًا. يربط ذلك طلب التشغيل بالتسجيل المدمج؛ فالسلسلة النصية للأمر وحدها لا تحدد أي كائن وسائط يتم التحكم فيه. يُضبط التأثير للبدء عند النقر أثناء العرض.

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

يُحفظ الأمر في `command.pptx`؛ ولا يتم تشغيل التسجيل. يتطلب التشغيل برنامج عرض شرائح يدعم الأمر والوسيط المستهدف.

## **إدارة مجموعة السلوكيات**

يدعم [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/)، [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/)، [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/)، و[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/). يفتح هذا المثال `rotation.pptx`، يضيف تحجيمًا، يضعه قبل الدوران، ثم يزيل الدوران. يؤدي إزالة وإعادة إدراج نفس الكائن إلى تغيير موقعه المخزن دون إنشاء نسخة.

تغيّر تسلسل التعديلات المجموعة من دوران–تحجيم إلى تحجيم–دوران، ثم إلى تحجيم فقط. تشير الفهارس إلى المجموعة الحالية، لذا يستخدم الحذف الفهرس الجديد للدوران بعد إعادة الترتيب. تؤكد العدّة النهائية أي سلوك سيُحفظ.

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

الناتج هو `ScaleEffect`: يبقى فقط التحجيم. لا يحدد ترتيب المجموعة بحد ذاته جدولة السلوكيات واحدةً تلو الأخرى. امسح المجموعة فقط عند استبدال جميع عملياتها.

## **تكوين توقيت السلوك**

يُظهر [IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/) بشكل مستقل عن [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/). يحدد توقيت التأثير جدول التأثير المحيط؛ يصف توقيت السلوك عملية داخله.

### **تحديد المدة، التأخير، التكرار، والتسارع**

افتح `rotation.pptx` وضع [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) و[TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) بالثواني، ثم اضبط [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/). تُعطى [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) و[Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) ككسر من المدة؛ حافظ على أن مجموعهما لا يتجاوز 1.

الملف الإدخالي هو ذلك الذي أنشئ في مثال الدوران، حيث يُعرف أن السلوك الأول هو دوران. يغيّر هذا المثال توقيت هذا السلوك فقط؛ تظل زاوية الـ90 درجة ثابتة. يبسط فصل الزاوية عن التوقيت تعديل السرعة دون الحاجة لإعادة بناء الرسوم المتحركة.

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

يستخدم السلوك مدة ثانيتين، وتأخير نصف ثانية، وعدد تكرار 3. تُستَخدم أول وآخر 20 % من مدته للتسارع والتباطؤ.

تشمل سياسات التكرار الأخرى [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/)، [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/)، و[RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/); اختر سياسةً واحدةً بدلًا من تمكين جميعها معًا. يُعيد [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) تشغيل الرسوم المتحركة إلى الخلف بعد المرور للأمام. يُطبق التسارع والتباطؤ على التغييرات المستمرة، لا على التعيينات المتقطعة أو الأوامر.

## **إنشاء مسار حركة**

استخدم [CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) لإنشاء حركة. تصف [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/)، [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/)، و[By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) إحداثيات أو إزاحات بنسب مئوية. لإنشاء مسار قابل للتحرير، أنشئ [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) وعيّنها إلى [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/). يخزن [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) أوامر المسار.

يحدد [MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) العملية:

| الأمر | النقاط | المعنى |
| --- | --- | --- |
| MoveTo | One | تحديد موقع البداية. |
| LineTo | One | الانتقال على مقطع مستقيم إلى نقطته النهائية. |
| CurveTo | Three | اتباع منحنى مكعب يُعرف بنقطتي التحكم ونقطة النهاية. |
| CloseLoop | None | العودة إلى موقع البداية. |
| End | None | إنهاء المسار. |

يصف [MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) خصائص تحرير النقاط، مثل النقاط الزاوية أو الناعمة. لا يستبدل نوع الأمر. استخدم نوع نقطة المنحنى للمثال التالي، ونوع نقطة الزاوية للمقاطع المستقيمة.

يُعَدَّل إحداثيات المسار إلى أبعاد الشريحة: إزاحة X بقيمة 0.25 تمثل ربع عرض الشريحة، وليس 0.25 نقطة. يتجه Y الموجب نحو الأسفل. تحدد الأوامر المطلقة المواقع في نظام إحداثيات المسار؛ تحدد الأوامر النسبية الإزاحات من الموقع الحالي. هذا منفصل عن [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/)، الذي يحدد إطار مرجعية المسار، و[PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/)، الذي يتحكم في تحريك المسار عندما يتحرك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بدء، مقطع مستقيم واحد، وأمر إنهاء. يأخذ [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) نوع الأمر، نقاطه، نوع النقطة، وعلم إحداثيات نسبية.

يُنشئ الأمر الافتتاحي (0, 0)، وينتهي الخط عند (0.25, 0)، مما يضيف إزاحة أفقية قدرها ربع عرض الشريحة. لا يحتوي أمر النهاية على نقاط إحداثية. بمجرد تعيين المسار، يربط إضافة سلوك الحركة إلى التأثير هذا المسار بالمستطيل.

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

`motion.pptx` يحتوي على سلوك حركة واحد مع ثلاثة أوامر مسار. تستخدم أمثلة تحرير الملفات التالية هذا الهيكل المعروف.

### **مقارنة الإحداثيات المطلقة والنسبية**

هذان الكائنان يصفان نفس المسار. ينتهي الأمر المطلق عند (0.3, 0.1)؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي (0.2, 0).

كلا المسارين يبدأان من نفس الموضع. بالنسبة للخط النسبي، أضف إزاحته X وY إلى الموضع الحالي للحصول على نقطة النهاية؛ بالنسبة للخط المطلق، اقرأ نقطة النهاية مباشرة. تحويل العلم دون تحويل الإحداثيات سيصوّر مسارًا مختلفًا.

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

عيّن أي من المسارين إلى سلوك حركة لاستخدامه في عرض تقديمي. يحدد الوسيط المنطقي الأخير إحداثيات نسبية لذلك الأمر.


<!-- visual-explanation:custom-animation:start -->
[![المسارات المتكافئة تبدأ عند .2,0 وتنتهي عند .3,.1، باستخدام إما نقطة نهائية مطلقة أو إزاحة نسبية .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*كلا أمرَي المسار ينتهي عند (0.3, 0.1). يحدد الأمر المطلق تلك النقطة النهائية؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي (0.2, 0). تُظهر الرسوميات حساب إحداثيات المسار، لا بكسلات الشريحة المقاسة.*
<!-- visual-explanation:custom-animation:end -->

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى مكعب. قدّم نقطتي التحكم أولاً، ثم نقطة النهاية.

توفر الأمر السابق موقع البداية. تشكّل النقطتان الأوليان المنحنى، بينما تُعَدُّ النقطة الثالثة الوجهة؛ ليست ثلاث نقاط متتالية للوجهات. يضمن تحديث نوع الأمر، نوع تحرير النقاط، ومصفوفة النقاط معًا تماسك المَقطَع مع الهندسة الجديدة.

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

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ الآن يعرّف الأمر الأوسط منحنى.

## **فحص وتحرير مسار محفوظ**

يُظهر كل [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/)، [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/)، [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/)، و[IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/). تستخدم الأمثلة التالية المسار المعروف ذو الثلاثة أوامر في `motion.pptx`. بالنسبة إلى إدخال عشوائي، حدّد التأثير المقصود وتفقد أنواع الأوامر وعدد النقاط قبل التحرير حسب الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. لا تحتاج أوامر End وCloseLoop إلى نقاط، لذا ينبغي السماح بمصفوفة نقاط فارغة.

تُظهر النتيجة كل أمر مع علم الإحداثيات النسبية قبل سرد نقاطه. يسمح لك ذلك بتمييز نقطة النهاية عن إزاحة قبل تعديل المسار. سيعرض منحنى ثلاث نقاط، بينما سيعرض الخط المستقيم في هذا الملف نقطة واحدة فقط.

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

تحتوي القائمة على نقطة بدء، وخط مطلق ينتهي عند (0.25, 0)، وأمر End.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لنقل نقطة النهاية.

في ملف الإدخال، الفهرس 0 هو الأمر الافتتاحي والفهرس 1 هو الخط. استبدال النقطة الواحدة للخط يغيّر وجهته دون تعديل نوع الأمر أو التوقيت أو موضعه في المجموعة. لأن الأمر يستخدم إحداثيات مطلقة، فإن الزوج الجديد يحدد موقعًا بدلاً من إزاحة مضافة.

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

ينتهي الخط في `motion-endpoint.pptx` عند (0.4, 0.1)؛ يبقى الملف الأصلي دون تغيير.

### **استبدال مقطع**

استخدم [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) و[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) لاستبدال الخط في `motion.pptx`. يؤدي الإدراج إلى إزاحة الخط القديم إلى الفهرس 2.

يوضح ذلك استبدال كائن الأمر بدلاً من تحرير إحداثياته الموجودة. بعد الإدراج، تحتوي المجموعة مؤقتًا على الأمر الافتتاحي، الخط الجديد، الخط القديم، وأمر End. يزيل [RemoveAt] الفهرس 2 الخط القديم ويترك المسار الجديد في مكانه.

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

لا يزال المسار المحفوظ يحتوي على ثلاثة أوامر، حيث ينتهي الخط الجديد عند (0.2, 0.1) وأمر End هو الأخير.

## **تعديل والتحقق من سلوك موجود**

عند عدم معرفة فهرس السلوك، اختره حسب النوع. يفتح هذا المثال `rotation.pptx`، يجد [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

يتيح الفحص حسب النوع تخطي السلوكيات غير الدوارة. يقرأ التحميل الثاني الملف المحفوظ في كائن عرض تقديمي منفصل، لذا تتحقق المقارنة من البيانات المستمرة بدلاً من القيمة التي لا تزال في الذاكرة. لا يزال هذا المثال يفترض أن التأثير المعروف هو الأول في السلسلة الرئيسية؛ لا يضمن اختيار سلوك حسب النوع العثور على التأثير الصحيح في عرض تقديمي عشوائي.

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

الناتج هو `Rotation preserved: True`. طبق نمط الفحص حسب النوع نفسه على سلوكيات أخرى. للتحقق الكامل من الحفظ، قارن شكل الهدف، التأثير، أنواع السلوكيات وترتيبها، التوقيت، وأوامر المسار. استخدم تسمية عددية للقيم العائمة. لعرض تقديمي ذات تخطيط رسوم متحركة غير معروف، راجع [Read Shape Animations](/slides/ar/net/shape-animation/#read-shape-animations) لتصفح السلاسل الرئيسية والتفاعلية.

## **ترتيب السلوكيات، الإعدادات المسبقة، والتشغيل**

يُظهر ترتيب [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) الترتيب المخزن لعمليات التأثير. لا يُعد ذلك قائمة تشغيل تجعل كل سلوك ينتظر سلوكًا قبله تلقائيًا. يحدد التوقيت والتأثير المحيط الجدولة. يمكن للسلوكيات أن تتداخل، وقد تتفاعل العمليات على نفس الخاصية عبر [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) و[Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/). لا تستخدم إعادة ترتيب المجموعة وحدها لتحديد جدول “تحريك، ثم تدوير”؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [Shape Animation](/slides/ar/net/shape-animation/).

يصف [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) و[Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) للتأثير الإعداد المسبق. لا يقدمان وصفًا كاملاً لشجرة سلوكيات تم تعديلها. اختر الإعداد المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يعيد تغيير الإعداد المسبق بناء المجموعة ويُزيل عملياتك المخصصة. على سبيل المثال، قد يستبدل تغيير تأثير Spin المخصص إلى Fade سلوك الدوران بسلوكيات تعيين وتصفية. افحص المجموعة مرة أخرى بعد تغيير الإعداد المسبق أو النوع الفرعي. قد يُزيل مسح سلوكيات الإعداد المسبق أيضًا عمليات الرؤية أو التهيئة التي يحتاجها الإعداد المسبق. تستخدم الأمثلة أشكالًا مرئية وتستبدل السلوكيات؛ لا تُعيد بناء تنفيذ كل إعداد مسبق.

## **توافق الصيغ**

لا يضمن حفظ شجرة سلوكيات أن يؤدي إلى تشغيل متطابق في كل عارض أو محوّل تصدير. تحقق من البيانات المحفوظة والمخرجات المرسومة بشكل منفصل.

| الصيغة أو المخرج | ما يجب التحقق منه |
| --- | --- |
| PPTX | استخدمه كالصيغة الأساسية لهذه الأمثلة. أعد فتحه للتحقق من شجرة السلوكيات القابلة للتحرير، ثم اختبر التشغيل في نسخة PowerPoint المستهدفة. |
| PPT | قد تختلف التمثيلات الثنائية القديمة عن PPTX. اختبر دورة حفظ-إعادة فتح منفصلة وتشغيل؛ لا تستنتج دعم جميع التركيبات المخصصة من نجاح مخرجات PPTX. |
| PDF, PNG, JPEG، وصور شرائح ثابتة أخرى | تحتوي على تمثيل شريحة ثابت، لا على جدول سلوكيات قابل للتشغيل أو إطار نهائي مضمون للرسوم المتحركة. |
| [HTML5](/slides/ar/net/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يتم تمكين رسوم متحركة الشكل في خيارات التصدير. اختبر التركيبات المخصصة في المتصفح. |
| [Animated GIF](/slides/ar/net/convert-powerpoint-to-animated-gif/) | يخزن إطارات مُرسومة، لا سلوكيات قابلة للتحرير أو تفاعل قائم على النقر. تحقق من الحركة الفعلية المرسومة. |
| [Video](/slides/ar/net/convert-powerpoint-to-video/) | يرسم إطارات الرسوم المتحركة ويحوّلها إلى فيديو. الدعم محدود إلى [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/net/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تتحول الأوامر والأحداث التفاعلية إلى جدول زمني قابل للتحرير. |

## **الأسئلة الشائعة**

**لماذا يحتوي تأثيري على سلوكيات قبل أن أضيف أي شيء؟**

يمكن لإنشاء تأثير مُعد مسبقًا أن يُنشئ عملياته الأساسية. افحصها قبل أن تقرر ما إذا كنت ستُوسع الإعداد المسبق أو تستبدل سلوكياته.

**هل يجعل نقل سلوك إلى البداية تشغيله أولاً؟**

ليس بالضرورة. لا يحل ترتيب المجموعة محل التوقيت. تحقق من التأخيرات، المدد، والتفاعلات بين العمليات على نفس الخاصية.

**لماذا لا يحتوي أمر End على نقاط؟**

يُحدد نهاية المسار ولا يحتاج إلى إحداثيات. افحص وجود مصفوفة نقاط فارغة عند فحص مسار تم قراءته من ملف.

**هل كفاية دورة حفظ-إعادة فتح لتأكيد التشغيل؟**

لا. تؤكد إعادة الفتح حفظ الخصائص التي فحصتها. اختبر مشغل عرض الشرائح أو تصدير الرسوم المتحركة منفصلًا لتأكيد سلوكه البصري.