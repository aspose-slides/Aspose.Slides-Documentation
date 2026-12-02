---
title: افزودن اشکال خطی به ارائه‌ها در Python
linktitle: خط
type: docs
weight: 50
url: /fa/python-net/line/
keywords:
- خط
- ایجاد خط
- افزودن خط
- خط ساده
- پیکربندی خط
- سفارشی‌سازی خط
- سبک خط تیره
- سر فلش
- PowerPoint
- ارائه
- Python
- Aspose.Slides
description: "خطوط افقی و فلش‌ها را به اسلایدهای PowerPoint در Python با Aspose.Slides برای Python از طریق .NET اضافه کنید. عرض خط، الگوهای خط تیره، رنگ‌ها و سرهای فلش را سفارشی‌سازی کنید."
---
## **نگاه کلی**

Aspose.Slides for Python via .NET به شما امکان می‌دهد خطوط را روی اسلایدهای PowerPoint ترسیم کنید و در Python قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و چگونه خطوط و سرهای فلش ظاهر آن را تغییر می‌دهند.

## **ایجاد یک خط ساده**

از [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) با [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) برای رسم خطی در اولین اسلاید استفاده کنید. خط از ۵۰ پوینت از لبه چپ و ۱۵۰ پوینت از بالای اسلاید شروع می‌شود. عرض ۳۰۰ پوینت و ارتفاع صفر باعث می‌شود به صورت افقی به سمت راست گسترش یابد.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **ایجاد خطی با شکل فلش**

از [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) برای سبک‌دهی به خط و تنظیم نقاط انتهایی آن به طور مستقل استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را نشان می‌دهد و یک سرفلش مثلثی طولانی به سمت راست اشاره می‌کند. خط ماریون ۱۰ پوینت عرض دارد، با یک نوار ضخیم بین دو نوار نازک و یک الگوی خط‑نقطه تکراری.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **مقایسه عرض سرهای فلش**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) ضخامت خط را بر حسب پوینت تنظیم می‌کند. در هر انتها، سبک سرفلش شکل را تعیین می‌کند، طول اندازه آن را در طول خط تنظیم می‌کند و عرض اندازهٔ آن را در عرض خط تنظیم می‌کند. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) و [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) هر کدام یک اندازه نسبی از پیش تعریف‌شده را از [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`، `MEDIUM` یا `WIDE` می‌گیرند. یک سبک سرفلش قابل مشاهده را برای هر انتهایی که می‌خواهید قالب‌بندی کنید، انتخاب کنید. با `NONE`، تنظیم عرض هیچ تأثیر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط ۶ پوینتی با سرفلش مثلثی متوسط‑طول رسم می‌کند. فقط عرض سرفلش‌ها تغییر می‌کند. خط آخر یک سرفلش شروع باریک را با یک سرفلش پایان عریض ترکیب می‌کند.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

از بالا به پایین، PowerPoint دو سرفلش باریک، دو سرفلش متوسط، دو سرفلش عریض و یک سرفلش چپ باریک همراه با یک سرفلش راست عریض را نشان می‌دهد.

![چهار خط افقی با ضخامت برابر و عرض‌های متفاوت سرفلش‌های شروع و پایان](arrowhead-widths.png)

## **سؤالات متداول**

**چگونه می‌توانم خط را هنگام جابه‌جایی اشکال به آن‌ها متصل نگه دارم؟**

از یک [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) و [پیوستن نقاط انتهایی به اشکال](/slides/fa/python-net/connector/) استفاده کنید. یک خط ساده در هنگام جابه‌جایی اشکال در جای خود باقی می‌ماند.

**چگونه می‌توانم قالب‌بندی خط را بخوانم وقتی PowerPoint تنظیمات تم را به خط ارث می‌بخشد؟**

[ویژگی‌های مؤثر](/slides/fa/python-net/shape-effective-properties/) را بخوانید. [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) تنظیمات خط حل‌شده را به شما می‌دهد، و [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) تنظیمات پر کردن حل‌شده را به شما می‌دهد.

**آیا می‌توانم از جابجا یا تغییر اندازهٔ خط توسط کاربران جلوگیری کنم؟**

بله. از [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) برای [قفل‌کردن حرکت، تغییر اندازه یا هر دو](/slides/fa/python-net/applying-protection-to-presentation/) استفاده کنید.