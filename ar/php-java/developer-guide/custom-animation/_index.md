---
title: إنشاء وتعديل سلوكيات التحريك المخصصة في PHP
linktitle: تحريك مخصص
type: docs
weight: 151
url: /ar/php-java/custom-animation/
keywords:
- تحريك مخصص
- سلوك التحريك
- مسار الحركة
- PowerPoint
- عرض تقديمي
- PHP
- Aspose.Slides
description: "إنشاء وفحص وتعديل سلوكيات التحريك المخصصة ومسارات الحركة القابلة للتحرير في عروض PowerPoint باستخدام Aspose.Slides للـ PHP عبر Java."
---
## **نظرة عامة**

تتيح لك سلوكيات التحريك المخصصة التحكم في العمليات الفردية داخل تأثير التحريك، مثل تغيير اللون، تدوير الشكل، أو اتباع مسار حركة قابل للتحرير. يوضح هذا الدليل كيفية إنشاء الجمع بين السلوكيات، تكوين توقيتها، فحص وتعديل الرسوم المتحركة الموجودة، والتحقق من بقاء خصائصها محفوظة عند حفظ وإعادة فتح العرض التقديمي.

للتأثيرات المحددة مسبقًا ومُشغّلات النقر، راجع [رسوم تحريك الشكل](/slides/ar/php-java/shape-animation/).

## **فهم نموذج التحريك**

يتم تنظيم التحريك كـ **الجدول الزمني → التسلسل → التأثير → السلوكيات**:

- يحتوي كل شريحة على جدول زمني يضم التسلسل الرئيسي والتسلسلات التفاعلية.
- يحتوي [Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) على تأثيرات قد تستهدف أشكالًا مختلفة.
- يحدد [Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) شكل الهدف، الإعداد المسبق، النوع الفرعي، وتوقيت التأثير.
- المجموعة التي تُرجعها [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) تحتوي على العمليات التي تنفّذ التأثير: تغيير اللون، التحريك، الدوران، تعيين خاصية، وما إلى ذلك.

## **إنشاء سلوكيات فردية**

استدعِ [Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect) لإنشاء تأثير والوصول إلى مجموعة [getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors). يمكن أن يملأ إعداد مسبق هذه المجموعة تلقائيًا. احتفظ بعملياته عند تمديد الإعداد المسبق، أو استخدم [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear) عند استبدالها عمدًا.

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) يخلق الأنواع الثمانية للسلوكيات الموضحة أدناه. يتم تغطية الحركة في [إنشاء مسار حركة](#build-a-motion-path). كل مقطع يشتمل على الاستيرادات ويُفترض أن جسر PHP/Java ومكتبة Aspose.Slides PHP قد تم تحميلهما. تذكر أمثلة التحرير اللاحقة أي ملف إخراج تُستخدم.

### **تدوير**

استخدم [createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect) لإنشاء تدوير. يحدد [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) زاوية نسبية بالدرجات؛ يحدد [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) و[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) نقاط النهاية.

يبدأ المثال بتأثير Spin، يستبدل عمليات الإعداد المسبق بسلوك تدوير واحد، ويعطي تلك العملية مدة ثانيتين. تعبر زاوية نسبية قدرها 90 درجة عن دور ربع دورة من توجيه الشكل الابتدائي، لذا لا يلزم تحديد زاوية بدء صريحة.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Spin, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $rotation = $factory->createRotationEffect();
    $rotation->setBy(90);
    $rotation->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($rotation);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`rotation.pptx` يحتوي على شكل واحد وسلوك تدوير واحد. تُستخدم المجموعة، التوقيت، وأمثلة تعديل التدوير أدناه هذا الملف.

### **تغيير الحجم**

استخدم [createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) بنسب X/Y: يصف [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) و[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) الحجم البداية والنهاية، بينما يصف [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) تغييرًا نسبيًا. هنا، 100 يعني الحجم الأصلي.

ينمو المثال البُعدين من 100% إلى 125% خلال ثانيتين. يؤدي استخدام نسب أفقية وعمودية متساوية إلى الحفاظ على نسب الشكل؛ النسب المختلفة ستمدد بُعدًا أكثر من الآخر.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::GrowShrink, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $initialSize = new Point2DFloat(100, 100);
    $scale->setFrom($initialSize);
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($scale);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "scale.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **لون**

اختر كيفية تقاطع PowerPoint بين ألوان التعبئة [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom) و[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo) باستخدام [ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace). يَتقاطع [ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) القنوات الحمراء والخضراء والزرقاء. يستخدم HSL الصبغة والتشبع والسطوع. بالنسبة إلى HSL، يختار [ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) المسار [clockwise or counterclockwise](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/) حول عجلة الصبغة. كلا الاتجاهين يعرضان اللون ابتداءً من اللون الأول إلى اللون الأخير بينما يبقى الشكل في موقعه.

يستخدم المثال [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect) لتحريك تعبئة ثلاثة مستطيلات من الأحمر إلى الأزرق. يبدأ الثلاثة معًا وتستمر لمدة ست ثوانٍ.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\ColorDirection;
use aspose\slides\ColorSpace;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$red = new Java("java.awt.Color", 255, 0, 0);
$blue = new Java("java.awt.Color", 0, 0, 255);

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $factory = new BehaviorFactory();

    $labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    $spaces = [ColorSpace::RGB, ColorSpace::HSL, ColorSpace::HSL];
    $directions = [ColorDirection::Clockwise, ColorDirection::Clockwise, ColorDirection::CounterClockwise];

    $x = 30;
    foreach ($labels as $i => $label) {
        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 190, 210, 120);
        $shape->addTextFrame($label);
        $shape->getFillFormat()->setFillType(FillType::Solid);
        $shape->getFillFormat()->getSolidFillColor()->setColor($red);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::ChangeFillColor, EffectSubtype::None, EffectTriggerType::WithPrevious);
        $effect->getBehaviors()->clear();

        $color = $factory->createColorEffect();
        $color->getProperties()->add(BehaviorProperty::getFillColor()->getValue());
        $color->getFrom()->setColor($red);
        $color->getTo()->setColor($blue);
        $color->setColorSpace($spaces[$i]);
        $color->setDirection($directions[$i]);
        $color->getTiming()->setDuration(6);
        $effect->getBehaviors()->add($color);

        $x += 225;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "color-spaces.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

افتح `color-spaces.pptx` في PowerPoint واضغط **F5** لبدء عرض الشرائح. راقب التعبئات في منتصف الانتقال. يمر المستطيل RGB عبر أرجواني داكن، ومستطيل HSL باتجاه عقارب الساعة عبر أخضر، ومستطيل HSL عكس اتجاه عقارب الساعة عبر أرجواني ساطع.

![ثلاثة مستطيلات تتغير من الأحمر إلى الأزرق في PowerPoint عبر أرجواني داكن، أخضر، وأرجواني ساطع على التوالي.](color-spaces.gif)

### **تصفية**

استخدم [createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect) لاختيار مسح. يحدد [getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType)، [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype)، و[getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) الفلتر، الاتجاه، وما إذا كان يتم إظهار الشكل أو إخفاؤه.

يضبط هذا المثال مسحًا لمدة ثانيتين يُظهر الشكل باستخدام النوع الفرعي باتجاه اليمين. تنتمي إعدادات الفلتر إلى السلوك داخل التأثير، لذا يتم تكوينها بعد إزالة عمليات الإعداد المسبق الأصلية.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FilterEffectRevealType;
use aspose\slides\FilterEffectSubtype;
use aspose\slides\FilterEffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Wipe, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $filter = $factory->createFilterEffect();
    $filter->setType(FilterEffectType::Wipe);
    $filter->setSubtype(FilterEffectSubtype::Right);
    $filter->setReveal(FilterEffectRevealType::In);
    $filter->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($filter);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "filter.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **خاصية**

استخدم [createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect) لتحريك التعتيم. تُفسَّر السلاسل في [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom)، [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo)، و[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) باستخدام [getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) و[getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode). اختر نقاط النهاية أو إزاحة نسبية بدلاً من ضبط الثلاثة معًا بلا تمييز.

هنا، الخاصية المختارة هي التعتيم، والسلاسل الرقمية تمثل تغييرًا من تعتيم 25% إلى تعتيم كامل. يصف التقاطع الخطي تغييرًا تدريجيًا بين تلك القيم. عند تعديل هذا المثال لخاصية أخرى، اختر نوع قيمة وقيم نهائية مناسبة لتلك الخاصية.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\PropertyCalcModeType;
use aspose\slides\PropertyValueType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Fade, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $property = $factory->createPropertyEffect();
    $property->getProperties()->add(BehaviorProperty::getStyleOpacity()->getValue());
    $property->setValueType(PropertyValueType::Number);
    $property->setCalcMode(PropertyCalcModeType::Linear);
    $property->setFrom("0.25");
    $property->setTo("1");
    $property->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($property);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "property.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **تعيين**

استخدم [createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect) لتعيين الظهور عبر [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo). لا يتقاطع سلوك التعيين بين نقاط النهاية.

يختار المثال خاصية الظهور ويعيّن السلسلة `visible` عندما يُنفّذ السلوك. المستطيل ظاهر بالفعل في هذا العرض التقديمي البسيط، لذا قد لا يُظهر التعيين تغييرًا بصريًا واضحًا بمفرده. تُعد مثل هذه العملية مفيدة كجزء من تأثير أكبر يتحكم أيضًا في متى يصبح الشكل مخفيًا أو ظاهرًا.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Appear, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $set = $factory->createSetEffect();
    $set->getProperties()->add(BehaviorProperty::getStyleVisibility()->getValue());
    $set->setTo("visible");

    $effect->getBehaviors()->add($set);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "set.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **أمر**

استخدم [createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) وكمِّن [getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType)، [getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString)، و[getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget). ضع ملف تسجيل WAV باسم `sample.wav` في دليل العمل. يدمج هذا المثال الملف باستخدام [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) ويربط أمر تشغيل بإطار الصوت.

إطار الصوت هو كل من هدف التأثير وهدف الأمر. يربط ذلك طلب التشغيل بالتسجيل المدمج؛ سلسلة الأوامر وحدها لا تحدد أي كائن وسائط يتم التحكم فيه. يُضبط التأثير ليبدأ عند النقر أثناء العرض الشرائحي.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\CommandEffectType;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $audioPath = $baseDirectory . DIRECTORY_SEPARATOR . "sample.wav";
    $audioStream = new Java("java.io.FileInputStream", $audioPath);
    try {
        $audioFrame = $slide->getShapes()->addAudioFrameEmbedded(100, 100, 40, 40, $audioStream);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($audioFrame, EffectType::MediaPlay, EffectSubtype::None, EffectTriggerType::OnClick);
        $effect->getBehaviors()->clear();

        $factory = new BehaviorFactory();
        $command = $factory->createCommandEffect();
        $command->setType(CommandEffectType::Call);
        $command->setCommandString("play");
        $command->setShapeTarget($audioFrame);

        $effect->getBehaviors()->add($command);

        $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "command.pptx", SaveFormat::Pptx);
    } finally {
        $audioStream->close();
    }
} finally {
    $presentation->dispose();
}
```

يحفظ الملف الأمر في `command.pptx`؛ ولا يتم تشغيل التسجيل. يتطلب التشغيل مشغل عرض شرائح يدعم الأمر وهدف وسائطه.

## **إدارة مجموعة السلوكيات**

يدعم [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) [add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add)، [insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert)، [remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove)، و[removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt). يفتح هذا المثال `rotation.pptx`، يضيف تحجيمًا، ينقله قبل التدوير، ويزيل التدوير. يغيّر الإزالة وإعادة الإدراج لنفس الكائن موضعه المخزن دون إنشاء نسخة.

تغيّر سلسلة التعديلات المجموعة من تدوير–تحجيم إلى تحجيم–تدوير، ثم إلى تحجيم فقط. تشير الفهارس إلى المجموعة الحالية، لذا يستخدم الإزالة فهرس التدوير الجديد بعد إعادة الترتيب. يؤكد التعداد النهائي أي سلوك سيُحفظ.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $behaviors = $effect->getBehaviors();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $behaviors->add($scale);

    $behaviors->remove($scale);
    $behaviors->insert(0, $scale);
    $behaviors->removeAt(1);

    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        echo java_values($behavior->getClass()->getSimpleName()) . PHP_EOL;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "collection-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

الناتج هو `ScaleEffect`: يبقى التحجيم فقط. لا يحدد ترتيب المجموعة بحد ذاته جدولة السلوكيات واحدةً تلو الأخرى. أفرغ المجموعة فقط عند استبدال جميع عملياتها.

## **تكوين توقيت السلوك**

للسلوك توقيته الخاص في [Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/)، مستقل عن التوقيت الذي تُرجعه [Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming). يحدد توقيت التأثير جدولة التأثير المُحاط؛ يصف توقيت السلوك عمليةً داخله.

### **تحديد المدة، التأخير، التكرار، والتسارع**

افتح `rotation.pptx` واضبط المدة عبر [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration) وتأخير المشغل عبر [getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime) بالثواني، ثم اضبط عدد التكرارات عبر [setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate) و[getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate) هي كسر من المدة؛ حافظ على مجموعهما لا يتجاوز 1.

الملف المُدخل هو الملف الذي تم إنشاؤه في مثال التدوير، حيث يُعرف أن السلوك الأول هو تدوير. يغيّر هذا المثال توقيت ذلك السلوك فقط؛ يبقى زاوية 90 درجة دون تغيير. فصل الزاوية عن التوقيت يجعل من السهل تعديل السرعة دون إعادة بناء التحريك.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $rotation = $effect->getBehaviors()->get_Item(0);
    $rotation->getTiming()->setDuration(2);
    $rotation->getTiming()->setTriggerDelayTime(0.5);
    $rotation->getTiming()->setRepeatCount(3);
    $rotation->getTiming()->setAccelerate(0.2);
    $rotation->getTiming()->setDecelerate(0.2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "timing.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

يستخدم السلوك مدة ثانيتين، وتأخير نصف ثانية، وعدد تكرار 3. تُستَخدم الـ20 % الأولى والأخيرة من مدته للتسارع والتباطؤ.

تشمل سياسات التكرار الأخرى [getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration)، [getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide)، و[getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick)؛ اختر سياسةً واحدةً بدلاً من تمكين جميعها معًا. تُعيد [getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse) تشغيل الرسوم المتحركة بالعكس بعد المرور الأمامي. يُطبق التسارع والتباطؤ على التغييرات المستمرة، وليس على التعيينات أو الأوامر المتقطعة.

## **إنشاء مسار حركة**

استخدم [createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect) لإنشاء حركة. تصف [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom)، [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo)، و[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy) إحداثيات أو إزاحات نسبة مئوية. لإنشاء مسار قابل للتحرير، أنشئ [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) وعيّنه عبر [MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath). يخزن [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) أوامر المسار.

يختار [MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) العملية:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | تحديد موضع البداية. |
| LineTo | One | التحريك على مقطع مستقيم إلى نقطة النهاية. |
| CurveTo | Three | اتباع منحنى مكعّب يحدده نقطتا تحكم ونقطة النهاية. |
| CloseLoop | None | العودة إلى موضع البداية. |
| End | None | إنهاء المسار. |

يصف [MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) خصائص تحرير النقاط، مثل الزوايا أو النقاط السلسة. لا يستبدل نوع الأمر. استخدم نوع نقطة المنحنى لمثال المنحنى أدناه، ونوع نقطة الزاوية للمقاطع المستقيمة.

إحداثيات المسار مُعَّدلة إلى أبعاد الشريحة: إزاحة X بقيمة 0.25 تمثل ربع عرض الشريحة، لا 0.25 نقطة. Y الموجبة تتجه للأسفل. الأوامر المطلقة تحدد مواضعًا في نظام إحداثيات المسار؛ الأوامر النسبية تحدد إزاحات من الموضع الحالي. هذا منفصل عن [getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin) الذي يحدد إطار مرجع المسار، و[getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode) الذي يتحكم في كيفية تحرك المسار عندما يتحرك الشكل.

### **إنشاء مسار مستقيم**

أنشئ سلوك حركة بنقطة بداية، مقطع مستقيم واحد، وأمر إنهاء. يأخذ [MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add) نوع الأمر، نقاطه، نوع النقطة، وعلامة الإحداثيات النسبية.

تحدد أمر البداية (0, 0)، وينتهي الخط عند (0.25, 0) مُعطيًا المسار إزاحة أفقية ربع عرض الشريحة. لا يحتوي أمر النهاية على نقاط إحداثية. بمجرد تعيين المسار، يضيف سلوك الحركة إلى التأثير لتوصيل ذلك المسار بالمستطيل.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionOriginType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::PathRight, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $motion = $factory->createMotionEffect();
    $motion->setOrigin(MotionOriginType::Layout);
    $motion->getTiming()->setDuration(2);

    $path = new MotionPath();
    $startPoints = [new Point2DFloat(0, 0)];
    $path->add(MotionCommandPathType::MoveTo, $startPoints, MotionPathPointsType::Auto, false);
    $endPoints = [new Point2DFloat(0.25, 0)];
    $path->add(MotionCommandPathType::LineTo, $endPoints, MotionPathPointsType::Corner, false);
    $path->add(MotionCommandPathType::End, [], MotionPathPointsType::None, false);

    $motion->setPath($path);
    $effect->getBehaviors()->add($motion);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion.pptx` يحتوي على سلوك حركة واحد مع ثلاثة أوامر مسار. تُستخدم أمثلة تحرير الملف أدناه هذا الهيكل المعروف.

### **مقارنة الإحداثيات المطلقة والنسبية**

هاتان الكائنتان للمسار تصفان نفس المسار. ينتهي الأمر المطلق عند (0.3, 0.1)؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي، (0.2, 0).

كلا المسارين يبدأان من نفس الموضع. بالنسبة للخط النسبي، أضف إزاحات X وY إلى الموضع الحالي للحصول على نقطة النهاية؛ بالنسبة للخط المطلق، اقرأ نقطة النهاية مباشرة. سيؤدي تبديل العلامة دون تحويل الإحداثيات إلى وصف مسار مختلف.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;

$absolutePath = new MotionPath();
$absoluteStart = [new Point2DFloat(0.2, 0)];
$absolutePath->add(MotionCommandPathType::MoveTo, $absoluteStart, MotionPathPointsType::Auto, false);
$absoluteEnd = [new Point2DFloat(0.3, 0.1)];
$absolutePath->add(MotionCommandPathType::LineTo, $absoluteEnd, MotionPathPointsType::Corner, false);

$relativePath = new MotionPath();
$relativeStart = [new Point2DFloat(0.2, 0)];
$relativePath->add(MotionCommandPathType::MoveTo, $relativeStart, MotionPathPointsType::Auto, false);
$relativeOffset = [new Point2DFloat(0.1, 0.1)];
$relativePath->add(MotionCommandPathType::LineTo, $relativeOffset, MotionPathPointsType::Corner, true);
```

عيّن أي من المسارين لسلوك حركة لاستخدامه في عرض تقديمي. يحدد المعامل البولياني الأخير إحداثيات نسبية لذلك الأمر.


<!-- visual-explanation:custom-animation:start -->
[![المسارات المكافئة تبدأ عند .2,0 وتنتهي عند .3,.1، باستخدام إما نقطة نهاية مطلقة أو إزاحة نسبية .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*كلا أمرَي المسار ينتهيان عند (0.3, 0.1). يحدد الأمر المطلق تلك النقطة النهاية؛ يضيف الأمر النسبي (0.1, 0.1) إلى الموضع الحالي (0.2, 0). تُظهر الرسوم توضيحات حسابية لإحداثيات المسار، لا بكسلات الشريحة المقاسة.*
<!-- visual-explanation:custom-animation:end -->

### **استبدال خط بمنحنى**

افتح `motion.pptx` واستبدل أمر الخط بمنحنى مكعّب. قدِّم نقطتي التحكم أولًا، ثم نقطة النهاية.

يتم توفير الموضع البداية بالأمر السابق. تشكّل النقطتين الأوليين المنحنى، بينما تمثّل الثالثة وجهته؛ ليست ثلاث وجهات متتابعة. يبقي تحديث نوع الأمر، نوع تحرير النقاط، ومصفوفة النقاط معًا الجزء متسقًا مع الهندسة الجديدة.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $path->get_Item(1)->setCommandType(MotionCommandPathType::CurveTo);
    $path->get_Item(1)->setPointsType(MotionPathPointsType::CurveSmooth);
    $curvePoints = [new Point2DFloat(0.1, 0), new Point2DFloat(0.2, 0.1), new Point2DFloat(0.3, 0.1)];
    $path->get_Item(1)->setPoints($curvePoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "curve.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

المسار في `curve.pptx` لا يزال يحتوي على ثلاثة أوامر؛ الآن يُعرّف الأمر الأوسط منحنى.

## **فحص وتحرير مسار محفوظ**

كل [MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/) يكشف عن [getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints)، [getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType)، [getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType)، و[isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative). تستخدم الأمثلة التالية المسار المعروف المكوّن من ثلاثة أوامر في `motion.pptx`. بالنسبة للمدخلات العشوائية، حدّد التأثير المقصود وتفقد أنواع الأوامر وعدد النقاط قبل التحرير حسب الفهرس.

### **قراءة الأوامر والإحداثيات**

اقرأ المسار دون تغييره. لا تحتاج أوامر النهاية وإغلاق الحلقة إلى نقاط، لذا أتح صِفَة مصفوفة نقاط فارغة.

تُظهر النتيجة كل نوع أمر رقمي مع علامة الإحداثيات النسبية قبل سرد نقاطه. يتيح لك ذلك التمييز بين نقطة النهاية وإزاحة قبل تعديل المسار. سيُظهر منحنى ثلاث نقاط، بينما يُظهر الخط المستقيم في هذا الملف نقطة واحدة فقط.

```php
use aspose\slides\Presentation;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $commandCount = java_values($path->getCount());
    for ($i = 0; $i < $commandCount; $i++) {
        $segment = $path->get_Item($i);
        $commandType = java_values($segment->getCommandType());
        $relative = java_values($segment->isRelative()) ? "true" : "false";
        echo $commandType . ", relative: " . $relative . PHP_EOL;
        $points = $segment->getPoints();
        if (!java_is_null($points)) {
            foreach ($points as $point) {
                echo "X=" . java_values($point->getX()) . ", Y=" . java_values($point->getY()) . PHP_EOL;
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

تحتوي القائمة على نقطة بداية، وخط مطلق ينتهي عند (0.25, 0)، وأمر إنهاء.

### **تغيير نقطة النهاية**

افتح `motion.pptx` واستبدل مصفوفة نقاط الخط لتحريك نقطة النهاية.

في الملف المُدخل، الفهرس 0 هو أمر البداية والفهرس 1 هو الخط. يغيّر استبدال نقطة الخط الوحيدة وجهتها دون تغيير نوع الأمر أو توقيته أو موقعه في المجموعة. لأن الأمر يستخدم إحداثيات مطلقة، يحدد الزوج الجديد موضعًا rather than an added offset.

```php
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $motion = $effect->getBehaviors()->get_Item(0);
    $endPoints = [new Point2DFloat(0.4, 0.1)];
    $motion->getPath()->get_Item(1)->setPoints($endPoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-endpoint.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

يُنهي الخط في `motion-endpoint.pptx` عند (0.4, 0.1)؛ الملف الأصلي يبقى دون تغيير.

### **استبدال مقطع**

استخدم [insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) و[removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt) لاستبدال الخط في `motion.pptx`. يدفع الإدراج الخط القديم إلى الفهرس 2.

يوضح هذا استبدال كائن أمر بدلاً من تحرير إحداثياته الحالية. بعد الإدخال، تحتوي المجموعة مؤقتًا على أمر البداية، الخط الجديد، الخط القديم، وأمر النهاية. يزيل إزالة الفهرس 2 الخط القديم ويترك المسار الجديد في موضعه.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $replacementPoints = [new Point2DFloat(0.2, 0.1)];
    $path->insert(1, MotionCommandPathType::LineTo, $replacementPoints, MotionPathPointsType::Corner, false);
    $path->removeAt(2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

لا يزال المسار المحفوظ يحتوي على ثلاثة أوامر، مع الخط الجديد ينتهي عند (0.2, 0.1) وأمر النهاية في الأخير.

## **تعديل والتحقق من سلوك موجود**

عندما يكون فهرس السلوك غير معروف، حدده حسب النوع. يفتح هذا المثال `rotation.pptx`، يجد [RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/)، يغيّر الزاوية، ويتحقق من القيمة المحفوظة بعد إعادة الفتح.

يسمح الفحص بالنوع للّوب بتخطي السلوكيات غير الدوارة. يقرأ التحميل الثاني الملف المحفوظ إلى كائن عرض تقديمي منفصل، لذا تتحقق المقارنة من البيانات المستمرة بدلاً من القيمة الموجودة في الذاكرة. لا يزال هذا المثال يفترض أن التأثير المعروف هو الأول في التسلسل الرئيسي؛ لا يضمن اختيار سلوك حسب النوع تحديد التأثير الصحيح في عرض تقديمي عشوائي.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$rotationClass = new JavaClass("com.aspose.slides.IRotationEffect");

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $behaviors = $effect->getBehaviors();
    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        if (java_instanceof($behavior, $rotationClass)) {
            $rotation = $behavior;
            $rotation->setBy(180);
        }
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx", SaveFormat::Pptx);

    $reopened = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx");
    try {
        $savedEffect = $reopened->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

        $savedBehaviors = $savedEffect->getBehaviors();
        $savedBehaviorCount = java_values($savedBehaviors->getCount());
        for ($i = 0; $i < $savedBehaviorCount; $i++) {
            $behavior = $savedBehaviors->get_Item($i);
            if (java_instanceof($behavior, $rotationClass)) {
                $rotation = $behavior;
                $preserved = abs(java_values($rotation->getBy()) - 180) < 0.001;
                echo "Rotation preserved: " . ($preserved ? "true" : "false") . PHP_EOL;
            }
        }
    } finally {
        $reopened->dispose();
    }
} finally {
    $presentation->dispose();
}
```

الناتج هو `Rotation preserved: true`. طبّق نمط الفحص حسب النوع على سلوكيات أخرى. للتحقق الشامل من الحفظ، قارن شكل الهدف، التأثير، أنواع السلوكيات وترتيبها، التوقيت، وأوامر المسار. استخدم تسامحًا عدديًا للقيم العائمة. لعرض تقديمي فيه تخطيط تحريك غير معروف، راجع [Read Shape Animations](/slides/ar/php-java/shape-animation/#read-shape-animations) لاستعراض التسلسلات الرئيسية والتفاعلية.

## **ترتيب السلوكيات، الإعدادات المسبقة، والتشغيل**

ترتيب [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) هو الترتيب المخزن لعمليات التأثير. ليس قائمة تشغيل تجعل كل سلوك ينتظر تلقائيًا السلوك السابق. يحدد التوقيت والتأثير المُحِيط الجدولة. يمكن أن تتداخل السلوكيات، وقد تتفاعل العمليات على الخاصية نفسها عبر إعدادات [additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/) و[accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/). لا تستخدم إعادة ترتيب المجموعة وحدها لجدولة “تحريك، ثم تدوير”؛ استخدم توقيتًا صريحًا أو تأثيرات منفصلة كما هو موضح في [رسوم تحريك الشكل](/slides/ar/php-java/shape-animation/).

يصف [getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType) و[getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype) للتأثير إعداده المسبق. لا يشكلان وصفًا كاملًا لشجرة سلوك معدلة. اختر الإعداد المسبق والنوع الفرعي قبل تخصيص السلوكيات: قد يُعيد تغيير الإعداد المسبق بناء المجموعة ويزيل عملياتك المخصَّصة. على سبيل المثال، قد يُستبدل سلوك تدوير مخصَّص في تأثير Spin بـ set وfilter عند تغيير الإعداد إلى Fade. أعد فحص المجموعة بعد تغيير إعداد مسبق أو نوع فرعي. قد يؤدي مسح سلوكيات الإعداد المسبق أيضًا إلى حذف عمليات الرؤية أو التهيئة التي يحتاجها الإعداد. تستخدم الأمثلة صراحةً أشكالًا مرئية وتستبدل السلوكيات؛ لا تُعيد بناء كل تنفيذ لإعداد مسبق.

## **توافق الصيغ**

شجرة سلوك محفوظة لا تضمن تشغيلًا متطابقًا في كل عارض أو مُصدّر. تحقق من البيانات المحفوظة والإخراج المُرَسَم بشكل منفصل.

| Format or output | What to verify |
| --- | --- |
| PPTX | استخدمه كالصيغة الأساسية لهذه الأمثلة. أعد فتحه للتحقق من شجرة السلوك القابلة للتحرير، ثم افحص التشغيل في نسخة PowerPoint المستهدفة. |
| PPT | قد يختلف تمثيل الثنائي القديم عن PPTX. اختبر دورة حفظ‑إعادة فتح منفصلة وتشغيل؛ لا تستنتج دعمًا لكل تركيبة مخصَّصة من نجاح إخراج PPTX. |
| PDF, PNG, JPEG, and other static slide images | تحتوي على تمثيل شريحة ثابت، وليس جدول سلوك تشغيل أو إطار رسوم متحرك نهائي مضمّن. |
| [HTML5](/slides/ar/php-java/export-to-html5/) | يمكنه تشغيل الرسوم المتحركة المدعومة عندما يتم تمكين تحريك الشكل في خيارات التصدير. اختبر تركيبات مخصَّصة في المتصفح. |
| [Animated GIF](/slides/ar/php-java/convert-powerpoint-to-animated-gif/) | يخزن إطارات مُرَسَمة، وليس سلوكيات قابلة للتحرير أو تفاعلات نقر. تحقق من الحركة المُرَسَمة فعليًا. |
| [Video](/slides/ar/php-java/convert-powerpoint-to-video/) | يرسم إطارات التحريك ويُشفّرها كفيديو. الدعم محدود إلى [الرسوم المتحركة والتأثيرات المدعومة](/slides/ar/php-java/convert-powerpoint-to-video/#supported-animations-and-effects)؛ لا تتحول الأوامر والأحداث التفاعلية إلى جدول زمني قابل للتحرير. |

## **الأسئلة المتكررة**

**لماذا يحتوي تأثيري على سلوكيات قبل أن أضيف أي شيء؟**

إن إنشاء تأثير مسبق قد يُنشئ عملياته الأساسية. افحصها قبل اتخاذ قرار بامتداد الإعداد المسبق أو استبدال سلوكياته.

**هل يجعل نقل سلوك إلى البداية تشغيله أولًا؟**

ليس بالضرورة. ترتيب المجموعة ليس بديلاً عن التوقيت. افحص التأخيرات، المدد، والتفاعلات بين العمليات على الخاصية نفسها.

**لماذا لا يحتوي أمر النهاية على نقاط؟**

هو علامة على نهاية المسار ولا يحتاج إلى إحداثيات. تحقق من مصفوفة نقاط فارغة عند فحص مسار يُقرأ من ملف.

**هل يكفي إكمال دورة حفظ‑إعادة فتح لتأكيد التشغيل؟**

لا. تؤكد إعادة الفتح حفظ الخصائص التي فحصتها. اختبر مشغل عرض الشرائح أو التصدير المتحرك بشكل منفصل لتأكيد سلوكه البصري.