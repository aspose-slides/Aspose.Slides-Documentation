---
title: مدیریت انتقال‌های اسلاید در ارائه‌ها با استفاده از C++
linktitle: انتقال اسلاید
type: docs
weight: 80
url: /fa/cpp/slide-transition/
keywords:
- انتقال اسلاید
- افزودن انتقال اسلاید
- اعمال انتقال اسلاید
- انتقال اسلاید پیشرفته
- انتقال مورف
- نوع انتقال
- اثر انتقال
- PowerPoint
- OpenDocument
- ارائه
- C++
- Aspose.Slides
description: "انتقال‌های اسلاید را اعمال کنید، پیشبرد خودکار اسلایدها را پیکربندی کنید و اثرات Morph و سایر اثرات انتقال را با Aspose.Slides برای C++ سفارشی کنید."
---
## **بررسی کلی**

انتقال‌های اسلاید کنترل می‌کنند که اسلایدها در حین نمایش اسلایدها چگونه ظاهر شوند. با Aspose.Slides برای C++، می‌توانید برای هر اسلاید یک اثر انتقال انتخاب کنید، پیشبرد را با کلیک ماوس یا زمان‌سنج تنظیم کنید و گزینه‌های خاص یک اثر را تنظیم نمایید. این مقاله از مثال‌های C++ برای اعمال انتقال‌ها، تنظیم دقیق مدت زمان انتقال، مدیریت زمان‌بندی اسلاید و ایجاد یک انتقال Morph بین دو اسلاید استفاده می‌کند. مثال‌ها همچنین نشان می‌دهند که چگونه تنظیمات را در یک فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک انتقال، یک ارائه را با کلاس [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) بارگذاری کنید و تنظیمات انتقال یک اسلاید را از طریق [get_SlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_slideshowtransition/) دسترسی پیدا کنید. با استفاده از [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) مقدار با یکی از مقادیر enum [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) را تنظیم کنید، سپس ارائه را ذخیره کنید.

مثال زیر یک انتقال Circle را به اسلاید اول و یک انتقال Comb را به اسلاید دوم اعمال می‌کند. از فایلی با نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

if (presentation->get_Slides()->get_Count() >= 2)
{
    presentation->get_Slide(0)->get_SlideShowTransition()->set_Type(TransitionType::Circle);
    presentation->get_Slide(1)->get_SlideShowTransition()->set_Type(TransitionType::Comb);

    presentation->Save(u"slide-transitions.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"The input presentation must contain at least two slides.");
}

presentation->Dispose();
```

## **انتقال Wheel**

متد [set_Spokes](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iwheeltransition/set_spokes/) از [IWheelTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iwheeltransition/) تعداد بخش‌های شعاعی که اسلاید مقصد را ظاهر می‌کند، کنترل می‌کند. قبل از دسترسی به [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/) به عنوان [IWheelTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iwheeltransition/)، متد [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) را با مقدار Wheel از [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) فراخوانی کنید.

این مثال دو جفت اسلاید یکسان ایجاد می‌کند: یک اسلاید سیاه که بعد از آن اسلایدی با یک مستطیل طلایی می‌آید. اسلایدهای مقصد از تعداد قطب‌های 1 و 8 استفاده می‌کنند، با سرعت یکسانی که از طریق [set_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_speed/) تنظیم شده و مدت زمان صریح 8 000 میلی‌ثانیه که از طریق [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) تنظیم شده است تا تفاوت به راحتی قابل مشاهده باشد.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideSize.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IBackground.h>
#include <DOM/BackgroundType.h>
#include <DOM/IFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/IColorFormat.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideShowTransition/IWheelTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <DOM/SlideShowTransition/TransitionSpeed.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <drawing/size_f.h>
#include <system/object_ext.h>
#include <cstdint>

using namespace System;
using namespace System::Drawing;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>();
auto slideWidth = presentation->get_SlideSize()->get_Size().get_Width();
auto slideHeight = presentation->get_SlideSize()->get_Size().get_Height();

auto blackSlide = presentation->get_Slide(0);
blackSlide->get_Shapes()->Clear();
blackSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
blackSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
blackSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Black());

auto destinationSlide = presentation->get_Slides()->AddClone(blackSlide);
auto rectangle = destinationSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 0, 0, slideWidth, slideHeight);
rectangle->get_FillFormat()->set_FillType(FillType::Solid);
rectangle->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Gold());
rectangle->get_TextFrame()->set_Text(u"Wheel transition");

presentation->get_Slides()->AddClone(blackSlide);
presentation->get_Slides()->AddClone(destinationSlide);

const uint32_t spokeCounts[] = { 1, 8 };
for (auto i = 0; i < 2; i++)
{
    auto transition = presentation->get_Slide(i * 2 + 1)->get_SlideShowTransition();
    transition->set_Type(TransitionType::Wheel);
    auto wheelTransition = ExplicitCast<IWheelTransition>(transition->get_Value());
    wheelTransition->set_Spokes(spokeCounts[i]);
    transition->set_Speed(TransitionSpeed::Slow);
    transition->set_Duration(8000);
}

presentation->Save(u"wheel-transitions.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

پیشنمایش خروجی را در PowerPoint باز کنید و نمایش اسلاید را اجرا کنید. از اسلاید 1 به اسلاید 2 پیش بروید، سپس از اسلاید 3 به اسلاید 4. در پخش PowerPoint، تعداد قطب‌های تأییدشده 1 اسلاید را با یک حرکت ساعت‌گرد نشان می‌دهد؛ تعداد قطب‌های 8 آن را همزمان از طریق هشت بخش شعاعی نشان می‌دهد. محتوا و زمان‌بندی اسلایدهای مقصد یکسان هستند، بنابراین تفاوت فقط در تعداد بخش‌های نمایش است.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از دسترسی به مقداری که توسط [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/) به عنوان [IFlyThroughTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iflythroughtransition/) برگردانده می‌شود، [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) را با `TransitionType::Flythrough` فراخوانی کنید. نوع انتخابی مشخص می‌کند کدام تنظیمات در دسترس هستند. با استفاده از [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iflythroughtransition/set_direction/) مقدار `In` یا `Out` از [TransitionInOutDirectionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitioninoutdirectiontype/) را برای انتخاب جهت حرکت تنظیم کنید. با [set_HasBounce](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iflythroughtransition/set_hasbounce/) مقدار `true` را برای افزودن bounce به حرکت تنظیم کنید.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس جفت را کپی می‌گیرد. هر دو انتقال جهت به سمت داخل دارند و مدت زمان دو ثانیه است. فقط اسلاید دوم bounce دارد.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideShowTransition/IFlyThroughTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionInOutDirectionType.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/object_ext.h>
#include <initializer_list>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>();

auto source = presentation->get_Slide(0);
auto destination = presentation->get_Slides()->AddEmptySlide(source->get_LayoutSlide());
source->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 50, 100, 240, 150);
destination->get_Shapes()->AddAutoShape(ShapeType::Ellipse, 380, 200, 200, 200);

presentation->get_Slides()->AddClone(source);
auto destinationWithBounce = presentation->get_Slides()->AddClone(destination);

for (const auto& slide : { destination, destinationWithBounce })
{
    auto transition = slide->get_SlideShowTransition();
    transition->set_Type(TransitionType::Flythrough);
    transition->set_Duration(2000);

    auto flythrough = ExplicitCast<IFlyThroughTransition>(transition->get_Value());
    flythrough->set_Direction(TransitionInOutDirectionType::In);
    flythrough->set_HasBounce(slide == destinationWithBounce);
}

presentation->Save(u"flythrough.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

فایل `flythrough.pptx` را در PowerPoint باز کنید و **F5** را فشار دهید تا نمایش اسلاید شروع شود. از اسلاید 1 به اسلاید 2 پیش بروید تا حرکت بدون bounce را ببینید، سپس از اسلاید 3 به اسلاید 4 بروید تا با bounce مشاهده کنید. تصاویر ثابت فقط شکل‌های ایستاده را نشان می‌دهند.

![نمایش همزمان PowerPoint از انتقال Flythrough به سمت داخل بدون bounce در سمت چپ و با bounce در سمت راست.](flythrough-bounce.gif)

## **محو شدن از طریق سیاه با انتقال Reveal**

نوع انتقال اسلاید مقصد را به Reveal تنظیم کنید، سپس روی رابط [IRevealTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/irevealtransition/) متد [set_ThroughBlack](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/irevealtransition/set_throughblack/) را فراخوانی کنید. مثال یک اسلاید منبع به رنگ فیروزه‌ای و یک اسلاید مقصد به رنگ مرجانی ایجاد می‌کند، سپس هر دو را کپی می‌کند تا بتوانید همان انتقال دو ثانیه‌ای را با ThroughBlack غیرفعال و فعال مقایسه کنید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IBackground.h>
#include <DOM/BackgroundType.h>
#include <DOM/IFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/IColorFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <DOM/ITextFrame.h>
#include <DOM/IParagraph.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionFormat.h>
#include <DOM/SlideShowTransition/IRevealTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionLeftRightDirectionType.h>
#include <DOM/SlideShowTransition/TransitionSpeed.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/object_ext.h>

using namespace System;
using namespace System::Drawing;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto styleSlide = [](SharedPtr<ISlide> slide, Color background, const String& label)
{
    slide->get_Background()->set_Type(BackgroundType::OwnBackground);
    auto fill = slide->get_Background()->get_FillFormat();
    fill->set_FillType(FillType::Solid);
    fill->get_SolidFillColor()->set_Color(background);

    auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 160, 180, 400, 130);
    auto textFrame = shape->get_TextFrame();
    textFrame->set_Text(label);
    textFrame->get_Paragraph(0)->get_Portion(0)->get_PortionFormat()->set_FontHeight(44);
};

auto presentation = MakeObject<Presentation>();

auto source = presentation->get_Slide(0);
auto destination = presentation->get_Slides()->AddClone(source);
styleSlide(source, Color::get_Teal(), u"Source");
styleSlide(destination, Color::get_Coral(), u"Destination");
presentation->get_Slides()->AddClone(source);
presentation->get_Slides()->AddClone(destination);

for (auto index : {1, 3})
{
    auto transition = presentation->get_Slide(index)->get_SlideShowTransition();
    transition->set_Type(TransitionType::Reveal);
    transition->set_Speed(TransitionSpeed::Slow);
    transition->set_Duration(2000);

    auto reveal = ExplicitCast<IRevealTransition>(transition->get_Value());
    reveal->set_Direction(TransitionLeftRightDirectionType::Left);
    reveal->set_ThroughBlack(index == 3);
}

presentation->Save(u"reveal-transitions.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

در یک نمایش اسلاید PowerPoint، از اسلاید 1 به اسلاید 2 پیش بروید. فیروزه‌ای مستقیم به مارجان تبدیل می‌شود. سپس از اسلاید 3 به اسلاید 4 پیش بروید. صفحه به‌طور مختصر تاریک می‌شود تا تقریباً سیاه شود و سپس اسلاید مارجان ظاهر می‌شود. هر دو اسلاید رنگ پس‌زمینه اصلی خود را حفظ می‌کنند.

در ردیف‌های زیر فریم‌هایی با فاصله نیم ثانیه‌ای از PowerPoint نشان داده شده است. برای مشاهده تأثیر تنظیم، فریم میانی هر ردیف را با هم مقایسه کنید.

![پخش PowerPoint با ThroughBlack غیرفعال (بالا) و فعال (پایین). فقط ردیف پایین از طریق تقریباً سیاه عبور می‌کند.](reveal-through-black.png)

## **افزودن انتقال اسلاید پیشرفته**

می‌توانید مدت زمان حضور اسلاید روی صفحه و اینکه آیا کلیک ماوس پیشبرد نمایش اسلاید را انجام می‌دهد یا نه را پیکربندی کنید. متدهای زیر این رفتار را کنترل می‌کنند:

- [set_AdvanceOnClick](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceonclick/) اجازه می‌دهد بیننده با کلیک ماوس پیش برود.
- [set_AdvanceAfter](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceafter/) پیشبرد خودکار را فعال می‌کند.
- [set_AdvanceAfterTime](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceaftertime/) تاخیر قبل از پیشبرد خودکار را بر حسب میلی‌ثانیه مشخص می‌کند.

هر دو پیشبرد کلیک و زمان‌دار را فعال کنید تا بیننده یا با کلیک یا پس از زمان‌سنج بتواند ادامه دهد. برای استفاده فقط از زمان‌سنج، [set_AdvanceOnClick](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceonclick/) را با `false` صدا بزنید. تاخیر زمان پیشبرد را کنترل می‌کند؛ مدت زمان اثر بصری را تنظیم نمی‌کند.

این مثال اثرهای مختلفی را به سه اسلاید اول اختصاص می‌دهد و پیشبرد خودکار را پس از 3، 5 و 7 ثانیه به ترتیب فعال می‌کند. کلیک‌های ماوس نیز می‌توانند این اسلایدها را پیش ببرند. از فایلی با نام `input.pptx` که حداقل سه اسلاید دارد استفاده کنید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

if (presentation->get_Slides()->get_Count() >= 3)
{
    auto firstTransition = presentation->get_Slide(0)->get_SlideShowTransition();
    firstTransition->set_Type(TransitionType::Circle);
    firstTransition->set_AdvanceOnClick(true);
    firstTransition->set_AdvanceAfter(true);
    firstTransition->set_AdvanceAfterTime(3000);

    auto secondTransition = presentation->get_Slide(1)->get_SlideShowTransition();
    secondTransition->set_Type(TransitionType::Comb);
    secondTransition->set_AdvanceOnClick(true);
    secondTransition->set_AdvanceAfter(true);
    secondTransition->set_AdvanceAfterTime(5000);

    auto thirdTransition = presentation->get_Slide(2)->get_SlideShowTransition();
    thirdTransition->set_Type(TransitionType::Zoom);
    thirdTransition->set_AdvanceOnClick(true);
    thirdTransition->set_AdvanceAfter(true);
    thirdTransition->set_AdvanceAfterTime(7000);

    presentation->Save(u"advanced-transitions.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"The input presentation must contain at least three slides.");
}

presentation->Dispose();
```

برای بررسی اینکه پیشبرد زمان‌دار فعال است یا نه، [get_AdvanceAfter](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_advanceafter/) را فراخوانی کنید. تنها داشتن مقدار تاخیر نشانگر فعال بودن تایمر نیست.

مثال بعدی فایلی که در بالا ذخیره شد را باز می‌کند، هر تایمر فعال را گزارش می‌دهد و پیشبرد خودکار را برای اسلایدهایی که تاخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک ماوس را فعال می‌کند و تنظیمات به‌روز شده را ذخیره می‌نماید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>(u"advanced-transitions.pptx");

for (auto&& slide : presentation->get_Slides())
{
    auto transition = slide->get_SlideShowTransition();

    if (transition->get_AdvanceAfter())
    {
        Console::WriteLine(u"Slide {0}: advance after {1} ms.", slide->get_SlideNumber(), transition->get_AdvanceAfterTime());

        if (transition->get_AdvanceAfterTime() > 2000)
        {
            transition->set_AdvanceAfter(false);
            transition->set_AdvanceOnClick(true);
        }
    }
}

presentation->Save(u"adjusted-transitions.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

## **کنترل دقیق زمان‌بندی انتقال**

از [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) برای مشخص کردن طول دقیق یک اثر انتقال به میلی‌ثانیه استفاده کنید. متد [get_SlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_slideshowtransition/) اسلاید این تنظیمات را از طریق [ISlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/) در دسترس می‌گذارد:

| متد | هدف |
| --- | --- |
| [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) | مدت زمان خود اثر انتقال را بر حسب میلی‌ثانیه تنظیم می‌کند. |
| [set_AdvanceAfterTime](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceaftertime/) | تاخیر قبل از پیشبرد خودکار اسلاید را بر حسب میلی‌ثانیه تنظیم می‌کند. برای فعال‌سازی این تایمر، [set_AdvanceAfter](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceafter/) را با `true` صدا بزنید. |
| [set_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_speed/) | یک دسته سرعت از پیش تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionspeed/) (Slow, Medium, Fast) انتخاب می‌کند. زمانی استفاده می‌شود که مدت زمان صریحی تعیین نشده باشد. |

[set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) فقط بر اثر انتقال تأثیر می‌گذارد؛ مدت زمان نمایش اسلاید را تعیین نمی‌کند. تاخیر پیشبرد خودکار را به‌صورت جداگانه تنظیم کنید. وقتی مدت زمان صریح تنظیم نشده باشد، Aspose.Slides مدت زمان اثر را بر اساس نوع انتقال و مقدار برگشتی از [get_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_speed/) محاسبه می‌کند.

<!-- visual-explanation:slide-transition:start -->
[![نوارهای جداگانه مدت زمان 750 ms انتقال و 5 000 ms پیشبرد خودکار را نشان می‌دهند.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*مثال مشترک هر اسلاید را با یک انتقال Fade به مدت 750 ms می‌دهد و پیشبرد خودکار را پس از 5 000 ms فعال می‌کند. مدت زمان انتقال فقط اثر را کنترل می‌کند؛ پیشبرد زمان خروج از اسلاید را. این نوارها تنظیمات شماتیک هستند، نه یک زمان‌سنج ترکیبی اندازه‌گیری‌شده.*  
<!-- visual-explanation:slide-transition:end -->

### **اعمال همان مدت زمان بر تمام اسلایدها**

برای حفظ نرخ یکنواخت، همان اثر و همان مدت زمان دقیق را بر تمام اسلایدها اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، Fade را از [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) انتخاب می‌کند و هر انتقال را به مدت 750 میلی‌ثانیه تنظیم می‌کند. پیشبرد خودکار را پس از 5 000 میلی‌ثانیه فعال می‌کند و پیشبرد با کلیک ماوس را غیرفعال می‌سازد، سپس نتیجه را به صورت PPTX ذخیره می‌کند.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

for (auto&& slide : presentation->get_Slides())
{
    auto transition = slide->get_SlideShowTransition();
    transition->set_Type(TransitionType::Fade);
    transition->set_Duration(750);

    // پیکربندی پیشبرد خودکار به‌صورت مستقل از مدت زمان اثر.
    transition->set_AdvanceAfter(true);
    transition->set_AdvanceAfterTime(5000);
    transition->set_AdvanceOnClick(false);
}

presentation->Save(u"precise-transitions.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

### **تنظیم مدت زمان‌های متفاوت برای اسلایدهای جداگانه**

اسلایدهای مختلف می‌توانند مدت زمان اثر متفاوتی داشته باشند. برای مثال، برای اسلاید عنوان یک انتقال کوتاه و برای معرفی بخش یک انتقال طولانی‌تر استفاده کنید. این مثال 500 میلی‌ثانیه برای اولین اسلاید و 1 200 میلی‌ثانیه برای دومین اسلاید تنظیم می‌کند. از فایلی با نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

if (presentation->get_Slides()->get_Count() >= 2)
{
    auto firstTransition = presentation->get_Slide(0)->get_SlideShowTransition();
    firstTransition->set_Type(TransitionType::Fade);
    firstTransition->set_Duration(500);

    auto secondTransition = presentation->get_Slide(1)->get_SlideShowTransition();
    secondTransition->set_Type(TransitionType::Push);
    secondTransition->set_Duration(1200);

    presentation->Save(u"individual-transition-durations.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"The input presentation must contain at least two slides.");
}

presentation->Dispose();
```

### **هماهنگی انتقال‌ها با خروجی انیمیشنی**

هنگام آماده‌سازی یک [animated GIF](/slides/fa/cpp/convert-powerpoint-to-animated-gif/)، یک [HTML5 presentation](/slides/fa/cpp/export-to-html5/)، یا یک [video](/slides/fa/cpp/convert-powerpoint-to-video/)، قبل از خروجی‌گیری مدت زمان دقیق انتقال‌ها را تنظیم کنید تا با سرعت موردنظر هم‌زمان باشد. برای مثال، یک فید 600 میلی‌ثانیه‌ای بین صحنه‌ها استفاده کنید و تاخیر پیشبرد هر اسلاید را به‌صورت جداگانه تنظیم کنید تا زمان کافی برای روایت یا محتوا فراهم شود.

برای GIF و ویدئو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: 600 میلی‌ثانیه معادل 18 فریم با سرعت 30 فریم در ثانیه است. در HTML5، انتقال‌های انیمیشنی را در تنظیمات خروجی فعال کنید. فرمت خروجی موردنظر را برای پشتیبانی اثرها و گزینه‌های زمان‌بندی بررسی کنید و پیش‌نمایش خروجی را برای تایید هماهنگی انجام دهید.

### **خواندن مدت زمان انتقال موجود**

قبل از تغییر انتقال، [get_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_duration/) را فراخوانی کنید تا ببینید آیا مقدار صریحی ذخیره شده است یا نه. مقدار `-1` به این معناست که هیچ مدت زمان صریحی تنظیم نشده؛ مقدار غیرمنفی مدت زمان ذخیره‌شده به میلی‌ثانیه را نشان می‌دهد. این مقدار تنظیم نشده، مدت زمان پخش محاسبه‌شده نیست: Aspose.Slides بر اساس نوع انتقال و مقدار برگشتی از [get_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_speed/) آن را محاسبه می‌کند. تنظیم نوع انتقال می‌تواند یک مدت زمان اولیه ایجاد کند، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <DOM/SlideShowTransition/TransitionSpeed.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;

auto presentation = MakeObject<Presentation>(u"input.pptx");

for (auto&& slide : presentation->get_Slides())
{
    auto transition = slide->get_SlideShowTransition();
    auto duration = transition->get_Duration();

    if (duration >= 0)
    {
        Console::WriteLine(u"Slide {0}: stored transition duration is {1} ms.", slide->get_SlideNumber(), duration);
    }
    else
    {
        Console::WriteLine(u"Slide {0}: no explicit duration; timing depends on {1} and {2}.", slide->get_SlideNumber(), transition->get_Type(), transition->get_Speed());
    }
}

presentation->Dispose();
```

## **انتقال Morph**

انتقال Morph تغییرات بین اشیاء روی اسلایدهای متوالی را انیمیشن می‌کند. برای ایجاد یک اثر ساده Morph، یک اسلاید را کپی کنید، یک شیء را در کپی جابه‌جا یا اندازه‌ی آن را تغییر دهید و انتقال Morph را به اسلاید دوم اعمال کنید. این کار به اشیاء متناظر اجازه می‌دهد بین حالت اصلی و تغییر یافته انیمیشن شوند.

مثال زیر یک اسلاید با یک مستطیل متنی ایجاد می‌کند، اسلاید را کپی می‌کند و موقعیت و اندازه مستطیل را در کپی تغییر می‌دهد. سپس برای اسلاید دوم Morph را از enum [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک نمایش‌کننده‌ای که Morph را پشتیبانی می‌کند باز کنید تا اثر را در طول نمایش اسلاید مشاهده کنید.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>();

auto firstSlide = presentation->get_Slide(0);
auto rectangle = firstSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 400, 100);
rectangle->get_TextFrame()->set_Text(u"Morph transition");

auto secondSlide = presentation->get_Slides()->AddClone(firstSlide);
auto movedRectangle = secondSlide->get_Shape(0);
movedRectangle->set_X(movedRectangle->get_X() + 100);
movedRectangle->set_Y(movedRectangle->get_Y() + 50);
movedRectangle->set_Width(movedRectangle->get_Width() - 200);
movedRectangle->set_Height(movedRectangle->get_Height() - 10);

secondSlide->get_SlideShowTransition()->set_Type(TransitionType::Morph);

presentation->Save(u"morph-transition.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

## **انواع انتقال Morph**

enum [TransitionMorphType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) نحوهٔ مطابقت و انیمیشن محتوا را کنترل می‌کند:

- [ByObject](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) هر شکل را به‌عنوان یک شیء کامل در نظر می‌گیرد.
- [ByWord](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) متن را با مطابقت کلمات (در صورت امکان) انیمیشن می‌کند.
- [ByChar](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) متن را با مطابقت کاراکترها (در صورت امکان) انیمیشن می‌کند.

[set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) را با Morph فراخوانی کنید قبل از دسترسی به [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/). سپس مقدار برگردانده شده رابط [IMorphTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/imorphtransition/) را فراهم می‌کند که متد [set_MorphType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/imorphtransition/set_morphtype/) حالت مطابقت را انتخاب می‌کند.

این مثال ارائه‌ای که در بخش قبلی ایجاد شد را باز می‌کند و اسلاید دوم را برای استفاده از انیمیشن Morph مبتنی بر کلمه تنظیم می‌کند.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/IMorphTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionMorphType.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/object_ext.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"morph-transition.pptx");

if (presentation->get_Slides()->get_Count() >= 2)
{
    auto transition = presentation->get_Slide(1)->get_SlideShowTransition();
    transition->set_Type(TransitionType::Morph);

    auto morphTransition = AsCast<IMorphTransition>(transition->get_Value());
    if (morphTransition != nullptr)
    {
        morphTransition->set_MorphType(TransitionMorphType::ByWord);
        presentation->Save(u"morph-by-word.pptx", SaveFormat::Pptx);
    }
    else
    {
        Console::WriteLine(u"Morph transition options are unavailable.");
    }
}
else
{
    Console::WriteLine(u"The input presentation must contain at least two slides.");
}

presentation->Dispose();
```

## **تنظیم اثرات انتقال**

برخی از انتقال‌ها گزینه‌های اضافی مانند جهت یا اینکه اثر از یک صفحه سیاه آغاز شود را ارائه می‌دهند. گزینه‌های موجود به نوع انتقال انتخاب‌شده وابسته‌اند. ابتدا نوع را تنظیم کنید، سپس از رابط مناسب که توسط [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/) برگردانده می‌شود استفاده کنید.

مثال زیر یک انتقال Cut را به اولین اسلاید `input.pptx` اعمال می‌کند. از طریق [IOptionalBlackTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/ioptionalblacktransition/) متد [set_FromBlack](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/ioptionalblacktransition/set_fromblack/) را با `true` فراخوانی می‌کند تا انتقال از یک صفحهٔ سیاه آغاز شود.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/IOptionalBlackTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/object_ext.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");
auto transition = presentation->get_Slide(0)->get_SlideShowTransition();
transition->set_Type(TransitionType::Cut);

auto cutTransition = AsCast<IOptionalBlackTransition>(transition->get_Value());
if (cutTransition != nullptr)
{
    cutTransition->set_FromBlack(true);
    presentation->Save(u"cut-from-black.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"Cut transition options are unavailable.");
}

presentation->Dispose();
```

## **FAQ**

**آیا می‌توانم سرعت پخش یک انتقال اسلاید را کنترل کنم؟**

بله. وقتی به مدت دقیق اثر به میلی‌ثانیه نیاز دارید، از [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) استفاده کنید. وقتی یک دسته سرعت پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionspeed/) (Slow, Medium, Fast) کافی است و مدت زمان صریحی تنظیم نشده، از [set_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_speed/) استفاده کنید. این تنظیمات اثر انتقال را به‌صورت مستقل از تاخیر پیشبرد خودکار کنترل می‌کنند.

**آیا می‌توانم صدا را به انتقال اضافه کنم و آن را حلقه‌دار کنم؟**

بله. با [set_Sound](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_sound/) صدای جاسازی‌شده را اختصاص دهید، [set_SoundMode](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_soundmode/) را با مقدار StartSound از enum [TransitionSoundMode](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionsoundmode/) صدا فعال کنید و با [set_SoundLoop](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_soundloop/) حلقه‌گذاری را فعال کنید. صدا تا رخداد صوتی بعدی در نمایش اسلایدها تکرار می‌شود.

**سریع‌ترین روش برای اعمال همان انتقال به همه اسلایدها چیست؟**

در حلقه‌ای که مجموعه بازگردانده‌شده توسط متد [get_Slides](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_slides/) ارائه را می‌پیماید، برای هر اسلاید [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) را با همان مقدار فراخوانی کنید. هر تنظیم زمان و اثر را در همان حلقه تنظیم کنید تا رفتار در تمام اسلایدها یکسان بماند.

**چگونه می‌توانم بررسی کنم که در حال حاضر کدام انتقال بر روی یک اسلاید تنظیم شده است؟**

روی انتقالی که از متد [get_SlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_slideshowtransition/) اسلاید برگردانده می‌شود، [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_type/) را فراخوانی کنید. این متد یک مقدار از enum [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) برمی‌گرداند؛ مقدار None به این معناست که هیچ اثر انتقالی اعمال نشده است.