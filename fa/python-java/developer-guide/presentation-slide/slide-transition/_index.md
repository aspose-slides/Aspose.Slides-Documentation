---
title: مدیریت انتقال اسلایدها در ارائه‌ها با استفاده از Python از طریق Java
linktitle: انتقال اسلاید
type: docs
weight: 80
url: /fa/python-java/slide-transition/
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
- Java
- Aspose.Slides
description: "انتقال اسلایدها را اعمال کنید، پیشرفت خودکار اسلاید را پیکربندی کنید و اثرات Morph و سایر اثرات انتقال را با Aspose.Slides برای Python از طریق Java سفارشی کنید."
---
## **مرور کلی**

انتقالات اسلاید کنترل می‌کنند که اسلایدها در طول نمایش اسلاید چگونه ظاهر شوند. با Aspose.Slides برای Python از طریق Java، می‌توانید برای هر اسلاید یک اثر انتقال انتخاب کنید، پیشرفت را با کلیک موس یا تایمر پیکربندی کنید، و گزینه‌های خاص هر اثر را تنظیم کنید. این مقاله با استفاده از مثال‌های Python انتقال‌ها را اعمال می‌کند، مدت زمان دقیق انتقال را تنظیم می‌کند، زمان‌بندی اسلایدها را مدیریت می‌کند و یک انتقال Morph بین دو اسلاید ایجاد می‌کند. مثال‌ها همچنین نشان می‌دهند که چگونه تنظیمات را در یک فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک انتقال، ارائه را با کلاس [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) بارگذاری کنید و تنظیمات انتقال اسلاید را از طریق [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) دسترسی پیدا کنید. با استفاده از [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) و مقدار از شمارش [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/)، سپس ارائه را ذخیره کنید.

مثال زیر یک انتقال Circle را بر روی اسلاید اول و یک انتقال Comb را بر روی اسلاید دوم اعمال می‌کند. از یک فایل `input.pptx` با حداقل دو اسلاید استفاده کنید.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle)
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb)

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **انتقال Wheel**

از [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) برای انتخاب Wheel از [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) استفاده کنید. سپس [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) را فراخوانی کنید تا به تنظیمات [WheelTransition](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/) دسترسی پیدا کنید. متد [setSpokes](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/#setSpokes) تعداد بخش‌های شعاعی که اسلاید مقصد را نمایش می‌دهند، کنترل می‌کند.

مثال دو جفت اسلاید یکسان ایجاد می‌کند. هر جفت با یک اسلاید سیاه آغاز می‌شود و با یک مستطیل طلایی تمام‑صفحه تمام می‌شود. هر دو اسلاید مقصد از همان سرعت آهسته‌ای که با [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) تنظیم شده و همان مدت زمان صریح 8 000 میلی‌ثانیه که با [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) تعیین شده، استفاده می‌کنند. تنها تعداد شعاع‌ها تغییر می‌کند.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, Presentation, SaveFormat, ShapeType, TransitionSpeed, TransitionType

Color = jpype.JClass("java.awt.Color")
presentation = Presentation()
try:
    width = jpype.JFloat(presentation.getSlideSize().getSize().getWidth())
    height = jpype.JFloat(presentation.getSlideSize().getSize().getHeight())

    slides = presentation.getSlides()
    black_slide = slides.get_Item(0)
    black_slide.getShapes().clear()
    background = black_slide.getBackground()
    background.setType(BackgroundType.OwnBackground)
    background.getFillFormat().setFillType(FillType.Solid)
    background.getFillFormat().getSolidFillColor().setColor(Color.BLACK)

    destination_slide = slides.addClone(black_slide)
    rectangle = destination_slide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, width, height)
    rectangle.getFillFormat().setFillType(FillType.Solid)
    rectangle.getFillFormat().getSolidFillColor().setColor(Color(255, 215, 0))
    rectangle.getTextFrame().setText("Wheel transition")

    slides.addClone(black_slide)
    slides.addClone(destination_slide)
    for slide_index, spokes in ((1, 1), (3, 8)):
        transition = slides.get_Item(slide_index).getSlideShowTransition()
        transition.setType(TransitionType.Wheel)
        wheel_transition = transition.getValue()
        wheel_transition.setSpokes(spokes)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(8000)

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`wheel-transitions.pptx` را در PowerPoint باز کنید و نمایش اسلاید را شروع کنید. از اسلاید 1 به اسلاید 2 پیش بروید تا یک چرخش ساعتگرد یک بخش را نشان دهد و مستطیل طلایی را آشکار کند. سپس از اسلاید 3 به اسلاید 4 پیش بروید تا هشت بخش شعاعی همزمان مستطیل را نشان دهند.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از فراخوانی [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) برای دسترسی به تنظیمات [FlyThroughTransition](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/) ، [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) را با [TransitionType.Flythrough](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/#Flythrough) صدا بزنید. نوع انتخاب‌شده تعیین می‌کند که کدام تنظیمات در دسترس هستند. مقدار `In` یا `Out` را از [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitioninoutdirectiontype/) به [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setDirection) بدهید تا جهت حرکت را انتخاب کنید. مقدار `True` را به [setBounce](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setBounce) پاس بدهید تا یک پرش به حرکت اضافه شود.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس جفت را کلون می‌کند. هر دو انتقال از جهت داخلی استفاده می‌کنند و دو ثانیه طول می‌کشند. فقط اسلاید دوم پرش دارد.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType, TransitionInOutDirectionType, TransitionType

presentation = Presentation()
try:
    slides = presentation.getSlides()
    source = slides.get_Item(0)
    destination = slides.addEmptySlide(source.getLayoutSlide())
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150)
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200)

    slides.addClone(source)
    destination_with_bounce = slides.addClone(destination)

    for slide in (destination, destination_with_bounce):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Flythrough)
        transition.setDuration(2000)

        flythrough = transition.getValue()
        flythrough.setDirection(TransitionInOutDirectionType.In)
        flythrough.setBounce(slide is destination_with_bounce)

    presentation.save("flythrough.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`flythrough.pptx` را در PowerPoint باز کنید و **F5** را فشار دهید تا نمایش اسلاید شروع شود. از اسلاید 1 به اسلاید 2 پیش بروید تا حرکت بدون پرش را ببینید، سپس از اسلاید 3 به اسلاید 4 پیش بروید تا با پرش مشاهده شود. تصاویر ثابت فقط شکل‌های در حالت استراحت را نشان می‌دهند.

![پخش همزمان PowerPoint از انتقال Flythrough به سمت داخلی بدون پرش در سمت چپ و با پرش در سمت راست.](flythrough-bounce.gif)

## **Fade Through Black با انتقال Reveal**

نوع انتقال اسلاید مقصد را به Reveal تنظیم کنید، سپس [setThroughBlack](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/#setThroughBlack) را روی تنظیمات [RevealTransition](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/) آن صدا بزنید. مثال یک اسلاید منبع به رنگ سبزآبی و یک اسلاید مقصد به رنگ مرجانی ایجاد می‌کند، سپس هر دو را کلون می‌کند. هر جفت از همان انتقال Reveal دو ثانیه‌ای استفاده می‌کند. فقط جفت دوم از طریق سیاه محو می‌شود.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, PresetColor, Presentation, SaveFormat, ShapeType
from asposeslides.api import TransitionLeftRightDirectionType, TransitionSpeed, TransitionType


def style_slide(slide, background_color, label):
    slide.getBackground().setType(BackgroundType.OwnBackground)
    fill = slide.getBackground().getFillFormat()
    fill.setFillType(FillType.Solid)
    fill.getSolidFillColor().setPresetColor(background_color)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130)
    shape.getTextFrame().setText(label)
    portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.getPortionFormat().setFontHeight(44)


presentation = Presentation()
try:
    source = presentation.getSlides().get_Item(0)
    destination = presentation.getSlides().addClone(source)
    style_slide(source, PresetColor.Teal, "Source")
    style_slide(destination, PresetColor.Coral, "Destination")

    presentation.getSlides().addClone(source)
    cloned_destination = presentation.getSlides().addClone(destination)
    for slide in (destination, cloned_destination):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Reveal)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(2000)

        reveal = transition.getValue()
        reveal.setDirection(TransitionLeftRightDirectionType.Left)
        reveal.setThroughBlack(slide is cloned_destination)

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`reveal-transitions.pptx` را در PowerPoint باز کنید و نمایش اسلاید را شروع کنید. از اسلاید 1 به اسلاید 2 پیش بروید تا رنگ سبزآبی مستقیماً به رنگ مرجانی محو شود. سپس از اسلاید 3 به اسلاید 4 پیش بروید. صفحه به‌طور موقت به تقریباً سیاه تیره می‌شود قبل از آنکه اسلاید مرجانی ظاهر شود. هر دو اسلاید رنگ زمینه اصلی خود را حفظ می‌کنند.

ردیف‌های زیر فریم‌هایی از PowerPoint با فاصله نیم‌ثانیه نشان می‌دهند. برای مشاهده اثر، فریم میانی هر ردیف را مقایسه کنید.

![پخش PowerPoint با غیرفعال شدن افکت Fade Through Black (بالا) و فعال شدن (پایین). فقط سطر پایین از رنگ نزدیک به سیاه عبور می‌کند.](reveal-through-black.png)

## **افزودن انتقال پیشرفته اسلاید**

می‌توانید مدت زمانی که یک اسلاید روی صفحه باقی می‌ماند و این که آیا کلیک موس نمایش اسلاید را پیش می‌برد تنظیم کنید. متدهای زیر این رفتار را کنترل می‌کنند:

- [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) به کاربر اجازه می‌دهد با کلیک موس پیش برود.
- [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) پیشرفت خودکار را فعال می‌کند.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) تاخیر قبل از پیشرفت خودکار را به میلی‌ثانیه تعیین می‌کند.

هر دو پیشرفت با کلیک و زمان‌بندی را فعال کنید تا بیننده بتواند با کلیک ادامه دهد یا صبر کند تا زمان‌ساز کار کند. برای استفاده فقط از زمان‌ساز، مقدار `False` را به [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) بدهید. تاخیر زمان پیشرفت نمایش اسلاید را کنترل می‌کند؛ مدت زمان اثر بصری را تعیین نمی‌کند.

این مثال اثرهای مختلفی را به سه اسلاید اول اختصاص می‌دهد و پیشرفت خودکار را پس از 3، 5 و 7 ثانیه به ترتیب فعال می‌کند. کلیک‌های موس نیز می‌توانند این اسلایدها را پیش ببرند. از یک فایل `input.pptx` با حداقل سه اسلاید استفاده کنید.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 3:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Circle)
        first_transition.setAdvanceOnClick(True)
        first_transition.setAdvanceAfter(True)
        first_transition.setAdvanceAfterTime(3000)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Comb)
        second_transition.setAdvanceOnClick(True)
        second_transition.setAdvanceAfter(True)
        second_transition.setAdvanceAfterTime(5000)

        third_transition = presentation.getSlides().get_Item(2).getSlideShowTransition()
        third_transition.setType(TransitionType.Zoom)
        third_transition.setAdvanceOnClick(True)
        third_transition.setAdvanceAfter(True)
        third_transition.setAdvanceAfterTime(7000)

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least three slides.")
finally:
    presentation.dispose()
```

برای بررسی اینکه آیا پیشرفت زمان‌دار فعال است یا نه، [getAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getAdvanceAfter) را فراخوانی کنید. تنها داشتن مقدار تاخیر نشانگر فعال بودن زمان‌ساز نیست.

مثال بعدی فایلی که در بالا ذخیره شد را باز می‌کند، هر زمان‌ساز فعال را گزارش می‌دهد، و پیشرفت خودکار را برای اسلایدهایی که تاخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک موس فعال می‌شود و تنظیمات به‌روز ذخیره می‌شوند.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("advanced-transitions.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()

        if transition.getAdvanceAfter():
            print(f"Slide {slide.getSlideNumber()}: advance after {transition.getAdvanceAfterTime()} ms.")

            if transition.getAdvanceAfterTime() > 2000:
                transition.setAdvanceAfter(False)
                transition.setAdvanceOnClick(True)

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **کنترل دقیق زمان‌بندی انتقال**

از [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) برای تعیین طول دقیق اثر انتقال به میلی‌ثانیه استفاده کنید. متد [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) اسلاید این تنظیمات را از طریق کلاس [SlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/) در دسترس می‌گذارد:

| Method | Purpose |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) | مدت زمان اثر انتقال خود را به میلی‌ثانیه تعیین می‌کند. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | تاخیر پیشرفت خودکار اسلاید را به میلی‌ثانیه تنظیم می‌کند. برای فعال‌سازی این زمان‌ساز مقدار `True` را به [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) بدهید. |
| [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) | یک دسته سرعت پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) (Slow, Medium یا Fast) را انتخاب می‌کند. زمانی که مدت زمان دقیق مشخص نشود، از این مقدار استفاده می‌شود. |

[setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) فقط بر اثر انتقال تاثیر می‌گذارد؛ مدت زمان ماندن اسلاید روی صفحه را تعیین نمی‌کند. تاخیر پیشرفت خودکار را به‌صورت جداگانه پیکربندی کنید. وقتی مدت زمان صریحی تنظیم نشده باشد، Aspose.Slides مدت زمان اثر را بر اساس نوع انتقال و مقدار [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) تعیین می‌کند.

<!-- visual-explanation:slide-transition:start -->
[![نوارهای جداگانه مدت زمان 750 ms انتقال و تنظیم پیشرفت خودکار 5 000 ms را مشخص می‌کنند.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*مثال مشترک به هر اسلاید یک انتقال Fade 750 ms می‌دهد و به‌صورت جداگانه پیشرفت خودکار را پس از 5 000 ms فعال می‌کند. مدت زمان انتقال فقط اثر را کنترل می‌کند؛ پیشرفت زمان خروج اسلاید را تعیین می‌کند. این نوارها تنظیمات شماتیک هستند، نه یک خط زمان ترکیبی اندازه‌گیری‌شده.*  
<!-- visual-explanation:slide-transition:end -->

### **اعمال همان مدت زمان برای هر اسلاید**

برای حفظ ریتیم ثابت، همان اثر و همان مدت زمان دقیق را بر تمام اسلایدها اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، Fade را از [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) انتخاب می‌کند و به هر انتقال مدت زمان 750 میلی‌ثانیه می‌دهد. پیشرفت خودکار را پس از 5 000 میلی‌ثانیه فعال می‌کند و پیشرفت با کلیک موس را غیرفعال می‌کند، سپس نتیجه را به صورت PPTX ذخیره می‌کند.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Fade)
        transition.setDuration(750)

        # پیشرفت خودکار را مستقل از مدت زمان اثر پیکربندی کنید.
        transition.setAdvanceAfter(True)
        transition.setAdvanceAfterTime(5000)
        transition.setAdvanceOnClick(False)

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **تنظیم مدت زمان‌های متفاوت برای اسلایدهای جداگانه**

اسلایدهای مختلف می‌توانند مدت زمان اثر متفاوت داشته باشند. برای مثال، می‌توانید یک انتقال کوتاه برای اسلاید عنوان و یک انتقال طولانی‌تر برای معرفی بخش استفاده کنید. این مثال 500 میلی‌ثانیه را برای اسلاید اول و 1 200 میلی‌ثانیه را برای اسلاید دوم تنظیم می‌کند. از یک فایل `input.pptx` با حداقل دو اسلاید استفاده کنید.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Fade)
        first_transition.setDuration(500)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Push)
        second_transition.setDuration(1200)

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

### **هماهنگ‌سازی انتقال‌ها با خروجی متحرک**

هنگام آماده‌سازی یک [GIF متحرک](/slides/fa/python-java/convert-powerpoint-to-animated-gif/)، [ارائه HTML5](/slides/fa/python-java/export-to-html5/) یا [ویدیو](/slides/fa/python-java/convert-powerpoint-to-video/)، قبل از خروجی‌گیری مدت زمان دقیق انتقال‌ها را تنظیم کنید تا با ریتم مدنظر هم‌خوانی داشته باشد. به‌عنوان مثال، از یک محو شدن 600 ms بین صحنه‌ها استفاده کنید و تاخیر پیشرفت هر اسلاید را به‌صورت جداگانه تنظیم کنید تا زمان کافی برای روایت یا محتوای آن فراهم شود.

برای GIF و ویدیو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: 600 ms معادل 18 فریم با سرعت 30 فریم بر ثانیه است. در HTML5، انتقال‌های متحرک را در تنظیمات خروجی فعال کنید. اثرات و گزینه‌های زمان‌بندی پشتیبانی‌شده توسط فرمت خروجی انتخابی را بررسی کنید و پیش‌نمایش خروجی را برای تأیید هم‌زمانی مشاهده کنید.

### **خواندن مدت زمان موجود یک انتقال**

قبل از تغییر انتقال، [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getDuration) را فراخوانی کنید تا بررسی کنید آیا مقدار صریحی ذخیره شده است یا نه. مقدار `-1` به این معنی است که مدت زمان صریحی تنظیم نشده؛ مقدار غیرمنفی مدت زمان ذخیره‌شده را به میلی‌ثانیه مشخص می‌کند. مقدار تنظیم‌نشده همان مدت زمان محاسبه‌شده پخش نیست: Aspose.Slides برای تعیین آن مدت زمان، از نوع انتقال و مقدار [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) استفاده می‌کند. تنظیم یک نوع انتقال می‌تواند مدت زمان را مقداردهی اولیه کند، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        duration = transition.getDuration()

        if duration >= 0:
            print(f"Slide {slide.getSlideNumber()}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.getSlideNumber()}: no explicit duration; timing depends on transition type {transition.getType()} and speed {transition.getSpeed()}.")
finally:
    presentation.dispose()
```

## **انتقال Morph**

انتقال Morph تغییرات بین اشیا را در اسلایدهای متوالی انیمیت می‌کند. برای ایجاد یک اثر Morph ساده، اسلایدی را کلون کنید، یک شیء را روی کلون جابه‌جا یا تغییر اندازه دهید و انتقال Morph را بر روی اسلاید دوم اعمال کنید. این کار به انتقال اجازه می‌دهد تا اشیای مربوطه را بین حالت اصلی و حالت تغییر یافته انیمیت کند.

مثال زیر اسلایدی با یک مستطیل متنی ایجاد می‌کند، اسلاید را کلون می‌کند و موقعیت و اندازه مستطیل را در کلون تغییر می‌دهد. سپس برای اسلاید دوم Morph را از شمارش [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک نمایشگر ارائه‌ای که از Morph پشتیبانی می‌کند باز کنید تا اثر را در طول نمایش اسلاید مشاهده کنید.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, ShapeType

presentation = Presentation()
try:
    first_slide = presentation.getSlides().get_Item(0)
    rectangle = first_slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100)
    rectangle.getTextFrame().setText("Morph transition")

    second_slide = presentation.getSlides().addClone(first_slide)
    moved_rectangle = second_slide.getShapes().get_Item(0)
    moved_rectangle.setX(moved_rectangle.getX() + 100)
    moved_rectangle.setY(moved_rectangle.getY() + 50)
    moved_rectangle.setWidth(moved_rectangle.getWidth() - 200)
    moved_rectangle.setHeight(moved_rectangle.getHeight() - 10)

    second_slide.getSlideShowTransition().setType(TransitionType.Morph)

    presentation.save("morph-transition.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **انواع انتقال Morph**

شمارش [TransitionMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/) نحوه‌ی تطبیق و انیمیشن محتوا توسط Morph را کنترل می‌کند:

- [ByObject](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByObject) هر شکل را به عنوان یک شیء کامل در نظر می‌گیرد.
- [ByWord](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByWord) متن را با تطبیق کلمات (در صورت امکان) انیمیت می‌کند.
- [ByChar](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByChar) متن را با تطبیق کاراکترها (در صورت امکان) انیمیت می‌کند.

از [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) برای انتخاب Morph قبل از دسترسی به [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) استفاده کنید. مقدار بازگشتی سپس یک نمونه از کلاس [MorphTransition](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/) است که متد [setMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/#setMorphType) حالت تطبیق را انتخاب می‌کند.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, TransitionMorphType, MorphTransition

presentation = Presentation("morph-transition.pptx")
try:
    if presentation.getSlides().size() >= 2:
        transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        transition.setType(TransitionType.Morph)
        transition_value = transition.getValue()

        if isinstance(transition_value, MorphTransition):
            morph_transition = transition_value
            morph_transition.setMorphType(TransitionMorphType.ByWord)
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **تنظیم اثرات انتقال**

برخی از انتقال‌ها گزینه‌های اضافی مانند جهت یا اینکه آیا اثر از صفحه سیاه آغاز شود را نشان می‌دهند. گزینه‌های موجود بستگی به انتقالی دارد که با [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) انتخاب شده است. ابتدا نوع را تنظیم کنید، سپس از کلاس مناسب که از [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) دریافت می‌کنید، استفاده کنید.

مثال زیر انتقال Cut را بر روی اولین اسلاید `input.pptx` اعمال می‌کند. با استفاده از [setFromBlack](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/#setFromBlack) از طریق کلاس [OptionalBlackTransition](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/) اطمینان می‌یابد که انتقال از صفحه سیاه آغاز می‌شود.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, OptionalBlackTransition

presentation = Presentation("input.pptx")
try:
    transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
    transition.setType(TransitionType.Cut)
    transition_value = transition.getValue()

    if isinstance(transition_value, OptionalBlackTransition):
        cut_transition = transition_value
        cut_transition.setFromBlack(True)
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx)
    else:
        print("Cut transition options are unavailable.")
finally:
    presentation.dispose()
```

## **FAQ**

**آیا می‌توانم سرعت پخش انتقال اسلاید را کنترل کنم؟**

بله. هنگامی که به مدت زمان دقیق اثر به میلی‌ثانیه نیاز دارید، از [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) استفاده کنید. وقتی یک دسته سرعت پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) (Slow, Medium یا Fast) کافی است و مدت زمان صریحی تنظیم نشده، از [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) استفاده کنید. این تنظیمات اثر انتقال را به‌طور مستقل از تاخیر پیشرفت خودکار کنترل می‌کنند.

**آیا می‌توانم صدا را به یک انتقال اضافه کنم و حلقه‌ای پخش شود؟**

بله. صدا را با [setSound](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSound) تعبیه کنید، مقدار StartSound را از شمارش [TransitionSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/transitionsoundmode/) به [setSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundMode) بدهید و با `True` به [setSoundLoop](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundLoop) فعال کنید. صدا تا رخداد صوتی بعدی در نمایش اسلاید حلقه می‌زند.

**سریع‌ترین راه برای اعمال یک انتقال یکسان بر همه اسلایدها چیست؟**

در حلقه‌ای بر روی مجموعه [getSlides](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getSlides) ارائه پیمایش کنید و برای هر اسلاید [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) را با همان مقدار صدا بزنید. هر تنظیم زمان‌بندی و اثر را در همان حلقه تنظیم کنید تا رفتار بین اسلایدها یکسان بماند.

**چگونه می‌توانم بررسی کنم که چه انتقالی در یک اسلاید تنظیم شده است؟**

روی نتایج [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) اسلاید، [getType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getType) را صدا بزنید. این متد مقداری از شمارش [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) باز می‌گرداند؛ مقدار None_ نشان می‌دهد هیچ انتقالی اعمال نشده است.