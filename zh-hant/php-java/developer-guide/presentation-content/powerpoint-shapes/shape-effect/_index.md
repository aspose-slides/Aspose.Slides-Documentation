---
title: 在簡報中使用 PHP 套用圖形效果
linktitle: 圖形效果
type: docs
weight: 30
url: /zh-hant/php-java/shape-effect/
keywords:
- 圖形效果
- 陰影效果
- 反射效果
- 發光效果
- 柔化邊緣效果
- 效果格式
- PowerPoint
- 簡報
- PHP
- Aspose.Slides
description: "使用 Aspose.Slides for PHP via Java 以先進的圖形效果轉換您的 PPT 和 PPTX 檔案——在數秒內打造引人注目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 中的效果可讓圖形更突出，但它們與[填充](/slides/zh-hant/php-java/shape-formatting/#gradient-fill)或輪廓不同。使用 PowerPoint 效果，您可以在圖形上製作逼真的反射、擴散圖形的發光等。

![形狀效果](shape-effect.png)

PowerPoint 提供六種可套用於圖形的效果。您可以對圖形套用一種或多種效果。

某些效果組合看起來比其他組合更佳。為此，PowerPoint 在 **預設** 下提供選項。預設選項是已知看起來不錯的兩種或多種效果的組合。這樣，透過選取預設，您就不必花時間測試或組合不同效果以找出合適的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) 類別中提供屬性與方法，讓您在 PowerPoint 簡報的圖形上套用相同的效果。

## **套用陰影效果**

Aspose.Slides for PHP via Java 支援圖形的外部與內部陰影。您可以自訂其顏色、方向、距離和模糊半徑，以符合簡報的設計。

### **套用外部陰影**

使用外部陰影可讓卡片或面板在投影片背景上更為突出。陰影延伸至圖形邊緣之外，給人圖形懸浮於投影片之上的感覺。調整其顏色、方向、距離和模糊半徑，以符合範本的光源與樣式。

以下 PHP 程式碼示範如何將[外部陰影效果](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect)套用於矩形：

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

![陰影效果](shadow_effect.png)

#### **在圖形旋轉時控制陰影方向**

預設情況下，外部陰影會隨圖形一起旋轉。若要讓不同旋轉角度的圖形看起來光源方向相同，請以 `false` 呼叫[setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape)，並使用[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection)為它們的陰影設定相同的方向。

此範例建立兩個藍色箭頭，灰色陰影向右偏移 42 點 (0°)。接著複製投影片，將兩個箭頭同時順時針旋轉 90°。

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

在第二張投影片中，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右。兩個陰影的方向皆維持 0°。

![PowerPoint 旋轉前後的渲染。兩個陰影起始皆在右側。旋轉後，左側箭頭的陰影移至下方，右側箭頭的陰影仍保持在右側。](arrow-shadow-rotation.png)

### **套用內部陰影**

在重現範本視覺樣式時，使用內部陰影可為卡片或面板營造凹陷的感覺。外部陰影延伸至圖形外部，使其看起來抬升；內部陰影則在圖形邊緣內側著色。

呼叫[enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect)，再設定由[getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect)回傳的陰影。較大的模糊半徑會產生較柔和的邊緣。

以下 PHP 範例建立一個淡藍色卡片，帶有深灰色內部陰影，並將其儲存為 PPTX 檔案。陰影方向為 225 度，距離為 7 點，模糊半徑為 6 點：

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

![帶有內部陰影的淡藍色矩形](inner_shadow_effect.png)

若要移除內部陰影，請對圖形的 effect format 呼叫[disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect)。

### **套用、變更與移除預設陰影**

呼叫[enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect)以啟用預設陰影。使用[setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset)選取[PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/)或在同一圖形上切換至其他樣式。呼叫[disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect)可在保留填色與輪廓的同時移除陰影。

此 PHP 範例在前三個階段之後每次皆複製矩形，讓您在同一投影片上並排比較四個階段。兩個陰影的偏移皆為 10 點。225° 的方向將第一個陰影置於矩形左上方，45° 的方向則將第二個陰影置於右下方。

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

| 原始 | 第一個預設 | 第二個預設 | 移除後 |
| :---: | :---: | :---: | :---: |
| ![無陰影](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![移除陰影後無陰影](preset_shadow_removed.png) |

## **套用反射效果**

在 Aspose.Slides for PHP via Java 中套用反射效果時，您可以為圖形加入鏡像式反射，並調整距離、透明度與大小等參數。此效果可提升簡報的美感，使圖形看起來更精緻、專業。透過簡單的程式碼即可快速在多個元素上套用，確保設計的一致性。

以下 PHP 程式碼示範如何將[反射效果](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect)套用於圖形：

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

![反射效果](reflection_effect.png)

### **控制反射淡入淡出**

[setStartPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartPosAlpha) 與 [setEndPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndPosAlpha) 指定**淡入開始與結束的位置**，以梯度距離的百分比表示。[setStartReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartReflectionOpacity) 與 [setEndReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndReflectionOpacity) 指定**在那些位置的透明度**。例如，當位置分別為 0% 與 50%，不透明度為 80% 與 0% 時，反射在 0% 處以 80% 不透明度開始，並在梯度中點逐漸變為完全透明。

[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setDirection) 設定反射相對於圖形的偏移角度。[setFadeDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setFadeDirection) 設定透明度變化的角度。範例將五個反射皆放在其矩形下方，並保持比例、距離與模糊相同。

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(720, 200, SlideSizeScaleType::DoNotScale);
    $slide = $presentation->getSlides()->get_Item(0);

    // 開始位置（%）、結束位置（%）、開始不透明度（%）、結束不透明度（%）、淡入角度（度）。
    $settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    foreach ($settings as $i => $fade) {
        $x = 16 + 144 * $i;

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 48, 112, 62);
        $shape->getEffectFormat()->enableReflectionEffect();
        $reflection = $shape->getEffectFormat()->getReflectionEffect();
        $reflection->setRectangleAlign(RectangleAlignment::Bottom);
        $reflection->setDirection(90);
        $reflection->setDistance(6);
        $reflection->setScaleHorizontal(100);
        $reflection->setScaleVertical(-100);
        $reflection->setBlurRadius(0);
        $reflection->setStartPosAlpha($fade[0]);
        $reflection->setEndPosAlpha($fade[1]);
        $reflection->setStartReflectionOpacity($fade[2]);
        $reflection->setEndReflectionOpacity($fade[3]);
        $reflection->setFadeDirection($fade[4]);
    }

    $presentation->save("reflection_fade.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![同一排的五個標記矩形。前四個反射向下淡出，最後一個向右淡出。](reflection_fade.png)

說明圖從左至右展示了五種設定。

- **基線。** 不透明度從 80% 緩降至 0%，覆蓋整個反射高度。
- **較晚開始。** 上半部保持 80% 不透明度，淡出從中間開始。
- **較早結束。** 反射在中間即降至 0% 不透明度，下半部變為透明。
- **不同不透明度。** 淡出跨越全部高度，起始 50% 不透明度，結束 25%，因此底部仍可見。
- **水平淡出。** 將最右側矩形與最左側的基線比較。兩者的反射皆向下偏移 90°。將淡出角度由 90° 改為 0°，則梯度向右轉。

## **套用發光效果**

在 Aspose.Slides for PHP via Java 中套用發光效果時，您可以為圖形添加柔和的光暈，並調整顏色與大小等屬性。此效果有助於讓圖形更突出，為簡報增添吸引人的視覺元素。實作簡單，只需少量程式碼，即可提升投影片的整體外觀。

以下 PHP 程式碼示範如何將[發光效果](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect)套用於圖形：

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

![發光效果](glow_effect.png)

## **套用柔化邊緣效果**

在 Aspose.Slides for PHP via Java 中套用柔化邊緣效果時，您可以在圖形的邊緣周圍建立平滑、模糊的過渡。此效果增添更細緻、柔和的外觀，適合需要柔和外貌的設計。您可以輕鬆調整半徑等參數，以在簡報的各種圖形上取得理想效果。

以下 PHP 程式碼示範如何將[柔化邊緣效果](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect)套用於圖形：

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

![柔化邊緣效果](soft_edges_effect.png)

## **套用模糊效果**

使用圖形模糊可軟化圖形的填色與輪廓，同時保持圖形可編輯。對圖形的 effect format 呼叫[setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect)。半徑以點為單位 (1/72 吋)：使用非負值，值越大模糊程度越強。半徑為 0 時外觀不變。

[getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) 設定控制效果的可見範圍。`false` 時，模糊會被裁剪至原始繪製範圍，包括輪廓；`true` 時，模糊可延伸超出該範圍。無論設定為何，都不會改變圖形的位置或尺寸。

下表比較使用相同填色、輪廓與圖形尺寸時的效果。上排使用 `grow = false`；下排使用 `grow = true`。

![原始矩形與模糊半徑 5 點與 15 點的比較，分別在關閉與啟用 grow 時顯示](shape_blur_comparison.png)

此 PHP 範例建立一個橙色矩形，搭配深藍色輪廓，先套用 5 點模糊，然後再次呼叫[setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect)改為 15 點模糊，並將兩個模糊狀態皆儲存。最後呼叫[disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect)並儲存未模糊的圖形。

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

圖形模糊同時影響填色與輪廓。柔化邊緣效果會淡化圖形的邊緣，而陰影模糊僅軟化陰影。影像轉換效果作用於影像內容；本例直接於圖形的 effect format 套用模糊，未將圖形轉換為影像。

## **套用填色覆蓋**

圖形的[getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) 方法會回傳其基礎填色設定。呼叫[enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) 可加入第二層填色。對由[getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) 回傳的覆蓋層呼叫[getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) 以設定覆蓋顏色。其[setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) 方法接受[FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) 值，控制兩層填色的混合方式。

此範例保留原始藍色矩形作為比較。先對副本套用實心珊瑚色覆蓋，接著在下一個副本僅變更混合模式。最後一個副本呼叫[disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect)移除覆蓋，顯示基礎填色。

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

在 PowerPoint 中，`Multiply` 會使藍色矩形變暗，`Screen` 會使其變亮。移除覆蓋後，最後一個矩形與原始相同。

![PowerPoint 中的四個矩形，從左至右依序為：原始藍色、使用 Multiply 變暗、使用 Screen 變亮、移除覆蓋後再次呈藍色](fill_overlay_comparison.png)

## **常見問答**

**我可以對同一圖形套用多個效果嗎？**

可以，您可以在單一圖形上結合陰影、反射、發光等不同效果，以打造更具動態感的外觀。

**哪些圖形可以套用效果？**

您可以對各種圖形套用效果，包括自動圖形、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組圖形套用效果嗎？**

可以，效果會套用至整個群組。