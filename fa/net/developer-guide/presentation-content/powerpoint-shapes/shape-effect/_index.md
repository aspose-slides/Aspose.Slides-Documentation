---
title: "اعمال افکت‌های شکل در ارائه‌ها با .NET"
linktitle: "افکت شکل"
type: docs
weight: 30
url: /fa/net/shape-effect/
keywords:
- "افکت شکل"
- "افکت سایه"
- "افکت انعکاس"
- "افکت درخشش"
- "افکت لبه‌های نرم"
- "قالب افکت"
- "پاورپوینت"
- "ارائه"
- ".NET"
- "C#"
- "Aspose.Slides"
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفته شکل در Aspose.Slides برای .NET تبدیل کنید—در عرض ثانیه‌ها اسلایدهای برجسته و حرفه‌ای ایجاد کنید."
---
## **مقدمه**

در حالی که افکت‌ها در PowerPoint می‌توانند برای برجسته‌کردن یک شکل استفاده شوند، آنها متفاوت از [پرکننده‌ها](/slides/fa/net/shape-formatting/#gradient-fill) یا خطوط مرزی هستند. با استفاده از افکت‌های PowerPoint می‌توانید انعکاس‌های قابل اعتماد روی یک شکل ایجاد کنید، درخشندگی شکل را گسترش دهید و غیره.

![اثر شکل](shape-effect.png)

PowerPoint شش افکت ارائه می‌دهد که می‌توانند به اشکال اعمال شوند. می‌توانید یک یا چند افکت را به یک شکل اعمال کنید.

برخی ترکیب‌های افکت بهتر از سایرین به نظر می‌رسند. به همین دلیل PowerPoint گزینه‌هایی تحت **Preset** دارد. گزینه‌های Preset در واقع ترکیب شناخته‌شده‌ای از دو یا چند افکت با ظاهر خوب هستند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف وقت برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب نخواهید داشت.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) فراهم می‌کند که به شما امکان می‌دهد همان افکت‌ها را به اشکال در ارائه‌های PowerPoint اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides for .NET از سایه‌های خارجی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع محو شدن آنها را طوری تنظیم کنید که با طراحی ارائه شما سازگار باشد.

### **اعمال سایه خارجی**

از سایه خارجی برای برجسته‌کردن یک کارت یا پنل در برابر پس‌زمینه اسلاید استفاده کنید. سایه از لبه‌های شکل فراتر می‌رود و این تصور را ایجاد می‌کند که شکل از اسلاید برآمده است. رنگ، جهت، فاصله و شعاع محو شدن آن را طوری تنظیم کنید که با نورپردازی و استایل قالب شما همخوانی داشته باشد.

این کد C# نشان می‌دهد چگونه [افکت سایه خارجی](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) را به یک مستطیل اعمال کنیم:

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

![افکت سایه](shadow_effect.png)

#### **کنترل جهت سایه هنگام چرخش شکل**

به طور پیش‌فرض، [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) برابر با `true` است، بنابراین سایه همراه با شکل می‌چرخد. برای اینکه اشکالی با چرخش‌های متفاوت به‌نظر برسند که از همان جهت نورانی شوند، این ویژگی را به `false` تنظیم کنید و جهت سایه‌های آنها را با استفاده از [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) یکسان کنید.

این مثال دو فلش با سایه‌های خاکستری که به سمت راست جابه‌جا شده‌اند (`Direction = 0`) ایجاد می‌کند. سپس اسلاید را تکثیر می‌کند و هر دو فلش را 90° ساعتگرد می‌چرخاند.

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

در اسلاید دوم، فلش چپ سایه خود را به سمت پایین می‌اندازد، در حالی که فلش راست هنوز سایه خود را به سمت راست می‌اندازد. جهت تنظیم‌شده برای هر دو سایه 0° باقی می‌ماند.

![رندر PowerPoint قبل و بعد از چرخش 90°. هر دو سایه از سمت راست شروع می‌شوند. پس از چرخش، سایه زیر فلش چپ حرکت می‌کند و برای فلش راست در سمت راست باقی می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازتولید ظاهر بصری یک قالب، از سایه داخلی برای دادن ظاهری فرو رفته به کارت یا پنل استفاده کنید. سایه خارجی بیرون از شکل گسترش می‌یابد و آن را برجسته نشان می‌دهد، در حالی که سایه داخلی داخل لبه‌های شکل را تاریک می‌کند.

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) را فراخوانی کنید، سپس [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) را پیکربندی کنید. مقادیر بزرگتر لبه‌های نرم‌تری تولید می‌کنند.

این مثال C# یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و به صورت فایل PPTX ذخیره می‌شود:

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

![مستطیل آبی روشن با سایه داخلی](inner_shadow_effect.png)

برای حذف سایه داخلی، بر روی فرمت افکت شکل [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) را فراخوانی کنید.

### **اعمال، تغییر و حذف پیش‌تنظیم سایه**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) را فراخوانی کنید و [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) را به یک [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) نام‌دار تنظیم کنید. برای تغییر سبک، پیش‌تنظیم را بر همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خط مرزی حفظ می‌شوند، [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) را فراخوانی کنید.

این مثال یک کپی از مستطیل را در هر مرحله نگه می‌دارد. هر دو سایه 10 پوینت جابه‌جا شده‌اند. جهت 225° اولین سایه را بالای چپ مستطیل قرار می‌دهد و 45° دومین سایه را پایین سمت راست.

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

| اصلی | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![سایه پایین‌چپ](preset_shadow_top_left.png) | ![سایه پایین‌راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال افکت انعکاس**

برای اعمال افکت انعکاس در Aspose.Slides برای .NET، می‌توانید انعکاس شبیه آینه‌ای را به اشکال اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت زیبایی ارائه‌های شما را با دادن ظاهری صیقلی و باوقار به اشکال ارتقا می‌دهد. پیاده‌سازی آن با کد ساده است و امکان اعمال سریع بر روی عناصر متعدد برای یک طراحی یکنواخت را فراهم می‌کند.

این کد C# نشان می‌دهد چگونه [افکت انعکاس](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) را به یک شکل اعمال کنیم:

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

![افکت انعکاس](reflection_effect.png)

### **کنترل محو شدن انعکاس**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) و [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) **جایی** که محو شدن شروع و پایان می‌یابد را به‌صورت درصدی از فاصله در طول گرادیان مشخص می‌کنند. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) و [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) **چقدر** انعکاس در آن موقعیت‌ها مات است را مشخص می‌کنند. به‌عنوان مثال، با موقعیت‌های 0% و 50% و شفافیت‌های 80% و 0%، انعکاس با شفافیت 80% شروع می‌شود و در نیمه‌ی مسیر گرادیان کاملاً شفاف می‌شود.

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) زاویه‌ای را که انعکاس نسبت به شکل جابه‌جا می‌شود تعیین می‌کند. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) زاویه‌ای را که شفافیت در آن تغییر می‌کند تنظیم می‌کند. مثال تمام پنج انعکاس را زیر مستطیل‌هایشان قرار می‌دهد و مقیاس، فاصله و محو شدن آنها را یکسان نگه می‌دارد.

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

![پنج مستطیل برچسب‌دار در یک ردیف. چهار انعکاس اول به سمت پایین محو می‌شوند و آخرین انعکاس به سمت راست.](reflection_fade.png)

نقاشی تنظیمات پنج‌گانه را از چپ به راست نشان می‌دهد.

- **خط پایه.** شفافیت از 80% به 0% در تمام ارتفاع انعکاس کاهش می‌یابد.
- **شروع دیرتر.** نیمهٔ بالایی با 80% شفافیت باقی می‌ماند. محو شدن از نیمهٔ مسیر شروع می‌شود.
- **پایان زودتر.** انعکاس در نیمهٔ مسیر به 0% شفافیت می‌رسد و نیمهٔ پایین شفاف می‌شود.
- **شفافیت‌های متفاوت.** محو شدن کل ارتفاع را در بر می‌گیرد، با شفافیت 50% شروع می‌شود و در 25% پایان می‌یابد، به‌طوری‌که لبهٔ پایین همچنان قابل مشاهده است.
- **محو افقی.** مستطیل آخر را با خط پایه در سمت چپ مقایسه کنید. هر دو انعکاس به‌صورت 90° به سمت پایین جابه‌جا شده‌اند. تغییر زاویه محو از 90° به 0° گرادیان را به سمت راست می‌چرخاند.

## **اعمال افکت درخشش**

برای اعمال افکت درخشش به یک شکل در Aspose.Slides برای .NET، می‌توانید یک هالهٔ نرم و روشن دور اشکال اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم کنید. این افکت به برجسته‌کردن اشکال کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه شما می‌افزاید. پیاده‌سازی آن با کد کم‌حجم ساده است و ظاهر کلی اسلایدهای شما را ارتقا می‌دهد.

این کد C# نشان می‌دهد چگونه [افکت درخشش](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) را به یک شکل اعمال کنیم:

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

![افکت درخشش](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال افکت لبه‌های نرم در Aspose.Slides برای .NET، می‌توانید یک تغییر نرم و مبهم اطراف لبه‌های یک شکل ایجاد کنید. این افکت ظاهر ملایم‌تر و دقیق‌تری می‌آورد که برای طراحی‌هایی که به ظاهر ملایم‌تری نیاز دارند مناسب است. می‌توانید به‌راحتی پارامترهایی مانند شعاع را تنظیم کنید تا اثر مطلوب را بر روی اشکال مختلف در ارائه خود به‌دست آورید.

این کد C# نشان می‌دهد چگونه [لبه‌های نرم](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) را به یک شکل اعمال کنیم:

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

![افکت لبه‌های نرم](soft_edges_effect.png)

## **اعمال افکت تار شدن**

از تار شدن شکل برای نرم‌کردن پرکننده و خط مرزی یک شکل استفاده کنید در حالی که شکل ویرایشی باقی می‌ماند. بر روی فرمت افکت شکل متد [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) را فراخوانی کنید. شعاع بر حسب نقطه (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگتر محو شدن قوی‌تری ایجاد می‌کنند. شعاع صفر ظاهر را بدون تغییر می‌گذارد.

تنظیم [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) محدوده قابل مشاهدهٔ افکت را کنترل می‌کند. اگر `false` باشد، تار شدن به مرزهای نقاشی اولیه شامل خط مرزی محدود می‌شود. اگر `true` باشد، تار شدن می‌تواند فراتر از آن مرزها گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسه زیر از همان پرکننده، خط مرزی و ابعاد شکل در سراسر مثال استفاده می‌کند. ردیف بالا `grow = false` را به کار می‌برد؛ ردیف پایین `grow = true` را به کار می‌برد.

![مستطیل اصلی مقایسه‌شده با شعاع‌های تار شدن 5 و 15 نقطه، با grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال C# یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تار شدن 5 نقطه‌ای اعمال می‌کند و سپس با فراخوانی دوباره [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) آن را به 15 نقطه ارتقا می‌دهد. هر دو حالت تار شده را ذخیره می‌کند، سپس [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) را فراخوانی می‌کند و شکل بدون تار شدن را ذخیره می‌نماید.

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

تار شدن شکل هم پرکننده و هم خط مرزی را به‌صورت یک‌جا تحت‌تاثیر قرار می‌دهد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تار شدن سایه فقط سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال تار شدن را مستقیماً بر فرمت افکت شکل بدون تبدیل شکل به تصویر اعمال می‌کند.

## **اعمال پوشش پرکننده**

[FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) یک شکل، پرکنندهٔ پایهٔ آن را تعریف می‌کند. برای افزودن پرکنندهٔ دوم، متد [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) را فراخوانی کنید. از [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) اثر [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) برای تنظیم رنگ پوشش استفاده کنید. ویژگی [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) آن یک مقدار [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) می‌گیرد که نحوهٔ ترکیب دو پرکننده را کنترل می‌کند.

مثال، مستطیل آبی اصلی را برای مقایسه نگه می‌دارد. یک پوشش صلب مرجانی را به یک کپی اعمال می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) پوشش را حذف می‌کند تا پرکنندهٔ پایه نمایان شود.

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

در PowerPoint، `Multiply` آبی مستطیل را تیره می‌کند و `Screen` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: آبی اصلی، تیره‌شده با Multiply، روشن‌شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **سؤالات متداول**

**آیا می‌توانم چند افکت را به یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، انعکاس و درخشش را بر روی یک شکل ترکیب کنید تا ظاهر دینامیک‌تری به دست آورید.

**به کدام اشکال می‌توانم افکت اعمال کنم؟**

می‌توانید افکت‌ها را بر اشکال مختلفی مانند اشکال خودکار، نمودارها، جدول‌ها، تصاویر، اشیاء SmartArt، اشیاء OLE و موارد دیگر اعمال کنید.

**آیا می‌توانم افکت‌ها را به اشکال گروهی اعمال کنم؟**

بله، می‌توانید افکت‌ها را به اشکال گروهی اعمال کنید. افکت به کل گروه اعمال خواهد شد.