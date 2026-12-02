---
title: افزودن اشکال خط به ارائه‌ها در Python از طریق Java
linktitle: خط
type: docs
weight: 50
url: /fa/python-java/line/
keywords:
- خط
- ایجاد خط
- افزودن خط
- خط ساده
- پیکربندی خط
- سفارشی‌سازی خط
- سبک خط چین
- سر پیکانی
- PowerPoint
- ارائه
- Python
- Aspose.Slides
description: "افزودن خطوط افقی و پیکان‌ها به اسلایدهای PowerPoint در Python با Aspose.Slides برای Python از طریق Java. سفارشی‌سازی عرض خط، الگوهای خط چین، رنگ‌ها و سرهای پیکانی."
---
## **نمای کلی**

Aspose.Slides for Python via Java به شما امکان می‌دهد خطوط را بر روی اسلایدهای PowerPoint رسم کنید و آنها را در Python قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و چگونه خط و سرهای پیکانی ظاهر آن را تغییر می‌دهند.

## **ایجاد یک خط ساده**

از [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) با [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) برای رسم خطی در اسلاید اول استفاده کنید. خط از ۵۰ پوینت از لبه چپ و ۱۵۰ پوینت از بالا شروع می‌شود. عرض ۳۰۰ پوینت و ارتفاع صفر باعث می‌شود به صورت افقی به سمت راست گسترش یابد.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **ایجاد یک خط با سر پیکانی**

از [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) برای قالب‌بندی خط و تنظیم نقاط انتهایی به‌صورت مستقل استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را نشان می‌دهد و یک سر پیکانی مثلثی بلند به سمت راست اشاره می‌کند. خط به رنگ خرسی ۱۰ پوینت عرض دارد، با یک نوار ضخیم بین دو نوار نازک و یک الگوی خط تیره‑نقطه‌ای تکراری.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **مقایسه عرض سرهای پیکانی**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) ضخامت خط را بر حسب پوینت تنظیم می‌کند. در هر انتها، سبک سر پیکانی شکل را تعیین می‌کند، طول اندازهٔ آن را در طول خط تنظیم می‌نماید و عرض اندازهٔ آن را در عرض خط تنظیم می‌کند. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) و [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) هر کدام یک اندازه نسبی پیش‌تعریف‌شده را از [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` یا `Wide` می‌گیرند. یک سبک سر پیکانی قابل مشاهده را در هر انتهایی که می‌خواهید قالب‌بندی کنید، انتخاب کنید. با مقدار `None`، تنظیم عرض هیچ اثر قابل مشاهده‌ای در آن انتها ندارد.

این مثال چهار خط ۶ پوینتی با سرهای پیکانی مثلثی متوسط‑طول رسم می‌کند. فقط عرض سرهای پیکانی تغییر می‌کند. خط آخر ترکیبی از سر پیکانی شروعی باریک و سر پیکانی انتهایی عریض است.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

از بالا به پایین، PowerPoint دو سر پیکانی باریک، دو سر پیکانی متوسط، دو سر پیکانی عریض، و یک سر پیکانی باریک سمت چپ همراه با یک سر پیکانی عریض سمت راست را نشان می‌دهد.

![چهار خط افقی با ضخامت مساوی و عرض‌های مختلف سرهای پیکانی شروع و پایان](arrowhead-widths.png)

## **سؤالات متداول**

**چگونه می‌توانم یک خط را هنگام حرکت اشکال متصل نگه دارم؟**

از [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) و [متصل کردن نقاط انتهایی آن به اشکال](/slides/fa/python-java/connector/) استفاده کنید. یک خط ساده در جای خود می‌ماند وقتی اشکال حرکت می‌کنند.

**چگونه می‌توانم قالب‌بندی خطی که PowerPoint نمایش می‌دهد را بخوانم هنگامی که خط تنظیمات قالب را به ارث می‌برد؟**

[ویژگی‌های مؤثر](/slides/fa/python-java/shape-effective-properties/) را بخوانید. [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) تنظیمات حل‌شدهٔ خط، از جمله تنظیمات پر شدن مؤثر را برمی‌گرداند.

**آیا می‌توانم مانع از جابجا یا تغییر اندازهٔ خط توسط کاربران شوم؟**

بله. از [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) برای [قفل کردن حرکت، تغییر اندازه یا هر دو](/slides/fa/python-java/applying-protection-to-presentation/) استفاده کنید.