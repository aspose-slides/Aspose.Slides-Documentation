---
title: إدارة انتقالات الشرائح في العروض التقديمية باستخدام Python عبر Java
linktitle: انتقال الشرائح
type: docs
weight: 80
url: /ar/python-java/slide-transition/
keywords:
- انتقال الشريحة
- إضافة انتقال الشرائح
- تطبيق انتقال الشرائح
- انتقال شرائح متقدم
- انتقال Morph
- نوع الانتقال
- تأثير الانتقال
- PowerPoint
- OpenDocument
- عرض تقديمي
- Python
- Java
- Aspose.Slides
description: "تطبيق انتقالات الشرائح، تكوين التقدم التلقائي للشرائح، وتخصيص انتقال Morph وغيره من تأثيرات الانتقال باستخدام Aspose.Slides للغة Python عبر Java."
---
## **نظرة عامة**

تتحكم انتقالات الشرائح في طريقة ظهور الشرائح أثناء عرض الشرائح. مع Aspose.Slides for Python via Java، يمكنك اختيار تأثير انتقال لكل شريحة، وتكوين التقدم عن طريق النقر بالفأرة أو المؤقت، وضبط الخيارات الخاصة بتأثير معين. يستخدم هذا المقال أمثلة بلغة Python لتطبيق الانتقالات، وتحديد مدة الانتقال بدقة، وإدارة توقيت الشرائح، وإنشاء انتقال Morph بين شريحتين. كما تُظهر الأمثلة كيفية حفظ الإعدادات في ملف PPTX.

## **إضافة انتقال للشرائح**

لتطبيق انتقال، حمّل عرض تقديمي باستخدام الفئة [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) وتوجه إلى إعدادات انتقال الشريحة عبر [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition). استخدم [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) مع قيمة من تعداد [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/)، ثم احفظ العرض التقديمي.

المثال التالي يطبق انتقال Circle على الشريحة الأولى وانتقال Comb على الشريحة الثانية. استخدم ملف `input.pptx` يحتوي على شريحتين على الأقل.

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

استخدم [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) لاختيار Wheel من تعداد [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/). ثم استدعِ [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) للوصول إلى إعدادات [WheelTransition](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/). تتحكم طريقة [setSpokes](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/#setSpokes) في عدد القطاعات الشعاعية التي تكشف الشريحة الوجهة.

ينشئ المثال زوجين متطابقين من الشرائح. يبدأ كل زوج بشريحة سوداء وينتهي بمستطيل ذهبي ممتد على كامل الشريحة. تستخدم كل الشرائح الوجهة نفس السرعة البطيئة التي تم ضبطها بواسطة [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) والمدة الصريحة 8 000 مللي ثانية التي تم ضبطها عبر [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration). يتغير عدد القطاعات فقط.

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

افتح `wheel-transitions.pptx` في PowerPoint وابدأ عرض الشرائح. انتقل من الشريحة 1 إلى الشريحة 2 لتلاحظ اكتمال كشبكة واحدة تدور في اتجاه عقارب الساعة وتكشف المستطيل الذهبي. ثم انتقل من الشريحة 3 إلى الشريحة 4 لتلاحظ ثمانية قطاعات شعاعية تكشف المستطيل نفسه في آنٍ واحد.

## **تعيين اتجاه Flythrough وإضافة ارتداد**

على الشريحة الوجهة، استدعِ [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) مع [TransitionType.Flythrough](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/#Flythrough) قبل استدعاء [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) للوصول إلى إعدادات [FlyThroughTransition](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/). يحدد النوع المختار الإعدادات المتاحة. مرّر `In` أو `Out` من تعداد [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitioninoutdirectiontype/) إلى [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setDirection) لاختيار اتجاه الحركة. مرّر `True` إلى [setBounce](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setBounce) لإضافة ارتداد إلى الحركة.

ينشئ المثال شريحة بها مستطيل وشريحة بها دائرة، ثم ينسخ الزوج. كلا الانتقالين يستخدمان الاتجاه الداخلي وتستغرقان ثانيتين. فقط الثانية تحتوي على ارتداد.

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

افتح `flythrough.pptx` في PowerPoint واضغط **F5** لبدء عرض الشرائح. انتقل من الشريحة 1 إلى الشريحة 2 لتلاحظ الحركة بدون ارتداد، ثم من الشريحة 3 إلى الشريحة 4 لتلاحظها مع ارتداد. تُظهر صور الشرائح الثابتة الأشكال في وضعية السكون فقط.

![تشغيل PowerPoint جنبًا إلى جنب لانتقال Flythrough الداخلي بدون ارتداد على اليسار ومع ارتداد على اليمين.](flythrough-bounce.gif)

## **Fade Through Black باستخدام انتقال Reveal**

عيّن نوع انتقال الشريحة الوجهة إلى Reveal، ثم استدعِ [setThroughBlack](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/#setThroughBlack) على إعدادات [RevealTransition](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/). يخلق المثال شريحة مصدر بلون فيروزي وشريحة هدف بلون مرجاني، ثم ينسخهما. يستخدم كل زوج انتقال Reveal لمدة ثانيتين. فقط الزوج الثاني يضيف تلاشي عبر اللون الأسود.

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

افتح `reveal-transitions.pptx` في PowerPoint وابدأ عرض الشرائح. انتقل من الشريحة 1 إلى الشريحة 2 لتلاحظ تحول اللون الفيروزي مباشرة إلى اللون المرجاني. ثم انتقل من الشريحة 3 إلى الشريحة 4؛ سيصبح الشاشة مظلمة تقريبًا إلى اللون الأسود قبل ظهور الشريحة المرجانية. تحتفظ كلتا الشريحتين بألوان الخلفية الأصلية.

الصفوف أدناه تُظهر إطارات من PowerPoint على فواصل نصف ثانية. قارن الإطار الأوسط في كل صف لرؤية التأثير.

![تشغيل PowerPoint مع تعطيل تلاشي عبر الأسود (أعلى) وتمكينه (أسفل). يمر الصف السفلي عبر اللون الأسود القريب.](reveal-through-black.png)

## **إضافة انتقال متقدم للشرائح**

يمكنك تكوين مدة بقاء الشريحة على الشاشة وما إذا كان النقر بالفأرة سيؤدي إلى تقدم عرض الشرائح. الطرق التالية تتحكم في هذا السلوك:

- [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) يسمح للمشاهد بالتقدم بالنقر.
- [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) يمكّن التقدم التلقائي.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) يحدد التأخير قبل التقدم التلقائي، بالمللي ثانية.

فعّل كل من التقدم بالنقر والتوقيت لتمكين المشاهد من الانتقال بالنقر أو الانتظار حتى انتهاء المؤقت. لاستخدام المؤقت فقط، مرّر `False` إلى [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick). يتحكم التأخير في وقت تقدم عرض الشرائح؛ لا يضبط مدة تأثير الانتقال البصري.

يعين هذا المثال تأثيرات مختلفة للشرائح الثلاث الأولى ويفعل التقدم التلقائي بعد 3، 5، و7 ثوانٍ على التوالي. يمكن للنقر بالفأرة أيضًا تقدم هذه الشرائح. استخدم ملف `input.pptx` يحتوي على ثلاث شرائح على الأقل.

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

للتحقق مما إذا كان التقدم الزمني مُفعَّلًا، استدعِ [getAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getAdvanceAfter). مجرد تخزين تأخير لا يُظهر أن المؤقت نشط.

المثال التالي يفتح الملف المحفوظ أعلاه، يُبلغ عن كل مؤقت مُفعَّل، ويعطل التقدم التلقائي للشرائح التي لديها تأخير أكبر من ثانيتين. يفعّل النقر بالفأرة لتلك الشرائح ويحفظ الإعدادات المحدثة.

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

## **التحكم في توقيت الانتقال بدقة**

استخدم [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) لتحديد الطول الدقيق لتأثير الانتقال بالمللي ثانية. تُظهر طريقة [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) للشرائح هذه الإعدادات عبر فئة [SlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/):

| الطريقة | الغرض |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) | يحدّد مدة تأثير الانتقال نفسه، بالمللي ثانية. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | يحدّد التأخير قبل أن تتقدم الشريحة تلقائيًا، بالمللي ثانية. مرّر `True` إلى [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) لتفعيل المؤقت. |
| [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) | يحدد فئة سرعة مسبقة التعريف من تعداد [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/): Slow، Medium، أو Fast. يُستخدم عندما لا تُحدّد مدة صريحة. |

يتحكم [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) فقط في تأثير الانتقال؛ لا يحدد مدة بقاء الشريحة مرئية. اضبط تأخير التقدم التلقائي بصورة منفصلة. عندما لا تُحدّد مدة صريحة، يحدِّد Aspose.Slides مدة التأثير بناءً على نوع الانتقال وقيمة [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed).

<!-- visual-explanation:slide-transition:start -->
[![الأشرطة المنفصلة تحدد مدة الانتقال 750 مللي ثانية وإعداد التقدم التلقائي 5 000 مللي ثانية.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*يُظهر المثال المشترك كل شريحة بمدة انتقال Fade تبلغ 750 مللي ثانية ويُفعّل التقدم التلقائي بعد 5 000 مللي ثانية بشكل منفصل. تتحكم مدة الانتقال في التأثير؛ يتحكم التقدم في وقت مغادرة الشريحة. هذه الأشرطة هي إعدادات تخطيطية، ليست مخططًا زمنيًا مقاسًا.*
<!-- visual-explanation:slide-transition:end -->

### **تطبيق نفس المدة على كل شريحة**

لضمان إيقاع ثابت، طبّق نفس التأثير والمدة الدقيقة على كل شريحة. يحمل هذا المثال `input.pptx`، يختار Fade من تعداد [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/)، ويعطي كل انتقال مدة 750 مللي ثانية. يفعّل التقدم التلقائي بعد 5 000 مللي ثانية ويعطل التقدم بالنقر، ثم يحفظ النتيجة كملف PPTX.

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

        # تكوين التقدم التلقائي بشكل مستقل عن مدة التأثير.
        transition.setAdvanceAfter(True)
        transition.setAdvanceAfterTime(5000)
        transition.setAdvanceOnClick(False)

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **تحديد مدد مختلفة للشرائح الفردية**

يمكن للشرائح المختلفة أن تستخدم مدد تأثير مختلفة. على سبيل المثال، استخدم انتقالًا قصيرًا لشريحة العنوان وانتقالًا أطول لمقدمة القسم. يحدد هذا المثال 500 مللي ثانية للشفرة الأولى و1 200 مللي ثانية للثانية. استخدم ملف `input.pptx` يحتوي على شريحتين على الأقل.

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

### **تنسيق الانتقالات مع مخرجات متحركة**

عند إعداد [animated GIF](/slides/ar/python-java/convert-powerpoint-to-animated-gif/)، [HTML5 presentation](/slides/ar/python-java/export-to-html5/)، أو [video](/slides/ar/python-java/convert-powerpoint-to-video/)، حدّد مدد الانتقالات بدقة قبل التصدير لتتناسب مع الإيقاع المقصود. على سبيل المثال، استخدم تلاشيً مدته 600 مللي ثانية بين المشاهد، واضبط تأخير تقدم كل شريحة بشكل منفصل لتوفر الوقت للسرد أو المحتوى.

بالنسبة للـ GIF والفيديو، نسق معدل إطارات الإخراج مع مدة التأثير: 600 مللي ثانية تُعادل 18 إطارًا بمعدل 30 إطارًا في الثانية. في HTML5، فعّل الانتقالات المتحركة في إعدادات التصدير. تحقق من تأثيرات وتوقيتات الصيغة المُصدَّرة المدعومة، ومعاينة الإخراج للتأكد من التزامن.

### **قراءة مدة انتقال موجودة**

استدعِ [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getDuration) قبل تعديل الانتقال لتحديد ما إذا كانت قيمة صريحة مخزّنة. القيمة `-1` تعني عدم وجود مدة صريحة؛ القيمة غير السالبة تُحدد المدة المخزّنة بالمللي ثانية. القيمة غير المحددة ليست مدة التشغيل المحسوبة: يحدِّد Aspose.Slides مدة الانتقال استنادًا إلى نوع الانتقال وقيمة [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed). قد تُنشئ تعيين نوع الانتقال مدة مبدئية، لذا افحص الإعدادات الأصلية أولًا.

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

يُحاكي انتقال Morph التغييرات بين الكائنات على شرائح متتالية. لإنشاء تأثير Morph بسيط، انسخ شريحة، حرّك أو غيّر حجم كائن على النسخة، وطبق انتقال Morph على الشريحة الثانية. يتيح ذلك للانتقال تحريك الكائنات المتطابقة بين حالتها الأصلية والمعدَّلة.

ينشئ المثال التالي شريحة تحتوي على مستطيل نصي، ينسخ الشريحة، ويغيّر موضع وحجم المستطيل في النسخة. ثم يختار Morph من تعداد [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) للشفرة الثانية. افتح الملف المحفوظ في عارض عروض يدعم Morph لمشاهدة التأثير أثناء عرض الشرائح.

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

## **أنواع انتقال Morph**

يُحدد تعداد [TransitionMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/) طريقة مطابقة وتحريك المحتوى في Morph:

- [ByObject](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByObject) يعتبر كل شكل ككائن كامل.
- [ByWord](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByWord) يُحرك النص بمطابقة الكلمات عندما يكون ذلك ممكنًا.
- [ByChar](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByChar) يُحرك النص بمطابقة الأحرف عندما يكون ذلك ممكنًا.

استخدم [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) لاختيار Morph قبل الوصول إلى [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue). تصبح القيمة حينها مثالًا على فئة [MorphTransition](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/)، وتختار طريقة المطابقة عبر طريقة [setMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/#setMorphType).

يفتح هذا المثال العرض التقديمي الذي تم إنشاؤه في القسم السابق ويُهيئ الشريحة الثانية لاستخدام تحريك Morph قائم على الكلمات.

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

## **تعيين تأثيرات الانتقال**

تُظهر بعض الانتقالات خيارات إضافية، مثل الاتجاه أو ما إذا كان التأثير يبدأ من شاشة سوداء. تعتمد الخيارات المتاحة على الانتقال المختار عبر [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType). عيّن النوع أولًا، ثم استخدم الفئة المناسبة من [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue).

يطبق المثال التالي انتقال Cut على الشريحة الأولى من `input.pptx`. يستدعي [setFromBlack](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/#setFromBlack) عبر فئة [OptionalBlackTransition](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/) لكي يبدأ الانتقال من شاشة سوداء.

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

## **الأسئلة الشائعة**

**هل يمكنني التحكم في سرعة تشغيل انتقال الشريحة؟**

نعم. استخدم [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) عندما تحتاج إلى مدة تأثير دقيقة بالمللي ثانية. استخدم [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) عندما تكون فئة سرعة مسبقة التعريف من تعداد [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/)—Slow، Medium، أو Fast—كافية ولا تحتاج إلى مدة صريحة. تتحكم هذه الإعدادات في تأثير الانتقال بشكل مستقل عن تأخير التقدم التلقائي.

**هل يمكنني إرفاق صوت بالانتقال وجعله يتكرر؟**

نعم. عيّن صوتًا مضمنًا عبر [setSound](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSound)، مرّر `StartSound` من تعداد [TransitionSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/transitionsoundmode/) إلى [setSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundMode)، وفعل [setSoundLoop](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundLoop) بـ `True`. يتكرر الصوت حتى حدث صوتي آخر في عرض الشرائح.

**ما أسرع طريقة لتطبيق نفس الانتقال على كل شريحة؟**

قم بتكرار مجموعة الشرائح عبر استدعاء [getSlides](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getSlides) ومن ثم استدعِ [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) بنفس القيمة لكل شريحة. عيّن أي إعدادات توقيت وتأثير في الحلقة نفسها للحفاظ على سلوك متسق عبر الشرائح.

**كيف يمكنني التحقق من نوع الانتقال المطبَّق حاليًا على شريحة؟**

استدعِ [getType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getType) على نتيجة [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) للشفرة. تُرجع قيمة من تعداد [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/)؛ القيمة `None_` تعني عدم تطبيق أي تأثير انتقال.