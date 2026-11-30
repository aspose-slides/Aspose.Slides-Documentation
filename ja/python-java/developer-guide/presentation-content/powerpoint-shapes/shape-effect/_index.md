---
title: プレゼンテーションで Python via Java を使用して図形エフェクトを適用する
linktitle: 図形エフェクト
type: docs
weight: 30
url: /ja/python-java/shape-effect/
keywords:
- 図形エフェクト
- 影エフェクト
- 反射エフェクト
- グローエフェクト
- ソフトエッジエフェクト
- エフェクトフォーマット
- PowerPoint
- プレゼンテーション
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java を使用して高度な図形エフェクトで PPT および PPTX ファイルを変換し、数秒で印象的でプロフェッショナルなスライドを作成します。"
---
## **導入**

PowerPoint のエフェクトは図形を際立たせるために使用できますが、[塗りつぶし](/slides/ja/python-java/shape-formatting/#gradient-fill)や輪郭とは異なります。PowerPoint のエフェクトを使用すると、図形にリアルな反射を付けたり、図形の光彩を広げたりすることができます。

![図形効果](shape-effect.png)

PowerPoint には図形に適用できる 6 つのエフェクトが用意されています。1 つまたは複数のエフェクトを図形に適用できます。

エフェクトの組み合わせの中には、他より見栄えが良いものがあります。このため、PowerPoint では **Preset** の下にオプションが用意されています。Preset オプションは、見栄えが良いと知られる 2 つ以上のエフェクトの組み合わせです。これにより、プリセットを選択するだけで、さまざまなエフェクトをテストしたり組み合わせて良い組み合わせを探す手間が省けます。

Aspose.Slides は、PowerPoint プレゼンテーションの図形に同じエフェクトを適用できるよう、[EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) クラスのプロパティとメソッドを提供します。

## **影エフェクトの適用**

Aspose.Slides for Python via Java は、図形に対する外側と内側の影をサポートしています。影の色、方向、距離、ぼかし半径をカスタマイズして、プレゼンテーションのデザインに合わせることができます。

### **外側の影の適用**

外側の影を使用すると、カードやパネルをスライドの背景から際立たせることができます。影は図形のエッジの外側まで伸び、図形がスライド上に浮き上がっているように見せます。テンプレートの照明やスタイルに合わせて、影の色、方向、距離、ぼかし半径を調整してください。

この Python コードは、矩形に[外側の影エフェクト](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect)を適用する方法を示しています：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![影エフェクト](shadow_effect.png)

#### **図形が回転したときの影の方向の制御**

デフォルトでは、外側の影は図形とともに回転します。回転角度が異なる図形でも同じ方向から光が当たっているように見せるには、`False` を指定して [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) を呼び出し、[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) を使用して影の方向を同じにします。

この例では、右方向に 42 ポイントオフセットしたグレーの影を持つ青色の矢印を 2 本作成します (0°)。その後、スライドを複製し、両方の矢印を時計回りに 90° 回転させます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

2 枚目のスライドでは、左側の矢印の影は下向きに投げられ、右側の矢印の影は依然として右向きのままです。設定された方向は両方の影で 0° のままです。

![90° 回転前後の PowerPoint 表示。両方の影は右側から始まり、回転後、左矢印の影は下に移動し、右矢印の影は右側に残ります。](arrow-shadow-rotation.png)

### **内側の影の適用**

テンプレートのビジュアルスタイルを再現する際は、内側の影を使用してカードやパネルにくぼんだ外観を付けます。外側の影は図形の外側に伸びて浮き上がって見えるのに対し、内側の影はエッジの内側に陰影を付けます。

[enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) を呼び出し、次に [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) が返す影を設定します。ぼかし半径の値が大きいほど、エッジが柔らかくなります。

この Python の例は、淡い青色のカードに濃い灰色の内側の影を付け、PPTX ファイルとして保存します。影の方向は 225 度、距離は 7 ポイント、ぼかし半径は 6 ポイントです：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![内側の影がある淡い青色の矩形](inner_shadow_effect.png)

内側の影を削除するには、図形の EffectFormat で [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) を呼び出します。

### **プリセット影の適用、変更、削除**

[enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) を呼び出し、[setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) を使用して [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/) を選択します。同じ図形でスタイルを切り替えるには、プリセットを変更します。塗りつぶしと輪郭を保持したまま影を削除するには、[disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) を呼び出します。

この例では、各段階で矩形をクローンし、1 つのスライド上で 4 つの状態を横に比較できるようにしています。両方の影は 10 ポイントオフセットしています。方向 225° は最初の影を矩形の左上に配置し、方向 45° は 2 番目の影を右下に配置します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| 元 | 最初のプリセット | 2 番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![影なし](preset_shadow_original.png) | ![左上のドロップ影](preset_shadow_top_left.png) | ![右下のドロップ影](preset_shadow_bottom_right.png) | ![削除後の影なし](preset_shadow_removed.png) |

## **反射エフェクトの適用**

Aspose.Slides for Python via Java で反射エフェクトを適用するには、形状に鏡のような反射を追加し、距離、透明度、サイズなどのパラメーターを調整します。このエフェクトは、形状により洗練された外観を与えることでプレゼンテーションの美観を向上させます。シンプルなコードで簡単に実装でき、複数の要素に迅速に適用して一貫したデザインを実現できます。

この Python コードは、形状に[反射エフェクト](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect)を適用する方法を示しています：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![反射エフェクト](reflection_effect.png)

## **グローエフェクトの適用**

Aspose.Slides for Python via Java で形状にグローエフェクトを適用するには、形状の周囲に柔らかく光るオーラを追加し、色やサイズなどのプロパティを調整します。このエフェクトは形状を際立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を加えます。最小限のコードで簡単に実装でき、スライド全体の外観を向上させます。

この Python コードは、形状に[グローエフェクト](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect)を適用する方法を示しています：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![グローエフェクト](glow_effect.png)

## **ソフトエッジエフェクトの適用**

Aspose.Slides for Python via Java でソフトエッジエフェクトを適用するには、形状のエッジ周辺に滑らかでぼやけたトランジションを作成できます。このエフェクトは、より微妙で洗練された外観を加え、柔らかく優しい外観が必要なデザインに最適です。半径などのパラメーターを簡単に調整して、プレゼンテーション内のさまざまな形状に目的の効果を実現できます。

この Python コードは、形状に[ソフトエッジエフェクト](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect)を適用する方法を示しています：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![ソフトエッジエフェクト](soft_edges_effect.png)

## **ぼかしエフェクトの適用**

形状のぼかしを使用すると、形状の塗りつぶしと輪郭を柔らかくしつつ、形状は編集可能なままです。形状の EffectFormat で [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) を呼び出します。半径はポイント (1/72 インチ) で測定され、負の値は使用できず、値が大きいほど強いぼかしになります。半径が 0 の場合、外観は変わりません。

[getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) 設定はエフェクトの可視範囲を制御します。`False` の場合、ぼかしは元の描画範囲（輪郭を含む）にクリップされます。`True` の場合、ぼかしはその範囲を超えて広がることができます。どちらの設定も形状の位置やサイズは変更しません。

以下の比較では、塗りつぶし、輪郭、形状のサイズはすべて同じです。上段は `grow = False`、下段は `grow = True` を使用しています。

![ぼかし半径 5 と 15 ポイント、grow 無効と有効の比較（元の矩形）](shape_blur_comparison.png)

この Python の例は、オレンジ色の矩形に濃い青色の輪郭を付け、5 ポイントのぼかしを適用し、次に [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) を再度呼び出して 15 ポイントのぼかしに更新します。両方のぼかし状態を保存し、その後 [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) を呼び出してぼかしのない形状を保存します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

形状のぼかしは塗りつぶしと輪郭の両方に影響します。ソフトエッジエフェクトは形状のエッジをぼかし、影のぼかしは影だけを柔らかくします。画像変換エフェクトは画像コンテンツに対して作用しますが、この例では形状を画像に変換せずに、直接形状の EffectFormat にぼかしを適用しています。

## **塗りつぶしオーバーレイの適用**

図形の [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) メソッドは基本の塗り設定を返します。2 番目の塗りを追加するには [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) を呼び出します。[getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) が返すオーバーレイに対して [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) を使用し、オーバーレイの色を設定します。その [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) メソッドは、2 つの塗りがどのように合成されるかを制御する [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) の値を受け取ります。

この例では比較のために元の青い矩形を保持します。コピーに単色のコーラルオーバーレイを適用し、次のコピーではブレンドモードのみを変更します。最後のコピーでは [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) を呼び出してオーバーレイを削除し、基本の塗りを表示します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

PowerPoint では、`Multiply` は青い矩形を暗くし、`Screen` は明るくします。オーバーレイを削除した後、最後の矩形は元と一致します。

![PowerPoint の 4 つの矩形（左から右へ順に：元の青、Multiply で暗くしたもの、Screen で明るくしたもの、オーバーレイ削除後の再び青）](fill_overlay_comparison.png)

## **よくある質問**

**Can I apply multiple effects to the same shape?**

はい、影、反射、グローなど、さまざまなエフェクトを単一の図形に組み合わせて、より動的な外観を作り出すことができます。

**What shapes can I apply effects to?**

自動図形、チャート、表、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな図形にエフェクトを適用できます。

**Can I apply effects to grouped shapes?**

はい、グループ化された図形にもエフェクトを適用できます。エフェクトはグループ全体に適用されます。