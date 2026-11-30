---
title: PHP を使用してプレゼンテーションに形状エフェクトを適用する
linktitle: 形状エフェクト
type: docs
weight: 30
url: /ja/php-java/shape-effect/
keywords:
- 形状エフェクト
- 影エフェクト
- 反射エフェクト
- グローエフェクト
- ソフトエッジエフェクト
- エフェクト形式
- PowerPoint
- プレゼンテーション
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java を使用して、PPT と PPTX ファイルに高度な形状エフェクトを適用し、数秒で印象的でプロフェッショナルなスライドを作成します。"
---
## **はじめに**

PowerPoint のエフェクトは形状を目立たせるために使用できますが、[塗り](/slides/ja/php-java/shape-formatting/#gradient-fill)や輪郭とは異なります。PowerPoint のエフェクトを使用すると、形状にリアルな反射を作成したり、形状の光彩を広げたりすることができます。

![Shape effect](shape-effect.png)

PowerPoint では、形状に適用できる 6 つのエフェクトが用意されています。1 つまたは複数のエフェクトを形状に適用できます。

エフェクトの組み合わせの中には、他よりも見栄えが良いものがあります。そのため、PowerPoint は **プリセット** のオプションを提供しています。プリセットは、見栄えが良いと知られている 2 つ以上のエフェクトの組み合わせです。プリセットを選択すれば、異なるエフェクトを試したり組み合わせて最適な組み合わせを探す時間を節約できます。

Aspose.Slides は、PowerPoint プレゼンテーションの形状に同じエフェクトを適用できるように、[EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) クラスのプロパティとメソッドを提供します。

## **影エフェクトの適用**

Aspose.Slides for PHP via Java は、形状の外側シャドウと内側シャドウをサポートしています。色、方向、距離、ぼかし半径をカスタマイズして、プレゼンテーションのデザインに合わせることができます。

### **外側シャドウの適用**

外側シャドウを使用すると、カードやパネルをスライドの背景から際立たせることができます。シャドウは形状のエッジの外側まで広がり、形状がスライド上で持ち上げられているように見えます。色、方向、距離、ぼかし半径を調整して、テンプレートの照明やスタイルに合わせましょう。

この PHP コードは、矩形に [外側シャドウ エフェクト](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) を適用する方法を示しています：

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

![Shadow effect](shadow_effect.png)

#### **形状が回転する場合のシャドウ方向の制御**

デフォルトでは、外側シャドウは形状と共に回転します。異なる回転角度の形状を同じ方向から照らされたように見せるには、`false` を指定して [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) を呼び出し、[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) でシャドウの方向を同じに設定します。

この例では、右方向に 42 ポイントずらした灰色のシャドウを持つ青い矢印を 2 本作成します (0°)。その後、スライドを複製し、2 本の矢印を時計回りに 90° 回転させます。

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

2 枚目のスライドでは、左側の矢印は下方向にシャドウを落とし、右側の矢印は依然として右方向にシャドウを落とします。設定された方向は両方のシャドウで 0° のままです。

![90° 回転前後の PowerPoint のレンダリング。両方のシャドウは最初は右側にあります。回転後、左矢印の下にシャドウが移動し、右矢印は右側のままです。](arrow-shadow-rotation.png)

### **内側シャドウの適用**

テンプレートのビジュアルスタイルを再現する際は、内側シャドウを使用してカードやパネルに凹んだ外観を付けます。外側シャドウは形状の外側に広がり、持ち上げられたように見せますが、内側シャドウはエッジの内部を陰影付けします。

[enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect) を呼び出し、次に [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect) が返すシャドウを設定します。ぼかし半径の値が大きいほど、エッジが柔らかくなります。

この PHP の例は、薄い青のカードに濃い灰色の内側シャドウを付け、PPTX ファイルとして保存します。シャドウの方向は 225 度、距離は 7 ポイント、ぼかし半径は 6 ポイントです：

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

![内側シャドウ付きの薄青い矩形](inner_shadow_effect.png)

内側シャドウを削除するには、形状の effect format で [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) を呼び出します。

### **プリセットシャドウの適用、変更、削除**

[enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) を呼び出してプリセットシャドウを有効にします。[setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) を使用して [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) を選択するか、同じ形状で別のスタイルに切り替えます。[disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) を呼び出すと、塗りと輪郭は保持したままシャドウを削除できます。

この PHP の例では、最初の 3 段階の後に矩形を複製し、1 スライド上で 4 段階を横に比較できるようにしています。両方のシャドウは 10 ポイントオフセットです。方向が 225° の場合、最初のシャドウは矩形の左上に配置され、45° の場合は右下に配置されます。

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

| 元の形状 | 最初のプリセット | 2 番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![シャドウなし](preset_shadow_original.png) | ![左上ドロップシャドウ](preset_shadow_top_left.png) | ![右下ドロップシャドウ](preset_shadow_bottom_right.png) | ![削除後のシャドウなし](preset_shadow_removed.png) |

## **反射エフェクトの適用**

Aspose.Slides for PHP via Java で反射エフェクトを適用するには、形状に鏡のような反射を追加し、距離、透明度、サイズなどのパラメータを調整します。このエフェクトは、形状に洗練された外観を付与し、プレゼンテーションの美観を高めます。シンプルなコードで簡単に実装でき、複数の要素に迅速に適用してデザインの一貫性を保つことができます。

この PHP のコードは、形状に [反射エフェクト](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) を適用する方法を示しています：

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

![反射エフェクト](reflection_effect.png)

## **グローエフェクトの適用**

Aspose.Slides for PHP via Java で形状にグローエフェクトを適用するには、形状の周囲に柔らかく光るオーラを追加し、色やサイズなどのプロパティを調整します。このエフェクトは形状を際立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を加えます。最小限のコードで簡単に実装でき、スライド全体の見栄えを向上させます。

この PHP のコードは、形状に [グローエフェクト](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) を適用する方法を示しています：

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

![グローエフェクト](glow_effect.png)

## **ソフトエッジエフェクトの適用**

Aspose.Slides for PHP via Java でソフトエッジエフェクトを適用するには、形状のエッジ周辺に滑らかでぼかされた遷移を作成します。このエフェクトは、より控えめで洗練された外観を付与し、柔らかく穏やかな外観が必要なデザインに最適です。半径などのパラメータを簡単に調整して、プレゼンテーション内のさまざまな形状に目的の効果を適用できます。

この PHP のコードは、形状に [ソフトエッジエフェクト](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) を適用する方法を示しています：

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

![ソフトエッジエフェクト](soft_edges_effect.png)

## **ぼかしエフェクトの適用**

形状のぼかしを使用すると、形状を編集可能なまま塗りと輪郭を柔らかくします。形状の effect format で [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) を呼び出します。半径はポイント (1/72 インチ) で測定され、負の値は使用できず、値が大きいほど強いぼかしになります。半径が 0 の場合、外観は変更されません。

[getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) 設定はエフェクトの表示領域を制御します。`false` の場合、ぼかしは元の描画領域（輪郭を含む）にクリップされます。`true` の場合、ぼかしはその領域を超えて拡張できます。どちらの設定も形状の位置やサイズは変更しません。

以下の比較では、全て同じ塗り、輪郭、形状のサイズを使用しています。上段は `grow = false`、下段は `grow = true` を使用しています。

![ぼかし半径 5 ポイントと 15 ポイントで比較した元の矩形（grow 無効と有効）](shape_blur_comparison.png)

この PHP の例は、オレンジ色の矩形に濃い青の輪郭を付け、5 ポイントのぼかしを適用し、次に [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) を再度呼び出して 15 ポイントのぼかしに更新します。両方のぼかし状態を保存し、[disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) を呼び出してぼかしなしの形状を保存します。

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

形状のぼかしは塗りと輪郭の両方に影響します。ソフトエッジエフェクトは形状のエッジをフェードさせ、シャドウぼかしはシャドウだけを柔らかくします。画像変換エフェクトは画像コンテンツに作用しますが、この例は形状を画像に変換せず、直接 shape の effect format にぼかしを適用しています。

## **塗りオーバーレイの適用**

形状の [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) メソッドは基本の塗り設定を返します。[enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) を呼び出すと、第二の塗りを追加できます。[getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) が返すオーバーレイに対して [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) を使用し、オーバーレイの色を設定します。その [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) メソッドは、2 つの塗りの合成方法を制御する [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) の値を受け取ります。

この例では比較のために元の青い矩形を残しています。コピーにソリッドコーラルのオーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは、[disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) がオーバーレイを削除し、基本の塗りを表示します。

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

PowerPoint では、`Multiply` が青い矩形を暗くし、`Screen` が明るくします。オーバーレイを削除すると、最後の矩形は元のものと同じになります。

![PowerPoint の 4 つの矩形（左から順に）：元の青、Multiply で暗くしたもの、Screen で明るくしたもの、オーバーレイ削除後の青](fill_overlay_comparison.png)

## **よくある質問**

**同じ形状に複数のエフェクトを適用できますか？**

はい、影、反射、グローなどの異なるエフェクトを単一の形状に組み合わせて、よりダイナミックな外観を作成できます。

**どのような形状にエフェクトを適用できますか？**

オートシェイプ、チャート、テーブル、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな形状にエフェクトを適用できます。

**グループ化された形状にエフェクトを適用できますか？**

はい、グループ化された形状にもエフェクトを適用できます。エフェクトはグループ全体に適用されます。