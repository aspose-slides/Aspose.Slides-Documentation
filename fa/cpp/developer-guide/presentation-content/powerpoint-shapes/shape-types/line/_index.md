---
title: "افزودن اشکال خط به ارائه‌ها در C++"
linktitle: "خط"
type: docs
weight: 50
url: /fa/cpp/line/
keywords:
- "خط"
- "ایجاد خط"
- "افزودن خط"
- "خط ساده"
- "پیکربندی خط"
- "سفارشی‌سازی خط"
- "سبک خط‌چین"
- "سرپیکان"
- "PowerPoint"
- "ارائه"
- "C++"
- "Aspose.Slides"
description: "افزودن خطوط افقی و پیکان‌ها به اسلایدهای PowerPoint در C++ با Aspose.Slides برای C++. سفارشی‌سازی عرض خط، الگوهای خط‌چین، رنگ‌ها و سرپیکان‌ها."
---
## **بررسی کلی**

Aspose.Slides برای C++ به شما امکان می‌دهد خطوط را بر روی اسلایدهای PowerPoint رسم کنید و آنها را در C++ قالب‌بندی کنید. مثال‌های زیر از همان خط افقی استفاده می‌کنند تا نشان دهند موقعیت و طول آن چگونه تنظیم می‌شود و خط و سرهای پیکانی ظاهر آن را چگونه تغییر می‌دهند.

## **ایجاد یک خط ساده**

از [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) با [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) برای رسم خطی در اولین اسلاید استفاده کنید. خط از 50 نقطه از لبه چپ و 150 نقطه از لبه بالا شروع می‌شود. عرض 300 نقطه و ارتفاع صفر باعث می‌شود به سمت راست به صورت افقی امتداد یابد.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **ایجاد خطی به شکل پیکان**

از [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) برای استایل‌دهی به خط و تنظیم مستقل نقاط انتهایی آن استفاده کنید. در این مثال، یک بیضی کوتاه انتهای چپ را علامت‌گذاری می‌کند و سر پیکان مثلثی بلند به سمت راست اشاره می‌کند. خط مالت رنگی با ضخامت 10 نقطه، دارای یک نوار ضخیم بین دو نوار نازک و الگوی خط‌چیدگی نقطه‌دار-خط‌چین است.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **مقایسه عرض سرهای پیکان**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) ضخامت خط را بر حسب نقطه تنظیم می‌کند. در هر انتها، سبک سر پیکان شکل را تعیین می‌کند، طول اندازهٔ آن را در طول خط تنظیم می‌کند و عرض اندازهٔ آن را در عرض خط تنظیم می‌کند. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) و [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) هر کدام یک اندازه نسبی از پیش تعریف شدهٔ [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/) را دریافت می‌کنند: `Narrow`، `Medium` یا `Wide`. برای هر انتهایی که می‌خواهید قالب‌بندی کنید، یک سبک سر پیکان قابل مشاهده را انتخاب کنید. با `None` تنظیم عرض هیچ اثری قابل مشاهده در آن انتها ندارند.

این مثال چهار خط 6‑نقطه‌ای با سر پیکان مثلثی متوسط طول رسم می‌کند. فقط عرض سرهای پیکان تغییر می‌کند. خط آخر ترکیبی از سر پیکان باریک در ابتدا و سر پیکان عریض در انتها است.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

از بالا به پایین، PowerPoint دو سر پیکان باریک، دو سر پیکان متوسط، دو سر پیکان عریض و یک سر پیکان باریک سمت چپ به همراه یک سر پیکان عریض سمت راست را نشان می‌دهد.

![چهار خط افقی با ضخامت برابر و عرض‌های متفاوت سرهای پیکان شروع و پایان](arrowhead-widths.png)

## **سوالات متداول**

**چگونه می‌توانم خط را طوری نگه دارم که هنگام جابه‌جایی اشکال به آن متصل بماند؟**

از یک [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) استفاده کنید و [نقطه‌های انتهایی آن را به اشکال وصل کنید](/slides/fa/cpp/connector/). یک خط ساده هنگام حرکت اشکال در جای خود می‌ماند.

**چگونه می‌توانم قالب‌بندی خطی را بخوانم که PowerPoint زمانی که خط تنظیمات تم را به ارث می‌برد نمایش می‌دهد؟**

[ویژگی‌های مؤثر](/slides/fa/cpp/shape-effective-properties/) را بخوانید. [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) تنظیمات نهایی خط را به شما می‌دهد و [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) تنظیمات پر کردن نهایی را ارائه می‌کند.

**آیا می‌توانم از جابه‌جایی یا تغییر اندازهٔ خط توسط کاربران جلوگیری کنم؟**

بله. از [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) برای [قفل کردن جابه‌جایی، تغییر اندازه یا هر دو](/slides/fa/cpp/applying-protection-to-presentation/) استفاده کنید.