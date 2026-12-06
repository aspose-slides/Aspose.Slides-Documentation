---
title: إنشاء وتعديل سلوكيات الرسوم المتحركة المخصصة في بايثون
linktitle: تحريك مخصص
type: docs
weight: 151
url: /ar/python-net/custom-animation/
keywords:
- رسوم متحركة مخصصة
- سلوك الرسوم المتحركة
- مسار الحركة
- PowerPoint
- عرض تقديمي
- Python
- Aspose.Slides
description: "إنشاء وتفتيش وتعديل سلوكيات الرسوم المتحركة المخصصة ومسارات الحركة القابلة للتحرير في عروض PowerPoint التقديمية باستخدام Aspose.Slides لبايثون عبر .NET."
---
## **نظرة عامة**

تسمح سلوكيات الرسوم المتحركة المخصصة لك بالتحكم في العمليات الفردية داخل تأثير الرسوم المتحركة، مثل تغيير لون، تدوير شكل، أو اتباع مسار حركة قابل للتحرير. يوضح هذا الدليل كيفية إنشاء السلوكيات ودمجها، ضبط توقيتها، فحص وتعديل الرسوم المتحركة الموجودة، والتحقق من بقاء خصائصها عند حفظ وإعادة فتح عرض تقديمي.

للتعرف على التأثيرات المسبقة ومشغلات النقر، انظر إلى [تحريك الشكل](/slides/ar/python-net/shape-animation/).

## **فهم نموذج الرسوم المتحركة**

يتم تنظيم الرسوم المتحركة كـ **الخط الزمني → التسلسل → التأثير → السلوكيات**:

- يحتوي [الخط الزمني](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) للشرائح على التسلسل الرئيسي والتسلسلات التفاعلية.
- يحتوي [التسلسل](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) على تأثيرات، قد تستهدف أشكالًا مختلفة.
- يحدد [التأثير](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) الشكل المستهدف، النموذج المسبق، النوع الفرعي، وتوقيت التأثير.
- يحتوي [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) على العمليات التي تنفّذ التأثير: تغيير اللون، التحريك، التدوير، ضبط خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) لإنشاء تأثير والوصول إلى مجموعة [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) الخاصة به. يمكن للنموذج المسبق أن يملأ هذه المجموعة تلقائيًا. احتفظ بعملياته عند توسيع النموذج المسبق، أو استخدم [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) عند استبدالها عمدًا.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) ينشئ ثمانية أنواع سلوك موضحة أدناه. يتم تغطية الحركة في قسم [بناء مسار حركة](#build-a-motion-path). كل مثال إنشاء هو برنامج كامل؛ أمثلة التحرير اللاحقة تشير إلى ملف الإخراج الذي يستخدمونه.

### **التدوير**

استخدم [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) لإنشاء تدوير. يحدد [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) زاوية نسبية بالدرجات؛ وتحدد [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) و[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) نقطتي النهاية.

يبدأ المثال بتأثير Spin، يستبدل عمليات النموذج المسبق بسلوك تدوير واحد، ويعطي تلك العملية مدة قدرها ثانيتان. زاوية نسبية مقدارها 90 درجة تعبر عن ربع دورة من التوجيه الابتدائي للشكل، لذلك لا يلزم تحديد زاوية بداية صريحة.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` يحتوي على شكل واحد وسلوك تدوير واحد. تُستخدم المجموعة، التوقيت، وأمثلة تعديل التدوير أدناه هذا الملف.

### **المقاس**

استخدم [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) بنسبة X/Y: يصف [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) و[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) الحجم الابتدائي والنهائي، بينما يصف [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) تغييرًا نسبيًا. هنا، 100 تعني الحجم الأصلي.

يزداد المثال كلا البعدين من 100 % إلى 125 % خلال ثانيتين. الحفاظ على نسب أفقية ورودية متساوية يحافظ على نسب الشكل؛ النسب المختلفة ستمدد أحد البعدين أكثر من الآخر.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **اللون**

اختر طريقة تمثيل PowerPoint للانتقال بين [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) و[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) ألوان التعبئة باستخدام [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/). [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) يدمج القنوات الحمراء، الخضراء، والزرقاء. يستخدم HSL الصبغية، التشبع، والإضاءة. بالنسبة إلى HSL، يختار [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) المسار [مع اتجاه عقارب الساعة أو عكس اتجاهها](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) حول دائرة الصبغة. كلا الاتجاهين ينتقلان من اللون الابتدائي إلى اللون النهائي بينما يبقى الشكل في مكانه.

يستخدم المثال [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) لتحريك تعبئة ثلاثة مستطيلات من الأحمر إلى الأزرق. يبدأ الثلاثة معًا وتستمر لمدة ست ثوانٍ.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لبدء عرض الشرائح. راقب التعبئات في منتصف الانتقال. المستطيل RGB يمر عبر اللون البنفسجي الداكن، ومستطيل HSL بعقارب الساعة يمر عبر الأخضر، ومستطيل HSL بعكس عقارب الساعة يمر عبر الفوشيا الفاتحة.

![ثلاثة مستطيلات تتغير من الأحمر إلى الأزرق في PowerPoint عبر البنفسجي الداكن، الأخضر، والفوشيا على التوالي.](color-spaces.gif)

### **الفلتر**

استخدم [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) لاختيار مسح. يحدد [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/)، و[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/)، و[reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) الفلتر، الاتجاه، وما إذا كان سيُظهر أو يُخفي الشكل.

يقوم هذا المثال بتهيئة مسح مدته ثانيتان يُظهر الشكل باستخدام النوع الفرعي باتجاه اليمين. تنتمي إعدادات الفلتر إلى السلوك داخل التأثير، لذا يتم تهيئتها بعد إزالة عمليات النموذج المسبق الأصلية.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **الخاصية**

استخدم [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) لتحريك الشفافية. تُفسَّر السلاسل في [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/)، [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/)، و[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) باستخدام [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) و[calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/). اختر نقاط النهاية أو إزاحة نسبية بدلاً من تعيين الثلاثة معًا بشكل عشوائي.

هنا، السمة المختارة هي الشفافية، وتمثل السلاسل الرقمية تغيرًا من شفافية 25 % إلى شفافية كاملة. يصف الاستيفاء الخطي تغيرًا تدريجيًا بين تلك القيم. عند تكييف هذا المثال لسمة أخرى، اختر نوع القيمة وقيم نقاط النهاية المناسبة لتلك السمة.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **التعيين**

استخدم [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) لتعيين الرؤية عبر [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/). لا يقوم سلوك التعيين بالاستيفاء بين نقاط النهاية.

يختار المثال سمة الرؤية ويعيّن السلسلة `visible` عند تشغيل السلوك. المستطيل مرئي بالفعل في هذا العرض التقديمي البسيط، لذا قد لا ينتج عن التعيين تغيير مرئي واضح بمفرده. يكون مثل هذا العملية مفيدة كجزء من تأثير أكبر يتحكم أيضًا في توقيت إظهار أو إخفاء الشكل.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **الأمر**

استخدم [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) وعيّن [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/)، [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/)، و[shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/). ضع ملف صوتي بصيغة WAV يُدعى `sample.wav` في دليل العمل. يدمج هذا المثال الملف باستخدام [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) ويربط أمر تشغيل بالإطار الصوتي.

الإطار الصوتي هو هدف كل من التأثير والأمر. يربط ذلك طلب التشغيل بالتسجيل المدمج؛ السلسلة النصية للأمر وحدها لا تحدد أي كائن وسائط يتحكم فيه. يُضبط التأثير للبدء عند النقر خلال عرض الشرائح.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

يحفظ الأمر في `command.pptx`؛ ولا يتم تشغيل التسجيل. يتطلب تشغيله مشغلاً لعروض الشرائح يدعم الأمر وهدف الوسائط الخاص به.

## **إدارة مجموعة السلوكيات**

تدعم [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) عمليات [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/)، [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/)، [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/)، و[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/). يفتح هذا المثال `rotation.pptx`، يضيف مقاسًا، ينقله قبل التدوير، ثم يزيل التدوير. يؤدي إزالة وإعادة إدخال نفس الكائن إلى تغيير موقعه المخزن دون إنشاء نسخة.

تغيّر تسلسل التعديلات المجموعة من تدوير‑مقياس إلى مقياس‑تدوير، ثم إلى مقياس فقط. تشير الفهارس إلى المجموعة الحالية، لذا يستخدم الإزالة فهرس التدوير الجديد بعد إعادة الترتيب. يؤكد العد النهائي أي سلوك سيُحفظ.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

الناتج هو `ScaleEffect`: يبقى فقط المقياس. ترتيب المجموعة لا يحدد بحد ذاته جدولة السلوكيات واحدةً تلو الأخرى. امسح المجموعة فقط عند استبدال جميع عملياتها.

## **ضبط توقيت السلوك**

يُظهر [Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/) المستقل عن [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/). يحدد توقيت التأثير جدولة التأثير الكامل؛ يصف توقيت السلوك عملية داخل ذلك التأثير.

### **تحديد المدة، التأخير، التكرار، والتسريع**

افتح `rotation.pptx` واضبط [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) و[trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) بالثواني، ثم عيّن [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/). تُعَدل [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) و[decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) ككسور من المدة؛ احرص على أن لا يتجاوز مجموعهما 1.

ملف الإدخال هو الملف الذي أنشئ في مثال التدوير، حيث يُعرف أن السلوك الأول هو تدوير. يغيّر هذا المثال توقيت ذلك السلوك فقط؛ تبقى زاوية 90 درجة بدون تغيير. فصل الزاوية عن التوقيت يسهل ضبط الوتيرة دون إعادة بناء الرسوم المتحركة.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

يستخدم السلوك مدة ثانيتين، وتأخير نصف ثانية، وعدد تكرارات 3. تُستَخدم أول 20 % وآخر 20 % من المدة للتسريع وتباطؤ.

تتضمن سياسات التكرار الأخرى [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/)، [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/)، و[repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); اختر سياسةً واحدةً بدلاً من تمكينها جميعًا. يُعيد [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) تشغيل الرسوم المتحركة بالعكس بعد المرور الأمامي. يُطبق التسريع والتباطؤ على التغييرات المستمرة، وليس على التعيينات أو الأوامر المتقطعة.

## **بناء مسار حركة**

استخدم [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) لإنشاء حركة. يصف [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/)، [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/)، و[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) إحداثيات أو إزاحات نسبية مئوية. لإنشاء مسار قابل للتحرير، أنشئ [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) وعيّنها إلى [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/). تخزّن [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) أوامر المسار.

يختار [MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) العملية:

| الأمر | النقاط | المعنى |
| --- | --- | --- |
| MOVE_TO | واحد | تعيين موضع البداية. |
| LINE_TO | واحد | التحرك على قطاع مستقيم إلى نقطة نهايته. |
| CURVE_TO | ثلاثة | اتباع منحنى ثلاثي التكعيب يُحدَّد بنقطتي تحكم ونقطة نهاية. |
| CLOSE_LOOP | لا شيء | العودة إلى موضع البداية. |
| END | لا شيء | إنهاء المسار. |

يصف [MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) خصائص تحرير النقاط، مثل نقاط الزاوية أو السَلسَة. لا يحل محل نوع الأمر. استخدم نوع نقطة المنحنى للمثال المنحني أدناه، ونوع نقطة الزاوية للقطاعات المستقيمة.

إحداثيات المسار مُطَبَّعة إلى أبعاد الشريحة: إزاحة X مقدارها 0.25 تمثل ربع عرض الشريحة، وليس 0.25 نقطة. Y الموجبة تتجه إلى الأسفل. تُحدِّد الأوامر المطلقة مواضعًا في نظام إحداثيات المسار؛ تُحدِّد الأوامر النسبية إزاحات عن الموضع الحالي. هذا منفصل عن [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/)، الذي يختار إطار مرجعي للمسار، و[path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/)، الذي يتحكم في كيفية تحرك المسار عندما يتحرك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بداية، قطاع مستقيم واحد، وأمر انتهاء. يأخذ [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) نوع الأمر، نقاطه، نوع النقطة، وعلامة الإحداثيات النسبية.

يحدد الأمر البداية (0, 0)، وتنتهي الخط إلى (0.25, 0)، مما يمنح المسار إزاحة أفقية تُقارب ربع عرض الشريحة. لا يحتوي أمر النهاية على إحداثيات. بمجرد تعيين المسار، يربط إضافة سلوك الحركة إلى التأثير ذلك المسار بالمستطيل.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

`motion.pptx` يحتوي على سلوك حركة واحد بثلاثة أوامر مسار. تُستخدم أمثلة تحرير الملف التالية هذه البنية المعروفة.

### **مقارنة الإحداثيات المطلقة والنسبية**

هذان الكائنان للمسار يصفان نفس المسار. ينتهي الأمر المطلق عند (0.3, 0.1)؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي (0.2, 0).

كلا المسارين يبدأان من نفس الموضع. للخط النسبي، أضف إزاحتي X وY إلى الموضع الحالي للحصول على نقطة النهاية؛ للخط المطلق، اقرأ نقطة النهاية مباشرة. سيؤدي تبديل العلامة دون تحويل الإحداثيات إلى وصف مسار مختلف.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

عيّن أي مسار إلى سلوك حركة لاستخدامه في عرض تقديمي. يحدد الوسيط البولياني النهائي الإحداثيات النسبية لذلك الأمر.

<!-- visual-explanation:custom-animation:start -->
[![المسارات المتكافئة تبدأ عند .2,0 وتنتهي عند .3,.1، باستخدام إما نقطة نهائية مطلقة أو إزاحة نسبية .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*كلا أمرى المسار ينتهيان عند (0.3, 0.1). يحدّد الأمر المطلق تلك النقطة النهائية؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي (0.2, 0). تُظهر المخططات حساب إحداثيات المسار، لا بكسلات الشريحة المُقاسة.*
<!-- visual-explanation:custom-animation:end -->

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى ثلاثي المكعب. قدّم نقطتي التحكم أولاً، ثم نقطة النهاية.

توفر الأمر السابق موضع البداية. تشكِّل النقطتان الأوليان المنحنى، بينما تُعد الثالثة هدفًا نهائيًا؛ ليست ثلاث نقاط متتالية للوجهة. يُحافظ تحديث نوع الأمر، نوع تحرير النقاط، ومصفوفة النقاط معًا على توافق القطعة مع هندستها الجديدة.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ يُعرِّف الأمر الأوسط الآن منحنى.

## **فحص وتحرير مسار محفوظ**

يعرض كل [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/)، [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/)، [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/)، و[is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/). تستخدم الأمثلة التالية المسار ذو الثلاثة أوامر المعروف في `motion.pptx`. للمدخلات العشوائية، حدِّد التأثير المقصود وتحقق من أنواع الأوامر وعدد النقاط قبل التحرير حسب الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. لا تحتاج أوامر النهاية وإغلاق الحلقة إلى نقاط، لذا احرص على السماح بمصفوفة نقاط `None`.

تُظهر النتيجة كل أمر مع علامته النسبية قبل سرد نقاطه. يتيح لك ذلك التمييز بين نقطة نهائية وإزاحة قبل تعديل المسار. يُظهر المنحنى ثلاث نقاط، بينما يُظهر الخط المستقيم في هذا الملف نقطة واحدة فقط.

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

تحتوي القائمة على نقطة بداية، خط مطلق ينتهي عند (0.25, 0)، وأمر انتهاء.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لتحريك نقطة النهاية.

في ملف الإدخال، الفهرس 0 هو أمر البداية والفهرس 1 هو الخط. يؤدي استبدال نقطة الخط الوحيدة إلى تغيير وجهتها دون تغيير نوع الأمر أو توقيته أو موقعه في المجموعة. نظرًا لأن الأمر يستخدم إحداثيات مطلقة، يحدد الزوج الجديد موضعًا بدلاً من إزاحة مضافة.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

ينتهي الخط في `motion-endpoint.pptx` عند (0.4, 0.1)؛ الملف الأصلي غير مُغيَّر.

### **استبدال قطعة**

استخدم [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) و[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) لاستبدال الخط في `motion.pptx`. يؤدي الإدراج إلى إزاحة الخط القديم إلى الفهرس 2.

يوضح هذا استبدال كائن الأمر بدلًا من تحرير إحداثياته الحالية. بعد الإدراج، تحتوي المجموعة مؤقتًا على أمر البداية، الخط الجديد، الخط القديم، وأمر النهاية. يزيل حذف الفهرس 2 الخط القديم ويترك المسار الجديد في مكانه.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

ما زال المسار المحفوظ يحتوي على ثلاثة أوامر، حيث ينتهي الخط الجديد عند (0.2, 0.1) وأمر النهاية يبقى آخرًا.

## **تعديل والتحقق من سلوك موجود**

عندما يكون فهرس السلوك غير معروف، حدده حسب النوع. يفتح هذا المثال `rotation.pptx`، يجد [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

تسمح فحص النوع بتخطي السلوكيات غير الدوارة. يقرأ التحميل الثاني الملف المحفوظ إلى كائن عرض تقديمي منفصل، لذا يتحقق المقارنة من البيانات المُستدامة بدلاً من القيمة الموجودة في الذاكرة. لا يزال هذا المثال يفترض أن التأثير المعروف هو الأول في التسلسل الرئيسي؛ لا يحدد اختيار السلوك حسب النوع التأثير الصحيح في عرض تقديمي عشوائي.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

الناتج هو `Rotation preserved: True`. طبّق نمط فحص النوع نفسه على سلوكيات أخرى. لإجراء فحص حفظ شامل، قارن الشكل الهدف، التأثير، أنواع السلوك وترتيبها، التوقيت، وأوامر المسار. استخدم هامشًا عدديًا للقيم العشرية. لعرض تقديمي ذو تخطيط رسوم متحركة غير معروف، راجع [قراءة رسومات تحريك الأشكال](/slides/ar/python-net/shape-animation/#read-shape-animations) لتصفح التسلسلات الرئيسية والتفاعلية.

## **ترتيب السلوكيات، النماذج المسبقة، والتشغيل**

الترتيب في [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) هو الترتيب المخزن لعمليات التأثير. هو ليس قائمة تشغيل تجعل كل سلوك ينتظر تلقائيًا السلوك السابق. يحدد التوقيت والتأثير المحيط الجدولة. يمكن أن تتداخل السلوكيات، وقد تتفاعل العمليات على الخاصية نفسها عبر [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) و[accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/). لا تستخدم إعادة ترتيب المجموعة وحدها لجدولة “تحريك، ثم تدوير”؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [تحريك الشكل](/slides/ar/python-net/shape-animation/).

يصف [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) و[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) للتأثير نموذجه المسبق. لا يُعَدُّان وصفًا كاملًا لشجرة سلوكيات مُحرَّرة. اختر النموذج المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يؤدي تغيير النموذج المسبق إلى إعادة بناء المجموعة وإلغاء عملياتك المخصَّصة. على سبيل المثال، قد يستبدل تغيير تأثير Spin مُخصَّص إلى Fade سلوك التدوير بسلوكيات تعيين وفلتر. افحص المجموعة مرة أخرى بعد تغيير النموذج المسبق أو النوع الفرعي. يمكن أن يؤدي مسح سلوكيات النموذج المسبق أيضًا إلى إزالة عمليات الرؤية أو التهيئة التي يحتاجها النموذج المسبق. تستخدم الأمثلة الشكل المرئي وتستبدل السلوكيات؛ لا تعيد بناء كل تنفيذ للنموذج المسبق.

## **توافق الصيغ**

لا يضمن حفظ شجرة السلوكيات تماثل التشغيل في كل عارض أو مُصدِّر. افحص البيانات المحفوظة والناتج المرسوم بشكل منفصل.

| الصيغة أو الإخراج | ما يجب التحقق منه |
| --- | --- |
| PPTX | استخدمها كالصيغة الأساسية لهذه الأمثلة. أعد فتحها للتحقق من شجرة السلوكيات القابلة للتحرير، ثم اختبر التشغيل في نسخة PowerPoint المستهدفة. |
| PPT | قد يختلف تمثيل الثنائي legacy عن PPTX. اختبر دورة حفظ‑إعادة فتح منفصلة وتشغيل؛ لا تستنتج دعم جميع التركيبات المخصَّصة من نجاح PPTX فقط. |
| PDF، PNG، JPEG، وصور شرائح ثابتة أخرى | تحتوي على تمثيل شريحة ثابت، لا خط زمني قابل للتشغيل أو إطار نهائي للرسوم المتحركة مضمون. |
| [HTML5](/slides/ar/python-net/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يتم تمكين تحريك الشكل في خيارات التصدير. اختبر التركيبات المخصَّصة في المتصفح. |
| [GIF متحرك](/slides/ar/python-net/convert-powerpoint-to-animated-gif/) | يخزن إطارات مُصوَّرة، لا سلوكيات قابلة للتحرير أو تفاعلات نقر. افحص الحركة الفعلية المرسومة. |
| [فيديو](/slides/ar/python-net/convert-powerpoint-to-video/) | يرسم إطارات الرسوم المتحركة ويُرمّزها كفيديو. الدعم محدود إلى [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/python-net/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تتحول الأوامر والأحداث التفاعلية إلى خط زمني قابل للتحرير. |

## **الأسئلة الشائعة**

**لماذا يحتوي التأثير على سلوكيات قبل أن أضيف أي شيء؟**

قد تُنشئ عملية إنشاء تأثير مسبق عملياته الأساسية. افحصها قبل اتخاذ قرار إما توسيع النموذج المسبق أو استبدال سلوكياته.

**هل يجعل نقل سلوك إلى البداية تشغيله أولًا؟**

ليس بالضرورة. ترتيب المجموعة ليس بديلاً عن التوقيت. تحقق من التأخيرات، المدد، والتفاعلات بين العمليات على الخاصية نفسها.

**لماذا لا يحتوي أمر النهاية على نقاط؟**

يمثّل نهاية المسار ولا يحتاج إلى إحداثيات. تحقق من مصفوفة نقاط `None` عند فحص مسار مقرأ من ملف.

**هل يكفي جولة حفظ‑إعادة فتح ناجحة لتأكيد التشغيل؟**

لا. تؤكد إعادة الفتح حفظ الخصائص التي فحصتها. اختبر مشغل عرض الشرائح أو تصدير الرسوم المتحركة بشكل منفصل لتأكيد سلوكه البصري.