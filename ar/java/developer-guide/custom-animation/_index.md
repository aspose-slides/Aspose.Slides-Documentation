---
title: إنشاء وتعديل سلوكيات الرسوم المتحركة المخصصة في Java
linktitle: الرسوم المتحركة المخصصة
type: docs
weight: 151
url: /ar/java/custom-animation/
keywords:
- الرسوم المتحركة المخصصة
- سلوك الرسوم المتحركة
- مسار الحركة
- PowerPoint
- عرض تقديمي
- Java
- Aspose.Slides
description: "إنشاء، فحص، وتعديل سلوكيات الرسوم المتحركة المخصصة ومسارات الحركة القابلة للتحرير في عروض PowerPoint باستخدام Aspose.Slides for Java."
---
## **نظرة عامة**

السلوكيات المخصصة للرسوم المتحركة تسمح لك بالتحكم في عمليات فردية داخل تأثير الرسوم المتحركة، مثل تغيير اللون، دوران الشكل، أو اتباع مسار حركة قابل للتحرير. يوضح هذا الدليل كيفية إنشاء السلوكيات ودمجها، وتكوين توقيتها، وفحص وتعديل الرسوم المتحركة الحالية، والتحقق من بقاء خصائصها بعد حفظ وإعادة فتح العرض التقديمي.

للتعرف على التأثيرات المسبقة ومحفزات النقر، راجع [رسوم متحركة الشكل](/slides/ar/java/shape-animation/).

## **فهم نموذج الرسوم المتحركة**

يتم تنظيم الرسوم المتحركة كـ **Timeline → Sequence → Effect → Behaviors**:

- الطريقة [getTimeline](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getTimeline--) تُعيد جدول زمني للشرائح، والذي يحتوي على السلسلة الرئيسية والسلاسل التفاعلية.
- تُحتوي [ISequence](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/) على تأثيرات، وقد تستهدف أشكالًا مختلفة.
- تُحدد [IEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/) شكل الهدف، الإعداد المسبق، النوع الفرعي، وتوقيت التأثير.
- المجموعة التي تُرجعها [IEffect.getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) تحتوي على العمليات التي تُنفّذ التأثير: تغيير اللون، التحريك، الدوران، ضبط خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [ISequence.addEffect](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) لإنشاء تأثير والوصول إلى مجموعة [getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--). يمكن للإعداد المسبق ملء هذه المجموعة تلقائيًا. احفظ عملياته عند توسيع الإعداد المسبق، أو استخدم [clear](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#clear--) عند استبدالها عمدًا.

[IBehaviorFactory](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/) تُنشئ الأنواع الثمانية للسلوكيات الموضحة أدناه. يتم شرح الحركة في [Build a Motion Path](#build-a-motion-path). يحتوي كل مقطع شفرة على الاستيرادات الخاصة به؛ ضع عبارات التنفيذ داخل طريقة. تُشير أمثلة التحرير اللاحقة إلى ملف الإخراج الذي تُستخدمه.

### **دوران**

استخدم [createRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) لإنشاء دوران. تُحدد [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getBy--) زاوية نسبية بالدرجات؛ تُحدد [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getFrom--) و[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getTo--) نقاط النهاية.

يبدأ المثال بتأثير Spin، يستبدل عملياته الخاصة بالإعداد المسبق بسلوك دوران واحد، ويُعطي هذا السلوك مدة ثانيتين. زاوية نسبية مقدارها 90 درجة تمثل ربع دورة من توجيه الشكل الابتدائي، لذا لا يلزم تحديد زاوية بدء صريحة.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` يحتوي على شكل واحد وسلوك دوران واحد. تُستخدم المجموعة، التوقيت، وأمثلة تحرير الدوران أدناه هذا الملف.

### **تحجيم**

استخدم [createScaleEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) مع نسب X/Y: تُصفّف [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getFrom--) و[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getTo--) حجم البداية والنهاية، بينما تُصفّف [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getBy--) تغييرًا نسبيًا. هنا، 100 تعني الحجم الأصلي.

ينمو المثال البعدين من 100% إلى 125% خلال ثانيتين. استخدام نسب أفقية ورأسية متساوية يحافظ على نسب الشكل؛ النسب المختلفة ستمدد بعدًا أكثر من الآخر.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new Point2D.Float(100, 100));
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **لون**

اختر طريقة interpolating PowerPoint بين ألوان التعبئة [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getFrom--) و[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getTo--) باستخدام [IColorEffect.setColorSpace](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setColorSpace-int-). [ColorSpace.RGB](https://reference.aspose.com/slides/java/com.aspose.slides/colorspace/#RGB) يُدخل القنوات الحمراء والخضراء والزرقاء. HSL يستخدم الصبغة، التشبع، والإضاءة. بالنسبة إلى HSL، يحدد [IColorEffect.setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setDirection-int-) المسار [clockwise or counterclockwise](https://reference.aspose.com/slides/java/com.aspose.slides/colordirection/) حول عجلة الصبغة. كلا الاتجاهين ينتقلان من اللون الابتدائي إلى اللون النهائي بينما يبقى الشكل في مكانه.

يستخدم المثال [createColorEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createColorEffect--) لتحريك تعبئة ثلاثة مستطيلات من الأحمر إلى الأزرق. يبدأ الثلاثة معًا وتستمر لمدة ست ثوانٍ.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لبدء العرض. راقب التعبئات في منتصف الانتقال. المستطيل RGB يمر عبر أرجواني داكن، مستطيل HSL باتجاه عقرب الساعة عبر أخضر، ومستطيل HSL باتجاه عكس عقرب الساعة عبر أرجواني ساطع.

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **مرشح**

استخدم [createFilterEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) لتحديد مسح. تُحدد [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getType--)، [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getSubtype--)، و[getReveal](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getReveal--) الفلتر، الاتجاه، وما إذا كان يجب إظهار أو إخفاء الشكل.

يُكوّن هذا المثال مسحًا مدته ثانيتان يكشف الشكل باستخدام النوع الفرعي باتجاه اليمين. تنتمي إعدادات الفلتر إلى السلوك داخل التأثير، لذا تُكوَّن بعد إزالة عمليات الإعداد المسبق الأصلية.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **خاصية**

استخدم [createPropertyEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) لتحريك الشفافية. تُفسَّر [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getFrom--)، [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getTo--)، و[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getBy--) كسلاسل نصية باستخدام [getValueType](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getValueType--) و[getCalcMode](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getCalcMode--). اختر نقاط النهاية أو إزاحة نسبية بدلاً من تعيين الثلاثة جميعًا دون تمييز.

في هذا المثال، الخاصية المختارة هي الشفافية، والسلاسل الرقمية تمثل تغييرًا من شفافية 25% إلى شفافية كاملة. يصف الاستيفاء الخطي تغييرًا تدريجيًا بين تلك القيم. عند تكييف المثال لخاصية أخرى، اختر نوع قيمة وقيم نقطية مناسبة لتلك الخاصية.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **تعيين**

استخدم [createSetEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createSetEffect--) لتعيين الظهور عبر [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iseteffect/#getTo--). سلوك التعيين لا يُجري استيفاءً بين نقطتي النهاية.

يختار المثال خاصية الظهور ويُعيّن السلسلة `visible` عند تشغيل السلوك. المستطيل مرئي بالفعل في هذا العرض التقديمي البسيط، لذا قد لا يُظهر التعيين تغييرًا مرئيًا واضحًا بمفرده. تُعد هذه العملية مفيدة كجزء من تأثير أكبر يتحكم أيضًا في توقيت إخفاء أو إظهار الشكل.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **أمر**

استخدم [createCommandEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) و‑ configure [getType](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getType--), [getCommandString](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getCommandString--), و[getShapeTarget](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getShapeTarget--). ضع تسجيل صوتي بصيغة WAV باسم `sample.wav` في دليل العمل. يدمجه هذا المثال باستخدام [addAudioFrameEmbedded](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) ويُلحق أمر تشغيل بإطار الصوت.

إطار الصوت هو كل من هدف التأثير وهدف الأمر. يربط هذا طلب التشغيل بالتسجيل المدمج؛ السلسلة الأمرية وحدها لا تُحدِّد أي كائن وسائط يجب التحكم فيه. يُكوَّن التأثير للبدء عند النقر أثناء عرض الشرائح.

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

يخزن الحفظ الأمر في `command.pptx`؛ لا يتم تشغيل التسجيل. يتطلب التشغيل مشغل عرض شرائح يدعم الأمر وهدف وسائطه.

## **إدارة مجموعة السلوكيات**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) تدعم [add](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-), [insert](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-), [remove](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-), و[removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#removeAt-int-). يفتح هذا المثال `rotation.pptx`، يضيف تحجيمًا، يضعه قبل الدوران، ثم يزيل الدوران. يغيّر إزالة وإعادة إدخال نفس الكائن موقعه المخزن دون إنشاء نسخة.

تغيّر تسلسل التعديلات المجموعة من دوران‑تحجيم إلى تحجيم‑دوران، ثم إلى تحجيم فقط. تشير الفهارس إلى المجموعة الحالية، لذا يستخدم الإزالة فهرس الدوران الجديد بعد إعادة الترتيب. يؤكد التعداد النهائي أي سلوك سيتم حفظه.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

الناتج هو `ScaleEffect`: يبقى فقط التحجيم. لا يُحدد ترتيب المجموعة بذاته جدولة السلوكيات واحدًا بعد الآخر. احذف المجموعة فقط عند استبدال جميع عملياتها.

## **تهيئة توقيت السلوك**

[IBehavior.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getTiming--) يُظهر [ITiming](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/)، بصورة مستقلة عن [IEffect.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getTiming--). يحدد توقيت التأثير الجدولة للتأثير المُحيط؛ يصف توقيت السلوك عملية داخل ذلك التأثير.

### **تعيين المدة، التأخير، التكرار، والتسارع**

افتح `rotation.pptx` وحدد المدة ([getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDuration--)) وتأخير المشغل ([getTriggerDelayTime](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getTriggerDelayTime--)) بالثواني، ثم اضبط عدد التكرارات عبر [setRepeatCount](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#setRepeatCount-float-). [getAccelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAccelerate--) و[getDecelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDecelerate--) هما كسور من المدة؛ حافظ على مجموعهما لا يتجاوز 1.

ملف الإدخال هو نفس الملف المُنشأ في مثال الدوران، حيث يُعرف أن السلوك الأول هو دوران. يغيّر هذا المثال توقيت ذلك السلوك فقط؛ يظل زاوية الـ 90 درجة دون تغيير. الحفاظ على الفصل بين الزاوية والتوقيت يُسهل تعديل السرعة دون إعادة بناء الرسوم المتحركة.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

يستخدم السلوك مدة ثانيتين، وتأخيرًا نصف ثانية، وعدد تكرارات يساوي 3. تُستَخدم أول 20% وآخر 20% من مدته للتسارع وإبطاء الحركة.

تتضمن سياسات التكرار الأخرى [getRepeatDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatDuration--), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilEndSlide--), و[getRepeatUntilNextClick](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilNextClick--); اختر سياسةً واحدةً بدلاً من تمكينها جميعًا. يُشغل [getAutoReverse](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAutoReverse--) الرسوم المتحركة عكسيًا بعد المرور الأمامي. ينطبق التسارع والإبطاء على التغييرات المستمرة، وليس على الإسنادات أو الأوامر المتقطعة.

## **إنشاء مسار حركة**

استخدم [createMotionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) لإنشاء حركة. تُصفّف [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getFrom--), [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getTo--), و[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getBy--) إحداثيات أو إزاحات بنسية مئوية. لإنشاء مسار قابل للتحرير، أنشئ كائنًا من نوع [MotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/motionpath/) وعيّنه عبر [IMotionEffect.setPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-). تُخزن [IMotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/) أوامر المسار.

[MotionCommandPathType](https://reference.aspose.com/slides/java/com.aspose.slides/motioncommandpathtype/) يحدِّد العملية:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | تعيين موضع البداية. |
| LineTo | One | التحرك على مقطع مستقيم إلى نقطته النهائية. |
| CurveTo | Three | اتباع منحنى مكعب يُحدَّد بنقطتي تحكم ونقطة نهائية. |
| CloseLoop | None | العودة إلى موضع البداية. |
| End | None | إنهاء المسار. |

[MotionPathPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/motionpathpointstype/) يصف خصائص تحرير النقاط، مثل الزوايا الحادة أو السلسة. لا يحل محل نوع الأمر. استخدم نوع نقطة المنحنى لمثال المنحنى أدناه، ونوع نقطة الزاوية للقطاعات المستقيمة.

إحداثيات المسار مُطابقة لأبعاد الشريحة: إزاحة X مقدارها 0.25 تمثل ربع عرض الشريحة، ليست 0.25 نقطة. Y الموجبة تتجه إلى الأسفل. الأوامر المطلقة تُحدِّد مواضعًا في نظام إحداثيات المسار؛ الأوامر النسبية تُحدِّد إزاحات من الموضع الحالي. يختلف ذلك عن [getOrigin](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getOrigin--) الذي يختار إطار مرجعي للمسار، و[getPathEditMode](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getPathEditMode--) الذي يتحكم في طريقة تحرك المسار عندما يتحرك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بداية، مقطع مستقيم واحد، وأمر النهاية. يأخذ [IMotionPath.add](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#add-int-java.awt.geom.Point2D.Float---int-boolean-) نوع الأمر، نقاطه، نوع النقطة، وعلم إحداثيات نسبية.

يُنشئ الأمر الأولي (0, 0)، وتنتهي الخط إلى (0.25, 0) مما يضيف إزاحة أفقية قدرها ربع عرض الشريحة. لا يحتوي أمر النهاية على نقاط إحداثية. بمجرد تعيين المسار، يضيف سلوك الحركة إلى التأثير ويربط هذا المسار بالمستطيل.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new Point2D.Float[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` يحتوي على سلوك حركة واحد بثلاث أوامر مسار. تُستخدم أمثلة تحرير الملفات التالية هذا الهيكل المعروف.

### **مقارنة الإحداثيات المطلقة والنسبية**

هذان كائكان مسار يصفان نفس المسار. الأمر المطلق ينتهي عند (0.3, 0.1)؛ الأمر النسبي يضيف (0.1, 0.1) إلى الموضع الحالي، (0.2, 0).

كلا المسارين يبدآن من نفس الموضع. بالنسبة إلى الخط النسبي، أضف إزاحات X وY إلى الموضع الحالي للحصول على نقطة النهاية؛ بالنسبة إلى الخط المطلق، اقرأ نقطة النهاية مباشرة. تبديل العلم دون تحويل الإحداثيات سيؤدي إلى وصف مسار مختلف.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

عيّن أي من المسارين إلى سلوك حركة لاستخدامه في عرض تقديمي. تُحدِّد الوسيطة البوليانية الأخيرة الإحداثيات النسبية لذلك الأمر.

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى مكعب. قدِّم نقطتي التحكم أولًا، ثم نقطة النهاية.

الموضع الابتدائي يُقدَّم بالأمر السابق. تشكِّل النقطتان الأوليتان المنحنى، بينما النقطة الثالثة هي وجهته؛ ليست ثلاث وجهات متتابعة. يضمن تحديث نوع الأمر، نوع تحرير النقطة، ومصفوفة النقاط معًا احتفاظ القطعة باتساق الهندسة الجديدة.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.1f, 0), new Point2D.Float(0.2f, 0.1f), new Point2D.Float(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ الآن يُعرِّف الأمر الأوسط منحنى.

<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*الخط الأصلي ينتهي عند (0.25, 0). الاستبدال المنحني يستخدم نقطتي تحكم (0.1, 0) و(0.2, 0.1)، ثم ينتهي عند (0.3, 0.1). الأمر السابق يوفِّر البداية؛ نقاط التحكم ليست وجهات متتابعة.*
<!-- visual-explanation:custom-animation:end -->

## **فحص وتحرير مسار محفوظ**

كل [IMotionCmdPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/) يُظهر [getPoints](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPoints--), [getCommandType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getCommandType--), [getPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPointsType--), و[isRelative](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#isRelative--). تستخدم الأمثلة التالية المسار الثلاثي الأوامر المعروف في `motion.pptx`. بالنسبة إلى إدخال عشوائي، حدِّد التأثير المقصود وتحقق من أنواع الأوامر وعدد النقاط قبل التحرير حسب الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. لا تحتاج أوامر النهاية وإغلاق الحلقة إلى نقاط، لذا احرص على إمكانية وجود مصفوفة نقاط null.

تُظهر النتيجة كل نوع أمر رقمي مع علم الإحداثيات النسبية قبل سرد نقاطه. يتيح لك ذلك التفريق بين نقطة نهائية وإزاحة قبل تعديل المسار. يُظهر المنحنى ثلاث نقاط، بينما يُظهر الخط المستقيم في هذا الملف نقطة واحدة فقط.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (Point2D.Float point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

تحتوي القائمة على نقطة بداية، خط مطلق ينتهي عند (0.25, 0)، وأمر انتهاء.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لتحريك نقطة النهاية.

في ملف الإدخال، الفهرس 0 هو الأمر الابتدائي والفهرس 1 هو الخط. استبدال النقطة الوحيدة للخط يغيّر وجهته دون تغيير نوع الأمر أو توقيته أو موقعه في المجموعة. لأن الأمر يستخدم إحداثيات مطلقة، تُحدِّد الزوج الجديد موضعًا وليس إزاحة مضافة.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

الخط في `motion-endpoint.pptx` ينتهي عند (0.4, 0.1)؛ الملف الأصلي لم يتغير.

### **استبدال جزء**

استخدم [insert](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#insert-int-int-java.awt.geom.Point2D.Float---int-boolean-) و[removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#removeAt-int-) لاستبدال الخط في `motion.pptx`. يدفع الإدراج الخط القديم إلى الفهرس 2.

يوضح هذا استبدال كائن الأمر بدلاً من تحرير إحداثياته الحالية. بعد الإدراج، تحتوي المجموعة مؤقتًا على الأمر الابتدائي، الخط الجديد، الخط القديم، وأمر النهاية. يزيل حذف الفهرس 2 الخط القديم ويترك المسار الجديد في مكانه.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المسار المحفوظ لا يزال يحتوي على ثلاثة أوامر، مع الخط الجديد ينتهي عند (0.2, 0.1) وأمر النهاية في الأخير.

## **تعديل والتحقق من سلوك موجود**

عند عدم معرفة فهرس السلوك، حدده حسب النوع. يفتح هذا المثال `rotation.pptx`، يجد [IRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

يسمح الفحص بالنوع لتخطي السلوكيات التي ليست دورانات. القراءة الثانية تُحمِّل الملف المحفوظ في كائن عرض تقديمي منفصل، لذا تتحقق المقارنة من البيانات المستمرة وليس من القيمة التي لا تزال في الذاكرة. لا يزال هذا المثال يفترض أن التأثير المعروف هو الأول في السلسلة الرئيسية؛ لا يضمن اختيار سلوك حسب النوع العثور على التأثير الصحيح في عرض تقديمي عشوائي.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

الناتج هو `Rotation preserved: true`. طبِّق نمط الفحص نفسه على سلوكيات أخرى. للتحقق الكامل من الحفظ، قارن شكل الهدف، التأثير، أنواع السلوكيات وترتيبها، التوقيت، وأوامر المسار. استخدم تسامحًا رقميًا للقيم العائمة. لعرض تقديمي يحتوي على تخطيط رسوم متحركة غير معروف، راجع [Read Shape Animations](/slides/ar/java/shape-animation/#read-shape-animations) لاستعراض السلاسل الرئيسية والتفاعلية.

## **ترتيب السلوكيات، الإعدادات المسبقة، والتشغيل**

الترتيب في [IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) هو ترتيب التخزين لعمليات التأثير. ليس قائمة تشغيلٍ تجعل كل سلوك ينتظر تلقائيًا السلوك السابق. يحدد التوقيت والتأثير المُحيط الجدولة. يمكن للسلوكيات التداخل، وقد تتفاعل العمليات على نفس الخاصية عبر [getAdditive](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAdditive--) و[getAccumulate](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAccumulate--). لا تستخدم إعادة ترتيب المجموعة وحده لجدولة “تحريك، ثم دوران”؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [رسوم متحركة الشكل](/slides/ar/java/shape-animation/).

يصف [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getType--) و[getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getSubtype--) للتأثير إعداداته المسبقة. لا يُعدان وصفًا كاملاً لشجرة سلوكيات مُعدَّلة. اختر الإعداد المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يُعيد تغيير الإعداد المسبق بناء المجموعة ويُزيل عملياتك المخصصة. على سبيل المثال، قد يستبدل تغيير تأثير Spin المخصص إلى Fade سلوك الدوران بـ سلوكيات تعيين ومرشح. افحص المجموعة مرة أخرى بعد تغيير إعداد مسبق أو نوع فرعي. قد يؤدي مسح سلوكيات الإعداد المسبق أيضًا إلى إزالة عمليات الرؤية أو التهيئة التي يحتاجها الإعداد المسبق. تُظهر الأمثلة صراحةً أشكالًا مرئية وتستبدل السلوكيات؛ لا تُعيد بناء تنفيذ كل إعداد مسبق.

## **توافق الصيغ**

شجرة سلوكيات مُحافظة لا تضمن تشغيلًا متطابقًا في كل عارض أو مُصدِّر. تحقق من البيانات المحفوظة والإخراج المرسوم بشكل منفصل.

| الصيغة أو المخرجات | ما الذي يجب التحقق منه |
| --- | --- |
| PPTX | استخدمه كالصيغة الأساسية لهذه الأمثلة. أعد فتحه للتحقق من شجرة السلوكيات القابلة للتحرير، ثم تحقق من التشغيل في نسخة PowerPoint المقصودة. |
| PPT | قد تختلف التمثيلات الثنائية القديمة عن PPTX. اختبر دورة حفظ‑إعادة فتح منفصلة وتشغيل؛ لا تستنتج دعم كل تركيبة مخصصة بناءً على نجاح إخراج PPTX فقط. |
| PDF, PNG, JPEG, وغيرها من صور الشرائح الثابتة | تحتوي على تمثيل ثابت للشرائح، وليس جدولة سلوكيات قابلة للتشغيل أو إطار نهائي للرسوم المتحركة مضمون. |
| [HTML5](/slides/ar/java/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يُفعَّل رسوم متحركة الشكل في خيارات التصدير. اختبر التركيبات المخصصة في المتصفح. |
| [Animated GIF](/slides/ar/java/convert-powerpoint-to-animated-gif/) | يخزن الإطارات المرسومة، وليس السلوكيات القابلة للتحرير أو التفاعل عند النقر. تحقق من الحركة المرسومة فعليًا. |
| [Video](/slides/ar/java/convert-powerpoint-to-video/) | يرسم إطارات الرسوم المتحركة ويحوِّلها إلى فيديو. يقتصر الدعم على [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/java/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تُصبح الأوامر والأحداث التفاعلية جدولًا زمنيًا قابلًا للتحرير. |

## **الأسئلة المتكررة**

**لماذا يحتوي التأثير على سلوكيات قبل أن أضيف أي شيء؟**

إنشاء تأثير مُسبق قد يُنشئ عملياته الأساسية. افحصها قبل اتخاذ قرار إما بتمديد الإعداد المسبق أو استبدال سلوكياته.

**هل يجعل نقل سلوك إلى البداية تشغيله أولًا؟**

ليس بالضرورة. ترتيب المجموعة ليس بديلاً للتوقيت. تحقق من التأخيرات، المدد، والتفاعلات بين العمليات على نفس الخاصية.

**لماذا لا يحتوي أمر النهاية على نقاط؟**

إنه يُشير إلى نهاية المسار ولا يحتاج إحداثيات. تحقق من وجود مصفوفة نقاط null عند فحص مسار مأخوذ من ملف.

**هل يكفي نجاح دورة حفظ‑إعادة فتح لتأكيد التشغيل؟**

لا. يؤكد فتح الملف مرة أخرى حفظ الخصائص التي فحصتها. اختبر مشغل عرض الشرائح أو التصدير المتحرك بشكل منفصل لتأكيد سلوكه البصري.