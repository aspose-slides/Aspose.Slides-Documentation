---
title: تطبيق تأثيرات الشكل في العروض التقديمية باستخدام .NET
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
description: "حوّل ملفات PPT و PPTX الخاصة بك باستخدام تأثيرات الشكل المتقدمة عبر Aspose.Slides for .NET—أنشئ شرائح جذابة واحترافية في ثوانٍ."
---
## **المقدمة**

في حين يمكن استخدام التأثيرات في PowerPoint لجعل الشكل يبرز، فإنها تختلف عن [التعبئات](/slides/ar/net/shape-formatting/#gradient-fill) أو الخطوط الخارجية. باستخدام تأثيرات PowerPoint، يمكنك إنشاء انعكاسات مقنعة على الشكل، أو نشر توهج الشكل، إلخ.

![تأثير الشكل](shape-effect.png)

يقدم PowerPoint ستة تأثيرات يمكن تطبيقها على الأشكال. يمكنك تطبيق تأثير واحد أو أكثر على الشكل.

بعض التركيبات من التأثيرات تبدو أفضل من غيرها. لهذا السبب، يحتوي PowerPoint على خيارات ضمن **Preset**. خيارات Preset هي أساسًا تركيبة معروفة ذات مظهر جيد من تأثيرين أو أكثر. بهذه الطريقة، باختيار إعداد مسبق، لن تحتاج إلى إضاعة الوقت في اختبار أو دمج تأثيرات مختلفة للعثور على تركيبة مناسبة.

توفر Aspose.Slides خصائص وأساليب ضمن فئة [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) التي تسمح لك بتطبيق نفس التأثيرات على الأشكال في عروض PowerPoint.

## **تطبيق تأثير الظل**

يدعم Aspose.Slides for .NET الظلال الخارجية والداخلية للأشكال. يمكنك تخصيص لونها، واتجاهها، والمسافة، ونصف قطر الضباب لتتناسب مع تصميم عرضك.

### **تطبيق ظل خارجي**

استخدم الظل الخارجي لجعل بطاقة أو لوحة تبرز ضد خلفية الشريحة. يمتد الظل خارج حدود الشكل، مما يخلق انطباعًا بأن الشكل مرتفع فوق الشريحة. عدل لونه، واتجاهه، ومسافته، ونصف قطر الضباب ليتناسب مع الإضاءة ونمط القالب الخاص بك.

يُظهر هذا الكود C# كيفية تطبيق [تأثير الظل الخارجي](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) على مستطيل:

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

#### **التحكم في اتجاه الظل عندما يدور الشكل**

بشكل افتراضي، تكون القيمة [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true`، لذا يدور الظل مع الشكل. لجعل الأشكال ذات التدويرات المختلفة تبدو مضاءة من نفس الاتجاه، اضبط هذه الخاصية إلى `false` وأعطِ ظلالها نفس قيمة [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/).

يقوم المثال بإنشاء سهمين بظلال رمادية مُزاحة إلى اليمين (`Direction = 0`). ثم يكرر الشريحة ويُدوّر كلا السهمين 90° في اتجاه عقارب الساعة.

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

في الشريحة الثانية، يلقي السهم الأيسر ظله للأسفل، بينما ما يزال السهم الأيمن يلقي ظله إلى اليمين. يبقى الاتجاه المحدد 0° لكلا الظلين.

![عرض PowerPoint قبل وبعد دوران 90°. كلا الظلين يبدأان على اليمين. بعد الدوران، يتحرك الظل أسفل السهم الأيسر ويبقى على يمين السهم الأيمن.](arrow-shadow-rotation.png)

### **تطبيق ظل داخلي**

عند إعادة إنتاج النمط البصري للقالب، استخدم ظلًا داخليًا لإضفاء مظهر غائر على البطاقة أو اللوحة. يمتد الظل الخارجي خارج الشكل ويجعله يبدو مرتفعًا، بينما يظلل الظل الداخلي داخل حوافه.

استدعِ [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/)، ثم اضبط [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/). القيم الأكبر تنتج حوافًا أكثر نعومة.

هذا المثال C# ينشئ بطاقة زرقاء فاتحة مع ظل داخلي رمادي داكن ويحفظها كملف PPTX:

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

![مستطيل أزرق فاتح مع ظل داخلي](inner_shadow_effect.png)

لإزالة الظل الداخلي، استدعِ [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) على تنسيق تأثير الشكل.

### **تطبيق، تغيير، وإزالة ظل مُعد مسبقًا**

استدعِ [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) واضبط [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) إلى نوع [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) مسمى. لتغيير الأنماط، غيّر الإعداد المسبق على نفس الشكل. استدعِ [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) لإزالة الظل مع الحفاظ على التعبئة والحد الخارجي.

يحافظ هذا المثال على نسخة من المستطيل في كل مرحلة. كلا الظلين مُزاحان بمقدار 10 نقاط. الاتجاه 225° يضع الظل الأول أعلى ويسار المستطيل، و45° يضع الظل الثاني أسفل ويسار المستطيل.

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

| الأصل | الإعداد المسبق الأول | الإعداد المسبق الثاني | بعد الإزالة |
| :---: | :---: | :---: | :---: |
| ![بدون ظل](preset_shadow_original.png) | ![ظل إسقاط أعلى اليسار](preset_shadow_top_left.png) | ![ظل إسقاط أسفل اليمين](preset_shadow_bottom_right.png) | ![بدون ظل بعد الإزالة](preset_shadow_removed.png) |

## **تطبيق تأثير الانعكاس**

لتطبيق تأثير الانعكاس في Aspose.Slides for .NET، يمكنك إضافة انعكاس شبيه بالمرآة إلى الأشكال، مع ضبط المعاملات مثل المسافة، والشفافية، والحجم. يعزز هذا التأثير جمالية عروضك من خلال إعطاء الأشكال مظهرًا أكثر صقلًا وتطورًا. من السهل تنفيذه باستخدام كود بسيط، مما يتيح تطبيقًا سريعًا عبر عناصر متعددة لتصميم متسق.

يُظهر هذا الكود C# كيفية تطبيق [تأثير الانعكاس](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) على شكل:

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

### **التحكم في تلاشي الانعكاس**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) و[EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) يحددان **أين** يبدأ التلاشي وينتهي، كنسب مئوية من المسافة على طول التدرج. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) و[EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) يحددان **مدى عتمة** الانعكاس في تلك المواقع. على سبيل المثال، مع مواضع 0% و50% وعتمات 80% و0%، يبدأ الانعكاس بعتمة 80% ويصبح شفافًا تمامًا في منتصف التدرج.

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) يحدد الزاوية التي يُزاح فيها الانعكاس عن الشكل. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) يحدد الزاوية التي يتغير فيها العتمة. يضع المثال كل الانعكاسات الخمسة أسفل مستطيلاتها ويحافظ على مقياسها، مسافتها، وضبابها متطابقة.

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

![خمسة مستطيلات معنونة في صف واحد. الانعكاسات الأربعة الأولى تتلاشى إلى الأسفل والأخيرة تتلاشى إلى اليمين.](reflection_fade.png)

تظهر الرسمة الإعدادات الخمسة من اليسار إلى اليمين.

- **الخط الأساسي.** العتمة تنخفض من 80% إلى 0% على طول ارتفاع الانعكاس بالكامل.
- **بدء متأخر.** النصف العلوي يبقى بعتمة 80%. يبدأ التلاشي في منتصف الارتفاع.
- **نهاية مبكرة.** يصل الانعكاس إلى عتمة 0% في منتصف الارتفاع، مما يترك النصف السفلي شفافًا.
- **عتمات مختلفة.** يمتد التلاشي على كامل الارتفاع، يبدأ بعتمة 50% وينتهي بـ 25%، لذا يبقى الحافة السفلية مرئية.
- **تلاشي أفقي.** قارن المستطيل الأخير بالخط الأساسي على أقصى اليسار. كلا الانعكاسين مُزاحان إلى الأسفل بزاوية 90°. تغيير زاوية التلاشي من 90° إلى 0° يحوّل التدرج إلى اليمين.

## **تطبيق تأثير التوهج**

لتطبيق تأثير التوهج على شكل في Aspose.Slides for .NET، يمكنك إضافة هالة ناعمة ومضيئة حول الأشكال، مع ضبط خصائص مثل اللون والحجم. يساعد هذا التأثير على إبراز الأشكال ويضيف عنصرًا بصريًا جذابًا وملفتًا للانتباه إلى عرضك. من السهل تنفيذه بقليل من الكود، مما يعزز المظهر العام للشرائح.

يُظهر هذا الكود C# كيفية تطبيق [تأثير التوهج](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) على شكل:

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

لتطبيق تأثير الحواف الناعمة في Aspose.Slides for .NET، يمكنك إنشاء انتقال ناعم ومُطمّس حول حواف الشكل. يضيف هذا التأثير مظهرًا أكثر رقة وتفصيلًا، وهو مثالي للتصاميم التي تحتاج إلى مظهر هادئ وألطف. يمكنك بسهولة ضبط المتغيّرات مثل نصف القطر لتحقيق التأثير المطلوب عبر أشكال مختلفة في عرضك.

يُظهر هذا الكود C# كيفية تطبيق [الحواف الناعمة](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) على شكل:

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

## **تطبيق تأثير الضباب**

استخدم ضباب الشكل لتنعيم تعبئة الشكل وحدوده مع الحفاظ على إمكانية تحرير الشكل. استدعِ [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) على تنسيق تأثير الشكل. يتم قياس نصف القطر بالنقاط (1/72 بوصة): استخدم قيمة غير سالبة، حيث القيم الأكبر تنتج ضبابًا أقوى. نصف القطر صفر يترك المظهر دون تغيير.

إعداد [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) يتحكم في الحدود المرئية للتأثير. عند `false`، يُقص الضباب إلى الحدود المرسومة الأصلية، بما في ذلك الخط الخارجي. عند `true`، يمكن للضباب أن يمتد خارج تلك الحدود. لا يغيّر أي من الإعدادين موضع الشكل أو أبعاده.

المقارنة أدناه تستخدم نفس التعبئة، والحد الخارجي، وأبعاد الشكل في كل الحالات. الصف العلوي يستخدم `grow = false`؛ الصف السفلي يستخدم `grow = true`.

![مستطيل أصلي مقارنةً مع أنصاف قطر الضباب 5 و15 نقطة، مع تعطيل وتمكين النمو](shape_blur_comparison.png)

هذا المثال C# ينشئ مستطيلًا برتقاليًا مع حد أزرق داكن، يطبق ضبابًا بخمس نقاط، ثم يحدّثه إلى ضباب بخمس عشرة نقطة عن طريق استدعاء [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) مرة أخرى. يحفظ الحالتين الضبابيتين، ثم يستدعي [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) ويحفظ الشكل دون ضباب.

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

يؤثر ضباب الشكل على التعبئة والحد الخارجي معًا. يخفّف تأثير الحواف الناعمة حواف الشكل، بينما ينعّم ضباب الظل الظل فقط. تعمل تأثيرات تحويل الصورة على محتوى الصورة؛ هذا المثال يطبق الضباب مباشرةً على تنسيق تأثير الشكل دون تحويل الشكل إلى صورة.

## **تطبيق تغطية تعبئة**

يحدد [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) للشكل تعبئته الأساسية. استدعِ [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) لإضافة تعبئة ثانية. استخدم [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) الخاص بـ [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) لتعيين لون التغطية. خاصية [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) تستقبل قيمة [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) التي تتحكم في كيفية دمج التعبئتين.

يحافظ المثال على المستطيل الأزرق الأصلي للمقارنة. يطبق تغطية كورال صلبة على نسخة، ثم يغيّر وضع الدمج فقط على النسخة التالية. في النسخة الأخيرة، يزيل [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) التغطية ليكشف عن التعبئة الأساسية.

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

في PowerPoint، `Multiply` يُغمق المستطيل الأزرق و`Screen` يُفسحه. بعد إزالة التغطية، يطابق المستطيل الأخير الأصلي.

![أربعة مستطيلات في PowerPoint، من اليسار إلى اليمين: الأزرق الأصلي، مظلم باستخدام Multiply، مفتّح باستخدام Screen، وأزرق مرة أخرى بعد إزالة التغطية](fill_overlay_comparison.png)

## **الأسئلة المتداولة**

**هل يمكنني تطبيق تأثيرات متعددة على نفس الشكل؟**

نعم، يمكنك دمج تأثيرات مختلفة، مثل الظل، والانعكاس، والتوهج، على شكل واحد لإنشاء مظهر أكثر ديناميكية.

**ما الأشكال التي يمكنني تطبيق التأثيرات عليها؟**

يمكنك تطبيق التأثيرات على أشكال مختلفة، بما في ذلك الأشكال التلقائية، المخططات، الجداول، الصور، كائنات SmartArt، كائنات OLE، وغيرها.

**هل يمكنني تطبيق التأثيرات على أشكال مُجمّعة؟**

نعم، يمكنك تطبيق التأثيرات على الأشكال المجمّعة. سيُطبق التأثير على المجموعة بأكملها.