---
title: افزودن شکل‌های خط به ارائه‌ها در PHP
linktitle: خط
type: docs
weight: 50
url: /fa/php-java/line/
aliases:
  - /fa/php-java/Line/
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
- PHP
- Aspose.Slides
description: "خطوط افقی و پیکان‌ها را به اسلایدهای PowerPoint در PHP با Aspose.Slides برای PHP از طریق Java اضافه کنید. عرض خط، الگوهای خط‌خاطره‌دار، رنگ‌ها و سرپیکان‌ها را سفارشی‌سازی کنید."
---
## **بررسی کلی**

Aspose.Slides برای PHP از طریق Java به شما امکان می‌دهد خطوط را بر روی اسلایدهای PowerPoint ترسیم کرده و آنها را در PHP قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و چگونه خطوط حاشیه و سرهای پیکان ظاهر آن را تغییر می‌دهند.

## **ایجاد یک خط ساده**

از [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) با [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) برای رسم یک خط در اولین اسلاید استفاده کنید. خط ۵۰ نقطه از لبهٔ چپ و ۱۵۰ نقطه از بالا شروع می‌شود. عرض ۳۰۰ نقطه و ارتفاع صفر باعث می‌شود که به صورت افقی به سمت راست گسترش یابد.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **ایجاد یک خط به شکل پیکان**

از [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) برای استایل‌دهی به خط و تنظیم انتهای آن به طور مستقل استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را نشان می‌دهد و سر پیکان طولانی مثلثی به سمت راست اشاره می‌کند. خط حاشیه‌ای به رنگ خرمایی ۱۰ نقطه عرض دارد، با یک نوار ضخیم بین دو نوار نازک و الگوی تکراری خط‌نقطه‌ای.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **مقایسهٔ عرض سرهای پیکان**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) عرض ضخامت خط را بر حسب نقطه تنظیم می‌کند. در هر انتها، سبک سر پیکان شکل را تعیین می‌کند، طول اندازهٔ آن را طول خط تنظیم می‌کند و عرض اندازهٔ آن را عرض خط تنظیم می‌کند. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) و [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) هر کدام یک اندازهٔ نسبی پیش‌تعریف‌شده را از [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` یا `Wide` می‌گیرند. یک سبک قابل مشاهدهٔ سر پیکان را در هر انتهایی که می‌خواهید قالب‌بندی کنید انتخاب کنید. با مقدار `None`، تنظیم عرض هیچ تأثیر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط ۶ نقطه‌ای با سر پیکان‌های متوسط‑طول مثلثی رسم می‌کند. فقط عرض سرهای پیکان تغییر می‌کند. خط آخر یک سر پیکان باریک در ابتدای خط را با یک سر پیکان پهن در انتهای آن ترکیب می‌کند.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

از بالا به پایین، PowerPoint دو سر پیکان باریک، دو سر پیکان متوسط، دو سر پیکان پهن، و یک سر پیکان باریک سمت چپ را همراه با یک سر پیکان پهن سمت راست نشان می‌دهد.

![چهار خط افقی با ضخامت برابر و عرض‌های متفاوت سرهای پیکان در ابتدا و انتها](arrowhead-widths.png)

## **سوالات متداول**

**چگونه می‌توانم یک خط را هنگام حرکت اشکال به آنها متصل نگه دارم؟**

از یک [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) و [اتصال انتهای آن به اشکال](/slides/fa/php-java/connector/) استفاده کنید. یک خط ساده هنگام جابه‌جایی اشکال در مکان خود باقی می‌ماند.

**چگونه می‌توانم قالب‌بندی خطی را که PowerPoint نمایش می‌دهد هنگامی که خط تنظیمات تم را به ارث می‌برد، بخوانم؟**

[ویژگی‌های مؤثر](/slides/fa/php-java/shape-effective-properties/) را بخوانید. برای خواندن تنظیمات حل‌شدهٔ حاشیه، بر روی فرمت خط متد [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) را فراخوانی کنید، سپس فرمت پر کردن آن را برای تنظیمات حل‌شدهٔ پر کردن بخوانید.

**آیا می‌توانم از جابجایی یا تغییر اندازهٔ خط توسط کاربران جلوگیری کنم؟**

بله. از [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) برای [قفل کردن جابجایی، تغییر اندازه یا هر دو](/slides/fa/php-java/applying-protection-to-presentation/) استفاده کنید.