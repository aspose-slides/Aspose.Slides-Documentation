---
title: افزودن اشکال خط به ارائه‌ها در اندروید
linktitle: خط
type: docs
weight: 50
url: /fa/androidjava/line/
aliases:
  - /fa/androidjava/Line/
keywords:
- خط
- ایجاد خط
- افزودن خط
- خط ساده
- پیکربندی خط
- سفارشی‌سازی خط
- سبک خط تیره
- سر پیکان
- PowerPoint
- ارائه
- Android
- Java
- Aspose.Slides
description: "افزودن خطوط افقی و پیکان‌ها به اسلایدهای PowerPoint در اندروید با Aspose.Slides برای اندروید از طریق Java. سفارشی‌سازی عرض خط، الگوهای خط تیره، رنگ‌ها و سرهای پیکان."
---
## **نمای کلی**

Aspose.Slides for Android via Java به شما امکان می‌دهد خطوط را بر روی اسلایدهای PowerPoint بکشید و آنها را در Java قالب‌بندی کنید. مثال‌های زیر از یک خط افقی مشابه استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و چگونه خط و سرهای پیکان ظاهر آن را تغییر می‌دهند.

## **ایجاد خط ساده**

با [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) همراه با [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) یک خط را بر روی اولین اسلاید رسم کنید. خط ۵۰ پوینت از لبه چپ و ۱۵۰ پوینت از بالا شروع می‌شود. پهنای ۳۰۰ پوینت و ارتفاع صفر باعث می‌شود که به صورت افقی به سمت راست امتداد یابد.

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

## **ایجاد خط به شکل پیکانی**

از [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) برای سبک‌دهی به خط و تنظیم مستقل نقاط انتهایی آن استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را نشان می‌دهد و یک سر پیکان مثلثی بلند به سمت راست اشاره می‌کند. خط به رنگ خرمایی عرض ۱۰ پوینت دارد، با یک نوار ضخیم بین دو نوار نازک و الگوی تکراری dash‑dot.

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

## **مقایسه عرض سرهای پیکان**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) ضخامت خط را بر حسب پوینت تنظیم می‌کند. در هر انتها، سبک سر پیکان شکل را تعیین می‌کند، طول اندازه آن را در طول خط تنظیم می‌کند و عرض اندازه آن را در عرض خط تنظیم می‌کند. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) و [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) هر یک یک اندازه نسبی از پیش تعریف‌شده را از [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` یا `Wide` می‌گیرند. یک سبک سر پیکان قابل مشاهده را در هر انتهایی که می‌خواهید قالب‌بندی کنید، انتخاب کنید. با `None`، تنظیم عرض اثر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط ۶ پوینتی با سرهای پیکان مثلثی متوسط طول رسم می‌کند. فقط عرض سرهای پیکان تغییر می‌کند. خط آخر یک سر پیکان باریک در شروع را با یک سر پیکان عریض در انتها ترکیب می‌کند.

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

از بالا به پایین، PowerPoint دو سر پیکان باریک، دو سر پیکان متوسط، دو سر پیکان عریض، و یک سر پیکان باریک سمت چپ همراه با یک سر پیکان عریض سمت راست را نشان می‌دهد.

![چهار خط افقی با ضخامت برابر که دارای عرض‌های متفاوت سرهای پیکان ابتدایی و انتهایی هستند](arrowhead-widths.png)

## **سؤالات متداول**

**چگونه می‌توانم یک خط را هنگام حرکت اشکال به‌همچنان متصل نگه دارم؟**

از یک [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) استفاده کنید و [پیوست نقاط انتهایی آن به اشکال](/slides/fa/androidjava/connector/). یک خط ساده هنگام حرکت اشکال در مکان خود ثابت می‌ماند.

**چگونه می‌توانم قالب‌بندی خطی که PowerPoint نمایش می‌دهد را بخوانم وقتی خط تنظیمات تم را به ارث می‌برد؟**

ویژگی‌های [ویژگی‌های مؤثر](/slides/fa/androidjava/shape-effective-properties/) را بخوانید. [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) تنظیمات نهایی خط را به شما می‌دهد و [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) تنظیمات نهایی پر کردن را به شما می‌دهد.

**آیا می‌توانم مانع کاربران از جابجایی یا تغییر اندازه یک خط شوم؟**

بله. از [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) برای [قفل کردن جابجایی، تغییر اندازه یا هر دو](/slides/fa/androidjava/applying-protection-to-presentation/) استفاده کنید.