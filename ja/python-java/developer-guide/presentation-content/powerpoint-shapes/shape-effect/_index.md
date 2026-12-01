---
title: Python via Java を使用してプレゼンテーションにシェイプ効果を適用する
linktitle: シェイプ効果
type: docs
weight: 30
url: /ja/python-java/shape-effect/
keywords:
  - シェイプ効果
  - 影効果
  - 反射効果
  - グロー効果
  - ソフトエッジ効果
  - エフェクト形式
  - PowerPoint
  - プレゼンテーション
  - Python
  - Java
  - Aspose.Slides
description: "Aspose.Slides for Python via Java を使用して高度なシェイプ効果で PPT および PPTX ファイルを変換し、数秒で印象的でプロフェッショナルなスライドを作成します。"
---
## **概要**

PowerPoint の効果は形状を際立たせるために使用できますが、[塗りつぶし](/slides/ja/python-java/shape-formatting/#gradient-fill) やアウトラインとは異なります。PowerPoint の効果を使用すると、形状にリアルな反射を作成したり、形状の発光を広げたりすることができます。

![Shape effect](shape-effect.png)

PowerPoint は形状に適用できる 6 つの効果を提供しています。形状に 1 つまたは複数の効果を適用できます。

効果の組み合わせの中には、他よりも見栄えが良いものがあります。そのため、PowerPoint は **Preset** の下にオプションを提供しています。Preset オプションは、見栄えが良いとされる 2 つ以上の効果の組み合わせです。このように、プリセットを選択すれば、時間をかけてさまざまな効果をテストしたり組み合わせたりして、良い組み合わせを探す必要がなくなります。

Aspose.Slides は、PowerPoint プレゼンテーションの形状に同じ効果を適用できるように、[EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) クラスの下にプロパティとメソッドを提供しています。

## **影効果の適用**

Aspose.Slides for Python via Java は、形状に対して外側および内側のシャドウをサポートしています。色、方向、距離、ぼかし半径をカスタマイズして、プレゼンテーションのデザインに合わせることができます。

### **外側シャドウの適用**

外側シャドウを使用して、カードやパネルをスライドの背景から際立たせます。シャドウは形状のエッジの外側に広がり、形状がスライドの上に持ち上げられたように見えます。色、方向、距離、ぼかし半径を調整して、テンプレートの照明やスタイリングに合わせます。

この Python コードは、矩形に[外側シャドウ効果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect)を適用する方法を示しています：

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

![Shadow effect](shadow_effect.png)

#### **形状が回転したときのシャドウ方向の制御**

デフォルトでは、外側シャドウは形状とともに回転します。異なる回転を持つ形状が同じ方向から光っているように見せるには、`False` を指定して[setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape)を呼び出し、[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection)を使用してシャドウの方向を同じに設定します。

この例では、左に 42 ポイントオフセットした灰色のシャドウを持つ 2 本の青い矢印を作成します（0°）。次にスライドを複製し、両方の矢印を時計回りに 90° 回転させます。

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

2 枚目のスライドでは、左側の矢印のシャドウは下向きに投影され、右側の矢印のシャドウは右向きのままです。設定された方向は両方のシャドウで 0° のままです。

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **内側シャドウの適用**

テンプレートのビジュアルスタイルを再現する際は、内側シャドウを使用してカードやパネルに凹んだ外観を付けます。外側シャドウは形状の外側に広がり、持ち上げられたように見えるのに対し、内側シャドウはエッジの内部をシェーディングします。

[enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) を呼び出し、次に [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) が返すシャドウを設定します。ぼかし半径が大きいほどエッジは柔らかくなります。

この Python 例では、薄い青のカードに濃い灰色の内側シャドウを付け、PPTX ファイルとして保存します。シャドウ方向は 225 度、距離は 7 ポイント、ぼかし半径は 6 ポイントです：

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

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

内側シャドウを削除するには、形状の effect format で[disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect)を呼び出します。

### **プリセットシャドウの適用、変更、削除**

まず[enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect)を呼び出し、次に[setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset)を使用して[PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/)を選択します。スタイルを切り替えるには、同じ形状でプリセットを変更します。シャドウを削除して塗りつぶしとアウトラインは保持したままにするには、[disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect)を呼び出します。

この例では、各段階で矩形をクローンし、1 つのスライドで 4 つの状態を横に比較できるようにしています。両方のシャドウは 10 ポイントオフセットです。方向 225° は最初のシャドウを矩形の左上に、方向 45° は二番目のシャドウを右下に配置します。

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

| オリジナル | 最初のプリセット | 2 番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **反射効果の適用**

Aspose.Slides for Python via Java で反射効果を適用するには、形状に鏡のような反射を追加し、距離、透明度、サイズなどのパラメータを調整できます。この効果は、形状に洗練された外観を与え、プレゼンテーションの美しさを向上させます。簡単なコードで実装でき、複数の要素に迅速に適用して一貫したデザインが実現できます。

この Python コードは、形状に[反射効果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect)を適用する方法を示しています：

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

![Reflection effect](reflection_effect.png)

### **反射のフェードの制御**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) と [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) は、グラデーション上の距離のパーセンテージとして、フェードの開始位置と終了位置を指定します。[setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) と [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) は、これらの位置での反射の不透明度を指定します。例えば、位置が 0% と 50%、不透明度が 80% と 0% の場合、反射は 80% の不透明度で始まり、グラデーションの途中で完全に透明になります。

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) は形状から反射がオフセットされる角度を設定します。[setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) は不透明度が変化する角度を設定します。例では、5 つの反射すべてを矩形の下に配置し、スケール、距離、ぼかしを同一に保ちます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # 開始位置 (%), 終了位置 (%), 開始不透明度 (%), 終了不透明度 (%), フェード角度 (度).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Five labeled rectangles in one row. The first four reflections fade downward and the last fades to the right.](reflection_fade.png)

図は左から右へ 5 つの設定を示しています。

- **ベースライン。** 不透明度は 80% から 0% へ、反射全体の高さにわたり減少します。
- **開始が遅い。** 上半分は 80% の不透明度のままです。フェードは途中から始まります。
- **終了が早い。** 反射は途中で 0% の不透明度に達し、下半分は透明になります。
- **異なる不透明度。** フェードは全高さにわたり、開始は 50% の不透明度、終了は 25% で、下端は見えるままです。
- **水平フェード。** 左端のベースラインの矩形と比較してください。両方の反射は 90° 下にオフセットされています。フェード角度を 90° から 0° に変更すると、グラデーションが右向きになります。

## **グロー効果の適用**

Aspose.Slides for Python via Java で形状にグロー効果を適用するには、形状の周囲に柔らかく光るオーラを追加し、色やサイズなどのプロパティを調整できます。この効果は形状を際立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を追加します。最小限のコードで簡単に実装でき、スライド全体の外観を向上させます。

この Python コードは、形状に[グロー効果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect)を適用する方法を示しています：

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

![Glow effect](glow_effect.png)

## **ソフトエッジ効果の適用**

Aspose.Slides for Python via Java でソフトエッジ効果を適用すると、形状のエッジ周囲に滑らかでぼやけた移行を作成できます。この効果は、デザインに微妙で洗練された外観を加えるのに最適です。半径などのパラメータを簡単に調整して、プレゼンテーション内のさまざまな形状に希望の効果を実現できます。

この Python コードは、形状に[ソフトエッジ効果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect)を適用する方法を示しています：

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

![Soft edges effect](soft_edges_effect.png)

## **ぼかし効果の適用**

形状のぼかしを使用すると、形状の塗りつぶしとアウトラインをソフトにしながら、形状を編集可能なままにできます。形状の effect format で[setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect)を呼び出します。半径はポイント単位（1/72 インチ）で指定し、負の値は使用できません。値が大きいほどぼかしが強くなります。半径が 0 の場合、外観は変更されません。

[getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) 設定は効果の表示範囲を制御します。`False` の場合、ぼかしは元の描画範囲（アウトラインを含む）にクリップされます。`True` の場合、ぼかしはその範囲を超えて広がることができます。どちらの設定でも、形状の位置やサイズは変更されません。

以下の比較では、同じ塗りつぶし、アウトライン、形状サイズを使用しています。上段は `grow = False`、下段は `grow = True` です。

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

この Python の例では、オレンジの矩形に濃い青のアウトラインを付け、5 ポイントのぼかしを適用し、次に[setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect)を再度呼び出して 15 ポイントのぼかしに更新します。両方のぼかし状態を保存し、最後に[disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect)を呼び出してぼかしなしの形状を保存します。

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

形状のぼかしは塗りつぶしとアウトラインの両方に影響します。ソフトエッジ効果は形状のエッジをフェードさせ、シャドウのぼかしはシャドウだけをソフトにします。画像変換効果は画像コンテンツに作用します。この例では、形状を画像に変換せず、shape の effect format に直接ぼかしを適用しています。

## **塗りつぶしオーバーレイの適用**

形状の[getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat)メソッドは基本的な塗りつぶし設定を返します。[enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect)を呼び出すと、2 番目の塗りつぶしを追加できます。[getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect)が返すオーバーレイに対して[getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat)を使用し、オーバーレイの色を設定します。その[setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend)メソッドは、2 つの塗りつぶしがどのように組み合わされるかを制御する[FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/)の値を受け取ります。

この例では、比較用に元の青い矩形を保持します。コピーに対しては、ソリッドコーラのオーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは、[disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect)を呼び出してオーバーレイを削除し、基本の塗りつぶしを表示させます。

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

PowerPoint では、`Multiply` は青い矩形を暗くし、`Screen` は明るくします。オーバーレイを削除した後、最後の矩形は元のものと同じになります。

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **FAQ**

**同じ形状に複数の効果を適用できますか？**

はい、影、反射、グローなどの異なる効果を組み合わせて、単一の形状に適用し、より動的な外観を作成できます。

**どのような形状に効果を適用できますか？**

自動図形、チャート、テーブル、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな形状に効果を適用できます。

**グループ化された形状に効果を適用できますか？**

はい、グループ化された形状にも効果を適用できます。効果はグループ全体に適用されます。