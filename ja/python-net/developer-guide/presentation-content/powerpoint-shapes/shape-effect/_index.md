---
title: プレゼンテーションで Python を使って図形効果を適用する
linktitle: 図形効果
type: docs
weight: 30
url: /ja/python-net/shape-effect
keywords:
- 図形効果
- 影効果
- 反射効果
- 発光効果
- ソフトエッジ効果
- エフェクトフォーマット
- PowerPoint
- OpenDocument
- プレゼンテーション
- Python
- Aspose.Slides
description: "Aspose.Slides for Python を使用して高度な図形効果で PPT、PPTX、ODP ファイルを変換し、数秒で印象的かつプロフェッショナルなスライドを作成します。"
---
## **はじめに**

PowerPoint の効果は図形を際立たせるために使用できますが、[塗りつぶし](/slides/ja/python-net/shape-formatting/#gradient-fill)や輪郭とは異なります。PowerPoint の効果を使用すると、図形にリアルな反射を作成したり、図形の光彩を広げたりすることができます。

![図形効果](shape-effect.png)

PowerPoint には図形に適用できる 6 つの効果が用意されています。図形に 1 つまたは複数の効果を適用できます。

効果の組み合わせによっては見栄えが良いものとそうでないものがあります。そのため、PowerPoint には **プリセット** のオプションがあります。プリセットは、実質的に 2 つ以上の効果の見栄えの良い組み合わせです。プリセットを選択すれば、さまざまな効果をテストしたり組み合わせて最適な組み合わせを見つける手間が省けます。

Aspose.Slides は、PowerPoint プレゼンテーションの図形に同じ効果を適用できるように、[EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) クラスのプロパティおよびメソッドを提供します。

## **影効果を適用する**

Aspose.Slides for Python via .NET は、図形に対して外側および内側の影をサポートしています。影の色、方向、距離、ぼかし半径をプレゼンテーションのデザインに合わせてカスタマイズできます。

### **外側の影を適用する**

外側の影を使用して、カードやパネルをスライドの背景に対して際立たせます。影は図形のエッジを超えて伸び、図形がスライド上に持ち上げられたように見えます。影の色、方向、距離、ぼかし半径をテンプレートの照明やスタイリングに合わせて調整します。

この Python コードは、矩形に[outer shadow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) を適用する方法を示しています。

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

![影効果](shadow_effect.png)

#### **図形が回転するときの影の方向を制御する**

デフォルトでは、[OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) は `True` で、影は図形とともに回転します。異なる回転角の図形が同じ方向から照らされているように見せるには、このプロパティを `False` に設定し、影の[方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) を同じにします。

この例は、灰色の影が右へ 42 ポイントオフセットされた 2 本の矢印を作成します（`direction = 0`）。その後、スライドを複製し、両方の矢印を時計回りに 90° 回転させます。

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

2 枚目のスライドでは、左側の矢印は影が下向きに落ち、右側の矢印は依然として右向きの影を落とします。設定された方向は両方の影で 0° のままです。

![90°回転前後のPowerPointレンダリング。両方の影は右に開始し、回転後は左矢印の下に影が移動し、右矢印の右側に残ります。](arrow-shadow-rotation.png)

### **内側の影を適用する**

テンプレートのビジュアルスタイリングを再現する場合、内側の影を使用してカードやパネルに凹んだ外観を与えます。外側の影は図形の外側に広がり、持ち上げられたように見せますが、内側の影はエッジの内側をシェーディングします。

[enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) を呼び出し、次に[inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) を設定します。ぼかし半径の値が大きいほどエッジは柔らかくなります。

この Python の例は、淡い青のカードに暗い灰色の内側の影を付けて PPTX ファイルとして保存します。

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

![内側の影がある淡い青の長方形](inner_shadow_effect.png)

内側の影を削除するには、図形の effect format で[disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) を呼び出します。

### **プリセット影の適用、変更、削除**

[enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) を呼び出し、影の[preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) プロパティに [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) の値を設定します。スタイルを切り替えるには、同じ図形でプリセットを変更します。[disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) を呼び出すと、塗りつぶしと輪郭は保持したまま影だけを削除できます。

この例は、1 つのスライド上で 4 つの段階を横並びで示しています。各変更前に矩形をクローンして結果を比較できます。両方の影は 10 ポイントオフセットされています。225° の方向は最初の影を矩形の左上に配置し、45° は 2 番目の影を右下に配置します。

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

| 元の状態 | 最初のプリセット | 2番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![影なし](preset_shadow_original.png) | ![左上ドロップシャドウ](preset_shadow_top_left.png) | ![右下ドロップシャドウ](preset_shadow_bottom_right.png) | ![削除後の影なし](preset_shadow_removed.png) |

## **反射効果を適用する**

Aspose.Slides for Python via .NET で反射効果を適用すると、形状に鏡のような反射を追加でき、距離、透明度、サイズなどのパラメーターを調整できます。この効果は、形状により洗練された外観を与え、プレゼンテーションの美観を高めます。シンプルなコードで簡単に実装でき、複数の要素に一貫したデザインを迅速に適用できます。

この Python コードは、形状に[reflection effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) を適用する方法を示しています。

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

![反射効果](reflection_effect.png)

### **反射のフェードを制御する**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) と [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) は、グラデーションに沿った距離のパーセンテージとして、フェードが開始する位置と終了する位置を指定します。 [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) と [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) は、これらの位置での反射の不透明度を指定します。たとえば、位置が 0% と 50%、不透明度が 80% と 0% の場合、反射は 80% の不透明度で開始し、グラデーションの途中で完全に透明になります。

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) は、形状から反射がオフセットされる角度を設定します。 [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) は、不透明度が変化する角度を設定します。例では、5 つの反射すべてを矩形の下に配置し、スケール、距離、ぼかしは同一に保っています。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![1 行に 5 つのラベル付き長方形。最初の4つの反射は下向きにフェードし、最後のものは右向きにフェード。](reflection_fade.png)

イラストは左から右への 5 つの設定を示しています。

- **ベースライン。** 不透明度は 80% から 0% へ、反射全体の高さにわたって減少します。
- **後半開始。** 上半分は 80% の不透明度を保ち、フェードは下半分の途中から始まります。
- **早期終了。** 反射は途中で 0% の不透明度に達し、下半分は完全に透明になります。
- **異なる不透明度。** フェードは全高さにわたり、開始時は 50% の不透明度、終了時は 25% で、下端が見える状態を保ちます。
- **水平フェード。** 左端のベースラインと最後の長方形を比較してください。両方の反射は 90° 下向きにオフセットされています。フェード角度を 90° から 0° に変更すると、グラデーションが右向きになります。

## **発光効果を適用する**

Aspose.Slides for Python via .NET で形状に発光効果を適用すると、形状の周囲に柔らかく輝くオーラを追加でき、色やサイズなどのプロパティを調整できます。この効果は、形状を際立たせ、プレゼンテーションに目を引く視覚要素を加えます。最小限のコードで簡単に実装でき、スライド全体の外観を向上させます。

この Python コードは、形状に[glow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) を適用する方法を示しています。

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

![発光効果](glow_effect.png)

## **ソフトエッジ効果を適用する**

Aspose.Slides for Python via .NET でソフトエッジ効果を適用すると、形状のエッジ周辺に滑らかでぼやけた遷移を作り出せます。この効果は、控えめで洗練された外観を加え、柔らかな外観が求められるデザインに最適です。半径などのパラメーターを簡単に調整して、プレゼンテーション内のさまざまな形状に効果を適用できます。

この Python コードは、形状に[soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) を適用する方法を示しています。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![ソフトエッジ効果](soft_edges_effect.png)

## **ぼかし効果を適用する**

形状のぼかしを使用すると、形状の塗りつぶしと輪郭を柔らかくしながら、形状を編集可能なままにできます。形状の effect format で[set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) を呼び出します。半径はポイント単位 (1/72 インチ) で測定され、非負の値を使用し、値が大きいほど強いぼかしになります。半径が 0 の場合、外観は変更されません。

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 設定は効果の可視範囲を制御します。`False` の場合、ぼかしは元の描画範囲（輪郭を含む）にクリップされます。`True` の場合、ぼかしはその範囲を超えて拡張できます。どちらの設定も形状の位置やサイズは変更しません。

下の比較は、同じ塗りつぶし、輪郭、形状サイズを使用しています。上段は `grow = False`、下段は `grow = True` です。

![ぼかし半径5と15ポイント、grow 無効・有効の比較の元の長方形](shape_blur_comparison.png)

この Python の例は、オレンジの矩形に濃い青の輪郭を付け、5 ポイントのぼかしを適用し、次に同じ矩形に 15 ポイントのぼかしを再度[set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) で適用します。両方のぼかし状態を保存し、[disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) を呼び出してぼかしなしの形状を保存します。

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

形状のぼかしは塗りつぶしと輪郭の両方に影響します。ソフトエッジ効果は形状のエッジをフェードさせ、影のぼかしは影だけを柔らかくします。画像変換効果は画像コンテンツに作用しますが、この例は形状を画像に変換せず、直接 shape の effect format にぼかしを適用しています。

## **塗りつぶしオーバーレイを適用する**

形状の[fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) はベースの塗りつぶしを定義します。[enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) を呼び出して二番目の塗りつぶしを追加します。[fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) の[fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) を使用してオーバーレイの色を設定します。その[blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) プロパティは、二つの塗りつぶしの合成方法を制御する [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) の値を受け取ります。

例では比較用に元の青い矩形を残し、コピーにコーラルのソリッドオーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは[disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) を呼び出してオーバーレイを削除し、ベースの塗りつぶしを再び表示させます。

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

PowerPoint では、`MULTIPLY` が青い矩形を暗くし、`SCREEN` が明るくします。オーバーレイを削除した後、最後の矩形は元の状態と一致します。

![PowerPointで左から右へ並んだ4つの長方形：元の青、Multiplyで暗く、Screenで明るく、オーバーレイ削除後の青](fill_overlay_comparison.png)

## **FAQ**

**同じ図形に複数の効果を適用できますか？**

はい、影、反射、発光などの異なる効果を組み合わせて、1 つの図形に動的な外観を作り出すことができます。

**どの図形に効果を適用できますか？**

自動図形、グラフ、表、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな図形に効果を適用できます。

**グループ化された図形に効果を適用できますか？**

はい、グループ化された図形全体に効果を適用できます。効果はグループ全体に適用されます。