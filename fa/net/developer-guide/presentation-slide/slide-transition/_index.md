---
title: مدیریت انتقال اسلایدها در ارائه‌ها در .NET
linktitle: انتقال اسلاید
type: docs
weight: 90
url: /fa/net/slide-transition/
keywords:
- انتقال اسلاید
- اضافه کردن انتقال اسلاید
- اعمال انتقال اسلاید
- انتقال اسلاید پیشرفته
- انتقال مورف
- نوع انتقال
- اثر انتقال
- PowerPoint
- OpenDocument
- ارائه
- .NET
- C#
- Aspose.Slides
description: "انتقال اسلایدها را اعمال کنید، پیشرفت خودکار اسلایدها را پیکربندی کنید و اثرهای مورف و سایر اثرهای انتقال را با Aspose.Slides برای .NET سفارشی کنید."
---
## **مرور کلی**

انتقال اسلایدها نحوه نمایش اسلایدها در طول نمایش اسلاید را کنترل می‌کند. با Aspose.Slides for .NET می‌توانید برای هر اسلاید یک اثر انتقال انتخاب کنید، پیشرفت را بر اساس کلیک موس یا زمان‌سنج تنظیم کنید و گزینه‌های خاص هر اثر را تنظیم کنید. این مقاله از مثال‌های C# برای اعمال انتقال‌ها، تنظیم دقیق مدت زمان انتقال، مدیریت زمان اسلاید و ایجاد انتقال Morph بین دو اسلاید استفاده می‌کند. مثال‌ها همچنین نشان می‌دهند چگونه تنظیمات را در یک فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک انتقال، ارائه را با کلاس [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) بارگذاری کنید و به خاصیت [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) اسلاید دسترسی پیدا کنید. مقدار [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) را به یکی از مقادیر [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) تنظیم کنید و سپس ارائه را ذخیره کنید.

مثال زیر یک انتقال Circle را به اسلاید اول و یک انتقال Comb را به اسلاید دوم اعمال می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **انتقال Wheel**

خاصیت [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) از [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) تعداد بخش‌های شعاعی که اسلاید مقصد را نشان می‌دهند، کنترل می‌کند. قبل از دسترسی به [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) به عنوان [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/)، خاصیت [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) اسلاید را به Wheel از [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) تنظیم کنید.

این مثال دو جفت اسلاید یکسان ایجاد می‌کند: یک اسلاید سیاه رنگ که پس از آن یک اسلاید با مستطیل طلایی می‌آید. اسلایدهای مقصد از شمارش Spokes برابر ۱ و ۸ استفاده می‌کنند، با همان [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) و یک [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) صریح برابر ۸۰۰۰ میلی‌ثانیه تا تفاوت به‌راحتی قابل مشاهده باشد.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

فایل خروجی را در PowerPoint باز کنید و نمایش اسلاید را اجرا کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید، سپس از اسلاید ۳ به اسلاید ۴. در پخش PowerPoint، شمارش Spokes برابر ۱ اسلاید را با یک حرکت ساعت‌گرد واحد نشان می‌دهد؛ شمارش ۸ اسلاید را همزمان با هشت بخش شعاعی نشان می‌دهد. محتوا و زمان‌گذاری انتقال مقصد یکسان است، بنابراین تفاوت فقط در تعداد بخش‌های آشکارسازی است.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از دسترسی به [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) به عنوان [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/)، خاصیت [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) را به `TransitionType.Flythrough` تنظیم کنید. نوع انتخاب‌شده تعیین می‌کند کدام تنظیمات در دسترس هستند. خاصیت [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) را به `In` یا `Out` از [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/) برای انتخاب جهت حرکت تنظیم کنید. خاصیت [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) را فعال کنید تا یک Bounce به حرکت اضافه شود.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس آن جفت را کلون می‌نماید. هر دو انتقال از جهت inward استفاده می‌کنند و دو ثانیه به طول می‌انجامند. فقط اسلاید دوم Bounce دارد.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

فایل `flythrough.pptx` را در PowerPoint باز کنید و کلید **F5** را بزنید تا نمایش اسلاید شروع شود. از اسلاید ۱ به اسلاید ۲ پیش بروید تا حرکت بدون Bounce را ببینید، سپس از اسلاید ۳ به اسلاید ۴ پیش بروید تا حرکت با Bounce را مشاهده کنید. تصاویر ثابت فقط اشکال در حالت استراحت را نشان می‌دهند.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Fade Through Black با انتقال Reveal**

نوع انتقال اسلاید مقصد را به Reveal تنظیم کنید، سپس از [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) برای تنظیم [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/) استفاده کنید. مثال یک اسلاید منبع به رنگ teal و یک اسلاید مقصد به رنگ coral ایجاد می‌کند، سپس هر دو را کلون می‌کند تا بتوانید همان انتقال دو‑ثانیه‌ای را با فعال و غیرفعال کردن Fade مقایسه کنید.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

در یک نمایش PowerPoint، از اسلاید ۱ به اسلاید ۲ پیش بروید. teal مستقیماً به coral محو می‌شود. سپس از اسلاید ۳ به اسلاید ۴ پیش بروید. صفحه به‌طور موقت تقریباً سیاه می‌شود قبل از ظاهر شدن اسلاید coral. هر دو اسلاید رنگ پس‌زمینه اصلی خود را حفظ می‌کنند.

ردیف‌های زیر فریم‌های PowerPoint را با فواصل نیم‑ثانیه‌ای نشان می‌دهند. برای مشاهده اثر تنظیم، فریم میانی هر ردیف را مقایسه کنید.

![PowerPoint playback with ThroughBlack disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **افزودن انتقال پیشرفته اسلاید**

می‌توانید مدت زمانی که اسلاید روی صفحه می‌ماند و اینکه آیا کلیک موس نمایش اسلاید را پیش می‌برد، تنظیم کنید. ویژگی‌های زیر این رفتار را کنترل می‌کنند:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) امکان پیشرفت توسط کلیک موس را به بیننده می‌دهد.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) پیشرفت خودکار را فعال می‌کند.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) تاخیر پیش از پیشرفت خودکار را بر حسب میلی‌ثانیه مشخص می‌کند.

هر دو پیشرفت کلیک و زمان‌دار را فعال کنید تا بیننده یا با کلیک یا پس از زمان‌سنج ادامه دهد. برای استفاده فقط از زمان‌سنج، [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) را به `false` تنظیم کنید. تاخیر زمان پیشرفت نمایش اسلاید را تعیین می‌کند؛ مدت زمان اثر انتقال بصری را تنظیم نمی‌کند.

این مثال اثرهای مختلف را به سه اسلاید اول اختصاص می‌دهد و پیشرفت خودکار را پس از ۳، ۵ و ۷ ثانیه به ترتیب فعال می‌کند. کلیک‌های موس نیز می‌توانند این اسلایدها را پیش ببرند. از فایلی به نام `input.pptx` که حداقل سه اسلاید دارد استفاده کنید.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

برای بررسی اینکه آیا پیشرفت زمان‌دار فعال است، مقدار [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) را بخوانید. یک تاخیر ذخیره‌شده به تنهایی نشانگر فعال بودن زمان‌سنج نیست.

مثال بعدی فایل ذخیره‌شده در بالا را باز می‌کند، هر زمان‌سنج فعال را گزارش می‌دهد و پیشرفت خودکار را برای اسلایدهایی که تاخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک موس فعال می‌شود و تنظیمات ذخیره می‌شوند.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **کنترل دقیق زمان‌گذاری انتقال**

از [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) برای تعیین دقیق طول یک اثر انتقال بر حسب میلی‌ثانیه استفاده کنید. خاصیت [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) اسلاید این تنظیمات را از طریق [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/) ارائه می‌دهد:

| Property | Purpose |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | مدت زمان خود اثر انتقال را به میلی‌ثانیه تنظیم می‌کند. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | تاخیر پیش از پیشرفت خودکار اسلاید را به میلی‌ثانیه تنظیم می‌کند. برای فعال کردن این زمان‌سنج [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) را فعال کنید. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | یک دسته سرعت پیش‌تعریف‌شده را از [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) (Slow, Medium یا Fast) انتخاب می‌کند. وقتی مدت زمان دقیق مشخص نیست از این مقدار استفاده می‌شود. |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) فقط بر اثر انتقال تأثیر می‌گذارد؛ مدت زمان دیده شدن اسلاید را تعیین نمی‌کند. تاخیر پیشرفت خودکار را به‌طور جداگانه تنظیم کنید. هنگامی که مدت زمان صریحی تنظیم نشود، Aspose.Slides مدت زمان اثر را از نوع انتقال و مقدار [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) استخراج می‌کند.

### **اعمال همان مدت زمان به تمام اسلایدها**

برای حفظ ریتم یکنواخت، همان اثر و همان مدت زمان دقیق را به هر اسلاید اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، نوع Fade را از [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) انتخاب می‌کند و به هر انتقال مدت زمان ۷۵۰ میلی‌ثانیه اختصاص می‌دهد. همچنین پیشرفت خودکار را پس از ۵۰۰۰ میلی‌ثانیه فعال می‌کند و پیشرفت با کلیک موس را غیرفعال می‌سازد، سپس نتیجه را به صورت PPTX ذخیره می‌کند.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // پیشرفت خودکار را به صورت مستقل از مدت زمان اثر پیکربندی کنید.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **تنظیم مدت زمان‌های متفاوت برای اسلایدهای منفرد**

اسلایدهای مختلف می‌توانند مدت زمان اثر متفاوت داشته باشند. به‌عنوان مثال، برای اسلاید عنوان یک انتقال کوتاه و برای اسلاید معرفی بخش یک انتقال طولانی‌تر استفاده کنید. این مثال مدت زمان ۵۰۰ میلی‌ثانیه را به اسلاید اول و ۱۲۰۰ میلی‌ثانیه را به اسلاید دوم اختصاص می‌دهد. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **هماهنگ‌سازی انتقال‌ها با خروجی‌های انیمیشنی**

هنگام آماده‌سازی یک [animated GIF](/slides/fa/net/convert-powerpoint-to-animated-gif/)، [HTML5 presentation](/slides/fa/net/export-to-html5/) یا [video](/slides/fa/net/convert-powerpoint-to-video/)، قبل از خروجی‌گیری مدت زمان دقیق انتقال‌ها را تنظیم کنید تا با ریتم موردنظر هم‑گام باشد. برای مثال، بین صحنه‌ها از یک Fade ۶۰۰ میلی‌ثانیه‌ای استفاده کنید و تاخیر پیشرفت هر اسلاید را جداگانه تنظیم کنید تا زمان کافی برای روایت یا محتوا وجود داشته باشد.

برای GIF و ویدیو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: ۶۰۰ میلی‌ثانیه برابر با ۱۸ فریم در سرعت ۳۰ فریم بر ثانیه است. در HTML5، انتقال‌های انیمیشنی را در تنظیمات صادرات فعال کنید. اثرات و گزینه‌های زمان‌گذاری پشتیبانی‌شده توسط فرمت خروجی انتخاب‌شده را بررسی کنید و پیش‌نمایش خروجی را برای تأیید هماهنگی ببینید.

### **خواندن مدت زمان انتقال موجود**

قبل از تغییر انتقال، [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) را بخوانید تا مشخص شود آیا مقدار صریحی ذخیره شده است یا خیر. مقدار `-1` به معنای عدم تنظیم مدت زمان صریح است؛ مقدار غیرمنفی مدت زمان ذخیره‌شده را بر حسب میلی‌ثانیه نشان می‌دهد. این مقدار تنظیم نشده، مدت زمان پخش محاسبه‌شده نیست: Aspose.Slides از نوع انتقال و [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) برای محاسبه آن استفاده می‌کند. تنظیم نوع انتقال می‌تواند مدت زمان را مقداردهی اولیه کند، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **انتقال Morph**

انتقال Morph تغییرات بین اشیاء در اسلایدهای متوالی را انیمیشن می‌کند. برای ایجاد یک اثر Morph ساده، اسلایدی را کلون کنید، شیء را در کلون جابه‌جا یا تغییر اندازه بدهید و انتقال Morph را به اسلاید دوم اعمال کنید. این کار به اشیاء مربوطه اجازه می‌دهد بین حالت اصلی و حالت تغییر یافته انیمیشن شوند.

مثال زیر یک اسلاید با مستطیل متنی ایجاد می‌کند، اسلاید را کلون می‌کند و موقعیت و اندازه مستطیل را در کلون تغییر می‌دهد. سپس برای اسلاید دوم، نوع Morph را از enumeration [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک نمایشگر ارائه که از Morph پشتیبانی می‌کند باز کنید تا اثر را در طول نمایش اسلاید مشاهده کنید.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **انواع انتقال Morph**

enumeration [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) نحوه مطابقت و انیمیشن محتوا را کنترل می‌کند:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) هر شکل را به عنوان یک شیء کامل در نظر می‌گیرد.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) متن را بر اساس واژه‌ها زمانی که ممکن باشد مطابقت می‌دهد.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) متن را بر اساس کاراکترها هنگام امکان مطابقت می‌دهد.

قبل از دسترسی به [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) خاصیت [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) را به Morph تنظیم کنید. سپس مقدار حاصل یک اینترفیس [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/) است که خاصیت [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) حالت مطابقت را انتخاب می‌کند.

این مثال ارائه‌ای که در بخش قبلی ایجاد شد را باز می‌کند و اسلاید دوم را برای انیمیشن Morph بر پایه واژه‌ها تنظیم می‌کند.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```


<!-- visual-explanation:slide-transition:start -->
[![واحدهای مطابقت Morph به صورت شکل کلی، کلمات جداگانه و حروف جداگانه نشان داده شده‌اند.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph می‌تواند شکل‌های کامل، کلمات یا حروف را در صورت امکان مطابقت دهد. این جعبه‌ها واحدهای مطابقت را شناسایی می‌کنند نه حرکت مشاهده‌شده. مثال در اسلاید دوم حالت ByWord را انتخاب می‌کند.*
<!-- visual-explanation:slide-transition:end -->

## **تنظیم اثرات انتقال**

برخی از انتقال‌ها گزینه‌های اضافی مانند جهت یا آیا اثر از صفحه سیاه آغاز می‌شود را افشا می‌کنند. گزینه‌های موجود به نوع انتقال انتخاب‌شده [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) بستگی دارد. ابتدا نوع را تنظیم کنید، سپس از اینترفیس مناسب از طریق [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) استفاده کنید.

مثال زیر یک انتقال Cut را به اسلاید اول `input.pptx` اعمال می‌کند. با استفاده از [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) از طریق [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) تنظیم می‌شود تا انتقال از صفحه سیاه آغاز شود.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **سؤالات متداول**

**آیا می‌توانم سرعت پخش یک انتقال اسلاید را کنترل کنم؟**

بله. وقتی به مدت دقیق اثر به میلی‌ثانیه نیاز دارید، از [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) استفاده کنید. وقتی یک دسته سرعت پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) (Slow, Medium یا Fast) کافی است و مدت زمان صریحی تنظیم نشده، از [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) استفاده کنید. این تنظیمات اثر انتقال را مستقل از تاخیر پیشرفت خودکار کنترل می‌کنند.

**آیا می‌توانم صدا را به یک انتقال متصل کنم و آن را به‌صورت حلقه‌ای پخش کنم؟**

بله. صوتی که داخل اسلاید تعبیه‌شده است به [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/) اختصاص دهید، [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) را به `StartSound` از enumeration [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) تنظیم کنید و [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/) را فعال کنید. صدا تا رویداد صوتی بعدی در نمایش اسلاید حلقه می‌زند.

**سریع‌ترین روش برای اعمال همان انتقال به تمام اسلایدها چیست؟**

در مجموعه [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) ارائه حلقه بزنید و برای هر اسلاید خاصیت [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) انتقال را به همان مقدار تنظیم کنید. هر تنظیم زمان یا اثر دیگری را نیز در همان حلقه تنظیم کنید تا رفتار در تمام اسلایدها یکسان بماند.

**چگونه می‌توانم بررسی کنم که چه انتقالی در یک اسلاید فعلاً تنظیم شده است؟**

خاصیت [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) را از [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) اسلاید بخوانید. این مقدار از enumeration [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) برمی‌گرداند؛ مقدار None به معنای عدم تنظیم هر گونه اثر انتقال است.