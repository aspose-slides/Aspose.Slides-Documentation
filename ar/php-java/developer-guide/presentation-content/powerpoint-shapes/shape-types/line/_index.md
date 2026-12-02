---
title: إضافة أشكال الخط إلى العروض التقديمية في PHP
linktitle: خط
type: docs
weight: 50
url: /ar/php-java/line/
keywords:
- خط
- إنشاء خط
- إضافة خط
- خط بسيط
- تكوين الخط
- تخصيص الخط
- نمط الشرط
- رأس السهم
- PowerPoint
- عرض تقديمي
- PHP
- Aspose.Slides
description: "أضف خطوطًا أفقية وأسهمًا إلى شرائح PowerPoint في PHP باستخدام Aspose.Slides for PHP عبر Java. خصّص عرض الخط، وأنماط الشرط، والألوان، ورؤوس الأسهم."
---
## **نظرة عامة**

يتيح Aspose.Slides for PHP عبر Java رسم خطوط على شرائح PowerPoint وتنسيقها في PHP. تستخدم الأمثلة أدناه نفس الخط الأفقي لتوضح كيفية ضبط موضعه وطوله وكيفية تغيير الحد ورؤوس السهام لمظهره.

## **إنشاء خط بسيط**

استخدم [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) مع [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) لرسم خط على الشريحة الأولى. يبدأ الخط 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. عرض قدره 300 نقطة وارتفاع صفر يجعل الخط يمتد أفقياً إلى اليمين.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **إنشاء خط على شكل سهم**

استخدم [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) لتنسيق الخط وتعيين نقاط نهايته بشكل مستقل. في هذا المثال، يحدد بيضاوي قصير الطرف الأيسر وسهم مثلثي طويل يشير إلى اليمين. الحد اللون القرمزي عرضه 10 نقاط، مع شريط سميك بين شريطيّن رفيعين ونمط dash‑dot متكرر.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **مقارنة عرض رؤوس السهام**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) يحدد سمك الخط بالنقاط. في كل طرف، يحدد نمط رأس السهم الشكل، وتحدد الطول حجمه على طول الخط، وتحدد العرض حجمه عبر الخط. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) و[setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) يأخذان كل منهما حجمًا نسبيًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium`، أو `Wide`. حدد نمط رأس السهم المرئي في كل طرف تريد تنسيقه. عند اختيار `None`، لا يكون لإعداد العرض أي تأثير مرئي على ذلك الطرف.

ترسم هذه المثال أربعة خطوط بطول 6 نقاط مع رؤوس سهام مثلثية متوسطّة الطول. تتغير فقط عرض رؤوس السهام. يجمع الخط الأخير رأس سهم بداية ضيق مع رأس سهم نهاية واسع.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

من الأعلى إلى الأسفل، يعرض PowerPoint سهمين ضيقين، وسهمين متوسطين، وسهمين واسعين، وسهمًا ضيقًا على اليسار مقترنًا بسهم واسع على اليمين.

![أربعة خطوط أفقية بسماكة متساوية بأعرض مختلفة لبداية ونهاية رؤوس السهام](arrowhead-widths.png)

## **الأسئلة المتكررة**

**كيف يمكنني جعل الخط يبقى مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) و[ربط نقاط نهايته بالأشكال](/slides/ar/php-java/connector/). يبقى الخط البسيط في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات السمة؟**

اقرأ [الخصائص الفعالة](/slides/ar/php-java/shape-effective-properties/). استدعِ [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) على تنسيق الخط لقراءة إعدادات الحد المحلولة، ثم اقرأ تنسيق التعبئة الخاص به للحصول على إعدادات التعبئة المحلولة.

**هل يمكنني منع المستخدمين من تحريك أو تغيير حجم الخط؟**

نعم. استخدم [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) لـ[قفل الحركة أو تغيير الحجم أو كليهما](/slides/ar/php-java/applying-protection-to-presentation/).