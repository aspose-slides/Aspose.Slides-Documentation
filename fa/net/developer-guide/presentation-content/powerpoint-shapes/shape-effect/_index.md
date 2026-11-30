---
title: اعمال افکت‌های شکل در ارائه‌ها در .NET
linktitle: افکت شکل
type: docs
weight: 30
url: /fa/net/shape-effect/
keywords:
- افکت شکل
- افکت سایه
- افکت بازتاب
- افکت نوردهی
- افکت لبه‌های نرم
- قالب افکت
- پاورپوینت
- ارائه
- .NET
- C#
- Aspose.Slides
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفتهٔ شکل در Aspose.Slides برای .NET—در عرض چند ثانیه اسلایدهای حرفه‌ای و چشم‌نواز ایجاد کنید."
---
## **معرفی**

در حالی که افکت‌ها در پاورپوینت می‌توانند برای برجسته کردن یک شکل استفاده شوند، آنها با [پر کردن](/slides/fa/net/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از افکت‌های پاورپوینت، می‌توانید بازتاب‌های قانع‌کننده‌ای روی یک شکل ایجاد کنید، تابش شکل را گسترش دهید و غیره.

![افکت شکل](shape-effect.png)

پاورپوینت شش افکت ارائه می‌دهد که می‌توانند بر روی اشکال اعمال شوند. می‌توانید یک یا چند افکت را بر روی یک شکل اعمال کنید.

برخی ترکیب‌های افکت نسبت به دیگران بهتر به نظر می‌رسند. به همین دلیل، پاورپوینت گزینه‌هایی تحت **پیش‌تنظیم** دارد. گزینه‌های پیش‌تنظیم اساساً ترکیبی شناخته‌شده و زیبا از دو یا چند افکت هستند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به هدر دادن زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب نخواهید داشت.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) ارائه می‌دهد که امکان اعمال همان افکت‌ها بر روی اشکال در ارائه‌های پاورپوینت را می‌دهد.

## **اعمال افکت سایه**

Aspose.Slides برای .NET از سایه‌های خارجی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع تاری آن‌ها را طوری تنظیم کنید که با طراحی ارائه شما مطابقت داشته باشد.

### **اعمال سایه خارجی**

از سایه خارجی برای برجسته‌کردن یک کارت یا پنل در مقابل پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل گسترش می‌یابد و این'impression' را ایجاد می‌کند که شکل بالای اسلاید قرار دارد. رنگ، جهت، فاصله و شعاع تارِی آن را برای مطابقت با نورپردازی و استایل قالب خود تنظیم کنید.

این کد C# نشان می‌دهد چگونه [اثر سایه خارجی](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) را بر روی یک مستطیل اعمال کنید:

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

به‌صورت پیش‌فرض، [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) مقدار `true` دارد، بنابراین سایه همراه با شکل می‌چرخد. برای اینکه اشکالی با چرخش‌های مختلف از همان جهت نوردهی شوند، این ویژگی را به `false` تنظیم کنید و جهت سایه‌ها را یکسان با [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) کنید.

مثال دو پیکان با سایه‌های خاکستری که به سمت راست جابجا شده‌اند (`Direction = 0`) ایجاد می‌کند. سپس اسلاید را کپی می‌کند و هر دو پیکان را 90° به ساعت می‌چرخاند.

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

در اسلاید دوم، پیکان چپ سایه خود را به سمت پایین می‌اندازد، در حالی که پیکان راست همچنان سایه‌اش به سمت راست می‌ماند. جهت تنظیم‌شده برای هر دو سایه 0° باقی می‌ماند.

![رندر پاورپوینت قبل و بعد از چرخش 90 درجه. هر دو سایه از سمت راست شروع می‌شوند. پس از چرخش، سایه زیر پیکان چپ می‌افتد و در سمت راست پیکان راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازتولید استایل بصری یک قالب، از سایه داخلی برای دادن ظاهری فرو رفته به کارت یا پنل استفاده کنید. سایه خارجی خارج از شکل گسترش می‌یابد و آن را برجسته می‌کند، در حالی که سایه داخلی داخل لبه‌های شکل را رنگ می‌زند.

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) را فراخوانی کنید، سپس [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) را پیکربندی کنید. مقادیر بزرگ‌تر لبه‌های softer تولید می‌کنند.

این مثال C# یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و به‌عنوان فایل PPTX ذخیره می‌شود:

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

برای حذف سایه داخلی، [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) را بر روی فرمت افکت شکل صدا بزنید.

### **اعمال، تغییر و حذف سایه پیش‌تنظیم**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) را فراخوانی کنید و [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) را به یک [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) نام‌گذاری‌شده تنظیم کنید. برای تغییر سبک، پیش‌تنظیم را بر همان شکل تغییر دهید. برای حذف سایه در حین حفظ پر و خط مرزی، [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) را صدا بزنید.

این مثال در هر مرحله یک نسخه کپی از مستطیل را نگه می‌دارد. هر دو سایه به اندازه 10 نقطه جابجا شده‌اند. جهت 225° اولین سایه را بالای سمت چپ مستطیل قرار می‌دهد و 45° دومین سایه را زیر سمت راست.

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
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **اعمال افکت بازتاب**

برای اعمال افکت بازتاب در Aspose.Slides برای .NET، می‌توانید بازتابی شبیه آینه به اشکال اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت زیبایی ارائه‌های شما را با ارائه‌ی شکل‌ها به ظاهر صیقلی و پیشرفته ارتقا می‌دهد. پیاده‌سازی آن با کد ساده آسان است و امکان اعمال سریع در عناصر متعدد برای یک طراحی سازگار را فراهم می‌کند.

این کد C# نشان می‌دهد چگونه [اثر بازتاب](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) را بر روی یک شکل اعمال کنید:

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

![افکت بازتاب](reflection_effect.png)

## **اعمال افکت نوردهی**

برای اعمال افکت نوردهی به یک شکل در Aspose.Slides برای .NET، می‌توانید یک هالهٔ نرم و درخشان اطراف شکل‌ها اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم نمایید. این افکت به برجسته شدن شکل‌ها کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه شما می‌افزاید. پیاده‌سازی آن با کد کم و ساده است و ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد C# نشان می‌دهد چگونه [اثر نوردهی](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) را بر روی یک شکل اعمال کنید:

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

![افکت نور](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال افکت لبه‌های نرم در Aspose.Slides برای .NET، می‌توانید یک انتقال صاف و تار در اطراف لبه‌های شکل ایجاد کنید. این افکت ظاهر ظریف‌تر و دقیق‌تری می‌بخشد که برای طراحی‌هایی که نیاز به ظاهر ملایم‌تر دارند، ایده‌آل است. می‌توانید به‌راحتی پارامترهایی مانند شعاع را تنظیم کنید تا اثر مطلوب را در اشکال مختلف ارائه خود به دست آورید.

این کد C# نشان می‌دهد چگونه [soft edges](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) را بر روی یک شکل اعمال کنید:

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

## **اعمال افکت تاری**

از تاری شکل استفاده کنید تا پر و خط مرزی شکل را نرم کنید در حالی که شکل ویرایش‌پذیر باقی می‌ماند. روی فرمت افکت شکل، [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) را فراخوانی کنید. شعاع بر حسب نقطه (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگ‌تر تاری قوی‌تری ایجاد می‌کنند. شعاع صفر ظاهر را تغییر نمی‌دهد.

تنظیم [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) مرزهای قابل مشاهدهٔ افکت را کنترل می‌کند. وقتی `false` باشد، تاری به مرزهای رنگ‌شدهٔ اصلی محدود می‌شود، شامل خط مرزی نیز می‌شود. وقتی `true` باشد، تاری می‌تواند فراتر از این مرزها گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهد.

مقایسه زیر از همان پر، خط مرزی و ابعاد شکل در تمام مراحل استفاده می‌کند. ردیف بالا `grow = false` را به‌کار می‌برد؛ ردیف پایین `grow = true`.

![مستطیل اصلی مقایسه‌شده با شعاع‌های تاری 5 و 15 نقطه، با غیرفعال و فعال بودن گزینه grow](shape_blur_comparison.png)

این مثال C# یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تاری 5‑نقطه‌ای اعمال می‌کند و سپس با فراخوانی مجدد [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) به تاری 15‑نقطه‌ای تغییر می‌دهد. هر دو حالت تاری را ذخیره می‌کند، سپس [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) را صدا زده و شکل را بدون تاری ذخیره می‌کند.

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

تاری شکل هم پر و هم خط مرزی را تحت تأثیر قرار می‌دهد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه فقط سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال تاری را مستقیماً بر فرمت افکت شکل بدون تبدیل شکل به تصویر اعمال می‌کند.

## **اعمال پوشش پر کردن**

[FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) یک شکل پایهٔ پر کردن آن را تعریف می‌کند. برای افزودن پر کردن دوم، [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) را صدا بزنید. از [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) مربوط به [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) برای تنظیم رنگ پوشش استفاده کنید. ویژگی [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) آن یک مقدار [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) می‌گیرد که نحوهٔ ترکیب دو پر کردن را کنترل می‌کند.

مثال مستطیل آبی اصلی را برای مقایسه نگه می‌دارد. یک پوشش صلب و کرال به یک کپی اعمال می‌کند، سپس فقط حالت blend را در کپی بعدی تغییر می‌دهد. در آخرین کپی، [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) پوشش را حذف می‌کند تا پر اصلی آشکار شود.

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

در پاورپوینت، `Multiply` مستطیل آبی را تیره می‌کند و `Screen` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در پاورپوینت، از چپ به راست: آبی اصلی، تیره‌شده با Multiply، روشن‌شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **پرسش‌های متداول**

**آیا می‌توانم چندین افکت را بر روی یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلف مانند سایه، بازتاب و نوردهی را بر روی یک شکل ترکیب کنید تا ظاهر پویا‌تری ایجاد شود.

**کدام اشکال را می‌توانم افکت‌ها به آن‌ها اعمال کنم؟**

می‌توانید افکت‌ها را بر روی انواع مختلفی از اشکال اعمال کنید، از جمله اشکال خودکار، نمودارها، جدول‌ها، تصاویر، اشیاء SmartArt، اشیاء OLE و موارد دیگر.

**آیا می‌توانم افکت‌ها را به اشکال گروه‌بندی‌شده اعمال کنم؟**

بله، می‌توانید افکت‌ها را به اشکال گروه‌بندی‌شده اعمال کنید. افکت به کل گروه اعمال خواهد شد.