---
title: افزودن اشکال خط به ارائه‌ها در .NET
linktitle: خط
type: docs
weight: 50
url: /fa/net/line/
aliases:
  - /fa/net/Line/
keywords:
- خط
- ایجاد خط
- افزودن خط
- خط ساده
- پیکربندی خط
- سفارشی‌سازی خط
- سبک خط‌چین
- سرپیکان
- PowerPoint
- ارائه
- .NET
- C#
- Aspose.Slides
description: "خطوط افقی و پیکان‌ها را به اسلایدهای PowerPoint در C# با Aspose.Slides برای .NET اضافه کنید. عرض خط، الگوهای خط‌چین، رنگ‌ها و سرپیکان‌ها را سفارشی‌سازی کنید."
---
## **مرور کلی**

Aspose.Slides برای .NET به شما امکان می‌دهد خطوط را روی اسلایدهای PowerPoint رسم کنید و آن‌ها را در C# قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و چگونه ضخامت و سرهای پیکان ظاهر آن را تغییر می‌دهند.

## **ایجاد خط ساده**

از [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) همراه با [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) برای رسم خطی در اسلاید اول استفاده کنید. خط 50 نقطه از لبهٔ چپ و 150 نقطه از بالا شروع می‌شود. عرض 300 نقطه و ارتفاع صفر باعث می‌شود که به صورت افقی به سمت راست گسترش یابد.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **ایجاد خط شکل‌دار به صورت پیکان**

از [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) برای استایل‌دهی به خط و تنظیم نقاط انتهایی آن به طور مستقل استفاده کنید. در این مثال، یک بیضی کوتاه انتهای سمت چپ را علامت‌گذاری می‌کند و یک سر پیکان مثلثی بلند به سمت راست اشاره دارد. خط مروارید عرض 10 نقطه دارد، با یک نوار ضخیم بین دو نوار نازک و یک الگوی خط تیره‑نقطه‌ای تکراری.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **مقایسهٔ عرض سرهای پیکان**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) تنظیم می‌کند ضخامت خط به‌واحد نقطه. در هر انتها، سبک سر پیکان شکل را تعیین می‌کند، طول اندازهٔ آن را در طول خط تنظیم می‌کند و عرض اندازهٔ آن را در عرض خط تنظیم می‌کند. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) و [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) هر کدام یک اندازهٔ نسبی پیش‌تعریف‌شده از [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/) می‌گیرند: `Narrow`, `Medium`, یا `Wide`. یک سبک سر پیکان قابل مشاهده برای هر انتهایی که می‌خواهید قالب‌بندی کنید انتخاب کنید. با `None` تنظیم عرض هیچ اثر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط 6‑نقطه‌ای با سرهای پیکان مثلثی متوسط‑طول رسم می‌کند. فقط عرض سرهای پیکان تغییر می‌کند. خط آخر ترکیبی از سر پیکان باریک در ابتدا و سر پیکان پهن در انتها است.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

از بالا به پایین، PowerPoint دو سر پیکان باریک، دو سر پیکان متوسط، دو سر پیکان پهن، و یک سر پیکان باریک سمت چپ همراه با یک سر پیکان پهن سمت راست را نشان می‌دهد.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **پرسش‌های متداول**

**چگونه می‌توانم خط را طوری تنظیم کنم که هنگام جابجایی اشکال به آنها چسبیده بماند؟**  
از [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) استفاده کنید و [attach its endpoints to the shapes](/slides/fa/net/connector/). یک خط ساده در مکان خود ثابت می‌ماند وقتی اشکال جابه‌جا می‌شوند.

**چگونه می‌توانم قالب‌بندی خطی را که PowerPoint نمایش می‌دهد وقتی خط تنظیمات قالب را به ارث می‌برد بخوانم؟**  
[effective properties](/slides/fa/net/shape-effective-properties/) را بخوانید. [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) تنظیمات نهایی خط را به شما می‌دهد، و [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) تنظیمات پر کردن نهایی را ارائه می‌کند.

**آیا می‌توانم از جابجا یا تغییر اندازهٔ خط توسط کاربران جلوگیری کنم؟**  
بله. از [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) برای [lock movement, resizing, or both](/slides/fa/net/applying-protection-to-presentation/) استفاده کنید.