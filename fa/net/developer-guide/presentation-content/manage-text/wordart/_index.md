---
title: ایجاد و اعمال اثرهای WordArt در .NET
linktitle: WordArt
type: docs
weight: 110
url: /fa/net/wordart/
keywords:
- WordArt
- ایجاد WordArt
- الگوی WordArt
- اثر WordArt
- اثر سایه
- اثر بازتاب
- اثر تابش
- تبدیل WordArt
- اثر 3D
- اثر سایه خارجی
- اثر سایه داخلی
- .NET
- C#
- Aspose.Slides
description: ایجاد و سفارشی‌سازی اثرهای WordArt در Aspose.Slides برای .NET. این راهنمای گام‌به‌گام به توسعه‌دهندگان کمک می‌کند تا ارائه‌ها را با متن حرفه‌ای در C# ارتقا دهند.
---
## **نمای کلی**

اثرهای WordArt به شما امکان می‌دهند متن را با پرکننده‌ها، خطوط دور، سایه‌ها، بازتاب‌ها، تابش، تغییر شکل و قالب‌بندی 3D استایل کنید. این مقاله توضیح می‌دهد چگونه می‌توانید این اثرها را در ارائه‌های PowerPoint با استفاده از Aspose.Slides برای .NET، بدون نصب Microsoft Office، ایجاد و سفارشی کنید.

## **ایجاد یک قالب WordArt ساده و اعمال آن بر متن**

مثال‌های زیر یک استایل ساده WordArt را با تنظیم متن، قلم، پرکننده الگو و خط دور می‌سازند.

هر مثال یک ارائه جدید ایجاد می‌کند و یک مستطیل را به اولین اسلاید آن اضافه می‌کند؛ نیازی به فایل ورودی نیست. مثال اول متن را به «Aspose.Slides» تنظیم می‌کند. موقعیت و ابعاد شکل بر حسب پوینت اندازه‌گیری می‌شود:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;

var portion = textFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
```

قلم را به Arial Black با اندازه 36 پوینت تنظیم کنید تا قالب‌بندی بیشتر دیده شود:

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

یک الگوی [SmallGrid](https://reference.aspose.com/slides/net/aspose.slides/patternstyle/) با پیش‌زمینه نارنجی تیره و پس‌زمینه سفید اعمال کنید، سپس یک خط دور سیاه برای متن با عرض 1 پوینت اضافه کنید:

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

متن حاصل:

![قالب ساده WordArt](WordArt_template.png)

## **اعمال دیگر اثرات WordArt**

مثال‌های زیر نشان می‌دهند چگونه می‌توانید سایه‌ها، بازتاب‌ها، تابش، تبدیلات و اثرات 3D را به متن اعمال کنید.

### **اعمال اثرات سایه خارجی**

سایه خارجی با قرار دادن سایه پشت متن عمق می‌افزاید. می‌توانید رنگ، جهت، فاصله، شعاع تار، مقیاس و تکانش آن را سفارشی کنید.

این مثال [EnableOuterShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableoutershadoweffect/) را فراخوانی می‌کند و یک سایه سیاه با شعاع تار 4 پوینت، جهت 230 درجه و فاصله 30 پوینت تنظیم می‌کند. مقادیر مقیاس 100 سایز سایه را حفظ می‌کند، در حالی که تکانش افقی آن را 20 درجه می‌چرخاند. تبدیل آلفا شفافیت را به 32٪ تنظیم می‌کند:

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

متن حاصل:

![اثر سایه خارجی](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- وقتی سایه‌های خارجی و پیش‌تنظیم شده همزمان استفاده شوند، تنها سایه خارجی اعمال می‌شود.
- اگر سایه‌های خارجی و داخلی همزمان باشند، اثر نهایی به نسخه PowerPoint بستگی دارد؛ برای مثال در PowerPoint 2013 اثر دو برابر می‌شود، در حالی که در PowerPoint 2007 فقط سایه خارجی اعمال می‌شود.
{{% /alert %}}

### **اعمال اثرات بازتاب**

بازتاب یک نسخهٔ آینه‌ای از متن ایجاد می‌کند. می‌توانید موقعیت، مقیاس، تاری و شفافیت آن را برای کنترل ظاهر تنظیم کنید.

این مثال [EnableReflectionEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablereflectioneffect/) را فراخوانی می‌کند و بازتاب را به صورت عمودی با مقیاس -100٪ برعکس می‌کند. از شعاع تار 0.5 پوینت و فاصله 4.72 پوینت استفاده می‌کند. شفافیت بین موقعیت‌های 0٪ و 60٪ در طول بازتاب از 60٪ به 0.9٪ کاهش می‌یابد:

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

متن حاصل:

![اثر بازتاب](reflection_effect.png)

برای مقایسهٔ بصری موقعیت‌های گرادیان، مقادیر شفافیت و زوایای محو شدن، به [Control the Reflection Fade](/slides/fa/net/shape-effect/#control-the-reflection-fade) مراجعه کنید.

### **اعمال اثرات تابش**

تابش یک خط دور نرم و رنگی دور متن اضافه می‌کند. می‌توانید رنگ، شفافیت و شعاع آن را تنظیم کنید.

این مثال [EnableGlowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablegloweffect/) را فراخوانی می‌کند و یک تابش قرمز با شفافیت 54٪ و شعاع 7 پوینت اضافه می‌کند:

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

متن حاصل:

![اثر تابش](glow_effect.png)

### **اعمال تبدیلات WordArt**

تبدیلات WordArt متن را خم، کشیده یا تاب می‌دهند.

[Transform](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/transform/) را به [ArchUpPour](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) تنظیم کنید تا فریم کل متن به سمت بالا منحنی شود:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";
textFrame.TextFrameFormat.Transform = TextShapeType.ArchUpPour;
```

متن حاصل:

![تبدیل WordArt](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides برای .NET مجموعه‌ای از [transformation types](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) پیش‌تعریف‌شده را فراهم می‌کند.
{{% /alert %}}

### **اعمال اثرات 3D بر اشکال و متن**

می‌توانید اثرات 3D را بر یک شکل یا روی متن آن اعمال کنید. برش‌ها، برآمدگی، نورپردازی و تنظیمات دوربین ظاهر نهایی را کنترل می‌کنند.

مثال زیر از [ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/threedformat/) برای افزودن برش‌های دایره‌ای، برآمدگی نارنجی و پیرامون قرمز تیره به مستطیل استفاده می‌کند. ابعاد برش، ارتفاع برآمدگی، عرض پیرامون و عمق بر حسب پوینت اندازه‌گیری می‌شوند. یک مادهٔ پلاستیکی، نورپردازی متعادل با چرخش 40 درجه حول محور Z و یک دوربین پرسپکتیو ظاهر را تعریف می‌کنند:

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

شکل حاصل:

![اثر 3D شکل](shape_3D_effect.png)

این مثال قالب‌بندی 3D مشابهی را بر متن از طریق [TextFrameFormat.ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/threedformat/) اعمال می‌کند. برش‌های کوچکتر لبه‌های حروف را شکل می‌دهند، در حالی که برآمدگی و نورپردازی عمق متن را می‌بخشند:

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

متن حاصل:

![اثر 3D متن](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
اعمال اثرات 3D بر متن یا شکل‌هایشان—and تعامل بین این اثرات—بر اساس قوانین خاصی مدیریت می‌شود. صحنه‌ای را در نظر بگیرید که شامل هر دو متن و شکل حاوی آن باشد. یک اثر 3D شامل نمایش 3D شی و صحنه‌ای است که در آن قرار گرفته است.

- اگر صحنه‌ای برای هر دو شکل و متن تنظیم شود، صحنهٔ شکل اولویت دارد و صحنهٔ متن نادیده گرفته می‌شود.
- اگر شکل صحنهٔ خود را نداشته باشد اما نمای 3D داشته باشد، صحنهٔ متن استفاده می‌شود.
- اگر شکل هیچ اثر 3D نداشته باشد، به‌عنوان مسطح درنظر گرفته می‌شود و اثر 3D فقط بر متن اعمال می‌شود.

این رفتارها به ویژگی‌های [ThreeDFormat.LightRig](https://reference.aspose.com/slides/net/aspose.slides/threedformat/lightrig/) و [ThreeDFormat.Camera](https://reference.aspose.com/slides/net/aspose.slides/threedformat/camera/) مربوط می‌شود.
{{% /alert %}}

برای حفظ متن به‌صورت مسطح و قابل‌خواندن در حالی که قالب‌بندی 3D شکل حفظ می‌شود، به [Keep Text Flat on a 3D Shape](/slides/fa/net/3d-presentation/) برای مقایسهٔ هر دو تنظیم و مثال کامل C# مراجعه کنید.

## **پرسش‌های متداول**

**آیا می‌توانم اثرهای WordArt را با قلم‌ها یا اسکریپت‌های مختلف (مثلاً عربی، چینی) استفاده کنم؟**

بله، Aspose.Slides برای .NET از یونیکد پشتیبانی می‌کند و با تمام قلم‌ها و اسکریپت‌های اصلی کار می‌کند. اثرهای WordArt مانند سایه، پرکننده و خط دور می‌توانند بدون توجه به زبان اعمال شوند، اگرچه در دسترس بودن قلم و رندر ممکن است به قلم‌های سیستمی بستگی داشته باشد.

**آیا می‌توانم اثرهای WordArt را بر عناصر مستر اسلاید اعمال کنم؟**

بله، می‌توانید اثرهای WordArt را بر اشکال موجود در اسلایدهای مستر، از جمله نگهدارنده‌های عنوان، پاورقی‌ها یا متن پس‌زمینه اعمال کنید. تغییرات اعمال‌شده به قالب مستر در تمام اسلایدهای مرتبط منعکس خواهد شد.

**آیا اثرهای WordArt بر حجم فایل ارائه تأثیر می‌گذارند؟**

کمی. اثرهای WordArt مانند سایه‌ها، تابش‌ها و پرکننده‌های گرادیان ممکن است متادیتای قالب‌بندی اضافه‌شده باعث افزایش جزئی حجم فایل شوند، اما این تفاوت معمولاً قابل‌توجه نیست.

**آیا می‌توانم پیش‌نمایش نتیجهٔ اثرهای WordArt را بدون ذخیرهٔ ارائه ببینم؟**

بله، می‌توانید اسلایدهای حاوی WordArt را به تصاویر (مانند PNG، JPEG) با استفاده از [ISlide.GetImage](https://reference.aspose.com/slides/net/aspose.slides/islide/getimage/) رندر کنید، یا اشکال منفرد را با [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) رندر کنید. این امکان پیش‌نمایش نتیجه را در حافظه یا روی صفحه نمایش قبل از ذخیره یا خروجی‌گیری کل ارائه فراهم می‌کند.