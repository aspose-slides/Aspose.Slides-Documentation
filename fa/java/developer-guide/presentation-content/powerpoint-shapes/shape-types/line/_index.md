---
title: افزودن شکل‌های خط به ارائه‌ها در جاوا
linktitle: خط
type: docs
weight: 50
url: /fa/java/line/
aliases:
  - /fa/java/Line/
keywords:
- خط
- ایجاد خط
- افزودن خط
- خط ساده
- پیکربندی خط
- سفارشی‌سازی خط
- استایل خط تیره
- سرپیکان
- PowerPoint
- ارائه
- Java
- Aspose.Slides
description: "خطوط افقی و پیکان‌ها را به اسلایدهای PowerPoint در جاوا با Aspose.Slides for Java اضافه کنید. عرض خط، الگوهای خط تیره، رنگ‌ها و سرپیکان‌ها را سفارشی‌سازی کنید."
---
## **بررسی کلی**

Aspose.Slides for Java به شما امکان می‌دهد خطوط را بر روی اسلایدهای PowerPoint رسم کنید و آنها را در Java قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و چگونه خط کش و سرپیکان‌ها ظاهر آن را تغییر می‌دهند.

## **ایجاد خط ساده**

از [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) با [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) برای رسم خط در اسلاید اول استفاده کنید. خط ۵۰ پوینت از لبه چپ و ۱۵۰ پوینت از بالا شروع می‌شود. عرض ۳۰۰ پوینت و ارتفاع صفر باعث می‌شود به‌صورت افقی به سمت راست گسترش یابد.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **ایجاد خط به شکل پیکان**

از [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) برای استایل‌دهی به خط و تنظیم انتهای آن به طور مستقل استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را نشان می‌دهد و سرپیکان مثلثی بلند به سمت راست اشاره می‌کند. خط مارون ۱۰ پوینت عرض دارد، با یک نوار ضخیم بین دو نوار نازک و یک الگوی نقطه‌خط تکراری.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **مقایسه عرض سرپیکان‌ها**

متد [setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) ضخامت خط را بر حسب پوینت تنظیم می‌کند. در هر انتها، سبک سرپیکان شکل را تعیین می‌کند، طول اندازه آن را در طول خط تنظیم می‌کند و عرض اندازه آن را در عرض خط تنظیم می‌کند. متدهای [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) و [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) هر کدام یک اندازه نسبی پیش‌تعریف‌شده را از [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) دریافت می‌کنند: `Narrow`، `Medium` یا `Wide`. یک سبک سرپیکان قابل مشاهده برای هر انتهایی که می‌خواهید قالب‌بندی کنید انتخاب کنید. با مقدار `None`، تنظیم عرض اثر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط ۶ پوینتی با سرپیکان‌های مثلثی متوسط طول رسم می‌کند. تنها عرض سرپیکان‌ها تغییر می‌کند. خط آخر ترکیبی از سرپیکان باریک در ابتدا و سرپیکان گسترده در انتها است.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

از بالا به پایین، PowerPoint دو سرپیکان باریک، دو سرپیکان متوسط، دو سرپیکان گسترده و یک سرپیکان باریک سمت چپ همراه با یک سرپیکان گسترده سمت راست را نمایش می‌دهد.

![چهار خط افقی با ضخامت برابر و عرض‌های مختلف سرپیکان‌های شروع و پایان](arrowhead-widths.png)

## **پرسش‌های متداول**

**چگونه می‌توانم خط را هنگام حرکت اشکال به آنها متصل نگه دارم؟**

از یک [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) استفاده کنید و [نقطه‌های انتهایی آن را به اشکال متصل کنید](/slides/fa/java/connector/). یک خط ساده هنگام حرکت اشکال در جای خود باقی می‌ماند.

**چگونه می‌توانم قالب‌بندی خطی را که PowerPoint هنگام وراثت تنظیمات تم نمایش می‌دهد بخوانم؟**

ویژگی‌های [effective properties](/slides/fa/java/shape-effective-properties/) را بخوانید. [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) تنظیمات خط حل‌شده را به شما می‌دهد و [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) تنظیمات پر شدن حل‌شده را ارائه می‌دهد.

**آیا می‌توانم کاربران را از جابجا یا تغییر اندازه خط منع کنم؟**

بله. از [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) برای [قفل کردن حرکت، تغییر اندازه یا هر دو](/slides/fa/java/applying-protection-to-presentation/) استفاده کنید.