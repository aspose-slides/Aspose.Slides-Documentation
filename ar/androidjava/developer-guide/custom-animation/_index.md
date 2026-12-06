---
title: إنشاء وتعديل سلوكيات الرسوم المتحركة المخصصة على Android
linktitle: الرسوم المتحركة المخصصة
type: docs
weight: 151
url: /ar/androidjava/custom-animation/
keywords:
- رسوم متحركة مخصصة
- سلوك الرسوم المتحركة
- مسار الحركة
- PowerPoint
- عرض تقديمي
- Android
- Java
- Aspose.Slides
description: "إنشاء وفحص وتعديل سلوكيات الرسوم المتحركة المخصصة ومسارات الحركة القابلة للتعديل في عروض PowerPoint باستخدام Aspose.Slides لـ Android عبر Java."
---
## **نظرة عامة**

تسمح سلوكيات الرسوم المتحركة المخصصة لك بالتحكم في عمليات فردية داخل تأثير الرسوم المتحركة، مثل تغيير اللون، أو تدوير الشكل، أو تتبع مسار حركة قابل للتعديل. يوضح هذا الدليل كيفية إنشاء السلوكيات ودمجها، وتكوين توقيتها، وفحص وتعديل الرسوم المتحركة الموجودة، والتحقق من بقاء خصائصها محفوظة بعد حفظ وإعادة فتح العرض التقديمي.

للأثار مسبقة التعريف ومشغلات النقر، راجع [رسوم متحركة للأشكال](/slides/ar/androidjava/shape-animation/).

## **فهم نموذج الرسوم المتحركة**

يتم تنظيم الرسوم المتحركة كـ **Timeline → Sequence → Effect → Behaviors**:

- الطريقة [getTimeline](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getTimeline--) تُعيد مخطط الشريحة الزمني، الذي يحتوي على السلسلة الرئيسية والسلاسل التفاعلية.
- الـ [ISequence](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/) يحتوي على تأثيرات، قد تستهدف أشكالًا مختلفة.
- الـ [IEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/) يحدد الشكل المستهدف، والإعداد المسبق، والنوع الفرعي، وتوقيت التأثير.
- المجموعة التي تُعيدها [IEffect.getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--) تحتوي على العمليات التي تُنفّذ التأثير: تغيير اللون، الحركة، الدوران، تعيين خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [ISequence.addEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) لإنشاء تأثير والوصول إلى مجموعة [getBehaviors](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getBehaviors--). يمكن للإعداد المسبق ملء هذه المجموعة تلقائيًا. احتفظ بعملياته عند توسيع الإعداد المسبق، أو استخدم [clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#clear--) عند استبدالها عمدًا.

[IBehaviorFactory](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/) تُنشئ ثمانية أنواع من السلوكيات الموضحة أدناه. يتم تغطية الحركة في [إنشاء مسار حركة](#build-a-motion-path). يتضمن كل مقطع استيراداته؛ ضع عبارات التنفيذ داخل طريقة. حالات التحرير لاحقًا تُشير إلى ملف الإخراج الذي تُستخدمه. على Android، استبدل أسماء ملفات العينة بمسارات كاملة في دليل يمكن للتطبيق الوصول إليه، مثل دليل ملفات تطبيقك.

### **دوران**

استخدم [createRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) لإنشاء دوران. تُحدّد [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getBy--) زاوية نسبية بالدرجات؛ وتُحدّد [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getFrom--) و[ getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/#getTo--) نقطتي البداية والنهاية.

يبدأ المثال بتأثير Spin، يستبدل عمليات الإعداد المسبق بسلوك دوران واحد، ويعطي هذا السلوك مدة ثانيتين. زاوية نسبية قدرها 90 درجة تُعبّر عن ربع دورة من توجيه الشكل الأصلي، لذا لا يُحتاج إلى زاوية بدء صريحة.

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

`rotation.pptx` يحتوي على شكل واحد وسلوك دوران واحد. تُستخدم المجموعة، والتوقيت، وأمثلة تعديل الدوران أدناه هذا الملف.

### **تحجيم**

استخدم [createScaleEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) بنسب X/Y: تُصفّـ[ getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getFrom--) و[ getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getTo--) الحجم الابتدائي والنهائي، بينما تُحدّد [getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iscaleeffect/#getBy--) تغييرًا نسبيًا. هنا، 100 تعني الحجم الأصلي.

ينمو المثال البُعدين من 100% إلى 125% خلال ثانيتين. يُحافظ استخدام نسب أفقية ورأسية متساوية على نسب الشكل؛ النسب المختلفة ستمدد بُعدًا أكثر من الآخر.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new PointF(100, 100));
    scale.setTo(new PointF(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **لون**

اختر طريقة PowerPoint للانتقال بين ألوان التعبئة التي تُحدّدها [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getFrom--) و[ getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#getTo--) باستخدام [IColorEffect.setColorSpace](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setColorSpace-int-). [ColorSpace.RGB](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colorspace/#RGB) ينتقل بين قنوات الأحمر، الأخضر، والأزرق. HSL يستخدم الصبغة، التشبع، والإضاءة. بالنسبة إلى HSL، تُحدّد [IColorEffect.setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icoloreffect/#setDirection-int-) المسار [مع اتجاه عقارب الساعة أو عكسه](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colordirection/) حول عجلة الصبغة. كلا الاتجاهين ينتقلان من اللون الابتدائي إلى اللون النهائي بينما يبقى الشكل ثابتًا.

يستخدم المثال [createColorEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createColorEffect--) لت animates تعبئة ثلاثة مستطيلات من الأحمر إلى الأزرق. تبدأ الثلاثة معًا وتستمر لمدة ست ثوانٍ.

```java
import com.aspose.slides.*;
import android.graphics.Color;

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

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لبدء العرض. راقب التعبئات في منتصف الانتقال. المستطيل RGB يمر عبر أرجواني غامق، ومستطيل HSL باتجاه عقارب الساعة يمر عبر أخضر، ومستطيل HSL عكس عقارب الساعة يمر عبر أرجواني فاتح.

![المستطيلات الثلاثة تتغيّر من الأحمر إلى الأزرق في PowerPoint عبر أرجواني غامق، أخضر، وأرجواني فاتح على التوالي.](color-spaces.gif)

### **تصفية**

استخدم [createFilterEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) لاختيار مسح. تُحدّد [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getType--)، و[ getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getSubtype--)، و[ getReveal](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifiltereffect/#getReveal--) الفلتر، الاتجاه، وما إذا كان سيُظهر أو يُخفِ الأشكال.

يُكوّن هذا المثال مسحًا لمدة ثانيتين يُظهر الشكل باستخدام النوع الفرعي باتجاه اليمين. تنتمي إعدادات الفلتر إلى السلوك داخل التأثير، لذا تُكوّن بعد إزالة عمليات الإعداد المسبق الأصلية.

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

استخدم [createPropertyEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) لت animates التعتيم. تُفسّر السلاسل في [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getFrom--)، [ getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getTo--)، و[ getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getBy--) وفقًا لـ [getValueType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getValueType--) و[ getCalcMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipropertyeffect/#getCalcMode--). اختر نقطتي النهاية أو إزاحة نسبية بدلاً من ضبط الثلاثة جميعًا بلا تمييز.

في هذا المثال، السمة المختارة هي التعتيم، والسلاسل الرقمية تمثل تغيّرًا من 25% تعتيم إلى تعتيم كامل. يُوصف الاستيفاء الخطي بتغيّر تدريجي بين تلك القيم. عند تكييف المثال إلى سمة أخرى، اختر نوع قيمة وقيم نقطتي النهاية المناسبة لتلك السمة.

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

استخدم [createSetEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createSetEffect--) لتعيين الظهور عبر [getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iseteffect/#getTo--). السلوك set لا ينتقل بين نقطتي النهاية.

يختار المثال سمة الظهور ويُعيّن السلسلة `visible` عندما يُنفّذ السلوك. المستطيل مرئي بالفعل في هذا العرض التقديمي البسيط، لذا قد لا يُظهر التعيين تغييرًا بصريًا واضحًا بمفرده. يُفيد مثل هذا الإجراء كجزء من تأثير أكبر يتحكم أيضًا في توقيت إظهار أو إخفاء الشكل.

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

استخدم [createCommandEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) واضبط [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getType--)، و[ getCommandString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getCommandString--)، و[ getShapeTarget](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icommandeffect/#getShapeTarget--). ضع ملف تسجيل WAV يُسمى `sample.wav` في دليل العمل. يُضمّن هذا المثال الملف باستخدام [addAudioFrameEmbedded](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) ويُرفق أمر تشغيل بإطار الصوت.

إطار الصوت هو هدف كل من التأثير والأمر. يربط هذا طلب التشغيل بالتسجيل المضمّن؛ السلسلة النصية للأمر وحدها لا تُحدّد أي كائن وسائط يتحكم فيه. يُكوّن التأثير للبدء عند النقر أثناء عرض الشرائح.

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

يُحفظ الأمر في `command.pptx`؛ لا يُشغل التسجيل. يتطلّب التشغيل مشغّل عرض شرائح يدعم الأمر وهدف وسائطه.

## **إدارة مجموعة السلوكيات**

[IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) تدعم [add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-)، و[insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-)، و[remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-)، و[removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/#removeAt-int-). يفتح هذا المثال `rotation.pptx`، يضيف تحجيمًا، يضعه قبل الدوران، ثم يزيل الدوران. يغيّر إزالة وإعادة إدراج نفس الكائن موقعه المخزن دون إنشاء نسخة.

تغيّر تسلسل التعديلات المجموعة من دوران‑تحجيم إلى تحجيم‑دوران، ثم إلى تحجيم فقط. تشير الفهارس إلى المجموعة الحالية، لذا يستخدم الإزالة الفهرس الجديد للدوران بعد إعادة الترتيب. يؤكّد التعداد النهائي أي سلوك سيُحفظ.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new PointF(125, 125));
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

الناتج هو `ScaleEffect`: يبقى التحجيم فقط. لا تجعل ترتيب المجموعة وحده يحدد جدولة السلوكيات واحدةً تلو الأخرى. نظّف المجموعة فقط عند استبدال جميع عملياتها.

## **تكوين توقيت السلوك**

[IBehavior.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getTiming--) يوفّر [ITiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/)، بشكل مستقل عن [IEffect.getTiming](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getTiming--). يحدد توقيت التأثير جدولة التأثير المحيط؛ توقيت السلوك يصف عملية داخله.

### **تعيين المدة، التأخير، التكرار، والتسارع**

افتح `rotation.pptx` واضبط المدة ([getDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDuration--)) وتوقيت تأخير المشغّل ([getTriggerDelayTime](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getTriggerDelayTime--)) بالثواني، ثم ظبط عدد التكرارات عبر [setRepeatCount](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#setRepeatCount-float-). [getAccelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAccelerate--) و[ getDecelerate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getDecelerate--) هما كُسور من المدة؛ حافظ على مجموعهما لا يتجاوز 1.

الملف الإدخالي هو الملف الذي أنشئ في مثال الدوران، حيث يُعرف أن السلوك الأول هو دوران. يغيّر هذا المثال توقيت ذلك السلوك فقط؛ تبقى زاوية 90 درجة كما هي. يُسهّل فصل الزاوية عن التوقيت ضبط السرعة دون الحاجة لإعادة بناء الرسوم المتحركة.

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

يستخدم السلوك مدة ثانيتين، وتأخير نصف ثانية، وعدد تكرار 3. تُستخدم أول 20% وآخر 20% من مدته للتسارع والتباطؤ.

تشمل سياسات التكرار الأخرى [getRepeatDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatDuration--)، و[ getRepeatUntilEndSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilEndSlide--)، و[ getRepeatUntilNextClick](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getRepeatUntilNextClick--); اختر سياسة واحدة بدلاً من تفعيلها جميعًا معًا. [getAutoReverse](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itiming/#getAutoReverse--) يُعيد تشغيل الرسوم المتحركة عكسيًا بعد المرور الأمامي. يُطبق التسارع والتباطؤ على التغييرات المستمرة، وليس على التعيينات المتقطعة أو الأوامر.

## **إنشاء مسار حركة**

استخدم [createMotionEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) لإنشاء حركة. تُصِف [getFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getFrom--)، و[ getTo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getTo--)، و[ getBy](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getBy--) إحداثيات أو إزاحات نسبة مئوية. لإنشاء مسار قابل للتعديل، أنشئ [MotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpath/) وعيّنها عبر [IMotionEffect.setPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-). [IMotionPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/) يخزن أوامر المسار.

[MotionCommandPathType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motioncommandpathtype/) يختار العملية:

| الأمر | النقاط | المعنى |
| --- | --- | --- |
| MoveTo | One | تعيين موضع البداية. |
| LineTo | One | التحرك على قطعة مستقيمة إلى نقطة النهاية. |
| CurveTo | Three | اتباع منحنى تكعيبي يحدده نقطتا تحكم ونقطة نهائية. |
| CloseLoop | None | العودة إلى موضع البداية. |
| End | None | إنهاء المسار. |

[MotionPathPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/motionpathpointstype/) يصف خصائص تحرير النقاط، مثل نقاط الزاوية أو السلاسة. لا يحل محل نوع الأمر. استخدم نوع نقطة المنحنى للمثال المنحني أدناه، ونوع نقطة الزاوية للمقاطع المستقيمة.

إحداثيات المسار مُعّربة إلى أبعاد الشريحة: إزاحة X مقدارها 0.25 تمثّل ربع عرض الشريحة، وليس 0.25 نقطة. Y الموجبة تتجه إلى الأسفل. تُحدّد الأوامر المطلقة المواقع في نظام إحداثيات المسار؛ الأوامر النسبية تُحدّد إزاحات من الموضع الحالي. هذا مستقل عن [getOrigin](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getOrigin--)، الذي يختار إطار مرجعي للمسار، و[getPathEditMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioneffect/#getPathEditMode--)، الذي يتحكم في تحريك المسار عند تحريك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بداية، مقطع مستقيم واحد، وأمر نهائي. [IMotionPath.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#add-int-android.graphics.PointF---int-boolean-) تستقبل نوع الأمر، نقطته، نوع النقطة، وعلم إحداثيات نسبية.

يُحدد الأمر الأول (0, 0)، وتُنتهي الخط إلى (0.25, 0) مما يمنح المسار إزاحة أفقية ربع عرض الشريحة. لا يحتوي الأمر النهائي على إحداثيات. بمجرد تعيين المسار، يربط إضافة سلوك الحركة إلى التأثير هذا المسار بالمستطيل.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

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
    path.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new PointF[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` يحتوي على سلوك حركة واحد بثلاثة أوامر مسار. تُستخدم أمثلة تحرير الملفات التالية هذا الهيكل المعروف.

### **مقارنة الإحداثيات المطلقة والنسبية**

هاتان الكائنتان من المسار تصفان نفس المسار. الأمر المطلق ينتهي عند (0.3, 0.1)؛ الأمر النسبي يضيف (0.1, 0.1) إلى الموضع الحالي، أي (0.2, 0).

كلا المسارين يبدأان من نفس الموضع. للخط النسبي، أضف إزاحات X وY إلى الموضع الحالي للحصول على نقطة النهاية؛ للخط المطلق، اقرأ نقطة النهاية مباشرة. تبديل العلم دون تحويل الإحداثيات سيصف مسارًا مختلفًا.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new PointF[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new PointF[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

عيّن أي مسار لسلوك حركة لاستخدامه في عرض تقديمي. تُحدّد الحجة البوليانية الأخيرة إحداثيات نسبية لذلك الأمر.

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى تكعيبي. قدِّم أولاً نقطتي التحكم، ثم نقطة النهاية.

الموضع الابتدائي يُوفره الأمر السابق. النقطتان الأوليتان تُشكّلان المنحنى، بينما الثالثة هي وجهته؛ ليست ثلاث وجهات متتالية. يضمن تحديث نوع الأمر، نوع تحرير النقاط، ومصفوفة النقاط معًا توافق الفقرة مع الشكل الهندسي الجديد.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new PointF[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ الآن يُعرّف الأمر الأوسط منحنىً.

<!-- visual-explanation:custom-animation:start -->
[![القطعة المستقيمة البرتقالية تنتهي عند .25,0؛ بديلها المكعب الأزرق يستخدم نقطتي تحكم مسماة وينتهي عند .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*الخط الأصلي ينتهي عند (0.25, 0). بديله المنحني يستخدم نقطتي تحكم (0.1, 0) و(0.2, 0.1)، ثم ينتهي عند (0.3, 0.1). يزود الأمر السابق بداية الخط؛ نقط التحكم ليست وجهات متتالية.*
<!-- visual-explanation:custom-animation:end -->

## **فحص وتعديل مسار محفوظ**

كل [IMotionCmdPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/) يوفّر [getPoints](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPoints--)، و[ getCommandType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getCommandType--)، و[ getPointsType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#getPointsType--)، و[ isRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotioncmdpath/#isRelative--). تُستخدم الأمثلة التالية المسار المكوّن من ثلاثة أوامر المعروف في `motion.pptx`. بالنسبة إلى إدخال عشوائي، حدّد التأثير المقصود وتحقّق من أنواع الأوامر وعدد النقاط قبل التحرير حسب الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. أوامر النهاية وإغلاق الحلقة لا تحتاج إلى نقاط، لذا اسمح بمصفوفة نقاط فارغة.

تُظهر النتيجة كل نوع أمر رقمي مع علم الإحداثيات النسبية قبل سرد نقاطه. يتيح لك ذلك التمييز بين نقطة النهاية والإزاحة قبل تعديل المسار. سيعرض منحنى ثلاث نقاط، بينما يعرض الخط المستقيم في هذا الملف نقطة واحدة فقط.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (PointF point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

القائمة تحتوي على نقطة بداية، وخط مطلق ينتهي عند (0.25, 0)، وأمر نهائي.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لتحريك نقطة نهايته.

في الملف الإدخالي، الفهرس 0 هو أمر البداية والفهرس 1 هو الخط. استبدال النقطة الوحيدة للخط يغيّر وجهته دون تغيير نوع الأمر أو توقيته أو موقعه في المجموعة. لأن الأمر يستخدم إحداثيات مطلقة، فإن الزوج الجديد يحدّد موقعًا وليس إزاحة مضافة.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new PointF[] { new PointF(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

الخط في `motion-endpoint.pptx` ينتهي عند (0.4, 0.1)؛ الملف الأصلي لم يتغيّر.

### **استبدال مقطع**

استخدم [insert](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#insert-int-int-android.graphics.PointF---int-boolean-) و[ removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imotionpath/#removeAt-int-) لاستبدال الخط في `motion.pptx`. يُؤدي الإدخال إلى إزاحة الخط القديم إلى الفهرس 2.

يوضح هذا استبدال كائن أمر بدلاً من تعديل إحداثياته الحالية. بعد الإدخال، تحتوي المجموعة مؤقتًا على أمر البداية، الخط الجديد، الخط القديم، وأمر النهاية. حذف الفهرس 2 يزيل الخط القديم ويترك المسار الجديد في مكانه.

```java
import com.aspose.slides.*;
import android.graphics.PointF;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new PointF[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

المسار المحفوظ لا يزال يحتوي على ثلاثة أوامر، حيث ينتهي الخط الجديد عند (0.2, 0.1) وأمر النهاية يبقى الأخير.

## **تعديل والتحقق من سلوك موجود**

عند عدم معرفة فهرس السلوك، حدده حسب النوع. يفتح هذا المثال `rotation.pptx`، يجد [IRotationEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

تسمح فحص النوع بتخطي السلوكيات التي لا تمثل دورانًا. القراءة الثانية تُحمّل الملف المحفوظ في كائن عرض تقديمي منفصل، لذا يُقارن البيانات المُحافظة بدلاً من القيمة المتبقية في الذاكرة. لا يزال المثال يفترض أن التأثير المعروف هو الأول في السلسلة الرئيسية؛ اختيار سلوك حسب النوع لا يضمن تحديد التأثير الصحيح في عرض تقديمي عشوائي.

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

الناتج هو `Rotation preserved: true`. طبّق نمط الفحص نفسه على سلوكيات أخرى. لإجراء فحص حفظ كامل، قارن الشكل المستهدف، التأثير، أنواع السلوكيات وترتيبها، التوقيت، وأوامر المسار. استخدم تسامحًا عدديًا للقيم العائمة. لعرض تقديمي بترتيب رسوم متحركة غير معروف، راجع [قراءة رسوم متحركة الشكل](/slides/ar/androidjava/shape-animation/#read-shape-animations) لتجوال السلاسل الرئيسية والتفاعلية.

## **ترتيب السلوكيات، الإعدادات المسبقة، والتشغيل**

ترتيب السلوكيات في [IBehaviorCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehaviorcollection/) هو الترتيب المخزن لعمليات التأثير. ليس قائمة تشغيل تُجبر كل سلوك على الانتظار حتى يكتمل السلوك السابق. يحدّد التوقيت والتأثير المحيط الجدولة. يمكن أن تتقاطع السلوكيات، وتُتفاعل العمليات على نفس الخاصية عبر [getAdditive](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAdditive--) و[ getAccumulate](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibehavior/#getAccumulate--). لا تستخدم إعادة ترتيب المجموعة وحده لجدولة «تحريك ثم تدوير»؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [رسوم متحركة الشكل](/slides/ar/androidjava/shape-animation/).

يصف [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getType--) و[ getSubtype](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffect/#getSubtype--) للتأثير الإعداد المسبق. ليسا وصفًا كاملاً لشجرة سلوكيات مُعدّلة. اختر الإعداد المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يعيد تغيير الإعداد المسبق بناء المجموعة ويُهمل عملياتك المخصصة. على سبيل المثال، تغيير تأثير Spin المخصص إلى Fade قد يستبدل سلوك الدوران بسلوكيات set وfilter. افحص المجموعة مرة أخرى بعد تغيير إعداد مسبق أو نوع فرعي. قد يزيل مسح سلوكيات الإعداد المسبق أيضًا عمليات الرؤية أو التهيئة التي يحتاجها الإعداد المسبق. تُظهر الأمثلة صراحةً أشكالًا مرئية وتستبدل السلوكيات؛ لا تُعيد بناء كل تنفيذ للإعداد المسبق.

## **توافق الصيغ**

شجرة سلوكيات محفوظة لا تضمن تشغيلًا متماثلاً في كل عارض أو مُصدّر. تحقق من البيانات المحفوظة والناتج المُرَسَم بشكل منفصل.

| الصيغة أو النتيجة | ما يجب التحقق منه |
| --- | --- |
| PPTX | استخدمه الصيغة الأساسية لهذه الأمثلة. أعد فتحه للتحقق من شجرة السلوكيات القابلة للتحرير، ثم اختبر التشغيل في نسخة PowerPoint المستهدفة. |
| PPT | التمثيل الثنائي القديم قد يختلف عن PPTX. اختبر دورة حفظ‑إعادة فتح منفصلة وتشغيل؛ لا تستنتج دعم كل تركيبة مخصصة من نجاح مخرجات PPTX. |
| PDF, PNG, JPEG، وغيرها من صور الشرائح الثابتة | تحتوي على تمثيل شريحة ثابت، لا على خط زمني قابل للتشغيل أو إطار نهائي للرسوم المتحركة المضمّن. |
| [HTML5](/slides/ar/androidjava/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يتم تمكين رسوم متحركة الشكل في خيارات التصدير. اختبر التركيبات المخصصة في المتصفح. |
| [GIF متحرك](/slides/ar/androidjava/convert-powerpoint-to-animated-gif/) | يخزن إطارات مُرسومة، لا سلوكيات قابلة للتحرير أو تفاعلات نقرية. افحص الحركة المرسومة فعليًا. |
| [فيديو](/slides/ar/androidjava/convert-powerpoint-to-video/) | يرسم إطارات الرسوم المتحركة ويُشفّرها كفيديو. الدعم مقيد بـ [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/androidjava/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تتحول الأوامر والأحداث التفاعلية إلى خط زمني قابل للتحرير. |

## **الأسئلة المتكررة**

**لماذا يحتوي التأثير الخاص بي على سلوكيات قبل أن أضيف أي شيء؟**

إن إنشاء تأثير مُعَرَّف مسبقًا قد يُنشئ عملياته الأساسية. افحصها قبل اتخاذ قرار إما توسيع الإعداد المسبق أو استبدال سلوكياته.

**هل تحريك سلوك إلى البداية يجعله يُشغَّل أولًا؟**

ليس بالضرورة. ترتيب المجموعة ليس بديلاً عن التوقيت. تحقق من التأخيرات، والمدة، والتفاعلات بين عمليات الخصائص نفسها.

**لماذا لا يحتوي أمر النهاية على نقاط؟**

يحدد نهاية المسار ولا يحتاج إلى إحداثيات. افحص وجود مصفوفة نقاط فارغة عند فحص مسار مُقروء من ملف.

**هل يكفي نجاح الدورة الكاملة لتأكيد التشغيل؟**

لا. إعادة الفتح تُؤكّد حفظ الخصائص التي فحصتها. اختبر مشغل عرض الشرائح أو تصدير الحركة بشكل منفصل لتأكيد سلوكه البصري.