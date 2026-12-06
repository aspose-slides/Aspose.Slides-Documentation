---
title: إنشاء وتعديل سلوكيات الرسوم المتحركة المخصصة في بايثون عبر جافا
linktitle: رسوم متحركة مخصصة
type: docs
weight: 151
url: /ar/python-java/custom-animation/
keywords:
- رسوم متحركة مخصصة
- سلوك الرسوم المتحركة
- مسار الحركة
- PowerPoint
- عرض تقديمي
- Python
- Java
- Aspose.Slides
description: "إنشاء، فحص، وتعديل سلوكيات الرسوم المتحركة المخصصة ومسارات الحركة القابلة للتحرير في عروض PowerPoint التقديمية باستخدام Aspose.Slides للبايثون عبر جافا."
---
## **نظرة عامة**

تسمح لك سلوكيات الرسوم المتحركة المخصصة بالتحكم في العمليات الفردية داخل تأثير الرسوم المتحركة، مثل تغيير اللون، أو تدوير الشكل، أو تتبع مسار حركة قابل للتحرير. يوضح هذا الدليل كيفية إنشاء سلوكيات وتجميعها، وتكوين التوقيت الخاص بها، وفحص وتعديل الرسوم المتحركة الموجودة، والتحقق من بقاء خصائصها محفوظة عند حفظ وإعادة فتح العرض التقديمي.

للأffects المحددة مسبقًا ومشغلات النقر، راجع [رسوم متحركة الشكل](/slides/ar/python-java/shape-animation/).

## **فهم نموذج الرسوم المتحركة**

تنظم الرسوم المتحركة على النحو التالي **Timeline → Sequence → Effect → Behaviors**:

- تُعيد طريقة [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) جدول شريحة الوقت، الذي يحتوي على السلسلة الرئيسية والسلاسل التفاعلية.
- تحتوي [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) على تأثيرات، قد تستهدف أشكالًا مختلفة.
- تُحدد [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) الشكل المستهدف، والإعداد المسبق، والنوع الفرعي، وتوقيت التأثير.
- المجموعة التي تُعيدها [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) تحتوي على العمليات التي تُنفّذ التأثير: تغيير اللون، التحريك، التدوير، تعيين خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) لإنشاء تأثير والوصول إلى مجموعة [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors). يمكن لإعداد مسبق ملء هذه المجموعة تلقائيًا. احتفظ بعملياتها عند توسيع الإعداد المسبق، أو استخدم [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear) عند استبدالها عمدًا.

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) تُنشئ الأنواع الثمانية للسلوك الموضحة أدناه. يتم تغطية الحركة في [إنشاء مسار حركة](#build-a-motion-path). كل مقتطف يتضمن الاستيرادات ويبدأ JVM إذا لزم الأمر. تُنشأ كائنات المصفوفات والنقاط في جافا عبر JPype حيث يتطلب ذلك الـ API. تُوضح أمثلة التحرير اللاحقة أي ملف إخراج تُستخدم.

### **التدوير**

استخدم [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) لإنشاء تدوير. تُحدّد [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) زاوية نسبية بالدرجات؛ تُحدّد [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) و [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) نقاط النهاية.

يبدأ المثال بتأثير Spin، يستبدل عمليات الإعداد المسبق بسلوك تدوير واحد، ويُعطي هذه العملية مدة ثانيتين. تعبر زاوية نسبية قدرها 90 درجة عن ربع دورة من توجيه الشكل الابتدائي، لذا لا تحتاج إلى زاوية بدء صريحة.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` يحتوي على شكل واحد وسلوك تدوير واحد. تُستخدم المجموعة، التوقيت، وأمثلة تحرير التدوير أدناه هذا الملف.

### **التحجيم**

استخدم [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) بنسب X/Y: تُصفِّف [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) و [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) الحجم الابتدائي والنهائي، بينما تُحدّد [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) تغييرًا نسبيًا. هنا يعني 100 الحجم الأصلي.

ينمو المثال البُعدين من 100% إلى 125% خلال ثانيتين. الحفاظ على نسب أفقية ورأسية متساوية يحافظ على نسب الشكل؛ النسب المختلفة ستمدد بُعدًا أكثر من الآخر.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **اللون**

اختر طريقة تعديل PowerPoint بين ألوان الملء [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) و [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) باستخدام [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace). يفسر [ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) القنوات الحمراء والخضراء والزرقاء. يستخدم HSL اللون، التشبع، والسطوع. بالنسبة إلى HSL، تُحدّد [ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) المسار [clockwise or counterclockwise](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/) حول عجلة اللون. كلا الاتجاهين ينتقلان من اللون الابتدائي إلى اللون النهائي بينما يبقى الشكل في مكانه.

يستخدم المثال [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) لتحريك ملء ثلاثة مستطيلات من الأحمر إلى الأزرق. يبدأ الثلاثة معًا وتستمر لمدة ست ثوانٍ.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لتشغيل العرض. راقب الملء في منتصف الانتقال. يمر المستطيل RGB عبر بنفسجي داكن، والمستطيل HSL باتجاه عقارب الساعة عبر أخضر، والمستطيل HSL عكس اتجاه العقارب عبر أرجواني ساطع.

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **الفلتر**

استخدم [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) لاختيار مسح. تُحدّد [getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType)، [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype)، و [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) الفلتر، الاتجاه، وما إذا كان سيتم إظهار أو إخفاء الشكل.

يضبط هذا المثال مسحًا لمدة ثانيتين يكشف الشكل باستخدام نوع فرعي باتجاه اليمين. إعدادات الفلتر تنتمي إلى السلوك داخل التأثير، لذا تُكوَّن بعد إزالة عمليات الإعداد المسبق الأصلية.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **الخاصية**

استخدم [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) لتحريك الشفافية. تُفسَّر السلاسل [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom)، [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo)، و [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) وفقًا لـ [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) و [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode). اختر نقاط النهاية أو إزاحة نسبية بدلاً من تعيين الثلاثة معًا عشوائيًا.

هنا، السمة المختارة هي الشفافية، وتمثل السلاسل الرقمية تغييرًا من شفافية 25% إلى شفافية كاملة. يصف الاستيفاء الخطي تغيرًا تدريجيًا بين تلك القيم. عند تعديل هذا المثال لسمة أخرى، اختر نوع قيمة وقيم نهائية مناسبة لتلك السمة.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **التعيين**

استخدم [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) لتعيين الرؤية عبر [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo). سلوك التعيين لا يُستَوْطِن بين نقطتي النهاية.

يختار المثال سمة الرؤية ويُعيّن السلسلة `visible` عند تشغيل السلوك. الشكل المستطيل مرئي بالفعل في هذا العرض التقديمي البسيط، لذا قد لا ينتج عن التعيين تغييرًا مرئيًا واضحًا من ذاته. هذه العملية مفيدة كجزء من تأثير أكبر يتحكم أيضًا في متى يصبح الشكل مخفيًا أو مرئيًا.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **الأمر**

استخدم [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) وكوّن [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType)، [getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString)، و [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget). ضع ملف تسجيل WAV باسم `sample.wav` في دليل العمل. يدمج هذا المثال الملف عبر [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) ويُرفق أمر تشغيل للإطار الصوتي.

الإطار الصوتي هو هدف التأثير وهدف الأمر معًا. يربط ذلك طلب التشغيل بالتسجيل المدمج؛ سلسلة الأمر وحدها لا تحدد أي كائن وسائط يجب التحكم به. يُكوَّن التأثير للبدء عند النقر أثناء عرض الشرائح.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

يخزن الحفظ الأمر في `command.pptx`؛ لا يُشغل التسجيل. يتطلب التشغيل مشغل عرض شرائح يدعم الأمر وهدف الوسائط الخاص به.

## **إدارة مجموعة السلوكيات**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) تدعم [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add)، [insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert)، [remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove)، و [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt). يفتح هذا المثال `rotation.pptx`، يضيف تحجيمًا، ينقله قبل التدوير، ويُزيل التدوير. يغيّر حذف وإعادة إدراج نفس الكائن موقعه المخزن دون إنشاء نسخة.

تغيّر سلسلة التعديلات المجموعة من تدوير–تحجيم إلى تحجيم–تدوير، ثم إلى تحجيم فقط. تُشير الفهارس إلى المجموعة الحالية، لذا يستخدم الإزالة الفهرس الجديد للتدوير بعد إعادة الترتيب. يؤكد العد النهائي أي سلوك سيتم حفظه.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

الناتج هو `ScaleEffect`: يبقى التحجيم فقط. لا يُحدِّد ترتيب المجموعة بمفرده جدولة السلوكيات واحدةً تلو الأخرى. أفرغ المجموعة فقط عند استبدال جميع عملياتها.

## **تكوين توقيت السلوك**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) يوفّر [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/)، مستقلًا عن [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming). يحدد توقيت التأثير جدول التأثير المشمول؛ يصف توقيت السلوك عملية داخل ذلك التأثير.

### **تعيين المدة، التأخير، التكرار، والتسارع**

افتح `rotation.pptx` واضبط المدة عبر [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration) وتأخير المشغل عبر [getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime) بالثواني، ثم عيّن عدد التكرار عبر [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) و [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) هما كسور من المدة؛ حافظ على مجموعهما ألا يتجاوز 1.

الملف المدخل هو الملف الذي تم إنشاؤه في مثال التدوير، حيث يُعرف أن السلوك الأول هو تدوير. يغيّر هذا المثال توقيت ذلك السلوك فقط؛ يظل زاويته 90 درجة كما هي. الحفاظ على الفصل بين الزاوية والتوقيت يُسهِّل تعديل السرعة دون إعادة بناء الرسوم المتحركة.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

يستخدم السلوك مدة ثانيتين، وتأخيرًا نصف ثانية، وعدد تكرار 3. تُستَخدم النسبة الأولى والأخيرة 20% من المدة للتسارع والتباطؤ.

تشمل سياسات التكرار الأخرى [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration)، [getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide)، و [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick)؛ اختر سياسةً واحدةً بدلاً من تفعيلها جميعًا معًا. تُعيد [getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) تشغيل الرسوم المتحركة باتجاه عكسي بعد المرور الأمامي. يُطبق التسارع والتباطؤ على التغييرات المستمرة، وليس على التعيينات المنفصلة أو الأوامر.

## **إنشاء مسار حركة**

استخدم [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) لإنشاء حركة. تصف [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom)، [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo)، و [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) إحداثيات أو إزاحات تعتمد على النسبة المئوية. لإنشاء مسار قابل للتحرير، أنشئ [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) وعيّنها عبر [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath). تُخزّن [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) أوامر المسار.

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) يحدّد العملية:

| الأمر | النقاط | المعنى |
| --- | --- | --- |
| MoveTo | واحدة | تعيين موقع البداية. |
| LineTo | واحدة | التحرك على مقطع مستقيم إلى نقطة نهايته. |
| CurveTo | ثلاث | اتباع منحنى مكعب يُحدَّد بنقطتي تحكم ونقطة نهاية. |
| CloseLoop | لا شيء | العودة إلى موقع البداية. |
| End | لا شيء | إنهاء المسار. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) يصف خصائص تحرير النقاط، مثل النقاط الزاوية أو السلسة. لا يُستبدل نوع الأمر به. استخدم نوع نقطة المنحنى لمثال المنحنى أدناه، ونوع نقطة الزاوية للمقاطع المستقيمة.

تُطَبَّق إحداثيات المسار بالنسبة لأبعاد الشريحة: إزاحة X مقدارها 0.25 تمثل ربع عرض الشريحة، وليس 0.25 نقطة. Y الموجبة تتجه إلى الأسفل. تُحدِّد الأوامر المطلقة المواقع في نظام إحداثيات المسار؛ تُحدِّد الأوامر النسبية الإزاحات من الموقع الحالي. هذا منفصل عن [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin)، الذي يختار إطار مرجعي للمسار، و[getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode)، الذي يتحكم في حركة المسار عندما يتحرك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بدء، مقطع مستقيم واحد، وأمر نهاية. يأخذ [MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) نوع الأمر، نقاطه، نوع النقطة، وعلم إحداثيات نسبية.

يُنشئ أمر البداية (0, 0)، وينتهي الخط عند (0.25, 0)، مما يُعطي المسار إزاحة أفقية تساوي ربع عرض الشريحة. لا يحتوي أمر النهاية على نقاط إحداثية. بمجرد تعيين المسار، يربط إضافة سلوك الحركة إلى التأثير هذا المسار بالمستطيل.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` يحتوي على سلوك حركة واحد بثلاثة أوامر مسار. تُستخدم أمثلة تحرير الملفات التالية هذا الهيكل المعروف.

### **مقارنة الإحداثيات المطلقة والنسبية**

هاتان كائنتا المسار تصفان نفس المسار. ينتهي الأمر المطلق عند (0.3, 0.1)؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموقع الحالي، (0.2, 0).

يبدأ كلا المسارين من نفس الموضع. بالنسبة للخط النسبي، أضف إزاحتي X وY إلى الموقع الحالي للحصول على نقطة النهاية؛ بالنسبة للخط المطلق، اقرأ نقطة النهاية مباشرة. سيؤدي تبديل العلم دون تحويل الإحداثيات إلى وصف مسار مختلف.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

عيّن أي من المسارين إلى سلوك حركة لاستخدامه في عرض تقديمي. تُحدِّد المعلمة البوليانية الأخيرة الإحداثيات النسبية لهذا الأمر.

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى مكعب. قدِّم نقطتي التحكم أولاً، ثم نقطة النهاية.

توفر الأمر السابق موضع البدء. تُشكل النقطتان الأوليتان المنحنى، بينما تُعَدُّ النقطة الثالثة وجهتها؛ ليست ثلاث وجهات متتابعة. يُحافظ تحديث نوع الأمر، نوع تحرير النقاط، ومصفوفة النقاط معًا على تماسك القطعة مع الشكل الهندسي الجديد.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ الآن يُعرِّف الأمر الأوسط منحنى.

<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*الخط الأصلي ينتهي عند (0.25, 0). استبداله بمنحنى مكعب يستخدم نقطتي تحكم (0.1, 0) و(0.2, 0.1)، ثم ينتهي عند (0.3, 0.1). الأمر السابق يوفّر نقطة البدء؛ نقاط التحكم ليست وجهات متتابعة.*
<!-- visual-explanation:custom-animation:end -->

## **فحص وتعديل مسار محفوظ**

كل [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) يوفّر [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints)، [getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType)، [getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType)، و [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative). تستخدم الأمثلة التالية مسارًا معروفًا من ثلاثة أوامر في `motion.pptx`. بالنسبة إلى إدخالات عشوائية، حدِّد التأثير المقصود وتفقد أنواع الأوامر وعدد النقاط قبل التحرير وفق الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. لا تحتاج أوامر النهاية وإغلاق الحلقة إلى نقاط، لذا احرص على السماح بمصفوفة نقاط فارغة.

تُظهر المخرجات كل نوع أمر عددي مع علم الإحداثيات النسبية قبل سرد نقاطه. يتيح لك ذلك التمييز بين نقطة النهاية والإزاحة قبل تعديل المسار. سيُظهر المنحنى ثلاث نقاط، بينما يُظهر الخط المستقيم في هذا الملف نقطة واحدة فقط.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

تحتوي القائمة على نقطة بدء، خط مطلق ينتهي عند (0.25, 0)، وأمر نهاية.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لنقل نقطته النهائية.

في ملف الإدخال، الفهرس 0 هو أمر البداية والفهرس 1 هو الخط. استبدال النقطة الوحيدة للخط يغيّر وجهته دون تغيير نوع الأمر أو توقيته أو موقعه في المجموعة. نظرًا لاستخدام الأمر إحداثيات مطلقة، يحدِّد الزوج الجديد موقعًا بدلًا من إضافة إزاحة.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

ينتهي الخط في `motion-endpoint.pptx` عند (0.4, 0.1)؛ الملف الأصلي غير متغير.

### **استبدال مقطع**

استخدم [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) و [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) لاستبدال الخط في `motion.pptx`. يُحوِّل الإدراج الخط القديم إلى الفهرس 2.

يُظهر هذا استبدال كائن أمر بدلاً من تحرير إحداثياته الحالية. بعد الإدراج، تحتوي المجموعة مؤقتًا على أمر البداية، الخط الجديد، الخط القديم، وأمر النهاية. يحذف إزالة الفهرس 2 الخط القديم ويترك الطريق الجديد في مكانه.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

المسار المحفوظ لا يزال يحتوي على ثلاثة أوامر، مع خط جديد ينتهي عند (0.2, 0.1) وأمر النهاية أخيرًا.

## **تعديل والتحقق من سلوك موجود**

عندما يكون فهرس السلوك غير معروف، حدده بالنوع. يفتح هذا المثال `rotation.pptx`، يجد [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

يسمح الفحص بالنوع للمرور فوق السلوكيات التي ليست تدويرات. يقرأ التحميل الثاني الملف المحفوظ إلى كائن عرض تقديمي منفصل، لذا يتحقق المقارنة من البيانات المستمرة بدلاً من القيمة التي لا تزال في الذاكرة. لا يزال هذا المثال يفترض أن التأثير المعروف هو الأول في السلسلة الرئيسية؛ اختيار سلوك بالنوع لا يحدد الموقع الصحيح للتأثير في عرض تقديمي عشوائي.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

المخرجات هي `Rotation preserved: True`. استخدم نمط الفحص بناءً على النوع مع سلوكيات أخرى. لإجراء فحص حفظ كامل، قارن شكل الهدف، التأثير، أنواع السلوكيات وترتيبها، التوقيت، وأوامر المسار. استخدم تسامحًا رقميًا للقيم العشرية. لعروض تقديمية ذات تخطيط رسوم متحركة غير معروف، انظر [قراءة رسوم متحركة الشكل](/slides/ar/python-java/shape-animation/#read-shape-animations) لتصفح السلاسل الرئيسية والتفاعلية.

## **ترتيب السلوكيات، الإعدادات المسبقة، والتشغيل**

الترتيب في [BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) هو ترتيب التخزين لعمليات التأثير. ليس قائمة تشغيل تُجعل كل سلوك ينتظر سلوكًا سابقًا تلقائيًا. يحدّد التوقيت والتأثير المحيط الجدولة. يمكن أن تتداخل السلوكيات، وقد تتفاعل العمليات على نفس الخاصية عبر [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) و [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate). لا تستخدْم إعادة ترتيب المجموعة وحدها لجدولة "تحريك، ثم تدوير"؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [رسوم متحركة الشكل](/slides/ar/python-java/shape-animation/).

يصف [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) و [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) للتأثير إعدادًا مسبقًا. هما ليسا وصفًا كاملًا لشجرة سلوكيات محررة. اختر الإعداد المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يُعيد تغيير الإعداد المسبق بناء المجموعة ويتجاهل عملياتك المخصصة. على سبيل المثال، قد يستبدل تغيير تأثير Spin المخصص إلى Fade سلوك التدوير بسلوكيات تعيين وفلتر. افحص المجموعة مرة أخرى بعد تغيير إعداد مسبق أو نوع فرعي. قد يؤدي مسح سلوكيات الإعداد المسبق إلى إزالة عمليات الرؤية أو التهيئة التي يحتاجها الإعداد المسبق. تُظهر الأمثلة صراحةً أشكالًا مرئية وتستبدل السلوكيات؛ لا تعيد بناء تنفيذ كل إعداد مسبق.

## **توافق الصيغ**

لا يضمن حفظ شجرة سلوكيات أن يُعاد تشغيلها بشكل متماثل في كل عارض أو مُصدِّر. تحقق من البيانات المحفوظة والإخراج المُرَصَد بشكل منفصل.

| الصيغة أو الإخراج | ما يجب التحقق منه |
| --- | --- |
| PPTX | استخدمه كالصيغة الأساسية لهذه الأمثلة. أعد فتحه للتحقق من شجرة السلوكيات القابلة للتحرير، ثم اختبر التشغيل في نسخة PowerPoint المستهدفة. |
| PPT | قد تختلف التمثيل الثنائي القديم عن PPTX. اختبر دورة حفظ‑إعادة فتح منفصلة وتشغيل؛ لا تستنتج دعم كل تركيبة مخصصة من نجاح مخرجات PPTX. |
| PDF, PNG, JPEG وصور الشرائح الثابتة الأخرى | تحتوي على تمثيل ثابت للشفرة، لا على خط زمني قابل للتشغيل أو إطار نهائي مضمَّن للرسوم المتحركة. |
| [HTML5](/slides/ar/python-java/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يُفعَّل رسوم متحركة الشكل في خيارات التصدير. جرّب تركيبات مخصصة في المتصفح. |
| [Animated GIF](/slides/ar/python-java/convert-powerpoint-to-animated-gif/) | يخزن إطارات مُصدَّرة، لا سلوكيات قابلة للتحرير أو تفاعلات نقر. تحقق من الحركة المصدَّرة فعليًا. |
| [Video](/slides/ar/python-java/convert-powerpoint-to-video/) | يُصدِّر إطارات الرسوم المتحركة ويُرمِّزها كفيديو. الدعم مقيد بـ [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/python-java/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تتحول الأوامر والأحداث التفاعلية إلى خط زمني قابل للتحرير. |

## **الأسئلة الشائعة**

**لماذا يحتوي تأثيري على سلوكيات قبل أن أضيف أي شيء؟**

قد تُنشئ عملية إنشاء تأثير مُحدد مسبقًا عملياته الأساسية. افحصها قبل اتخاذ قرار إما بتمديد الإعداد المسبق أو استبدال سلوكياته.

**هل يجعل وضع سلوك في البداية تشغيله أولًا؟**

ليس بالضرورة. ترتيب المجموعة لا يُعَدّ بديلاً للتوقيت. افحص التأخيرات، والمدة، والتفاعل بين العمليات على نفس الخاصية.

**لماذا لا يحتوي أمر النهاية على نقاط؟**

يُشير إلى نهاية المسار ولا يحتاج إلى إحداثيات. تحقق من مصفوفة نقاط فارغة عند فحص مسار مقروء من ملف.

**هل جولة حفظ‑إعادة فتح ناجحة كافية لتأكيد التشغيل؟**

لا. تؤكد إعادة الفتح حفظ الخصائص التي فحصتها. اختبر مشغل عرض الشرائح أو التصدير المتحرك بشكل منفصل لتأكيد سلوكه البصري.