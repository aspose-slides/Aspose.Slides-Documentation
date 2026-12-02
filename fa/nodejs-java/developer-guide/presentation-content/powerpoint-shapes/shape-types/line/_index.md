---
title: افزودن اشکال خط به ارائه‌ها در JavaScript
linktitle: خط
type: docs
weight: 50
url: /fa/nodejs-java/line/
keywords:
- خط
- ایجاد خط
- افزودن خط
- خط ساده
- پیکربندی خط
- سفارشی‌سازی خط
- سبک خط تیره
- سرپیکان
- PowerPoint
- ارائه
- Node.js
- JavaScript
- Aspose.Slides
description: "افزودن خطوط افقی و پیکان‌ها به اسلایدهای PowerPoint در JavaScript با Aspose.Slides برای Node.js از طریق Java. سفارشی‌سازی عرض خط، الگوهای خط تیره، رنگ‌ها و سرپیکان‌ها."
---
## **بررسی کلی**

Aspose.Slides for Node.js via Java به شما امکان می‌دهد خطوط را روی اسلایدهای PowerPoint رسم کنید و آن‌ها را در JavaScript قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول خط چگونه تنظیم می‌شود و خط و سرهای پیکان آن چگونه ظاهرش را تغییر می‌دهند.

## **ایجاد خط ساده**

از [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) با [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) برای رسم خطی در اولین اسلاید استفاده کنید. خط از ۵۰ پوینت از لبه چپ و ۱۵۰ پوینت از بالا شروع می‌شود. عرض ۳۰۰ پوینت و ارتفاع صفر باعث می‌شود به صورت افقی به سمت راست گسترش یابد.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **ایجاد خطی با شکل پیکان**

از [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) برای استایل‌دهی به خط و تنظیم نقاط انتهایی آن به صورت جداگانه استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را نشان می‌دهد و یک سرپیکان مثلثی طولانی به سمت راست اشاره می‌کند. خط به رنگ سرمه‌ای عرض ۱۰ پوینت دارد، با یک نوار ضخیم بین دو نوار نازک و الگوی خط‑نقطه‌ای تکراری.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **مقایسه عرض سرپیکان‌ها**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) ضخامت خط را بر حسب پوینت تنظیم می‌کند. در هر انتها، سبک سرپیکان شکل را تعیین می‌کند، طول اندازه آن را در طول خط مشخص می‌کند و عرض اندازه آن را در عرض خط تنظیم می‌کند. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) و [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) هر کدام یک اندازه نسبی پیش‌تعریف شده از [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` یا `Wide` می‌گیرند. یک سبک سرپیکان قابل مشاهده برای هر انتهایی که می‌خواهید قالب‌بندی کنید، انتخاب کنید. با مقدار `None`، تنظیم عرض هیچ تأثیر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط با ضخامت ۶ پوینت و سرپیکان‌های مثلثی با طول متوسط را رسم می‌کند. فقط عرض سرپیکان‌ها تغییر می‌کند. خط آخر ترکیبی از سرپیکان باریک در ابتداء و سرپیکان وسیع در انتها است.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

از بالا به پایین، PowerPoint دو سرپیکان باریک، دو سرپیکان متوسط، دو سرپیکان وسیع و یک سرپیکان باریک سمت چپ همراه با یک سرپیکان وسیع سمت راست را نشان می‌دهد.

![چهار خط افقی با ضخامت برابر و عرض‌های مختلف سرپیکان شروع و پایان](arrowhead-widths.png)

## **سوالات متداول**

**چگونه می‌توانم خط را طوری نگه دارم که هنگام جابجایی اشکال به آن‌ها متصل بماند؟**

از یک [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) و [اتصال نقاط انتهایی آن به اشکال](/slides/fa/nodejs-java/connector/) استفاده کنید. یک خط ساده هنگام جابجایی اشکال در محل خود می‌ماند.

**چگونه می‌توانم قالب‌بندی خطی را که PowerPoint نمایش می‌دهد وقتی خط تنظیمات تم را به ارث می‌برد بخوانم؟**

[خصوصیات مؤثر](/slides/fa/nodejs-java/shape-effective-properties/) را بخوانید. [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) به شما تنظیمات نهایی خط را می‌دهد، و `LineFillFormatEffectiveData` تنظیمات پر شدن نهایی را می‌دهد.

**آیا می‌توانم از جابجایی یا تغییر اندازه خط توسط کاربران جلوگیری کنم؟**

بله. از [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) برای [قفل‌کردن حرکت، تغییر اندازه یا هر دو](/slides/fa/nodejs-java/applying-protection-to-presentation/) استفاده کنید.