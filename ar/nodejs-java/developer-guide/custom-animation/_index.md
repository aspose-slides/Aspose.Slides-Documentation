---
title: إنشاء وتعديل سلوكيات الرسوم المتحركة المخصصة في JavaScript
linktitle: الرسوم المتحركة المخصصة
type: docs
weight: 151
url: /ar/nodejs-java/custom-animation/
keywords:
- رسوم متحركة مخصصة
- سلوك الرسوم المتحركة
- مسار الحركة
- PowerPoint
- عرض تقديمي
- Node.js
- JavaScript
- Aspose.Slides
description: "إنشاء وفحص وتعديل سلوكيات الرسوم المتحركة المخصصة ومسارات الحركة القابلة للتحرير في عروض PowerPoint باستخدام Aspose.Slides لـ Node.js عبر Java."
---
## **نظرة عامة**

تسمح لك سلوكيات الرسوم المتحركة المخصصة بالتحكم في العمليات الفردية داخل تأثير الرسوم المتحركة، مثل تغيير اللون، أو تدوير الشكل، أو اتباع مسار حركة قابل للتحرير. يوضح هذا الدليل طريقة إنشاء السلوكيات ودمجها، وتكوين توقيتها، وفحص وتعديل الرسوم المتحركة الموجودة، والتحقق من بقاء خصائصها بعد حفظ وإعادة فتح العرض التقديمي.

للأffects المسبقة ومشغلات النقر، راجع [رسوم متحركة للأشكال](/slides/ar/nodejs-java/shape-animation/).

## **فهم نموذج الرسوم المتحركة**

يتم تنظيم الرسوم المتحركة كـ **Timeline → Sequence → Effect → Behaviors**:

- طريقة [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) تُرجع المخطط الزمني للشفرة، والذي يحتوي على المتسلسلة الرئيسية والمتسلسلات التفاعلية.
- الـ [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) يحتوي على التأثيرات، وقد يستهدف أشكالًا مختلفة.
- الـ [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) يحدد الشكل المستهدف، والإعداد المسبق، والنوع الفرعي، وتوقيت التأثير.
- المجموعة التي تُرجعها [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) تحتوي على العمليات التي تنفذ التأثير: تغيير اللون، التحريك، الدوران، تعيين خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) لإنشاء تأثير والوصول إلى مجموعة [getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors). يمكن أن يملأ الإعداد المسبق هذه المجموعة تلقائيًا. احتفظ بعملياتها عند توسيع الإعداد المسبق، أو استخدم [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) عندما تستبدلها عمدًا.

[BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) يُنشئ ثمانية أنواع سلوك موضّحة أدناه. يتم تغطية الحركة في [إنشاء مسار حركة](#build-a-motion-path). كل مثال يتضمن استيرادات الوحدة الخاصة به ويمكن تشغيله كسكربت Node.js مع حزم `aspose.slides.via.java` و `java` مُثبتة. شغّل أمثلة إنشاء الملفات قبل الأمثلة التي تقرأ مخرجاتها. توضح أمثلة التحرير اللاحقة أي ملف خروج تستخدمه.

### **دوران**

استخدم [createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) لإنشاء دوران. تحدد [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) زاوية نسبية بالدرجات؛ وتحدد [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) و [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) نقاط البداية والنهاية.

يبدأ المثال بتأثير Spin، يستبدل عمليات الإعداد المسبق بسلوك دوران واحد، ويعطي هذا السلوك مدة قدرها ثانيتان. تعبر زاوية نسبية قدرها 90 درجة عن ربع دورة من توجيه الشكل الابتدائي، لذلك لا يلزم زاوية بدء صريحة.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` يحتوي على شكل واحد وسلوك دوران واحد. تُستخدم المجموعة، والتوقيت، وأمثلة تحرير الدوران أدناه هذا الملف.

### **تحجيم**

استخدم [createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) مع نسب X/Y: تصف [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) و [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) الحجم الابتدائي والنهائي، بينما تصف [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) تغيّرًا نسبيًا. هنا، 100 تعني الحجم الأصلي.

ينمّي المثال البعدين من 100 % إلى 125 % خلال ثانيتين. الحفاظ على نسب أفقية ورأسية متساوية يحافظ على تناسب الشكل؛ النسب المختلفة ستمدد بُعدًا أكثر من الآخر.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **لون**

اختر طريقة PowerPoint لتقريب بين ألوان التعبئة [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) و [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) باستخدام [ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) يُقرب القنوات الحمراء والخضراء والزرقاء. يستخدم HSL درجة اللون، التشبع، والسطوع. بالنسبة إلى HSL، يحدد [ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection) المسار [مع عقارب الساعة أو عكسها](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) حول عجلة اللون. كلا الاتجاهين ينتقلان من اللون الابتدائي إلى اللون النهائي بينما يبقى الشكل في مكانه.

يستخدم المثال [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) لتحريك تعبئة ثلاث مستطيلات من الأحمر إلى الأزرق. تبدأ المستطيلات الثلاثة معًا وتستمر لمدة ست ثوانٍ.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لبدء العرض. راقب التعبئة في منتصف الانتقال. يمر المستطيل RGB عبر اللون الأرجواني الداكن، والمستطيل HSL مع عقارب الساعة عبر الأخضر، والمستطيل HSL عكس عقارب الساعة عبر الماجنتا الفاتحة.

![ثلاثة مستطيلات تتغيّر من الأحمر إلى الأزرق في PowerPoint عبر اللون الأرجواني الداكن، الأخضر، والماجنتا على التوالي.](color-spaces.gif)

### **تصفية**

استخدم [createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) لتحديد مسح. تحدد [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType)، و [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype)، و [getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) الفلتر، والاتجاه، وما إذا كان سيتم إظهار أو إخفاء الشكل.

يضبط هذا المثال مسحًا لمدة ثانيتين يكشف الشكل باستخدام نوع فرعي للاتجاه إلى اليمين. إعدادات الفلتر تنتمي إلى السلوك داخل التأثير، لذا يتم تكوينها بعد إزالة عمليات الإعداد المسبق الأصلية.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **خاصية**

استخدم [createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) لتحريك الشفافية. تُفسَّر السلاسل النصية في [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom)، [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo)، و [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) باستخدام [getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) و [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode). اختر نقاط النهاية أو إزاحة نسبية بدلاً من ضبط الثلاثة جميعًا دون تمييز.

هنا، الخاصية المختارة هي الشفافية، وتمثل السلاسل الرقمية تغيرًا من شفافية 25 % إلى شفافية كاملة. يصف التقريب الخطي تغيرًا تدريجيًا بين تلك القيم. عند تعديل هذا المثال إلى خاصية أخرى، اختر نوع قيمة وقيم نهائية مناسبة لتلك الخاصية.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **تعيين**

استخدم [createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) لتعيين الرؤية عبر [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo). سلوك التعيين لا يُقرب بين نقاط النهاية.

يختار المثال خاصية الرؤية ويعيّن السلسلة النصية `visible` عند تشغيل السلوك. الشكل المستطيل مرئي بالفعل في هذا العرض البسيط، لذا قد لا ينتج عن التعيين تغيرًا مرئيًا واضحًا بمفرده. تكون هذه العملية مفيدة كجزء من تأثير أكبر يتحكم أيضًا في توقيت إخفاء أو إظهار الشكل.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **أمر**

استخدم [createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) واضبط [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType)، و [getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString)، و [getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget). ضع ملف تسجيل WAV باسم `sample.wav` في دليل العمل. يدمج هذا المثال التسجيل باستخدام [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) ويربط أمر تشغيل بإطار الصوت.

يُعد إطار الصوت كلًا من هدف التأثير وهدف الأمر. يربط هذا طلب التشغيل بالتسجيل المُدمج؛ السلسلة النصية للأمر وحدها لا تحدد كائن الوسائط الذي يجب التحكم فيه. يُضبط التأثير للبدء عند النقر أثناء عرض الشرائح.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

يُحفظ الأمر في `command.pptx`؛ ولا يتم تشغيل التسجيل. يتطلب التشغيل مشغٍّ للعرض يدعم الأمر وهدف الوسائط الخاص به.

## **إدارة مجموعة السلوكيات**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) تدعم [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add)، و [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert)، و [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove)، و [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt). يفتح هذا المثال `rotation.pptx`، يضيف تحجيمًا، ينقله قبل الدوران، ثم يزيل الدوران. إزالة وإعادة إدراج نفس الكائن يغيّر موقعه المخزن دون إنشاء نسخة.

تغيّر سلسلة التعديلات المجموعة من دوران‑تحجيم إلى تحجيم‑دوران، ثم إلى تحجيم فقط. تشير الفهارس إلى المجموعة الحالية، لذا يستخدم الإزالة الفهرس الجديد للدوران بعد إعادة الترتيب. تؤكد التعداد النهائي أي سلوك سيتم حفظه.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المخرج هو `ScaleEffect`: لا يبقى سوى التحجيم. لا يُحدد ترتيب المجموعة، بحد ذاته، جدولة السلوكيات واحدًا تلو الآخر. امسح المجموعة فقط عند استبدال جميع عملياتها.

## **تكوين توقيت السلوك**

[Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming) يُظهر [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/)، مستقلاً عن [Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming). يحدد توقيت التأثير جدولة التأثير المُحاط؛ توقيت السلوك يصف عملية داخل ذلك التأثير.

### **تحديد المدة، التأخير، التكرار، والتسارع**

افتح `rotation.pptx` واضبط المدة ([getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration)) وتأخير الزناد ([getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime)) بالثواني، ثم اضبط عدد التكرارات عبر [setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount). إن [getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) و [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) هما كسور من المدة؛ حافظ على مجموعهما لا يتجاوز 1.

الملف الإدخالي هو ذلك الذي تم إنشاؤه في مثال الدوران، حيث يُعرف أن السلوك الأول هو دوران. يغيّر هذا المثال توقيت ذلك السلوك فقط؛ وتظل زاوية 90 درجة كما هي. إبقاء الزاوية والتوقيت منفصلين يُسهل تعديل السرعة دون إعادة بناء الرسوم المتحركة.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

يستخدم السلوك مدة ثانيتين، تأخير نصف ثانية، وعدد تكرار 3. تُستَخدم أول 20 % وآخر 20 % من مدته للتسارع والتباطؤ.

تشمل سياسات التكرار الأخرى [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration)، و [getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide)، و [getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick)؛ اختر سياسةً واحدةً بدلاً من تفعيلها جميعًا معًا. يُعيد [getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) تشغيل الرسوم المتحركة إلى الخلف بعد المرور للأمام. يُطبق التسارع والتباطؤ على التغييرات المستمرة، وليس على التعيينات المتقطعة أو الأوامر.

## **إنشاء مسار حركة**

استخدم [createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) لإنشاء حركة. تصف [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom)، و [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo)، و [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) إحداثيات أو إزاحات تعتمد على النسب المئوية. لإنشاء مسار قابل للتحرير، أنشئ [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) واستخدمه مع [MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath). يخزن [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) أوامر المسار.

[MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) يختار العملية:

| الأمر | النقاط | المعنى |
| --- | --- | --- |
| MoveTo | واحدة | تعيين الموضع الابتدائي. |
| LineTo | واحدة | التحرك على قطعة مستقيمة إلى نقطتها النهائية. |
| CurveTo | ثلاث | اتباع منحنى مكعب يُحدَّد بنقطتي تحكم ونقطة النهاية. |
| CloseLoop | لا شيء | العودة إلى الموضع الابتدائي. |
| End | لا شيء | إنهاء المسار. |

[MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) يصف خصائص تحرير النقاط، مثل الزوايا أو النقاط الملساء. لا يحل محل نوع الأمر. استخدم نوع نقطة المنحنى لمثال المنحنى أدناه، ونوع نقطة الزاوية للقطع المستقيمة.

إحداثيات المسار مُطبعَة إلى أبعاد الشريحة: إزاحة X بنسبة 0.25 تمثّل ربع عرض الشريحة، لا 0.25 نقطة. Y الموجبة تتجه للأسفل. تحدد الأوامر المطلقة المواضع في نظام إحداثيات المسار؛ الأوامر النسبية تُحدّد إزاحات من الموضع الحالي. هذا منفصل عن [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin)، الذي يختار إطار مرجعي للمسار، و [getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode)، الذي يتحكم في كيفية تحرّك المسار عندما يتحرّك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بداية، قطعة مستقيمة واحدة، وأمر انتهاء. يأخذ [MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) نوع الأمر، نقاطه، نوع النقطة، وعَلَام إحداثيات نسبية.

يُنشئ الأمر الابتدائي (0, 0)، وتنتهي الخط إلى (0.25, 0)، مما يضيف إزاحة أفقية قدرها ربع عرض الشريحة. لا يحتوي أمر النهاية على نقاط إحداثية. بمجرد تعيين المسار، يربط إضافة سلوك الحركة إلى التأثير ذلك المسار بالمستطيل.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` يحتوي على سلوك حركة واحد مع ثلاثة أوامر مسار. تستخدم أمثلة تحرير الملفات التالية هذا الهيكل المعروف.

### **مقارنة الإحداثيات المطلقة والنسبية**

هذان الكائنان للمسار يصفان نفس المسار. ينتهي الأمر المطلق عند (0.3, 0.1)؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي، (0.2, 0).

يبدأ كلا المسارين من نفس الموضع. بالنسبة للخط النسبي، أضف إزاحات X و Y إلى الموضع الحالي للحصول على نقطة النهاية؛ بالنسبة للخط المطلق، اقرأ نقطة النهاية مباشرة. تغيير العلامة دون تحويل الإحداثيات سيصف مسارًا مختلفًا.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

عيّن أي من المسارين إلى سلوك حركة لاستخدامه في عرض تقديمي. يحدد المعامل البولياني النهائي الإحداثيات النسبية لذلك الأمر.

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى مكعب. قدّم نقطتي التحكم أولاً، ثم نقطة النهاية.

توفر الأمر السابق الموضع الابتدائي. تُشكّل النقطتان الأوليان المنحنى، بينما الثالثة هي الوجهة؛ ليست ثلاث وجهات متتابعة. يضمن تعديل نوع الأمر، ونوع تحرير النقاط، ومصفوفة النقاط معًا اتساق القطعة مع الهندسة الجديدة.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ الآن يُعرّف الأمر الأوسط منحنىً.

<!-- visual-explanation:custom-animation:start -->
[![المستقيم البرتقالي ينتهي عند .25,0؛ واستبداله المكعب الأزرق يستخدم نقطتي تحكم مُعَلَّمَتين وينتهي عند .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*الخط الأصلي ينتهي عند (0.25, 0). يستبدله المنحنى المكعب باستخدام نقطتي تحكم (0.1, 0) و (0.2, 0.1)، ثم ينتهي عند (0.3, 0.1). الأمر السابق يوفّر نقطة البدء؛ ونقاط التحكم ليست وجهات متتابعة.*
<!-- visual-explanation:custom-animation:end -->

## **فحص وتحرير مسار محفوظ**

كل [MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) يُظهر [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints)، و [getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType)، و [getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType)، و [isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative). تستخدم الأمثلة التالية المسار المكوّن من ثلاثة أوامر في `motion.pptx`. بالنسبة إلى مدخل عشوائي، حدّد التأثير المقصود وتحقق من أنواع الأوامر وعدد النقاط قبل التحرير حسب الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. لا تحتاج أوامر النهاية وإغلاق الحلقة إلى نقاط، لذا احرص على السماح بمصفوفة نقاط فارغة.

تُظهر النتيجة كل نوع أمر رقمي مع علم إحداثياته النسبية قبل سرد نقاطه. يُمكِّنك ذلك من تمييز نقطة النهاية عن إزاحة قبل تعديل المسار. سيعرض المنحنى ثلاث نقاط، في حين يعرض الخط المستقيم في هذا الملف نقطة واحدة فقط.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

تحتوي القائمة على نقطة بداية، وخط مطلق ينتهي عند (0.25, 0)، وأمر انتهاء.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لنقل نقطة نهايته.

في ملف الإدخال، الفهرس 0 هو الأمر الابتدائي والفهرس 1 هو الخط. استبدال النقطة الوحيدة للخط يغيّر وجهته دون تعديل نوع الأمر أو توقيته أو موقعه في المجموعة. نظرًا لاستخدام الأمر إحداثيات مطلقة، يُحدّد الزوج الجديد موضعًا وليس إزاحةً مضافة.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

الخط في `motion-endpoint.pptx` ينتهي عند (0.4, 0.1)؛ الملف الأصلي غير متغيّر.

### **استبدال قطعة**

استخدم [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) و [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) لاستبدال الخط في `motion.pptx`. يُزيح الإدراج الخط القديم إلى الفهرس 2.

يوضح هذا استبدال كائن الأمر بدلاً من تحرير إحداثياته الحالية. بعد الإدراج، تحتوي المجموعة مؤقتًا على الأمر الابتدائي، الخط الجديد، الخط القديم، وأمر النهاية. يُزيل `removeAt` الفهرس 2 الخط القديم ويترك المسار الجديد في مكانه.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المسار المحفوظ ما يزال يحتوي على ثلاثة أوامر، مع انتهاء الخط الجديد عند (0.2, 0.1) وأمر النهاية أخيرًا.

## **تعديل والتحقق من سلوك موجود**

عند عدم معرفة فهرس السلوك، حدده حسب النوع. يفتح هذا المثال `rotation.pptx`، يجد [RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

يسمح فحص النوع بتخطي السلوكيات التي ليست دورانًا. يقرأ التحميل الثاني الملف المحفوظ إلى كائن عرض تقديمي منفصل، لذا تتحقق المقارنة من البيانات المستمرة بدلاً من القيمة التي لا تزال في الذاكرة. لا يزال هذا المثال يفترض أن التأثير المعروف هو الأول في المتسلسلة الرئيسية؛ لا يضمن اختيار سلوك حسب النوع تحديد التأثير الصحيح في عرض تقديمي عشوائي.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

الناتج هو `Rotation preserved: true`. طبق نمط الفحص حسب النوع على سلوكيات أخرى. لإجراء فحص حفظ شامل، قارن الشكل المستهدف، التأثير، أنواع السلوكيات وترتيبها، التوقيت، وأوامر المسار. استخدم هامشًا رقميًا للقيم العائمة. لعروض تقديمية ذات تخطيط رسوم متحركة غير معروف، راجع [قراءة رسوم متحركة للأشكال](/slides/ar/nodejs-java/shape-animation/#read-shape-animations) لتصفح المتسلسلات الرئيسية والتفاعلية.

## **ترتيب السلوكيات، الإعدادات المسبقة، والتشغيل**

الترتيب في [BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) هو ترتيب التخزين لعمليات التأثير. لا يُعد ذلك قائمة تشغيل ينتظر كل سلوك تلقائيًا السلوك السابق. يحدد التوقيت والتأثير المُحَطّ جدول التنفيذ. يمكن للسلوكيات التداخل، وقد تتفاعل العمليات على نفس الخاصية عبر [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) و [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate). لا تُعيد فقط إعادة ترتيب المجموعة جدولة “تحريك ثم دوران”؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [رسوم متحركة للأشكال](/slides/ar/nodejs-java/shape-animation/).

يصف [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) و [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) للتأثير الإعداد المسبق. لا يمثلان وصفًا كاملاً لشجرة سلوكيات معدلة. اختر الإعداد المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يُعيد تغيير الإعداد المسبق بناء المجموعة ويزيل عملياتك المخصصة. على سبيل المثال، قد يُستبدل تأثير Spin المخصص بـ Fade ويستبدل سلوك الدوران بسلوكيات تعيين وتصفية. افحص المجموعة مرة أخرى بعد تغيير إعداد مسبق أو نوع فرعي. قد يُزيل مسح سلوكيات الإعداد المسبق أيضًا عمليات الرؤية أو التهيئة التي يحتاجها الإعداد المسبق. تستخدم الأمثلة صراحةً أشكالًا مرئية وتستبدل السلوكيات؛ لا تُعيد بناء تنفيذ كل إعداد مسبق.

## **توافق الصيغ**

شجرة سلوكيات محفوظة لا تضمن تشغيلًا متطابقًا في كل عارض أو مُصدِّر. تحقق من البيانات المحفوظة والمخرجات المُصدَّرة بشكل منفصل.

| الصيغة أو المخرجات | ما يجب التحقق منه |
| --- | --- |
| PPTX | استخدمه الصيغة الأساسية لهذه الأمثلة. أعد فتحه للتحقق من شجرة السلوكيات القابلة للتحرير، ثم اختبر التشغيل في نسخة PowerPoint المستهدفة. |
| PPT | قد تختلف تمثيلات الباينري القديمة عن PPTX. جرب دورة حفظ‑إعادة‑فتح منفصلة واختبر التشغيل؛ لا تستنتج دعم كل تركيبة مخصصة من نجاح مخرجات PPTX. |
| PDF, PNG, JPEG، وغيرها من صور الشرائح الثابتة | تحتوي على تمثيل ثابت للشرائح، لا على مسار سلوكيات قابل للتشغيل أو إطار نهائي للرسوم المتحركة. |
| [HTML5](/slides/ar/nodejs-java/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يتم تمكين رسوم متحركة الشكل في خيارات التصدير. جرّب تركيبات مخصصة في المتصفح. |
| [GIF متحرك](/slides/ar/nodejs-java/convert-powerpoint-to-animated-gif/) | يخزن إطارات مُصدَّرة، لا سلوكيات قابلة للتحرير أو تفاعلات نقر. تحقق من الحركة المُصدَّرة فعليًا. |
| [فيديو](/slides/ar/nodejs-java/convert-powerpoint-to-video/) | يُصدِّر إطارات الرسوم المتحركة ويضغطها كفيديو. الدعم محدود إلى [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تُصبح الأوامر والأحداث التفاعلية جدولًا زمنيًا قابلًا للتحرير. |

## **الأسئلة الشائعة**

**لماذا يحتوي التأثير على سلوكيات قبل أن أضيف أي منها؟**

إنشاء تأثير مُعد مسبقًا قد يُنشئ عملياته الأساسية. افحصها قبل اتخاذ قرار توسيع الإعداد المسبق أو استبدال سلوكياته.

**هل يجعل نقل سلوك إلى البداية تشغيله أولًا؟**

ليس بالضرورة. ترتيب المجموعة ليس بديلاً عن التوقيت. افحص التأخيرات، والمدة، وتفاعلات العمليات على نفس الخاصية.

**لماذا لا يحتوي أمر النهاية على نقاط؟**

يُشير إلى نهاية المسار ولا يحتاج إلى إحداثيات. تحقّق من مصفوفة نقاط فارغة عند فحص مسار مأخوذ من ملف.

**هل جولة حفظ‑إعادة‑فتح ناجحة كافية لتأكيد التشغيل؟**

لا. تؤكد إعادة الفتح حفظ الخصائص التي فحصتها. اختبر مشغٍّ للشرائح أو تصديرًا متحركًا منفصلًا لتأكيد سلوكه البصري.