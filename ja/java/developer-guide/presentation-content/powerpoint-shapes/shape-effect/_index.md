---
title: Java を使用したプレゼンテーションでの図形効果の適用
linktitle: 図形効果
type: docs
weight: 30
url: /ja/java/shape-effect/
keywords:
- 図形効果
- 影効果
- 反射効果
- 発光効果
- ソフトエッジ効果
- 効果フォーマット
- PowerPoint
- プレゼンテーション
- Java
- Aspose.Slides
description: "Aspose.Slides for Java を使用して高度な図形効果で PPT および PPTX ファイルを変換し、数秒で印象的でプロフェッショナルなスライドを作成します。"
---
## **はじめに**

PowerPoint の効果は図形を目立たせるために使用できますが、[塗りつぶし](/slides/ja/java/shape-formatting/#gradient-fill)や輪郭とは異なります。PowerPoint の効果を使用すると、図形にリアルな反射を作成したり、図形の発光を広げたりすることができます。

![図形効果](shape-effect.png)

PowerPoint では、図形に適用できる 6 つの効果が提供されています。1 つまたは複数の効果を図形に適用できます。

効果の組み合わせの中には、他より見栄えが良いものがあります。そのため、PowerPoint は **Preset** の下にオプションを提供しています。Preset オプションは、見栄えが良いと分かっている 2 つ以上の効果の組み合わせです。これにより、プリセットを選択するだけで、さまざまな効果をテストしたり組み合わせたりして良い組み合わせを探す時間を節約できます。

Aspose.Slides は、PowerPoint プレゼンテーションの図形に同じ効果を適用できるように、[EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) クラスのプロパティとメソッドを提供します。

## **影効果の適用**

Aspose.Slides for Java は、図形に対して外側と内側の影をサポートしています。影の色、方向、距離、ぼかし半径をカスタマイズして、プレゼンテーションのデザインに合わせることができます。

### **外側の影の適用**

外側の影を使用すると、カードやパネルがスライドの背景から際立ちます。影は図形のエッジを超えて広がり、図形がスライド上に浮き上がっているように見えます。影の色、方向、距離、ぼかし半径を調整して、テンプレートの照明やスタイルに合わせます。

この Java コードは、長方形に [外側の影効果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) を適用する方法を示しています:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![シャドウ効果](shadow_effect.png)

#### **図形が回転するときの影の方向の制御**

デフォルトでは、外側の影は図形と共に回転します。回転が異なる図形でも同じ方向から照らされているようにするには、`false` を指定して [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) を呼び出し、[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) で影の方向を同じにします。

この例では、右方向に 42 ポイントずらした灰色の影を持つ青い矢印を 2 本作成します (0°)。その後、スライドを複製し、両方の矢印を時計回りに 90° 回転させます。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

2 枚目のスライドでは、左側の矢印の影は下向きに投影され、右側の矢印の影は依然として右向きのままです。設定された方向は両方の影で 0° のままです。

![PowerPoint の 90° 回転前後の表示。両方の影は右側から開始し、回転後、左矢印の影は下に移動し、右矢印の影は右側に残ります。](arrow-shadow-rotation.png)

### **内側の影の適用**

テンプレートのビジュアルスタイルを再現する際は、内側の影を使用してカードやパネルに凹んだ外観を与えます。外側の影は図形の外側に広がり浮き上がって見えるのに対し、内側の影はエッジの内部を陰影付けします。

[enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) を呼び出し、その後 [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) が返す影を設定します。ぼかし半径を大きくすると、エッジがより柔らかくなります。

この Java の例は、淡い青色のカードに濃い灰色の内側の影を付けて PPTX ファイルとして保存します。影の方向は 225 度、距離は 7 ポイント、ぼかし半径は 6 ポイントです:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![内側の影が付いた淡い青い長方形](inner_shadow_effect.png)

内側の影を削除するには、対象図形の effect format で [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) を呼び出します。

### **プリセット影の適用、変更、削除**

[enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) を呼び出し、[setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) を使って [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) を選択します。同じ図形上でプリセットを変更するとスタイルを切り替えられます。塗りつぶしと輪郭は保持したまま影を削除するには、[disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) を呼び出します。

この例は、1 つのスライド上に 4 つの段階を並べて示しています。両方の影は 10 ポイントずらしています。方向が 225° の場合、最初の影は長方形の左上に配置され、45° の場合、2 番目の影は右下に配置されます。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 元 | 最初のプリセット | 2番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **反射効果の適用**

Aspose.Slides for Java で反射効果を適用するには、図形に鏡面のような反射を追加し、距離、透明度、サイズなどのパラメータを調整します。この効果により、図形がより洗練された外観になり、プレゼンテーションの美しさが向上します。シンプルなコードで簡単に実装でき、複数の要素に素早く適用できるため、一貫したデザインが実現します。

この Java コードは、図形に [反射効果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) を適用する方法を示しています:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![反射効果](reflection_effect.png)

## **発光効果の適用**

Aspose.Slides for Java で図形に発光効果を適用するには、図形の周囲に柔らかく光るオーラを加え、色やサイズなどのプロパティを調整します。この効果は図形を際立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を追加します。最小限のコードで簡単に実装でき、スライド全体の見栄えを向上させます。

この Java の例は、図形に [発光効果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) を適用する方法を示しています:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![発光効果](glow_effect.png)

## **ソフトエッジ効果の適用**

Aspose.Slides for Java でソフトエッジ効果を適用すると、図形のエッジ周辺に滑らかでぼかされた移行を作成できます。この効果は、より繊細で洗練された外観を加え、柔らかい外観が必要なデザインに最適です。半径などのパラメータを簡単に調整して、プレゼンテーション内のさまざまな図形に目的の効果を実現できます。

この Java の例は、図形に [ソフトエッジ効果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) を適用する方法を示しています:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![ソフトエッジ効果](soft_edges_effect.png)

## **ぼかし効果の適用**

形状のぼかしを使用すると、形状を編集可能なまま塗りつぶしと輪郭を柔らかくできます。図形の effect format で [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) を呼び出します。半径はポイント (1/72 インチ) で測定され、負でない値を使用し、値が大きいほど強いぼかしになります。半径を 0 にすると外観は変わりません。

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) 設定は効果の可視範囲を制御します。`false` の場合、ぼかしは元の描画領域（輪郭を含む）にクリップされます。`true` の場合、ぼかしはその領域を超えて広がります。どちらの設定も図形の位置やサイズは変更しません。

以下の比較では、塗りつぶし、輪郭、図形のサイズをすべて同じにしています。上段は `grow = false`、下段は `grow = true` を使用しています。

![ぼかし半径 5 ポイントと 15 ポイント、grow 無効・有効の比較](shape_blur_comparison.png)

この Java の例は、オレンジ色の長方形に濃い青の輪郭を付け、5 ポイントのぼかしを適用し、さらに [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) を再度呼び出して 15 ポイントのぼかしに更新します。両方のぼかし状態を保存し、その後 [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) を呼び出してぼかしなしの形状を保存します。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

形状のぼかしは塗りつぶしと輪郭の両方に影響します。ソフトエッジ効果は図形のエッジをフェードさせ、影のぼかしは影だけを柔らかくします。画像変換効果は画像コンテンツに対して動作しますが、この例は形状を画像に変換せず、shape の effect format に直接ぼかしを適用しています。

## **塗りつぶしオーバーレイの適用**

図形の [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) メソッドは基本的な塗り設定を返します。[enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) を呼び出して 2 番目の塗りを追加します。[getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) が返すオーバーレイに対して [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) を使用し、オーバーレイの色を設定します。その [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) メソッドは、2 つの塗りをどのように組み合わせるかを制御する [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) の値を受け取ります。

この例では、比較のために元の青い長方形を保持します。コピーにソリッドコーラルのオーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは、[disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) を呼び出してオーバーレイを削除し、基本の塗りを表示します。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint では、`Multiply` は青い長方形を暗くし、`Screen` は明るくします。オーバーレイを削除すると、最後の長方形は元のものと同じになります。

![PowerPoint の 4 つの長方形（左から右へ）：元の青、Multiply で暗くしたもの、Screen で明るくしたもの、オーバーレイ削除後の青](fill_overlay_comparison.png)

## **FAQ**

**同じ図形に複数の効果を適用できますか？**

はい、影、反射、発光などの異なる効果を単一の図形に組み合わせて、よりダイナミックな外観を作ることができます。

**どのような図形に効果を適用できますか？**

オートシェイプ、チャート、テーブル、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな図形に効果を適用できます。

**グループ化された図形に効果を適用できますか？**

はい、グループ化された図形にも効果を適用できます。その効果はグループ全体に適用されます。