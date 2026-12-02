---
title: مدیریت انتقال‌های اسلاید در ارائه‌ها با استفاده از Python
linktitle: انتقال اسلاید
type: docs
weight: 90
url: /fa/python-net/slide-transition/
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
- Python
- Aspose.Slides
description: "انتقال‌های اسلاید را اعمال کنید، پیشبرد خودکار اسلاید را پیکربندی کنید و اثرات Morph و سایر اثرات انتقال را با Aspose.Slides برای Python از طریق .NET سفارشی کنید."
---
## **نمای کلی**

انتقال‌های اسلاید کنترل می‌کند که اسلایدها چگونه در طول نمایش اسلاید ظاهر می‌شوند. با Aspose.Slides برای Python از طریق .NET، می‌توانید برای هر اسلاید یک اثر انتقال انتخاب کنید، پیشبرد را با کلیک ماوس یا تایمر تنظیم کنید و گزینه‌های خاص یک اثر را تنظیم نمایید. این مقاله از مثال‌های Python برای اعمال انتقال‌ها، تعیین زمان دقیق انتقال، مدیریت زمان‌بندی اسلاید و ایجاد انتقال Morph بین دو اسلاید استفاده می‌کند. مثال‌ها همچنین نشان می‌دهند چگونه تنظیمات را در یک فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک انتقال، یک ارائه را با کلاس [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) بارگذاری کنید و به ویژگی [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) اسلاید دسترسی پیدا کنید. مقدار [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) آن را به یکی از مقادیر شمارش‌گر [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) تنظیم کنید، سپس ارائه را ذخیره کنید.

مثال زیر یک انتقال Circle را به اولین اسلاید و یک انتقال Comb را به اسلاید دوم اعمال می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        presentation.slides[0].slide_show_transition.type = slides.slideshow.TransitionType.CIRCLE
        presentation.slides[1].slide_show_transition.type = slides.slideshow.TransitionType.COMB

        presentation.save("slide-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

## **انتقال چرخ (Wheel Transition)**

ویژگی [spokes](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/spokes/) از [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) تعداد بخش‌های شعاعی که اسلاید مقصد را آشکار می‌کند، کنترل می‌کند. قبل از دسترسی به [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) به عنوان [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/)، ویژگی [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) اسلاید را به WHEEL از [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) تنظیم کنید.

این مثال دو جفت اسلاید یکسان ایجاد می‌کند: یک اسلاید سیاه و سپس یک اسلاید با مستطیل طلایی. اسلایدهای مقصد از تعداد spokeهای 1 و 8 استفاده می‌کنند، با همان [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) و یک [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) صریح 8 000 میلی‌ثانیه برای راحتی مشاهده تفاوت.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide_width = presentation.slide_size.size.width
    slide_height = presentation.slide_size.size.height

    black_slide = presentation.slides[0]
    black_slide.shapes.clear()
    black_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    black_slide.background.fill_format.fill_type = slides.FillType.SOLID
    black_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BLACK

    destination_slide = presentation.slides.add_clone(black_slide)
    rectangle = destination_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, slide_width, slide_height)
    rectangle.fill_format.fill_type = slides.FillType.SOLID
    rectangle.fill_format.solid_fill_color.preset_color = slides.PresetColor.GOLD
    rectangle.text_frame.text = "Wheel transition"

    presentation.slides.add_clone(black_slide)
    presentation.slides.add_clone(destination_slide)

    spoke_counts = [1, 8]
    for i, spoke_count in enumerate(spoke_counts):
        transition = presentation.slides[i * 2 + 1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.WHEEL
        wheel_transition = transition.value
        wheel_transition.spokes = spoke_count
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 8000

    presentation.save("wheel-transitions.pptx", slides.export.SaveFormat.PPTX)
```

پرزنتیشن خروجی را در PowerPoint باز کنید و نمایش اسلاید را اجرا کنید. از اسلاید 1 به اسلاید 2 و سپس از اسلاید 3 به اسلاید 4 پیش بروید. در پخش PowerPoint، تعداد spoke 1 باعث می‌شود اسلاید با یک گرداب ساعتگرد نشان داده شود؛ عدد 8 اسلاید را همزمان از هشت بخش شعاعی نشان می‌دهد. محتوا و زمان‌بندی انتقال مقصد یکسان است، بنابراین تفاوت فقط در تعداد بخش‌های آشکارسازی است.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از دسترسی به [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) به عنوان یک [FlyThroughTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/)، ویژگی [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) را به [TransitionType.FLYTHROUGH](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) تنظیم کنید. نوع انتخاب‌شده تعیین می‌کند کدام تنظیمات در دسترس هستند. ویژگی [direction](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/direction/) را به `IN` یا `OUT` از [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitioninoutdirectiontype/) برای انتخاب جهت حرکت تنظیم کنید. برای اضافه کردن bounce به حرکت، [has_bounce](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/has_bounce/) را فعال کنید.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس جفت را کلون می‌کند. هر دو انتقال از جهت داخلی استفاده می‌کنند و دو ثانیه دوام دارند. فقط دومین انتقال دارای bounce است.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_empty_slide(source.layout_slide)
    source.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 100, 240, 150)
    destination.shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 380, 200, 200, 200)

    presentation.slides.add_clone(source)
    destination_with_bounce = presentation.slides.add_clone(destination)

    for slide, has_bounce in ((destination, False), (destination_with_bounce, True)):
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FLYTHROUGH
        transition.duration = 2000

        flythrough = transition.value
        flythrough.direction = slides.slideshow.TransitionInOutDirectionType.IN
        flythrough.has_bounce = has_bounce

    presentation.save("flythrough.pptx", slides.export.SaveFormat.PPTX)
```

فایل `flythrough.pptx` را در PowerPoint باز کنید و کلید **F5** را برای شروع نمایش اسلاید فشار دهید. از اسلاید 1 به اسلاید 2 پیش بروید تا حرکت بدون bounce را ببینید، سپس از اسلاید 3 به اسلاید 4 پیش بروید تا با bounce مشاهده کنید. تصاویر اسلایدهای ثابت فقط شکل‌ها را در حالت استراحت نشان می‌دهند.

![پخش کنار‑به‑کنار PowerPoint از انتقال Flythrough به سمت داخل بدون bounce در سمت چپ و با bounce در سمت راست.](flythrough-bounce.gif)

## **Fade Through Black با انتقال Reveal**

ویژگی [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) اسلاید مقصد را به Reveal تنظیم کنید، سپس ویژگی [through_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/through_black/) را بر روی شیء [RevealTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/) تنظیم کنید. مثال یک اسلاید منبع به رنگ سبز دریایی و یک اسلاید مقصد به رنگ مرجانی ایجاد می‌کند، سپس جفت را کلون می‌کند. هر دو جفت از یک انتقال Reveal دو ثانیه‌ای استفاده می‌کنند. فقط جفت دوم از طریق رنگ سیاه محو می‌شود.

```python
import aspose.slides as slides


def style_slide(slide, background_color, label):
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = background_color

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 160, 180, 400, 130)
    shape.text_frame.text = label
    shape.text_frame.paragraphs[0].portions[0].portion_format.font_height = 44


with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_clone(source)
    style_slide(source, slides.PresetColor.TEAL, "Source")
    style_slide(destination, slides.PresetColor.CORAL, "Destination")
    presentation.slides.add_clone(source)
    presentation.slides.add_clone(destination)

    for index in (1, 3):
        transition = presentation.slides[index].slide_show_transition
        transition.type = slides.slideshow.TransitionType.REVEAL
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 2000
        
        reveal = transition.value
        reveal.direction = slides.slideshow.TransitionLeftRightDirectionType.LEFT
        reveal.through_black = index == 3

    presentation.save("reveal-transitions.pptx", slides.export.SaveFormat.PPTX)
```

فایل `reveal-transitions.pptx` را در PowerPoint باز کنید و نمایش اسلاید را آغاز کنید. از اسلاید 1 به اسلاید 2 پیش بروید تا ببینید رنگ سبز دریایی مستقیماً به رنگ مرجانی تبدیل می‌شود. سپس از اسلاید 3 به اسلاید 4 پیش بروید. صفحه به طور موقت تقریباً به سیاه تغییر می‌کند قبل از ظاهر شدن اسلاید مرجانی. هر دو اسلاید پس‌زمینه اصلی خود را حفظ می‌کنند.

ردیف‌های زیر فریم‌های PowerPoint را با فاصله نیم ثانیه نشان می‌دهند. فریم میانی هر ردیف را مقایسه کنید تا اثر تنظیم را ببینید.

![پخش PowerPoint با غیرفعال بودن through_black (بالا) و فعال بودن (پایین). فقط ردیف پایینی از طریق سیاه نزدیک عبور می‌کند.](reveal-through-black.png)

## **افزودن انتقال پیشرفته اسلاید**

می‌توانید مدت زمان حضور اسلاید روی صفحه و اینکه آیا کلیک ماوس نمایش اسلاید را پیش می‌برد تنظیم کنید. ویژگی‌های زیر این رفتار را کنترل می‌کنند:

- [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) اجازه می‌دهد کاربر با کلیک ماوس پیش برود.
- [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) پیشبرد خودکار را فعال می‌کند.
- [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) تأخیر قبل از پیشبرد خودکار را برحسب میلی‌ثانیه تعیین می‌کند.

هر دو پیشبرد کلیک و زمان‌بندی شده را فعال کنید تا کاربر بتواند با کلیک یا انتظار برای تایمر ادامه دهد. برای استفاده فقط از تایمر، [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) را به `False` تنظیم کنید. تأخیر زمان پیشرفت اسلاید را تعیین می‌کند؛ مدت زمان اثر بصری را تنظیم نمی‌کند.

این مثال اثرهای مختلفی را به سه اسلاید اول اختصاص می‌دهد و پیشبرد خودکار را به ترتیب پس از 3، 5 و 7 ثانیه فعال می‌کند. کلیک ماوس نیز می‌تواند این اسلایدها را پیش برد. از فایلی به نام `input.pptx` که حداقل سه اسلاید دارد استفاده کنید.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 3:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.CIRCLE
        first_transition.advance_on_click = True
        first_transition.advance_after = True
        first_transition.advance_after_time = 3000

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.COMB
        second_transition.advance_on_click = True
        second_transition.advance_after = True
        second_transition.advance_after_time = 5000

        third_transition = presentation.slides[2].slide_show_transition
        third_transition.type = slides.slideshow.TransitionType.ZOOM
        third_transition.advance_on_click = True
        third_transition.advance_after = True
        third_transition.advance_after_time = 7000

        presentation.save("advanced-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least three slides.")
```

برای بررسی اینکه آیا پیشبرد زمانی فعال است، مقدار [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) را بخوانید. یک تأخیر ذخیره‌شده تنها نشان‌دهنده فعال بودن تایمر نیست.

مثال بعدی فایل ذخیره‌شده در بالا را باز می‌کند، هر تایمر فعال را گزارش می‌دهد و پیشبرد خودکار را برای اسلایدهایی که تأخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک ماوس فعال می‌شود و تنظیمات به‌روز ذخیره می‌شوند.

```python
import aspose.slides as slides

with slides.Presentation("advanced-transitions.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition

        if transition.advance_after:
            print(f"Slide {slide.slide_number}: advance after {transition.advance_after_time} ms.")

            if transition.advance_after_time > 2000:
                transition.advance_after = False
                transition.advance_on_click = True

    presentation.save("adjusted-transitions.pptx", slides.export.SaveFormat.PPTX)
```

## **کنترل دقیق زمان‌بندی انتقال**

از [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) برای تعیین طول دقیق یک اثر انتقال برحسب میلی‌ثانیه استفاده کنید. ویژگی [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) اسلاید این تنظیمات را از طریق [SlideShowTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/) در دسترس می‌کند:

| Property | Purpose |
| --- | --- |
| [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) | مدت زمان خود اثر انتقال را برحسب میلی‌ثانیه تنظیم می‌کند. |
| [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) | تأخیر پیشبرد خودکار اسلاید را برحسب میلی‌ثانیه تنظیم می‌کند. برای فعال‌سازی این تایمر، [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) را فعال کنید. |
| [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) | یک دسته سرعت پیش‌تعریف‌شده را از [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/) انتخاب می‌کند: SLOW، MEDIUM یا FAST. زمانی که مدت زمان دقیق مشخص نشده باشد، استفاده می‌شود. |

[duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) فقط بر اثر انتقال تأثیر می‌گذارد؛ مدت زمان حضور اسلاید را تعیین نمی‌کند. تأخیر پیشبرد خودکار را جداگانه تنظیم کنید. وقتی مدت زمان صریحی تنظیم نشود، Aspose.Slides مدت زمان اثر را بر اساس نوع انتقال و مقدار [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) تعیین می‌کند.

<!-- visual-explanation:slide-transition:start -->
[![نوارهای جداگانه مدت زمان 750 ms انتقال و تنظیم 5 000 ms پیشبرد خودکار را نشان می‌دهند.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*مثال مشترک به هر اسلاید یک انتقال Fade 750 ms می‌دهد و پیشبرد خودکار را به‌صورت جداگانه در 5 000 ms فعال می‌کند. مدت زمان انتقال فقط اثر را کنترل می‌کند؛ پیشبرد زمان خروج از اسلاید را. این نوارها تنظیمات شماتیک هستند، نه یک خط زمان ترکیبی اندازه‌گیری‌شده.* 
<!-- visual-explanation:slide-transition:end -->

### **اعمال همان مدت زمان به همه اسلایدها**

برای حفظ سرعتی ثابت، همان اثر و همان مدت زمان دقیق را به تمام اسلایدها اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، Fade را از [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) انتخاب می‌کند و به هر انتقال مدت زمان 750 میلی‌ثانیه می‌دهد. پیشبرد خودکار را پس از 5 000 میلی‌ثانیه فعال می‌کند و پیشبرد با کلیک ماوس را غیرفعال می‌سازد، سپس نتیجه را به‌صورت PPTX ذخیره می‌کند.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FADE
        transition.duration = 750

        # پیشبرد خودکار را به‌صورت مستقل از مدت زمان اثر پیکربندی کنید.
        transition.advance_after = True
        transition.advance_after_time = 5000
        transition.advance_on_click = False

    presentation.save("precise-transitions.pptx", slides.export.SaveFormat.PPTX)
```

### **تنظیم مدت زمان‌های مختلف برای اسلایدهای جداگانه**

اسلایدهای مختلف می‌توانند از مدت زمان اثر متفاوتی استفاده کنند. برای مثال، برای اسلاید عنوان یک انتقال کوتاه و برای معرفی بخش یک انتقال طولانی‌تر استفاده کنید. این مثال 500 میلی‌ثانیه برای اسلاید اول و 1 200 میلی‌ثانیه برای اسلاید دوم تنظیم می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.FADE
        first_transition.duration = 500

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.PUSH
        second_transition.duration = 1200

        presentation.save("individual-transition-durations.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

### **هماهنگ‌سازی انتقال‌ها با خروجی‌های متحرک**

هنگام آماده‌سازی یک [GIF متحرک](/slides/fa/python-net/convert-powerpoint-to-animated-gif/)، [ارائه HTML5](/slides/fa/python-net/export-to-html5/) یا [ویدیو](/slides/fa/python-net/convert-powerpoint-to-video/)، قبل از استخراج مدت زمان دقیق انتقال‌ها را تنظیم کنید تا با سرعت مورد نظر هم‌خوانی داشته باشد. برای مثال، یک محو شدن 600 میلی‌ثانیه‌ای بین صحنه‌ها استفاده کنید و تأخیر پیشبرد هر اسلاید را جداگانه تنظیم کنید تا برای روایت یا محتوای آن زمان کافی باشد.

برای GIF و ویدیو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: 600 میلی‌ثانیه معادل 18 فریم در 30 فریم بر ثانیه است. در HTML5، انتقال‌های متحرک را در تنظیمات خروجی فعال کنید. گزینه‌های اثر و زمان‌بندی پشتیبانی‌شده توسط قالب خروجی انتخاب‌شده را بررسی کنید و خروجی را پیش‌نمایش کنید تا هماهنگی را تأیید کنید.

### **خواندن مدت زمان انتقال موجود**

قبل از تغییر انتقال، [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) را بخوانید تا تعیین کنید آیا مقدار صریحی ذخیره شده است یا نه. مقدار `-1` به این معنی است که هیچ مدت زمان صریحی تنظیم نشده؛ مقدار غیرمنفی مدت زمان ذخیره‌شده را بر حسب میلی‌ثانیه نشان می‌دهد. این مقدار تنظیم نشده، همان مدت زمان پخش محاسبه‌شده نیست: Aspose.Slides مدت زمان را بر اساس نوع انتقال و [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) تعیین می‌کند. تنظیم نوع انتقال می‌تواند یک مدت زمان پیش‌فرض ایجاد کند، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        duration = transition.duration

        if duration >= 0:
            print(f"Slide {slide.slide_number}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.slide_number}: no explicit duration; timing depends on {transition.type} and {transition.speed}.")
```

## **انتقال Morph**

انتقال Morph تغییرات بین اشیاء در اسلایدهای متوالی را متحرک می‌کند. برای ایجاد یک اثر Morph ساده، یک اسلاید را کلون کنید، روی کلون شیء‌ای را جابجا یا اندازه‌اش را تغییر دهید و انتقال Morph را به اسلاید دوم اعمال کنید. این کار به اشیائی که باید بین حالت اصلی و تغییر یافته انیمیشن شوند، اجازه می‌دهد.

مثال زیر یک اسلاید با مستطیل متنی ایجاد می‌کند، اسلاید را کلون می‌کند و موقعیت و اندازه مستطیل را در کلون تغییر می‌دهد. سپس برای اسلاید دوم، Morph را از شمارش‌گر [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک مرورگر ارائه‌ای که Morph را پشتیبانی می‌کند باز کنید تا اثر را در طول نمایش اسلاید مشاهده کنید.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]
    rectangle = first_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 400, 100)
    rectangle.text_frame.text = "Morph transition"

    second_slide = presentation.slides.add_clone(first_slide)
    moved_rectangle = second_slide.shapes[0]
    moved_rectangle.x += 100
    moved_rectangle.y += 50
    moved_rectangle.width -= 200
    moved_rectangle.height -= 10

    second_slide.slide_show_transition.type = slides.slideshow.TransitionType.MORPH

    presentation.save("morph-transition.pptx", slides.export.SaveFormat.PPTX)
```

## **انواع انتقال Morph**

شمارش‌گر [TransitionMorphType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) تعیین می‌کند Morph چگونه محتوا را مطابقت داده و انیمیشن می‌کند:

- [BY_OBJECT](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) هر شکل را به عنوان یک شیء کامل در نظر می‌گیرد.
- [BY_WORD](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) متن را با مطابقت واژه‌ها (در صورت امکان) انیمیشن می‌کند.
- [BY_CHAR](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) متن را با مطابقت کاراکترها (در صورت امکان) انیمیشن می‌کند.

مقدار [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) را به Morph تنظیم کنید قبل از دسترسی به [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/). سپس مقدار شیء [MorphTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/) را دریافت می‌کنید که ویژگی [morph_type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/morph_type/) حالت مطابقت را انتخاب می‌کند.

این مثال ارائه‌ای را که در بخش قبل ساخته شد باز می‌کند و اسلاید دوم را برای انیمیشن Morph بر پایه واژه‌ها تنظیم می‌کند.

```python
import aspose.slides as slides

with slides.Presentation("morph-transition.pptx") as presentation:
    if len(presentation.slides) >= 2:
        transition = presentation.slides[1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.MORPH
        morph_transition = transition.value

        if isinstance(morph_transition, slides.slideshow.MorphTransition):
            morph_transition.morph_type = slides.slideshow.TransitionMorphType.BY_WORD
            presentation.save("morph-by-word.pptx", slides.export.SaveFormat.PPTX)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
```

## **تنظیم اثرهای انتقال**

برخی انتقال‌ها گزینه‌های اضافی مانند جهت یا اینکه آیا اثر از صفحهٔ سیاه شروع می‌شود را نشان می‌دهند. گزینه‌های موجود به نوع انتقال [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) انتخاب‌شده بستگی دارد. ابتدا نوع را تنظیم کنید، سپس از شیء انتقال مناسب از طریق [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) استفاده کنید.

مثال زیر یک انتقال Cut را به اولین اسلاید `input.pptx` اعمال می‌کند. ویژگی [from_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/from_black/) را از طریق [OptionalBlackTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/) تنظیم می‌کند تا انتقال از صفحهٔ سیاه آغاز شود.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    transition = presentation.slides[0].slide_show_transition
    transition.type = slides.slideshow.TransitionType.CUT
    cut_transition = transition.value

    if isinstance(cut_transition, slides.slideshow.OptionalBlackTransition):
        cut_transition.from_black = True
        presentation.save("cut-from-black.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("Cut transition options are unavailable.")
```

## **سوالات متداول**

**آیا می‌توانم سرعت پخش یک انتقال اسلاید را کنترل کنم؟**

بله. زمانی که به یک مدت زمان دقیق اثر بر حسب میلی‌ثانیه نیاز دارید، از [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) استفاده کنید. وقتی یک دسته سرعت پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/) کافی است و هیچ مدت زمان صریحی تنظیم نشده، از [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) استفاده کنید. این تنظیمات اثر انتقال را به‌طور مستقل از تأخیر پیشبرد خودکار کنترل می‌کنند.

**آیا می‌توانم صدا را به یک انتقال وصل کنم و آن را حلقه‌ای کنم؟**

بله. صداهای جاسازی‌شده را به [sound](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound/) اختصاص دهید، [sound_mode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_mode/) را به START_SOUND از شمارش‌گر [TransitionSoundMode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionsoundmode/) تنظیم کنید و [sound_loop](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_loop/) را فعال کنید. صدا تا رویداد صوتی بعدی در نمایش اسلاید حلقه می‌زند.

**سریع‌ترین راه برای اعمال همان انتقال به همه اسلایدها چیست؟**

در حلقه‌ای به پیمایش مجموعهٔ [slides](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/slides/) ارائه بپردازید و برای هر اسلاید ویژگی [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) انتقال را به همان مقدار تنظیم کنید. هر تنظیم زمان‌بندی و اثر را در همان حلقه تنظیم کنید تا رفتار در تمام اسلایدها یک‌دست باشد.

**چگونه می‌توانم بررسی کنم که در حال حاضر چه انتقالی بر روی یک اسلاید تنظیم شده است؟**

مقدار [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) را از ویژگی [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) اسلاید بخوانید. این مقدار از شمارش‌گر [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) برمی‌گردد؛ NONE به این معنی است که هیچ اثر انتقالی اعمال نشده است.