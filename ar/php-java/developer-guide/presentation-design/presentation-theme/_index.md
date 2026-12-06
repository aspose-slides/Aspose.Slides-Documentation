---
title: إدارة سمات العرض في PHP
linktitle: سمة العرض
type: docs
weight: 10
url: /ar/php-java/presentation-theme/
keywords:
- سمة PowerPoint
- سمة العرض
- سمة الشريحة
- تعيين سمة
- تغيير سمة
- إدارة سمة
- سمة خارجية
- THMX
- لون السمة
- لوحة ألوان إضافية
- خط السمة
- نمط السمة
- تأثير السمة
- PowerPoint
- OpenDocument
- عرض
- PHP
- Aspose.Slides
description: "إدارة سمات العروض الرئيسية في Aspose.Slides للـ PHP عبر Java لإنشاء وتخصيص وتحويل ملفات PowerPoint مع الحفاظ على الهوية البصرية المتناسقة."
---
## **المقدمة**

تعرف سمة العرض مجموعة منسقة من الألوان، الخطوط، أنماط الخلفية، التعبئات، الخطوط، والتأثيرات. تشير الكائنات المدركة للسمة إلى هذه التعريفات المشتركة بدلاً من تخزين كل خاصية بصرية كقيمة ثابتة، وبالتالي يمكن لتغيير السمة تحديث العديد من الكائنات مرة واحدة.

في Aspose.Slides، تتوفر سمة مستوى العرض عبر [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/). يمكن أن يحتوي العرض أيضًا على استبدالات سمة في مستويات أدنى. يمكن للرأس (master) استبدال سمة العرض عبر [MasterThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/masterthememanager/)، بينما يمكن للتخطيط أو الشريحة الفردية استبدال سمتها الموروثة عبر [BaseOverrideThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/). عمليًا، يتم حل السمة الفعّالة لشريحة ما عبر سلسلة الوراثة هذه: سمة العرض، استبدال الرأس، استبدال التخطيط، واستبدال الشريحة.

![مكوّنات السمة: الألوان، الخطوط، أنماط الخلفية، والتأثيرات](theme-constituents.png)

تظهر الأقسام أدناه أكثر سير عمل السمة شيوعًا: فحص سمة، تغيير الألوان والخطوط، نسخ أو تطبيق سمة، تحديث أنماط الخلفية والتأثيرات، وقراءة القيم الفعّالة بعد حل الوراثة والاستبدالات.

## **فحص السمة**

كائن [MasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) يُظهر مخطط ألوان السمة، مخطط الخطوط، ومخطط الصيغ عبر [MasterTheme::getColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/)، [MasterTheme::getFontScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/)، و[MasterTheme::getFormatScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/). فحص هذه المجموعات قبل تعديلها مفيد بشكل خاص عندما يأتي العرض من مصدر خارجي لأن عدد ومحتوى عناصر الأنماط يمكن أن يختلف.

المثال التالي يقرأ خصائص السمة الرئيسية ويبلغ عن عدد أنماط الخلفية، التعبئة، الخط، والتأثير المخزنة في السمة:

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $theme = $presentation->getMasterTheme();

    echo "Theme name: " . $theme->getName() . PHP_EOL;
    echo "Accent 1: " . $theme->getColorScheme()->getAccent1()->getColor() . PHP_EOL;
    echo "Major Latin font: " . $theme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Minor Latin font: " . $theme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Background fill styles: " . java_values($theme->getFormatScheme()->getBackgroundFillStyles()->size()) . PHP_EOL;
    echo "Fill styles: " . java_values($theme->getFormatScheme()->getFillStyles()->size()) . PHP_EOL;
    echo "Line styles: " . java_values($theme->getFormatScheme()->getLineStyles()->size()) . PHP_EOL;
    echo "Effect styles: " . java_values($theme->getFormatScheme()->getEffectStyles()->size()) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

إذا كان الملف يستخدم عدة رؤاسات، لا تفترض أن كل شريحة لها نفس السمة الفعّالة. افحص الرؤاسة المرتبطة بالشريحة، واستخدم سير عمل السمة الفعّالة الموضح لاحقًا في هذه المقالة عندما قد تكون هناك استبدالات في التخطيط أو الشريحة.

### **الحصول على أنماط التعبئة والخط الفعّالة للون محدد**

لمقارنة أنماط السمة دون تطبيقها على الأشكال، استدعِ [createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/#createThemeEffective) على مدير سمة الشريحة. استخدم مخطط الصيغ الناتج (`getFormatScheme`) لاستدعاء `getFillStyles` و`getLineStyles`.

كلتا الطريقتين تستخدمان `styleColor` لحل الألوان التي تعتمد على القيمة المقدَّمة. يمكن للسمة تطبيق تحويلات لإنتاج درجات أفتح أو أغمق. يمكن أن تبقى الألوان الثابتة دون تغيير.

المثال التالي يقارن أنماط التعبئة والخط لسمة العرض الافتراضية الجديدة باستخدام اللونين الأحمر والأزرق.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->createThemeEffective();
    $scheme = $theme->getFormatScheme();

    foreach ([java("java.awt.Color")->RED, java("java.awt.Color")->BLUE] as $styleColor) {
        echo "Style color: " . $styleColor . PHP_EOL;

        $fillIterator = $scheme->getFillStyles($styleColor)->iterator();
        while (java_values($fillIterator->hasNext())) {
            $fill = $fillIterator->next();
            $fillType = java_values($fill->getFillType());
            echo "Fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }

        $lineIterator = $scheme->getLineStyles($styleColor)->iterator();
        while (java_values($lineIterator->hasNext())) {
            $line = $lineIterator->next();
            $fill = $line->getFillFormat();
            $fillType = java_values($fill->getFillType());
            echo "Line width: " . java_values($line->getWidth()) . " pt, fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

في السمة الافتراضية، يؤدي التحول من الأحمر إلى الأزرق إلى تغيير ألوان التعبئة الصلبة، وألوان نقاط التدرج، وألوان الخط. تبقى سماكة الخط ثابتة عند 0.75 و2 و3 نقاط. قد تنتج سمات أخرى نتائج مختلفة.

هذه الطرق تفحص أنماط السمة الفعّالة دون تغيير السمة أو تعيين أنماط للأشكال. يمكن للتنسيق المحلي تجاوز تلك الأنماط. لتفحص المظهر النهائي لشكل، راجع [Shape Effective Properties](/slides/ar/php-java/shape-effective-properties/).

## **تغيير ألوان السمة**

التعبئات، الخطوط، والنصوص المدركة للسمة يمكن أن تشير إلى لون منطقي من تعداد [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/). عندما تغير الإدخال المقابل في [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/)، يتم حل جميع الكائنات التي لا تزال تشير إلى ذلك اللون السمة مقابل القيمة الجديدة. الكائنات التي تستخدم لون RGB مباشر لا تتغير بتحديث لون السمة.

المثال الشامل التالي ينشئ شكلاً يستخدم `Accent4`، يغيّر لون السمة `Accent4` إلى الأحمر، يحفظ العرض، يعيد فتحه، ويطبع لون التعبئة الفعّال:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 100, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $shape->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $presentation->getMasterTheme()->getColorScheme()->getAccent4()->setColor(java("java.awt.Color")->RED);

    $presentation->save("theme-color.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$savedPresentation = new Presentation("theme-color.pptx");
try {
    $savedSlide = $savedPresentation->getSlides()->get_Item(0);

    $savedShape = $savedSlide->getShapes()->get_Item(0);
    $effectiveColor = $savedShape->getFillFormat()->getEffective()->getSolidFillColor();
    echo sprintf("Effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
} finally {
    $savedPresentation->dispose();
}
```

نظرًا لأن المستطيل يظل مرتبطًا بـ`Accent4`، يصبح لونه الظاهر أحمر بعد تغيير السمة. إذا استبدلت لون المخطط بلون مباشر على الشكل، فإن التغييرات اللاحقة على `Accent4` لن تؤثر على تلك التعبئة.

### **استخدام الألوان من اللوحة الإضافية**

يستخلص PowerPoint ألوانًا أفتح وأغمق من لون السمة عبر تطبيق تحويلات لونية. تعرض Aspose.Slides هذه التحويلات من خلال تعداد [ColorTransformOperation](https://reference.aspose.com/slides/php-java/aspose.slides/colortransformoperation/).

![الألوان الرئيسية للسمة والألوان الأفتح والأغمق المولدة من اللوحة الإضافية](additional-palette-colors.png)

**1** - الألوان الرئيسية للسمة.  
**2** - المتغيّرات الأفتح والأغمق المُنتجة من الألوان الرئيسية للسمة.

المثال التالي ينشئ ستة مستطيلات بناءً على `Accent4`، يطبق تحويلات سطوع على خمس منها، ويحفظ النتيجة:

```php
use aspose\slides\ColorTransformOperation;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape1 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 50, 50);
    $shape1->getFillFormat()->setFillType(FillType::Solid);
    $shape1->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $shape2 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 70, 50, 50);
    $shape2->getFillFormat()->setFillType(FillType::Solid);
    $shape2->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.2);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.8);

    $shape3 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 130, 50, 50);
    $shape3->getFillFormat()->setFillType(FillType::Solid);
    $shape3->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.6);

    $shape4 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 190, 50, 50);
    $shape4->getFillFormat()->setFillType(FillType::Solid);
    $shape4->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.6);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.4);

    $shape5 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 250, 50, 50);
    $shape5->getFillFormat()->setFillType(FillType::Solid);
    $shape5->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape5->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.75);

    $shape6 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 310, 50, 50);
    $shape6->getFillFormat()->setFillType(FillType::Solid);
    $shape6->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape6->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.5);

    $presentation->save("theme-color-palette.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

تظل هذه المتغيّرات مستندة إلى لون السمة. إذا تغير `Accent4` لاحقًا، تُعاد حساب الألوان المحوّلة من قيمة `Accent4` الجديدة.

### **ربط قيم `SchemeColor` بفتحات `ColorScheme`**

تعدد [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) يستخدم `Text1`، `Background1`، `Text2`، و`Background2`، بينما يفضح [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/) نفس فتحات السمة كـ`Dark1`، `Light1`، `Dark2`، و`Light2`. الترابط ثابت:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

هذه أسماء بديلة لنفس فتحات السمة؛ ليست قيمًا تُحوَّل ديناميكيًا من شكل إلى آخر.

## **تغيير خطوط السمة**

يحتوي مخطط الخط السمة على مجموعة خطوط رئيسية للعناوين ومجموعة خطوط فرعية للنص الأساسي. تُظهر طريقتا [FontScheme::getMajor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) و[FontScheme::getMinor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) تلك المجموعات.

يمكن استخدام معرفات خطوط السمة المتوافقة مع PowerPoint في تنسيق النص:

* `+mn-lt` - خط النص الأساسي اللاتيني (خط لاتيني صغیر)
* `+mj-lt` - خط العنوان اللاتيني (خط لاتيني كبیر)
* `+mn-ea` - خط النص الأساسي الآسيوي الشرقي (خط آسيوي شرقي صغیر)
* `+mj-ea` - خط العنوان الآسيوي الشرقي (خط آسيوي شرقي كبیر)
* `+mn-cs` - خط النص الأساسي للخط المعقد (خط معقد صغیر)
* `+mj-cs` - خط العنوان للخط المعقد (خط معقد كبیر)

المثال التالي ينشئ عنوانًا يستخدم الخط اللاتيني الرئيسي وخط نص أساسي لاتيني، ثم يغيّر خطوط السمة ويحفظ النتيجة:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $heading = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 40, 500, 60);
    $heading->getTextFrame()->setText("Theme heading");
    $heading->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mj-lt"));

    $body = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 120, 500, 60);
    $body->getTextFrame()->setText("Theme body text");
    $body->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $presentation->getMasterTheme()->getFontScheme()->getMajor()->setLatinFont(new FontData("Aptos Display"));
    $presentation->getMasterTheme()->getFontScheme()->getMinor()->setLatinFont(new FontData("Arial"));

    $presentation->save("theme-fonts.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

يتبع العنوان الخط الرئيسي والنص الأساسي يتبع الخط الفرعي. النص الذي يحتوي على اسم خط صريح بدلاً من معرف سمة لن يتحول تلقائيًا عند تغيير مخطط خطوط السمة.

يمكن أن تحتوي مجموعات الخطوط الرئيسية والفرعية أيضًا على تعيينات خطوط لأنظمة كتابة فردية، مثل السيريلية، العربية، اليابانية، الجورجية، والثعانية. للتفحص، الإضافة، الاستبدال أو الإزالة، راجع [خطوط السمة الخاصة بالنصوص](/slides/ar/php-java/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
لمزيد من المعلومات حول خطوط العرض، راجع [PowerPoint Fonts](/slides/ar/php-java/powerpoint-fonts/).
{{% /alert %}}

### **حل مراجع خطوط السمة**

عند فحص النص، قد تُعيد [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) مرجع سمة مثل `+mn-lt` بدلًا من اسم عائلة الخط. استدعِ [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) مع بيانات السمة الفعّالة المناسبة لحل ذلك المرجع. تُحدِّد السافات `+mj` و`+mn` مجموعات الخطوط الرئيسية والفرعية؛ وتُحدِّد اللاحقات `-lt`، `-ea`، و`-cs` الخطوط اللاتينية، الآسيوية الشرقية، والخط المعقد على التوالي.

احصل على السمة الفعّالة عبر [Slide::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) على الكائن الذي تنطبق سمةه على النص المفحوص. للنص العادي على شريحة، استدعِ هذه الطريقة على الشريحة لتشمل السمة الموروثة للشفرة والبدائل المحلية. عند فحص تخطيط أو رأس بحد ذاته، استخدم سمةه الفعّالة. لا تفترض أن سمة الرأس الأول تنطبق على كل شريحة.

المثال التالي ينشئ جزء نص يُشير صراحةً إلى الخط اللاتيني الفرعي. يتهيئ مخطط خطوط الشريحة عبر [OverrideTheme::initFontSchemeFromInherited](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) ويحدد عائلات الخطوط اللاتينية الرئيسية والفرعية إلى `Arial` و`Calibri`، مما يجعل النتيجة قابلة للتكرار دون ملف إدخال.

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->getOverrideTheme();
    $theme->initFontSchemeFromInherited();
    $theme->getFontScheme()->getMajor()->setLatinFont(new FontData("Arial"));
    $theme->getFontScheme()->getMinor()->setLatinFont(new FontData("Calibri"));

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 60);
    $shape->getTextFrame()->setText("Text using the minor theme font");

    $portion = $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $font = $portion->getPortionFormat()->getLatinFont();
    $effectiveTheme = $slide->createThemeEffective();
    echo $font->getFontName() . " -> " . $font->getFontName($effectiveTheme) . PHP_EOL;

    $explicitFont = new FontData("Verdana");
    echo $explicitFont->getFontName() . " -> " . $explicitFont->getFontName($effectiveTheme) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

الناتج هو `+mn-lt -> Calibri` متبوعًا بـ `Verdana -> Verdana`. يبقى المرجع المخزن دون تغيير، بينما يُرجَع اسم العائلة الصريح كما هو. إذا استخدم الجزء `+mj-lt`، سيُحل إلى `Arial` في هذه السمة.

يحدد حل مرجع السمة عائلة الخط المحددة بواسطة السمة. لا يتحقق من توفر الخط أو يحدد ملف الخط المستخدم نهائيًا بعد الاستبدال أو fallback أثناء التجسيد. راجع [Font Selection Sequence](/slides/ar/php-java/font-selection-sequence/) و[Font Substitution](/slides/ar/php-java/font-substitution/) لهذه الخطوات المنفصلة.

## **نسخ أو تطبيق سمة**

تحل سير العمل أدناه مشكلات مختلفة متعلقة بالسمة.

### **تطبيق سمة خارجية على الشرائح التابعة للرأس (Master)**

استخدم [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) عندما يكون لديك ملف سمة PowerPoint (`.thmx`) وتريد إعادة تنسيق كل الشريحة التي تعتمد على رأس معين. اختر الرأس من مجموعة [Presentation::getMasters](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/)، والتي تمثلها [MasterSlideCollection](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/)، ومرّر مسار ملف السمة إلى الطريقة.

تنفّذ الطريقة العمليات التالية:

1. ينشئ شريحة رئيسية جديدة استنادًا إلى الرأس المحدد.  
2. يطبق السمة الخارجية على الرأس الجديد.  
3. يعيّن الرأس الجديد لجميع الشرائح التي كانت تعتمد على الرأس المحدد مسبقًا.  
4. يُعيد الرأس الجديد [MasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/).

المثال التالي يطبق سمة خارجية على الشرائح التي تعتمد على الرأس الأول ويحفظ العرض:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $selectedMaster = $presentation->getMasters()->get_Item(0);
    $themedMaster = $selectedMaster->applyExternalThemeToDependingSlides("corporate-theme.thmx");

    echo "Created master: " . java_values($themedMaster->getName()) . PHP_EOL;

    $presentation->save("presentation-with-external-theme.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

قد يتسبب سمة غير صالحة، تالفة، أو غير مدعومة في حدوث [PptxReadException](https://reference.aspose.com/slides/php-java/aspose.slides/pptxreadexception/). تحقق من صحة المسارات التي يزودها المستخدمون، وتعامل مع فشل الوصول إلى نظام الملفات، واحفظ العرض فقط بعد تطبيق السمة بنجاح.

يُعاد تعيين الشرائح التي كانت تعتمد على الرأس المحدد فقط. الشرائح المرتبطة برؤاسات أخرى تحتفظ بالرؤاسات والسماة الحالية. تُحل الألوان، الخطوط، التعبئات، الخطوط، الخلفيات، والتأثيرات المدركة للسمة مقابل السمة الخارجية. قد تظل الألوان، الخطوط، التعبئات، والتنسيق الصريح الآخر دون تغيير. يمكن أن تتغلب استبدالات على مستوى التخطيط أو الشريحة على القيم الموروثة من الرأس الجديد.

قد تشير السمة إلى خطوط غير متوفرة في بيئة التنفيذ. للحصول على تجسيد وتصدير متسقين، ثبّت الخطوط المطلوبة، أو وفّرها عبر [مصادر الخطوط المخصَّصة](/slides/ar/php-java/custom-font/)، أو اضبط [استبدال الخط](/slides/ar/php-java/font-substitution/).

هذا سير عمل مباشر على مستوى الرأس: تقبل الطريقة مسار ملف `.thmx` ولا تتطلب إنشاء استبدالات سمة على مستوى الشريحة أو التخطيط يدويًا.

### **تطبيق سمات خارجية مختلفة في عرض متعدد الرؤاسات**

عندما لا يُعرف الرأس المناسب مسبقًا، احصله من شريحة تمثيلية عبر [Slide::getLayoutSlide](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) و[LayoutSlide::getMasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslide/). احفظ مراجع الرؤاسات الأصلية قبل تطبيق أي سمات لأن كل استدعاء ينشئ رأسًا آخر في العرض.

المثال التالي يستخدم شرائح من قسمين لتحديد رؤاساتهما ويطبق سمة خارجية مختلفة على كل مجموعة:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (java_values($presentation->getSlides()->size()) < 5) {
        echo "The presentation does not contain the expected representative slides." . PHP_EOL;
    } else {
        $firstGroupMaster = $presentation->getSlides()->get_Item(0)->getLayoutSlide()->getMasterSlide();
        $secondGroupMaster = $presentation->getSlides()->get_Item(4)->getLayoutSlide()->getMasterSlide();

        if (java_values($firstGroupMaster->getSlideId()) === java_values($secondGroupMaster->getSlideId())) {
            echo "The representative slides use the same master." . PHP_EOL;
        } else {
            $firstThemedMaster = $firstGroupMaster->applyExternalThemeToDependingSlides("blue-theme.thmx");
            $secondThemedMaster = $secondGroupMaster->applyExternalThemeToDependingSlides("green-theme.thmx");

            echo "First themed master: " . java_values($firstThemedMaster->getName()) . PHP_EOL;
            echo "Second themed master: " . java_values($secondThemedMaster->getName()) . PHP_EOL;

            $presentation->save("multi-master-with-external-themes.pptx", SaveFormat::Pptx);
        }
    }
} finally {
    $presentation->dispose();
}
```

التنفيذ الأول يؤثر فقط على الشرائح التي كانت تعتمد على `$firstGroupMaster`، والثاني يؤثر فقط على الشرائح التي كانت تعتمد على `$secondGroupMaster`. الشرائح المرتبطة بأي رأس آخر لا تُعاد تنسيقها.

### **الحفاظ على سمة المصدر عند نقل الشرائح**

إذا أردت نقل شريحة إلى عرض آخر مع الحفاظ على تصميمها الأصلي، استنسخ الرأس المصدر إلى العرض الهدف عبر [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/)، ثم استنسخ الشريحة عبر [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/) مع الرأس المستنسخ. ينقل هذا الرأس وتخطيطاته والسمة المرتبطة معه معًا.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $sourceSlide = $source->getSlides()->get_Item(0);

        $sourceMaster = $sourceSlide->getLayoutSlide()->getMasterSlide();
        $clonedMaster = $target->getMasters()->addClone($sourceMaster);

        $target->getSlides()->addClone($sourceSlide, $clonedMaster, true);

        $target->save("theme-preserved.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

هذا هو سير العمل المفضَّل عندما يجب أن تبدو الشريحة المصدرية نفسها في الوجهة. مجرد استنساخ المحتوى على رأس وجهة غير مرتبط قد يغيّر الألوان، الخطوط، الخلفيات، والتأثيرات المدفوعة بالسمة.

### **تطبيق قيم السمة على شريحة موجودة**

إذا كان على الشريحة الهدف البقاء على رأسها وتخطيطها الحالي، ابدأ استبدالًا على مستوى الشريحة من السمة المصدر. تنسخ طرق [OverrideTheme::initColorSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/)، [OverrideTheme::initFontSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/)، و[OverrideTheme::initFormatSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) المكوّنات الثلاثة الرئيسية للسمة إلى الاستبدال.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);

        $overrideTheme = $targetSlide->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-slide.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

يغيّر هذا السمة المستخدمة لتلك الشريحة دون تغيير السمة الموروثة للشرائح الأخرى. لإزالة الاستبدال المحلي والعودة إلى القيم الموروثة، استدعِ [OverrideTheme::clear](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/).

### **تطبيق استبدال سمة على تخطيط**

استبدال على مستوى التخطيط يطبق على الشرائح التي تستخدم ذلك التخطيط، ما لم يكن لدى شريحة معينة استبدالها الخاص. يمكن استخدام نفس طرق التهيئة عبر [LayoutSlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslidethememanager/):

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);
        
        $overrideTheme = $targetSlide->getLayoutSlide()->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-layout.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

استخدم سمة على مستوى الرأس أو العرض عندما يجب أن تتشارك العديد من التخطيطات والشرائح نفس التصميم الأساسي، واستخدم استبدال التخطيط عندما تحتاج عائلة تخطيط واحدة إلى تنسيق مختلف، واستخدم استبدال الشريحة فقط للاستثناءات الحقيقية. تجعل الاستبدالات المفرطة على مستوى الشريحة تغييرات السمة العامة لاحقًا أصعب في التنبؤ.

## **تحديث أنماط خلفية السمة**

تُخزَّن تعبئات خلفية السمة في [FormatScheme::getBackgroundFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/). قد يقدم PowerPoint خيارات خلفية أكثر في واجهته مقارنةً بعدد تعريفات التعبئة الفعلية المخزنة في هذه المجموعة لأن الواجهة يمكنها دمج تعبئات السمة مع ألوان السمة ومراجع أنماط أخرى.

![معرض أنماط خلفية PowerPoint لسمة عرض](presentation-design_8.png)

قبل استخدام نمط الخلفية، افحص المجموعة المخزَّنة و[Background::getStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/background/). مؤشر النمط `0` يعني عدم وجود تعبئة مَسْتَندة إلى سمة؛ القيم الإيجابية هي مراجع أنماط خلفية سمة. هذا يختلف عن فهرسة مجموعة PHP مباشرةً، حيث يعني `get_Item(0)` العنصر الأول المخزَّن. لا تفترض أن كل عرض يحتوي على نفس عدد أنماط تعبئة الخلفية.

المثال التالي يبلغ عن عدد تعبئات الخلفية المتاحة، يعيّن مرجع خلفية سمة إلى الرأس الأول، ويحفظ العرض:

```php
use aspose\slides\BackgroundType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("input.pptx");
try {
    $backgroundStyleCount = java_values($presentation->getMasterTheme()->getFormatScheme()->getBackgroundFillStyles()->size());
    echo "Background fill styles: " . $backgroundStyleCount . PHP_EOL;
    if ($backgroundStyleCount === 0) {
        throw new RuntimeException("The presentation theme does not contain background fill styles.");
    }

    $masterSlide = $presentation->getMasters()->get_Item(0);
    $masterSlide->getBackground()->setType(BackgroundType::Themed);
    $masterSlide->getBackground()->setStyleIndex(1);

    $presentation->save("theme-background.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

تعتمد النتيجة الظاهرة على مدخل السمة الذي يشير إليه الرأس وأي استبدالات خلفية على مستوى التخطيط أو الشريحة. إذا استخدمت شريحة خلفيتها الخاصة، قد لا يغيّر تغيير خلفية الرأس تلك الشريحة. استخدم [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) عندما تحتاج إلى معرفة الخلفية النهائية بعد تطبيق الوراثة.

{{% alert color="warning" title="Warning" %}}
لا تتعامل مع مؤشر النمط كأنه فهرس مجموعة يبدأ من الصفر. كذلك تجنّب ترميز رقم نمط من ملف واحد وفرض أنه سيظهر بنفس الشكل في ملف آخر؛ تعريفات أنماط السمة خاصة بالعرض.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
للتنسيق الخلفي المباشر ووراثة الخلفية، راجع [Presentation Background](/slides/ar/php-java/presentation-background/).
{{% /alert %}}

## **تحديث تأثيرات السمة**

يحتوي مخطط صيغ السمة على مجموعات منفصلة من أنماط التعبئة، الخط، والتأثير تُعرَض عبر [FormatScheme::getFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/)، [FormatScheme::getLineStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/)، و[FormatScheme::getEffectStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/). غالبًا ما تحتوي سمات Office على ثلاث إدخالات أساسية تتوافق بصريًا مع تنسيقات خفيفة، معتدلة، وشديدة، لكن يجب فحص كل مجموعة بدلاً من افتراض عدد ثابت.

![تأثيرات سمة خفيفة، معتدلة، وشديدة مطبقة على الشكل نفسه](presentation-design_10.png)

عند الوصول إلى هذه المجموعات في PHP، يكون فهرس المجموعة يبدأ من الصفر: `get_Item(0)` هو أول نمط مخزَّن و`get_Item(2)` هو الثالث. مؤشرات مرجع نمط الشكل مفهوم منفصل، تُعرَض عبر [ShapeStyle](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/). تعديل نمط سمة يؤثر على الأشكال التي تُشير إلى ذلك النمط؛ قد تظل الأشكال ذات التنسيق المباشر دون تغيير.

المثال التالي يتأكد من وجود الإدخالات المطلوبة، يغيّر أول نمط خط، يغيّر ثالث نمط تعبئة، يفعّل ظلًا خارجيًا في ثالث نمط تأثير، ويحفظ النتيجة:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    $formatScheme = $presentation->getMasterTheme()->getFormatScheme();
    if (java_values($formatScheme->getLineStyles()->size()) < 1 || java_values($formatScheme->getFillStyles()->size()) < 3 || java_values($formatScheme->getEffectStyles()->size()) < 3) {
        throw new RuntimeException("The theme does not contain the style entries required by this example.");
    }

    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->setFillType(FillType::Solid);
    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->RED);
    $formatScheme->getFillStyles()->get_Item(2)->setFillType(FillType::Solid);
    $formatScheme->getFillStyles()->get_Item(2)->getSolidFillColor()->setColor(new Java("java.awt.Color", 34, 139, 34));
    $effectFormat = $formatScheme->getEffectStyles()->get_Item(2)->getEffectFormat();
    $effectFormat->enableOuterShadowEffect();
    $effectFormat->getOuterShadowEffect()->setDistance(10.0);

    $presentation->save("theme-effects.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

بالنسبة للأشكال التي تُشير إلى هذه الفتحات، يصبح أول خط سمة أحمر، والثالث تعبئة سمة صلبة خضراء غابية، والثالث تأثير سمة يضيف ظلًا خارجيًا بمسافة 10 نقاط. لا يزال المظهر النهائي يعتمد على أي فتحات نمط كل شكل يُشير إليها وما إذا كان التنسيق المباشر يتجاوز السمة.

![أنماط تأثير السمة بعد تعديل الخط، التعبئة، وإعدادات الظل](presentation-design_11.png)

## **اختيار أنماط تعبئة وخط السمة لشكل**

يمكن للشكل اختيار تعبئته وحدوده بشكل مستقل عبر [ShapeStyle::setFillStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setFillStyleIndex) و[ShapeStyle::setLineStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setLineStyleIndex). لكل طريقة، يختار الفهرس `1` الإدخال الأول في مجموعة السمة المقابلة (`get_Item(0)`)، ويختار الفهرس `2` الإدخال الثاني (`get_Item(1)`).

المثال التالي يُعدّ نمطين تعبئة (ذهبي وأزرق سماوي) ونمطين خط (أزرق غامق بسمك 6 نقطة وأحمر غامق بسمك 12 نقطة) في السمة الافتراضية لعروض جديدة. يحفظ الشريحة في ثلاث مراحل لتتمكن من مقارنة النتائج في PowerPoint.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $styles = $presentation->getMasterTheme()->getFormatScheme();

    $goldFill = $styles->getFillStyles()->get_Item(0);
    $goldFill->setFillType(FillType::Solid);
    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 255, 215, 0));
    $blueFill = $styles->getFillStyles()->get_Item(1);
    $blueFill->setFillType(FillType::Solid);
    $blueFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 135, 206, 235));

    $thinLine = $styles->getLineStyles()->get_Item(0);
    $thinLine->getFillFormat()->setFillType(FillType::Solid);
    $thinLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 0, 0, 139));
    $thinLine->setWidth(6);
    $thickLine = $styles->getLineStyles()->get_Item(1);
    $thickLine->getFillFormat()->setFillType(FillType::Solid);
    $thickLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 139, 0, 0));
    $thickLine->setWidth(12);

    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();
    $left = $shapes->addAutoShape(ShapeType::Rectangle, 100, 205, 200, 130);
    $right = $shapes->addAutoShape(ShapeType::Rectangle, 420, 205, 200, 130);
    $left->getShapeStyle()->setFillStyleIndex(1);
    $right->getShapeStyle()->setFillStyleIndex(2);
    $left->getShapeStyle()->setLineStyleIndex(1);
    $right->getShapeStyle()->setLineStyleIndex(1);
    $presentation->save("01-initial.pptx", SaveFormat::Pptx);

    $right->getShapeStyle()->setLineStyleIndex(2);
    $presentation->save("02-line-changed.pptx", SaveFormat::Pptx);

    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 46, 139, 87));
    $presentation->save("03-theme-changed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| الأنماط الأولية | تغيير الحدود اليمنى | تعديل أول تعبئة سمة |
|:---:|:---:|:---:|
| ![مستطيلات ذهبية وزرقاء سماوية مع حدود رقيقة زرقاء غامقة متطابقة](theme-style-initial.png) | ![المستطيل الأزرق السماوي الآن له حد سميك أحمر غامق](theme-style-line-changed.png) | ![المستطيل الأيسر الآن أخضر وكلا الحدود غير متغيّرة](theme-style-fill-changed.png) |

تغيّر نمط خط مختلف يغيّر حدود المستطيل الأيمن فقط. تعديل أول تعبئة سمة يحدّث كل الأشكال التي تستخدمه. هنا، يتحول المستطيل الأيسر إلى اللون الأخضر فقط.

على شكل موجود، يمكن للون تعبئة محلي، لون خط، أو سمك خط أن يتجاوز ذلك الجزء من نمط السمة. إذا لم يحدث أي تأثير مرئي عند تغيير فهرس النمط، تحقق من [التنسيق المباشر](/slides/ar/php-java/shape-formatting/).

## **تحديد ما إذا كان التعبئة الصلبة الفعّالة يستخدم لون سمة**

يمكن أن تُخزَّن التعبئة مباشرةً على كائن أو تُورَث من فقرة، تخطيط، رأس، نمط سمة، أو مستوى تنسيق آخر. استدعِ [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) لحل تلك السلسلة إلى بيانات تعبئة ثابتة غير قابلة للتغيير. أولًا افحص نتيجة `getFillType`. فقط عندما تكون `FillType::Solid` يجب قراءة خصائص التعبئة الصلبة.

للتعبئة الصلبة، تُرجِع `getSolidFillColor` القيمة النهائية RGB بعد الوراثة، البحث في السمة، وتطبيق تحويلات الألوان. تُرجِع طريقة `getSolidFillSchemeColor` الفتحة المنطقية ذات الصلة من [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) مثل `Text1` أو `Accent6`. قيمة `SchemeColor::NotDefined` تعني أن التعبئة الصلبة الفعّالة ليست مستندة إلى لون مخطط. في سير عمل حيث تكون التعبئات إما ألوان سمة أو ألوان RGB مباشرة، تحدد هذه القيمة تعبئة RGB مباشرة.

لا تستخدم قيمة [ColorFormat::getSchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/colorformat/) المحلية وحدها لتصنيف تعبئة. على سبيل المثال، قد لا يحتوي جزء نص على لون مخطط معرف محليًا، وبالتالي تكون قيمته المحلية `NotDefined`، بينما تُورّث تعبئته لون سمة وتُحل إلى `Text1` أو `Accent6`. بالعكس، تُخبرك `getSolidFillSchemeColor` أي فئة من السمة أنتجت اللون الفعلي، لكنها لا تخبرك ما إذا كانت تلك الفتحة جاءت من الكائن، الفقرة، التخطيط، الرأس، أو مستوى آخر في هيكل التنسيق.

المثال التالي يحمل عرضًا، يراجع تعبئات الأشكال وتعبئات أجزاء النص، يطبع كل قيمة RGB نهائية واللون المخطط المرتبط، ويشير إلى التعبئات الصلبة التي لن تتتبع تغييرات ألوان السمة:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SchemeColor;

$auditFill = function (string $objectName, $localFill): void {
    $effectiveFill = $localFill->getEffective();

    if (java_values($effectiveFill->getFillType()) != FillType::Solid) {
        echo $objectName . ": fill type = " . java_values($effectiveFill->getFillType()) . "; not a solid fill." . PHP_EOL;
        return;
    }

    $rgb = $effectiveFill->getSolidFillColor();
    $effectiveSchemeColor = java_values($effectiveFill->getSolidFillSchemeColor());
    $localSchemeColor = java_values($localFill->getSolidFillColor()->getSchemeColor());

    echo sprintf("%s: RGB = #%02X%02X%02X", $objectName, java_values($rgb->getRed()), java_values($rgb->getGreen()), java_values($rgb->getBlue())) . PHP_EOL;
    echo $objectName . ": local scheme = " . $localSchemeColor . ", effective scheme = " . $effectiveSchemeColor . PHP_EOL;

    if ($effectiveSchemeColor == SchemeColor::NotDefined) {
        echo $objectName . ": direct RGB or another non-scheme fill; audit as theme-independent." . PHP_EOL;
    } else {
        echo $objectName . ": theme-dependent through " . $effectiveSchemeColor . "." . PHP_EOL;
    }
};

$autoShapeClass = new JavaClass("com.aspose.slides.AutoShape");
$presentation = new Presentation("input.pptx");
try {
    $slideCount = java_values($presentation->getSlides()->size());
    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);

        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            $shapeName = "Slide " . ($slideIndex + 1) . ", shape " . ($shapeIndex + 1);
            $auditFill($shapeName, $shape->getFillFormat());

            if (java_instanceof($shape, $autoShapeClass)) {
                $paragraphCount = java_values($shape->getTextFrame()->getParagraphs()->getCount());
                for ($paragraphIndex = 0; $paragraphIndex < $paragraphCount; $paragraphIndex++) {
                    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item($paragraphIndex);

                    $portionCount = java_values($paragraph->getPortions()->getCount());
                    for ($portionIndex = 0; $portionIndex < $portionCount; $portionIndex++) {
                        $portion = $paragraph->getPortions()->get_Item($portionIndex);
                        $portionName = $shapeName . ", paragraph " . ($paragraphIndex + 1) . ", portion " . ($portionIndex + 1);
                        $auditFill($portionName, $portion->getPortionFormat()->getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

توفِّر الفرع `NotDefined` قائمة تدقيق للتعبئات الصلبة التي لن تستجيب لتغييرات فتحات ألوان السمة. راجع تلك الكائنات عندما يجب أن يتبع عرضك لوحة ألوان علامة تجارية جديدة. لا يزال قيمة RGB المعروضة تُظهر المظهر الحالي، بينما توضح قيمة المخطط ما إذا كان هذا المظهر متصلًا بالسمة.

كائنات الصيغة الفعّالة هي لقطات. بعد تغيير سمة العرض، أو استبدال سمة، أو أي تنسيق مُورَّث، استدعِ `getEffective` مرة أخرى واقرأ بيانات التعبئة الفعّالة الجديدة قبل المقارنة أو الإبلاغ عن الألوان.

## **قراءة قيم السمة الفعّالة**

تُظهر كائنات السمة الخام ما تم تعريفه عند مستوى معين. تُظهر القيم الفعّالة ما يستخدمه الشريحة أو الشكل فعليًا بعد حل الوراثة والاستبدالات المحلية. لشريحة، استدعِ [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/). للخلفية، استخدم [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/)، وللتعبئة، استخدم [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/).

المثال التالي يقرأ السمة الفعّالة، الخلفية، وتعبئة الشكل الأول من شريحة:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $effectiveTheme = $slide->getThemeManager()->createThemeEffective();
    $effectiveBackground = $slide->getBackground()->getEffective();

    echo "Effective major Latin font: " . $effectiveTheme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective minor Latin font: " . $effectiveTheme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective background fill type: " . java_values($effectiveBackground->getFillFormat()->getFillType()) . PHP_EOL;

    if (java_values($slide->getShapes()->size()) > 0) {
        $effectiveFill = $slide->getShapes()->get_Item(0)->getFillFormat()->getEffective();
        echo "First shape effective fill type: " . java_values($effectiveFill->getFillType()) . PHP_EOL;
        if (java_values($effectiveFill->getFillType()) == FillType::Solid) {
            $effectiveColor = $effectiveFill->getSolidFillColor();
            echo sprintf("First shape effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

استخدم البيانات الفعّالة لتشخيص التجسيد، التحقق، والمقارنات. إذا فحصت فقط [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/)، قد تغفل استبدالًا في رأس، تخطيط، شريحة، أو شكل يُغيّر المظهر النهائي.

## **الأسئلة المتكررة**

**هل يؤثر تطبيق سمة خارجية على كل شريحة في العرض؟**

لا. [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) يعيد تعيين الشرائح التي تعتمد فقط على الرأس المحدد. الشرائح التي تستخدم رؤاسات أخرى تحتفظ بالسماات الحالية.

**هل يمكنني تطبيق سمة على شريحة واحدة دون تغيير الرأس؟**

نعم. استخدم [SlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/slidethememanager/) الخاص بالشريحة وتهيئ استبدال السمة الخاص به. يبقى التغيير محليًا لتلك الشريحة؛ تستمر الشرائح الأخرى في وراثة السمات الحالية.

**ما هي الطريقة الأكثر أمانًا لنقل سمة من عرض إلى آخر؟**

عند نقل شريحة والحفاظ على مظهرها الأصلي، استنسخ الرأس المصدر إلى الوجهة واستنسخ الشريحة باستخدام [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) و[SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/). يحتفظ ذلك بالرأس، التخطيطات، والسمة معًا.

**كيف يمكنني رؤية القيم الفعّالة بعد الوراثة والاستبدالات؟**

استخدم [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) لشريحة أو سمة تخطيط، واستخدم طرق البيانات الفعّالة المقابلة لكائنات الصيغة مثل [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) و[FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/). تُعيد هذه الواجهات القيم المحلولة بعد تطبيق الوراثة والاستبدالات.