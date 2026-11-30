---
title: Применение эффектов формы в презентациях с использованием PHP
linktitle: Эффект формы
type: docs
weight: 30
url: /ru/php-java/shape-effect/
keywords:
- эффект формы
- эффект тени
- эффект отражения
- эффект свечения
- эффект мягких краев
- формат эффекта
- PowerPoint
- презентация
- PHP
- Aspose.Slides
description: "Преобразуйте свои файлы PPT и PPTX с помощью расширенных эффектов формы, используя Aspose.Slides for PHP via Java — создавайте впечатляющие, профессиональные слайды за считанные секунды."
---
## **Введение**

Хотя эффекты в PowerPoint можно использовать, чтобы выделить форму, они отличаются от [заливок](/slides/ru/php-java/shape-formatting/#gradient-fill) или контуров. С помощью эффектов PowerPoint вы можете создавать убедительные отражения на форме, распространять свечение формы и т.д.

![Эффект формы](shape-effect.png)

PowerPoint предоставляет шесть эффектов, которые можно применять к формам. Можно применить один или несколько эффектов к форме.

Некоторые комбинации эффектов выглядят лучше других. По этой причине PowerPoint предоставляет параметры в разделе **Preset**. Параметры Preset — это комбинации двух и более эффектов, которые, как известно, выглядят хорошо. Таким образом, выбрав предустановку, вам не придётся тратить время на тестирование или комбинирование разных эффектов в поисках удачной комбинации.

Aspose.Slides предоставляет свойства и методы класса [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/), которые позволяют применять те же эффекты к формам в презентациях PowerPoint.

## **Применение эффекта тени**

Aspose.Slides for PHP via Java поддерживает внешние и внутренние тени для форм. Вы можете настраивать их цвет, направление, расстояние и радиус размытия, чтобы соответствовать дизайну вашей презентации.

### **Применение внешней тени**

Используйте внешнюю тень, чтобы карта или панель выделялись на фоне слайда. Тень выходит за пределы краёв формы, создавая впечатление, что форма поднята над слайдом. Настройте её цвет, направление, расстояние и радиус размытия в соответствии со светом и стилем вашего шаблона.

Этот PHP‑код показывает, как применить [внешний эффект тени](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) к прямоугольнику:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableOuterShadowEffect();
    $shadowColor = new Java("java.awt.Color", 169, 169, 169);
    $shape->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor($shadowColor);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDistance(10);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDirection(45);

    $presentation->save("shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Эффект тени](shadow_effect.png)

#### **Управление направлением тени при вращении формы**

По умолчанию внешняя тень вращается вместе с формой. Чтобы формы с разными углами поворота выглядели освещёнными из одного направления, вызовите [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) со значением `false` и используйте [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection), чтобы задать одинаковое направление тени.

В примере создаются две голубые стрелки с серыми тенями, смещёнными на 42 пункта вправо (0°). Затем слайд дублируется, и обе стрелки вращаются на 90° по часовой стрелке.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $before = $presentation->getSlides()->get_Item(0);
    
    $left = $before->getShapes()->addAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
    $left->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $left->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $left->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $left->getEffectFormat()->enableOuterShadowEffect();
    $shadow = $left->getEffectFormat()->getOuterShadowEffect();
    $shadow->getShadowColor()->setColor(java("java.awt.Color")->GRAY);
    $shadow->setDirection(0);
    $shadow->setDistance(42);
    $shadow->setBlurRadius(0);
    $shadow->setRotateShadowWithShape(true);

    $right = $before->getShapes()->addClone($left);
    $right->setX(395);
    $right->getEffectFormat()->getOuterShadowEffect()->setRotateShadowWithShape(false);

    $after = $presentation->getSlides()->addClone($before);
    foreach ($after->getShapes()->toArray() as $arrow) {
        $arrow->setRotation(90);
    }

    $presentation->save("arrow_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

На втором слайде левая стрелка отбрасывает тень вниз, тогда как у правой стрелки тень остаётся направленной вправо. Настроенное направление остаётся 0° для обеих теней.

![На первом слайде обе тени находятся справа. После поворота тень перемещается вниз под левую стрелку и остаётся справа от правой стрелки.](arrow-shadow-rotation.png)

### **Применение внутренней тени**

При воссоздании визуального стиля шаблона используйте внутреннюю тень, чтобы придать карте или панели вдавленный вид. Внешняя тень выходит за пределы формы и делает её выглядящей поднятой, тогда как внутренняя тень затемняет внутренние края.

Вызовите [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect), затем настройте тень, возвращаемую [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect). Большие значения радиуса размытия дают более мягкие края.

Этот PHP‑пример создаёт светло‑голубую карту с тёмно‑серой внутренней тенью и сохраняет её как файл PPTX. Направление тени — 225°; расстояние — 7 пунктов; радиус размытия — 6 пунктов:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 200, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 173, 216, 230);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $shape->getEffectFormat()->enableInnerShadowEffect();
    $shadow = $shape->getEffectFormat()->getInnerShadowEffect();
    $shadowColor = new Java("java.awt.Color", 105, 105, 105);
    $shadow->getShadowColor()->setColor($shadowColor);
    $shadow->setDirection(225);
    $shadow->setDistance(7);
    $shadow->setBlurRadius(6);

    $presentation->save("inner_shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Светло‑голубой прямоугольник с внутренней тенью](inner_shadow_effect.png)

Чтобы удалить внутреннюю тень, вызовите [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) у формата эффектов формы.

### **Применение, изменение и удаление предустановленной тени**

Вызовите [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect), чтобы включить предустановленную тень. Используйте [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) для выбора [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) или переключения на другой стиль у той же формы. Вызовите [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect), чтобы удалить тень, сохранив заливку и контур.

Этот PHP‑пример клонирует прямоугольник после каждой из первых трёх стадий, чтобы вы могли сравнить все четыре стадии рядом на одном слайде. Обе тени смещены на 10 пунктов. Направление 225° размещает первую тень сверху слева от прямоугольника, а 45° — вторую снизу справа.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\PresetShadowType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(800, 120, SlideSizeScaleType::DoNotScale);
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $shape = $shapes->addAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $lineFill = $shape->getLineFormat()->getFillFormat();
    $lineFill->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $lineFill->getSolidFillColor()->setColor($lineColor);
    $shape->getTextFrame()->setText("No shadow");
    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
    $paragraph->getParagraphFormat()->getDefaultPortionFormat()->setFontHeight(14);
    $shapes->addClone($shape);

    $shape->setX(215);
    $effects = $shape->getEffectFormat();
    $effects->enablePresetShadowEffect();
    $shadow = $effects->getPresetShadowEffect();
    $shadow->setPreset(PresetShadowType::TopLeftDropShadow);
    $shadow->setDistance(10);
    $shadow->setDirection(225);
    $shape->getTextFrame()->setText("TopLeftDropShadow");
    $shapes->addClone($shape);

    $shape->setX(415);
    $shadow->setPreset(PresetShadowType::BottomRightDropShadow);
    $shadow->setDirection(45);
    $shape->getTextFrame()->setText("BottomRightDropShadow");
    $shapes->addClone($shape);

    $shape->setX(615);
    $effects->disablePresetShadowEffect();
    $shape->getTextFrame()->setText("No shadow");

    $presentation->save("preset_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Оригинал | Первый предустановленный | Второй предустановленный | После удаления |
| :---: | :---: | :---: | :---: |
| ![Без тени](preset_shadow_original.png) | ![Тень сверху слева](preset_shadow_top_left.png) | ![Тень снизу справа](preset_shadow_bottom_right.png) | ![Без тени после удаления](preset_shadow_removed.png) |

## **Применение эффекта отражения**

Чтобы применить эффект отражения в Aspose.Slides for PHP via Java, вы можете добавить зеркальное отражение к формам, регулируя такие параметры, как расстояние, прозрачность и размер. Этот эффект улучшает эстетический вид ваших презентаций, придавая форму более полированное и изысканное ощущение. Реализация проста и позволяет быстро применять её к нескольким элементам для согласованного дизайна.

Этот PHP‑код показывает, как применить [эффект отражения](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) к форме:

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableReflectionEffect();
    $shape->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::Bottom);
    $shape->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $shape->getEffectFormat()->getReflectionEffect()->setDistance(40);
    $shape->getEffectFormat()->getReflectionEffect()->setBlurRadius(2);

    $presentation->save("reflection_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Эффект отражения](reflection_effect.png)

## **Применение эффекта свечения**

Чтобы применить эффект свечения к форме в Aspose.Slides for PHP via Java, вы можете добавить мягкое светящееся сияние вокруг формы, настраивая такие свойства, как цвет и размер. Этот эффект помогает выделить формы и добавляет привлекательный визуальный элемент к вашей презентации. Реализовать его легко, используя минимальный объём кода, что улучшает общий вид ваших слайдов.

Этот PHP‑код показывает, как применить [эффект свечения](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) к форме:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableGlowEffect();
    $shape->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->MAGENTA);
    $shape->getEffectFormat()->getGlowEffect()->setRadius(15);

    $presentation->save("glow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Эффект свечения](glow_effect.png)

## **Применение эффекта мягких краев**

Чтобы применить эффект мягких краев в Aspose.Slides for PHP via Java, вы можете создать плавный размытый переход по краям формы. Этот эффект добавляет более нежный и изысканный вид, идеально подходящий для дизайнов, требующих мягкого появления. Вы легко можете регулировать такие параметры, как радиус, чтобы достичь нужного результата на разных формах в вашей презентации.

Этот PHP‑код показывает, как применить [эффект мягких краев](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) к форме:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 150);
    $shape->getEffectFormat()->enableSoftEdgeEffect();
    $shape->getEffectFormat()->getSoftEdgeEffect()->setRadius(8);

    $presentation->save("soft_edges_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Эффект мягких краёв](soft_edges_effect.png)

## **Применение эффекта размытия**

Используйте размытие формы, чтобы смягчить её заливку и контур, оставляя форму редактируемой. Вызовите [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) у формата эффектов формы. Радиус измеряется в пунктах (1/72 дюйма): используйте неотрицательное значение, большие значения дают более сильное размытие. Радиус 0 не меняет внешний вид.

Параметр [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) управляет видимыми границами эффекта. При `false` размытие ограничено исходными границами рисунка, включая контур. При `true` размытие может выходить за эти границы. Ни одна из настроек не меняет положение или размеры формы.

Сравнение ниже использует одни и те же заливку, контур и размеры формы. Верхний ряд — `grow = false`; нижний ряд — `grow = true`.

![Оригинальный прямоугольник сравнивается с радиусами размытия 5 и 15 пунктов, при отключённом и включённом росте](shape_blur_comparison.png)

Этот PHP‑пример создаёт оранжевый прямоугольник с тёмно‑синим контуром, применяет размытие радиусом 5 пунктов, затем обновляет его до размытия 15 пунктов, вызвав [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) ещё раз. Он сохраняет оба размытия, затем вызывает [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) и сохраняет форму без размытия.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 80, 160, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 255, 165, 0);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $shape->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor($lineColor);
    $shape->getLineFormat()->setWidth(8);

    $shape->getEffectFormat()->setBlurEffect(5, false);
    $presentation->save("shape_blur_5.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->setBlurEffect(15, true);
    $presentation->save("shape_blur_15.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->disableBlurEffect();
    $presentation->save("shape_blur_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Размытие формы воздействует одновременно на заливку и контур. Эффект мягких краев размывает края формы, тогда как размытие тени смягчает только тень. Эффекты преобразования изображений работают с содержимым изображения; в этом примере размытие применяется непосредственно к формату эффектов формы без преобразования её в изображение.

## **Применение наложения заливки**

Метод [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) формы возвращает её базовые настройки заливки. Вызовите [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect), чтобы добавить вторую заливку. Используйте [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) у наложения, возвращаемого [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect), чтобы задать цвет наложения. Его метод [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) принимает значение [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/), которое управляет тем, как две заливки комбинируются.

В примере оригинальный синий прямоугольник сохраняется для сравнения. На копии применяется сплошное коралловое наложение, затем на следующей копии меняется только режим смешивания. На последней копии [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) удаляет наложение, раскрывая базовую заливку.

```php
use aspose\slides\FillBlendMode;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $original = $shapes->addAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
    $original->getFillFormat()->setFillType(FillType::Solid);
    $original->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 80, 140, 200));
    $original->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $multiply = $shapes->addClone($original);
    $multiply->setX(170);
    $multiply->getEffectFormat()->enableFillOverlayEffect();
    $overlay = $multiply->getEffectFormat()->getFillOverlayEffect();
    $overlay->getFillFormat()->setFillType(FillType::Solid);
    $overlay->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 200, 100, 80));
    $overlay->setBlend(FillBlendMode::Multiply);

    $screen = $shapes->addClone($multiply);
    $screen->setX(330);
    $screen->getEffectFormat()->getFillOverlayEffect()->setBlend(FillBlendMode::Screen);

    $removed = $shapes->addClone($multiply);
    $removed->setX(490);
    $removed->getEffectFormat()->disableFillOverlayEffect();

    $presentation->save("fill_overlay.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

В PowerPoint режим `Multiply` затемняет синий прямоугольник, а `Screen` осветляет его. После удаления наложения последний прямоугольник совпадает с оригиналом.

![Четыре прямоугольника в PowerPoint слева направо: оригинальный синий, затемнённый умножением, осветлённый экраном и снова синий после удаления наложения](fill_overlay_comparison.png)

## **Вопросы и ответы**

**Можно ли применить несколько эффектов к одной и той же форме?**

Да, вы можете комбинировать различные эффекты, такие как тень, отражение и свечение, на одной форме, чтобы создать более динамичный внешний вид.

**Каким формам можно применять эффекты?**

Эффекты можно применять к различным формам, включая автофигуры, диаграммы, таблицы, изображения, объекты SmartArt, объекты OLE и др.

**Можно ли применять эффекты к сгруппированным формам?**

Да, эффекты можно применять к сгруппированным формам. Эффект будет применён ко всей группе.