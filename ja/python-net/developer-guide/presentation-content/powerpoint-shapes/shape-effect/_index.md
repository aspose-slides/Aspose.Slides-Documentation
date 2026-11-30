---
title: Python を使用したプレゼンテーションでの図形エフェクトの適用
linktitle: 図形エフェクト
type: docs
weight: 30
url: /ja/python-net/shape-effect
keywords:
- 図形エフェクト
- 影エフェクト
- 反射エフェクト
- グローエフェクト
- ソフトエッジエフェクト
- エフェクトフォーマット
- PowerPoint
- OpenDocument
- プレゼンテーション
- Python
- Aspose.Slides
description: "Aspose.Slides for Python を使用して高度な図形エフェクトで PPT、PPTX、ODP ファイルを変換し、数秒で印象的でプロフェッショナルなスライドを作成します。"
---
## **導入**

PowerPoint のエフェクトは図形を強調するために使用できますが、[塗りつぶし](/slides/ja/python-net/shape-formatting/#gradient-fill)や輪郭とは異なります。PowerPoint のエフェクトを使用すると、図形にリアルな反射を作成したり、図形のグローを広げたりすることができます。

![図形エフェクト](shape-effect.png)

PowerPoint では図形に適用できる 6 つのエフェクトが提供されています。1 つまたは複数のエフェクトを図形に適用できます。

一部のエフェクトの組み合わせは他よりも見栄えが良くなります。そのため、PowerPoint には **Preset** というオプションがあります。Preset オプションは、実質的に見栄えの良い 2 つ以上のエフェクトの組み合わせをあらかじめ用意したものです。このように、プリセットを選択すれば、さまざまなエフェクトを試したり組み合わせて最適なものを見つける手間が省けます。

Aspose.Slides は、PowerPoint プレゼンテーションの図形に同じエフェクトを適用できるよう、[EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) クラスのプロパティとメソッドを提供します。

## **影エフェクトを適用**

Aspose.Slides for Python via .NET は、図形に対して外側および内側の影をサポートしています。色、方向、距離、ぼかし半径をカスタマイズして、プレゼンテーションのデザインに合わせることができます。

### **外側の影を適用**

外側の影を使用すると、カードやパネルをスライドの背景から際立たせることができます。影は図形の端の外側まで広がり、図形がスライド上に浮き上がっているように見せます。色、方向、距離、ぼかし半径を調整して、テンプレートの照明やスタイルに合わせます。

この Python のコードは、[外側の影エフェクト](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) を長方形に適用する方法を示しています：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![影エフェクト](shadow_effect.png)

#### **図形が回転したときの影の方向の制御**

デフォルトでは、[OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) が `True` になっているため、影は図形とともに回転します。異なる回転角の図形が同じ方向から光が当たっているように見せるには、このプロパティを `False` に設定し、影の [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) を同じ値にします。

この例では、右方向に 42 ポイントオフセットした灰色の影を持つ矢印を 2 本作成します（`direction = 0`）。その後、スライドを複製し、両方の矢印を時計回りに 90° 回転させます。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

2 枚目のスライドでは、左側の矢印の影は下向きに落ち、右側の矢印の影は依然として右向きです。両方の影の設定された方向は 0° のままです。

![PowerPoint のレンダリング（90° 回転前後）。両方の影は最初は右側にあり、回転後は左矢印の下に移動し、右矢印の右側に残ります。](arrow-shadow-rotation.png)

### **内側の影を適用**

テンプレートのビジュアルスタイルを再現する際は、内側の影を使用してカードやパネルにくぼんだ外観を与えます。外側の影は図形の外側に広がり、浮き上がって見えますが、内側の影はエッジの内側を暗くします。

まず [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) を呼び出し、次に [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) を設定します。ぼかし半径の値が大きいほど、エッジが柔らかくなります。

この Python の例は、淡い青色のカードに濃い灰色の内側の影を付け、PPTX ファイルとして保存します：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![内側の影付き淡青色の長方形](inner_shadow_effect.png)

内側の影を削除するには、図形の effect format に対して [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) を呼び出します。

### **プリセット影の適用、変更、削除**

まず [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) を呼び出し、影の [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) プロパティに [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) の値を設定します。スタイルを切り替えるには、同じ図形上でプリセットを変更します。[disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) を呼び出すと、塗りつぶしと輪郭は維持したまま影だけを削除できます。

この例は、1 枚のスライド上で四つの段階を横に並べて示します。各変更前に長方形をクローンして結果を比較できるようにしています。両方の影は 10 ポイントオフセットしています。方向 225° は最初の影を長方形の左上に、45° は二番目の影を右下に配置します。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| 元 | 最初のプリセット | 二番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![影なし](preset_shadow_original.png) | ![左上のドロップ影](preset_shadow_top_left.png) | ![右下のドロップ影](preset_shadow_bottom_right.png) | ![削除後の影なし](preset_shadow_removed.png) |

## **反射エフェクトを適用**

Aspose.Slides for Python via .NET で反射エフェクトを適用するには、図形に鏡面のような反射を追加し、距離、透明度、サイズなどのパラメーターを調整します。このエフェクトは、図形に洗練された外観を与えることでプレゼンテーションの美しさを向上させます。シンプルなコードで簡単に実装でき、複数の要素に迅速に適用してデザインの一貫性を保つことができます。

この Python のコードは、[反射エフェクト](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) を図形に適用する方法を示しています：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![反射エフェクト](reflection_effect.png)

## **グローエフェクトを適用**

図形にグローエフェクトを適用するには、ソフトで光るオーラを図形の周囲に追加し、色やサイズなどのプロパティを調整します。このエフェクトは図形を目立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を加えます。最小限のコードで簡単に実装でき、スライド全体の外観を向上させます。

この Python のコードは、[グローエフェクト](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) を図形に適用する方法を示しています：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![グローエフェクト](glow_effect.png)

## **ソフトエッジエフェクトを適用**

ソフトエッジエフェクトを適用すると、図形のエッジ周辺に滑らかでぼかされた遷移が作成されます。このエフェクトは、より控えめで洗練された外観を加え、柔らかい外観が必要なデザインに最適です。半径などのパラメーターを簡単に調整して、プレゼンテーション内のさまざまな図形に目的の効果を実現できます。

この Python のコードは、[ソフトエッジ](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) を図形に適用する方法を示しています：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![ソフトエッジエフェクト](soft_edges_effect.png)

## **ブラーエフェクトを適用**

シェイプブラーを使用すると、図形を編集可能なまま塗りつぶしと輪郭をソフトにできます。図形の effect format に対して [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) を呼び出します。半径はポイント単位（1/72 インチ）で測定され、非負の値を使用し、値が大きいほど強いブラーになります。半径が 0 の場合、外観は変わりません。

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 設定はエフェクトの可視範囲を制御します。`False` の場合、ブラーは元の描画領域（輪郭を含む）にクリップされます。`True` の場合、ブラーはその領域を超えて拡張できます。いずれの設定も図形の位置やサイズは変更しません。

以下の比較は、全体で同じ塗りつぶし、輪郭、図形サイズを使用しています。上段は `grow = False`、下段は `grow = True` を使用しています。

![ブラー半径 5 ポイントと 15 ポイント、grow 無効・有効で比較した元の長方形](shape_blur_comparison.png)

この Python の例は、オレンジ色の長方形に濃い青の輪郭を付け、5 ポイントのブラーを適用し、続いて [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) を再度呼び出して 15 ポイントのブラーに更新します。両方のブラー状態を保存し、[disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) を呼び出してブラーなしの図形を保存します。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

シェイプブラーは塗りつぶしと輪郭の両方に影響します。ソフトエッジエフェクトは図形のエッジだけをフェードさせ、影ブラーは影だけをソフトにします。画像変換エフェクトは画像コンテンツに対して作用しますが、この例は図形を画像に変換せず、直接図形の effect format にブラーを適用しています。

## **塗りつぶしオーバーレイを適用**

図形の [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) は基礎となる塗りつぶしを定義します。[enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) を呼び出すと、2 番目の塗りつぶしが追加されます。[fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) の [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) を使用してオーバーレイの色を設定します。その [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) プロパティは、2 つの塗りつぶしの組み合わせ方法を制御する [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) の値を取ります。

この例では比較のために元の青い長方形を保持します。コピーにソリッドコーラルのオーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは、[disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) を呼び出してオーバーレイを削除し、基礎塗りつぶしを表示させます。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

PowerPoint では `MULTIPLY` が青い長方形を暗くし、`SCREEN` が明るくします。オーバーレイを削除すると、最後の長方形は元のものと同じになります。

![PowerPoint の 4 つの長方形（左から右へ）：元の青、Multiply で暗くしたもの、Screen で明るくしたもの、オーバーレイ削除後の再び青](fill_overlay_comparison.png)

## **よくある質問**

**同じ図形に複数のエフェクトを適用できますか？**

はい、影、反射、グローなどの異なるエフェクトを組み合わせて、1 つの図形により動的な外観を作成できます。

**どの図形にエフェクトを適用できますか？**

図形、チャート、テーブル、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな図形にエフェクトを適用できます。

**グループ化された図形にエフェクトを適用できますか？**

はい、グループ化された図形にもエフェクトを適用できます。エフェクトはグループ全体に適用されます。