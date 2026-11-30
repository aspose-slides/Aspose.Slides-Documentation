---
title: تطبيق تأثيرات الشكل في العروض التقديمية على .NET
linktitle: تأثير الشكل
type: docs
weight: 30
url: /ar/net/shape-effect/
keywords:
- تأثير الشكل
- تأثير الظل
- تأثير الانعكاس
- تأثير التوهج
- تأثير الحواف الناعمة
- تنسيق التأثير
- PowerPoint
- عرض تقديمي
- .NET
- C#
- Aspose.Slides
description: "حوّل ملفات PPT و PPTX الخاصة بك باستخدام تأثيرات الشكل المتقدمة عبر Aspose.Slides for .NET—أنشئ شرائح مُبهرة واحترافية في ثوانٍ."
---
## **المقدمة**

في حين يمكن استخدام التأثيرات في PowerPoint لجعل الشكل يبرز، فإنها تختلف عن [الملء](/slides/ar/net/shape-formatting/#gradient-fill) أو المخططات. باستخدام تأثيرات PowerPoint، يمكنك إنشاء انعكاسات مقنعة على الشكل، ونشر توهج الشكل، إلخ.

![تأثير الشكل](shape-effect.png)

يوفر PowerPoint ستة تأثيرات يمكن تطبيقها على الأشكال. يمكنك تطبيق تأثير واحد أو أكثر على الشكل.

تبدو بعض تركيبات التأثيرات أفضل من غيرها. لهذا السبب، يحتوي PowerPoint على خيارات تحت **Preset**. خيارات Preset هي في الأساس تركيبة معروفة ذات مظهر جيد من تأثيرين أو أكثر. بهذه الطريقة، باختيار إعداد مسبق، لن تضطر إلى إضاعة الوقت في اختبار أو دمج تأثيرات مختلفة للعثور على تركيبة جيدة.

توفر Aspose.Slides خصائص وأساليب تحت فئة [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) التي تسمح لك بتطبيق نفس التأثيرات على الأشكال في عروض PowerPoint.

## **تطبيق تأثير الظل**

يدعم Aspose.Slides for .NET الظلال الخارجية والداخلية للأشكال. يمكنك تخصيص لونها، اتجاهها، مسافتها، ونصف قطر الضبابية لتتناسب مع تصميم عرضك.

### **تطبيق ظل خارجي**

استخدم ظلًا خارجيًا لجعل بطاقة أو لوحة تبرز ضد خلفية الشريحة. يمتد الظل خارج حواف الشكل، مما يعطي الانطباع بأن الشكل مرتفع فوق الشريحة. اضبط لونه، اتجاهه، مسافته، ونصف قطر الضبابية لتتناسب مع إضاءة ونمط القالب الخاص بك.

هذا الكود C# يوضح كيفية تطبيق [تأثير الظل الخارجي](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) على مستطيل:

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

![تأثير الظل](shadow_effect.png)

#### **التحكم في اتجاه الظل عند تدوير الشكل**

بشكلٍ افتراضي، تكون الخاصية [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true`، لذا يدور الظل مع الشكل. لجعل الأشكال ذات التدويرات المختلفة تبدو مضاءة من نفس الاتجاه، اضبط هذه الخاصية إلى `false` ومنح ظلالها نفس [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/).

ينشئ المثال سهمين بظلال رمادية متزاحة إلى اليمين (`Direction = 0`). ثم يكرّر الشريحة ويدور كلا السهمين 90° مع عقارب الساعة.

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

في الشريحة الثانية، يلقي السهم الأيسر ظله إلى الأسفل، بينما يظل السهم الأيمن يلقي ظله إلى اليمين. يبقى الاتجاه المحدد 0° لكلا الظلين.

![عرض PowerPoint قبل وبعد تدوير 90°. يبدأ كل من الظلّين على اليمين. بعد التدوير، يتحرك الظل أسفل السهم الأيسر ويبقى على يمين السهم الأيمن.](arrow-shadow-rotation.png)

### **تطبيق ظل داخلي**

عند إعادة إنتاج نمط بصري للقالب، استخدم ظلًا داخليًا لإعطاء بطاقة أو لوحة مظهرًا مغمورًا. الظل الخارجي يمتد خارج الشكل ويجعله يبدو مرتفعًا، بينما الظل الداخلي يظلل داخل حواف الشكل.

استدعِ [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/)، ثم اضبط [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/). القيم الأكبر تنتج حوافًا أطرق.

هذا المثال C# ينشئ بطاقة زرقاء فاتحة بظل داخلي رمادي غامق ويحفظها كملف PPTX:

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

![مستطيل أزرق فاتح بظل داخلي](inner_shadow_effect.png)

لإزالة الظل الداخلي، استدعِ [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) على تنسيق تأثير الشكل.

### **تطبيق وتغيير وإزالة ظل مُعد مسبقًا**

استدعِ [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) واضبط [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) إلى نوع [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) مسمى. لتبديل الأنماط، غيّر الإعداد المسبق على نفس الشكل. استدعِ [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) لإزالة الظل مع الحفاظ على التعبئة والمخطط.

هذا المثال يحتفظ بنسخة من المستطيل في كل مرحلة. كلا الظلين متقابلان بمقدار 10 نقاط. اتجاه 225° يضع الظل الأول أعلى ويسار المستطيل، و45° يضع الظل الثاني أسفل ويمين المستطيل.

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

| الأصل | الظل المسبق الأول | الظل المسبق الثاني | بعد الإزالة |
| :---: | :---: | :---: | :---: |
| ![بدون ظل](preset_shadow_original.png) | ![ظل أسقط أعلى اليسار](preset_shadow_top_left.png) | ![ظل أسقط أسفل اليمين](preset_shadow_bottom_right.png) | ![بدون ظل بعد الإزالة](preset_shadow_removed.png) |

## **تطبيق تأثير الانعكاس**

لتطبيق تأثير انعكاس في Aspose.Slides for .NET، يمكنك إضافة انعكاس شبيه بالمرآة إلى الأشكال، مع ضبط المعلمات مثل المسافة والشفافية والحجم. هذا التأثير يعزز جمالية عروضك من خلال إعطاء الأشكال مظهرًا أكثر صقلًا وتطورًا. من السهل تنفيذه باستخدام شفرة بسيطة، مما يتيح تطبيقًا سريعًا عبر عدة عناصر لتصميم متسق.

هذا الكود C# يوضح كيفية تطبيق [تأثير الانعكاس](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) على شكل:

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

![تأثير الانعكاس](reflection_effect.png)

## **تطبيق تأثير التوهج**

لتطبيق تأثير توهج على شكل في Aspose.Slides for .NET، يمكنك إضافة هالة ناعمة ومشرقة حول الأشكال، مع ضبط خصائص مثل اللون والحجم. يساعد هذا التأثير على إبراز الأشكال وإضافة عنصر بصري جذاب إلى عرضك. من السهل تنفيذه بشفرة قليلة، مما يعزز المظهر العام للشرائح.

هذا الكود C# يوضح كيفية تطبيق [تأثير التوهج](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) على شكل:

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

![تأثير التوهج](glow_effect.png)

## **تطبيق تأثير الحواف الناعمة**

لتطبيق تأثير الحواف الناعمة في Aspose.Slides for .NET، يمكنك إنشاء انتقال سلس ومموه حول حواف الشكل. يضيف هذا التأثير مظهرًا أكثر رقة ودقة، مثاليًا للتصاميم التي تحتاج إلى مظهر ناعم. يمكنك ضبط معلمات مثل نصف القطر بسهولة لتحقيق التأثير المطلوب عبر الأشكال المتنوعة في عرضك.

هذا الكود C# يوضح كيفية تطبيق [الحواف الناعمة](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) على شكل:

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

![تأثير الحواف الناعمة](soft_edges_effect.png)

## **تطبيق تأثير الضبابية**

استخدم ضبابية الشكل لتنعيم تعبئة الشكل ومخططه مع إبقاء الشكل قابلًا للتحرير. استدعِ [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) على تنسيق تأثير الشكل. يُقاس نصف القطر بالنقاط (1/72 بوصة): استخدم قيمة غير سالبة، حيث تنتج القيم الأكبر ضبابية أقوى. نصف القطر صفر يترك المظهر دون تغيير.

الإعداد [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) يتحكم في حدود التأثير المرئية. مع `false`، تُقَص الضبابية إلى الحدود المرسومة الأصلية، بما في ذلك المخطط. مع `true`، يمكن للضبابية أن تمتد خارج تلك الحدود. لا يغيّر أي من الإعدادين موضع أو أبعاد الشكل.

المقارنة أدناه تستخدم نفس التعبئة، المخطط، وأبعاد الشكل طوال الوقت. الصف العلوي يستخدم `grow = false`؛ والصف السفلي يستخدم `grow = true`.

![المستطيل الأصلي مقارنةً بنقاطع الضبابية 5 و15 نقطة، مع تعطيل وتمكين خيار النمو](shape_blur_comparison.png)

هذا المثال C# ينشئ مستطيلًا برتقاليًا بمخطط أزرق غامق، يطبق ضبابية 5 نقاط، ثم يُحدّثها إلى 15 نقطة باستدعاء [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) مرةً أخرى. يحفظ كلا الحالتين الضبابيتين، ثم يستدعي [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) ويحفظ الشكل بدون ضبابية.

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

تؤثر ضبابية الشكل على التعبئة والمخطط معًا. يخفّف تأثير الحواف الناعمة حواف الشكل، بينما يخفّف ضبابية الظل الظل فقط. تعمل تأثيرات تحويل الصورة على محتوى الصورة؛ هذا المثال يطبق الضبابية مباشرةً على تنسيق تأثير الشكل دون تحويل الشكل إلى صورة.

## **تطبيق تغطية تعبئة**

تعرف فئة [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) تعبئة الشكل الأساسية. استدعِ [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) لإضافة تعبئة ثانية. استخدم [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) لـ [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) لتعيين لون التغطية. تأخذ خاصية [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) قيمة من نوع [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) تتحكم في كيفية دمج التعبئتين.

يحتفظ المثال بالمستطيل الأزرق الأصلي للمقارنة. يضيف تغطية صلبة من اللون المرجاني إلى نسخة، ثم يغيّر وضع المزج فقط في النسخة التالية. في النسخة الأخيرة، يستدعي [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) لإزالة التغطية وإظهار التعبئة الأساسية.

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

في PowerPoint، يقوم `Multiply` بتغميق المستطيل الأزرق و`Screen` بتفتيحها. بعد إزالة التغطية، يتطابق المستطيل الأخير مع الأصلي.

![أربعة مستطيلات في PowerPoint من اليسار إلى اليمين: أزرق أصلي، مظلم باستخدام Multiply، فاتح باستخدام Screen، وأزرق مرة أخرى بعد إزالة التغطية](fill_overlay_comparison.png)

## **الأسئلة الشائعة**

**هل يمكنني تطبيق تأثيرات متعددة على نفس الشكل؟**

نعم، يمكنك دمج تأثيرات مختلفة مثل الظل والانعكاس والتوهج على شكل واحد لإنشاء مظهر أكثر ديناميكية.

**ما الأشكال التي يمكنني تطبيق التأثيرات عليها؟**

يمكنك تطبيق التأثيرات على أشكال متنوعة، بما في ذلك الأشكال التلقائية، المخططات، الجداول، الصور، كائنات SmartArt، كائنات OLE، والمزيد.

**هل يمكنني تطبيق التأثيرات على الأشكال المجمعة؟**

نعم، يمكنك تطبيق التأثيرات على الأشكال المجمعة. سيُطبق التأثير على المجموعة بأكملها.