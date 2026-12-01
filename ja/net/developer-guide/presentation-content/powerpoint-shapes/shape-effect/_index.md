---
title: .NET のプレゼンテーションでシェイプ効果を適用
linktitle: シェイプ効果
type: docs
weight: 30
url: /ja/net/shape-effect/
keywords:
- シェイプ効果
- 影効果
- 反射効果
- グロー効果
- ソフトエッジ効果
- エフェクトフォーマット
- PowerPoint
- プレゼンテーション
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET を使用して高度なシェイプ効果で PPT および PPTX ファイルを変換し、数秒で印象的でプロフェッショナルなスライドを作成します。"
---
## **概要**

PowerPoint の効果は図形を目立たせるために使用できますが、[塗りつぶし](/slides/ja/net/shape-formatting/#gradient-fill)やアウトラインとは異なります。PowerPoint の効果を使用すると、図形にリアルな反射を作成したり、グローを広げたりすることができます。

![図形効果](shape-effect.png)

PowerPoint は図形に適用できる 6 つの効果を提供しています。1 つまたは複数の効果を図形に適用できます。

効果の組み合わせによっては他よりも見栄えが良くなります。そのため、PowerPoint には **Preset** のオプションがあります。Preset オプションは、実質的に見栄えの良い 2 つ以上の効果の組み合わせをあらかじめ定義したものです。これにより、プリセットを選択するだけで、さまざまな効果を試したり組み合わせて最適な組み合わせを探す手間が省けます。

Aspose.Slides は [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) クラスにプロパティとメソッドを提供しており、PowerPoint プレゼンテーションの図形に同じ効果を適用できます。

## **影効果の適用**

Aspose.Slides for .NET は図形に対して外側と内側の影をサポートしています。影の色、方向、距離、ぼかし半径をカスタマイズして、プレゼンテーションのデザインに合わせることができます。

### **外側の影の適用**

外側の影を使用すると、カードやパネルをスライドの背景から際立たせることができます。影は図形の境界の外側に広がり、図形がスライド上に持ち上がっているように見えます。色、方向、距離、ぼかし半径を調整して、テンプレートの照明やスタイルに合わせます。

この C# コードは、四角形に [outer shadow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) を適用する方法を示しています。

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![影効果](shadow_effect.png)

#### **図形が回転したときの影の方向の制御**

既定では、[RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) は `true` で、影は図形に合わせて回転します。異なる回転角の図形でも同じ方向から光が当たっているように見せるには、このプロパティを `false` に設定し、影の [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) を同じ値にします。

この例では、右方向にずれた灰色の影（`Direction = 0`）を持つ矢印を 2 本作成します。その後、スライドを複製し、両方の矢印を時計回りに 90° 回転させます。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

2 枚目のスライドでは、左側の矢印の影は下向きに投影され、右側の矢印の影は依然として右向きのままです。両方の影の設定された方向は 0° のままです。

![PowerPoint の 90° 回転前後のレンダリング。両方の影は右側から開始。回転後、左矢印の影は下に移動し、右矢印の影は右側に残ります。](arrow-shadow-rotation.png)

### **内部影の適用**

テンプレートのビジュアルスタイルを再現する際には、内部影を使用してカードやパネルにくぼんだ外観を付けます。外側の影は図形の外側に広がり、浮き上がって見えるのに対し、内部影はエッジの内側を陰影付けします。

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) を呼び出し、続いて [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) を設定します。値を大きくするほどエッジが柔らかくなります。

この C# の例は、薄い青色のカードに濃い灰色の内部影を付け、PPTX ファイルとして保存します。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![内部影付きの淡い青い四角形](inner_shadow_effect.png)

内部影を削除するには、図形の EffectFormat で [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) を呼び出します。

### **プリセット影の適用、変更、削除**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) を呼び出し、[Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) に名前付きの [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) を設定します。スタイルを切り替えるには、同じ図形のプリセットを変更します。[DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) を呼び出すと、塗りつぶしとアウトラインは保持したまま影を削除できます。

この例では、各段階で四角形のコピーを保持しています。両方の影は 10 ポイントずつオフセットされています。方向 225° は最初の影を四角形の左上に配置し、45° は2番目の影を右下に配置します。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| 元の状態 | 最初のプリセット | 2番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![影なし](preset_shadow_original.png) | ![左上ドロップシャドウ](preset_shadow_top_left.png) | ![右下ドロップシャドウ](preset_shadow_bottom_right.png) | ![削除後の影なし](preset_shadow_removed.png) |

## **反射効果の適用**

Aspose.Slides for .NET で反射効果を適用するには、図形に鏡のような反射を追加し、距離、透明度、サイズなどのパラメータを調整します。この効果は図形に洗練された外観を付与し、プレゼンテーションの美観を向上させます。シンプルなコードで簡単に実装でき、複数の要素に素早く適用してデザインの一貫性を保てます。

この C# コードは、図形に [reflection effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) を適用する方法を示しています。

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![反射効果](reflection_effect.png)

### **反射のフェードの制御**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) と [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) はフェードの開始位置と終了位置を示し、グラデーションに沿った距離のパーセンテージとして指定します。[StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) と [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) はそれらの位置での反射の不透明度を示します。例えば、開始位置 0% と終了位置 50%、不透明度がそれぞれ 80% と 0% の場合、反射は 80% の不透明度で開始し、グラデーションの中間で完全に透明になります。

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) は反射が図形からオフセットされる角度を設定します。[FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) は不透明度が変化する角度を設定します。この例では、5 つの反射すべてを四角形の下に配置し、スケール、距離、ぼかしを同じにしています。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var settings = new (int StartPos, int EndPos, int StartOpacity, int EndOpacity, int FadeAngle)[]
{
    (0, 100, 80, 0, 90),
    (50, 100, 80, 0, 90),
    (0, 50, 80, 0, 90),
    (0, 100, 50, 25, 90),
    (0, 100, 80, 0, 0)
};

for (int i = 0; i < settings.Length; i++)
{
    var fade = settings[i];
    var x = 16 + 144 * i;
    
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
    shape.EffectFormat.EnableReflectionEffect();
    var reflection = shape.EffectFormat.ReflectionEffect;
    reflection.RectangleAlign = RectangleAlignment.Bottom;
    reflection.Direction = 90;
    reflection.Distance = 6;
    reflection.ScaleHorizontal = 100;
    reflection.ScaleVertical = -100;
    reflection.BlurRadius = 0;
    reflection.StartPosAlpha = fade.StartPos;
    reflection.EndPosAlpha = fade.EndPos;
    reflection.StartReflectionOpacity = fade.StartOpacity;
    reflection.EndReflectionOpacity = fade.EndOpacity;
    reflection.FadeDirection = fade.FadeAngle;
}

presentation.Save("reflection_fade.pptx", SaveFormat.Pptx);
```

![1 行にラベル付きの五つの四角形。最初の四つの反射は下向きにフェードし、最後の反射は右向きにフェードする。](reflection_fade.png)

- **ベースライン。** 不透明度は反射の全高さにわたり 80% から 0% に減少します。
- **開始遅延。** 上半分は 80% の不透明度のままです。フェードは途中から始まります。
- **終了早め。** 反射は途中で 0% の不透明度に達し、下半分は透明になります。
- **異なる不透明度。** フェードは全高さにわたり、開始は 50% の不透明度、終了は 25% で、下端が見える状態です。
- **水平フェード。** 左端のベースラインと最後の四角形を比較してください。両方の反射は 90° 下向きにオフセットされています。フェード角度を 90° から 0° に変更すると、グラデーションが右向きになります。

## **グロー効果の適用**

Aspose.Slides for .NET で図形にグロー効果を適用するには、形状の周囲に柔らかく光るオーラを追加し、色やサイズなどのプロパティを調整します。この効果は図形を際立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を加えます。最小限のコードで簡単に実装でき、スライド全体の外観を向上させます。

この C# コードは、図形に [glow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) を適用する方法を示しています。

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![グロー効果](glow_effect.png)

## **ソフトエッジ効果の適用**

Aspose.Slides for .NET でソフトエッジ効果を適用すると、図形のエッジ周辺に滑らかでぼやけたトランジションを作成できます。この効果はより微妙で洗練された外観を加え、柔らかい外観が必要なデザインに最適です。半径などのパラメータを簡単に調整して、プレゼンテーション内のさまざまな図形に望む効果を実現できます。

この C# コードは、図形に [soft edges](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) を適用する方法を示しています。

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![ソフトエッジ効果](soft_edges_effect.png)

## **ぼかし効果の適用**

シェイプぼかしを使用すると、図形の塗りとアウトラインを軟らかくしつつ、図形を編集可能なままにできます。図形の EffectFormat で [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) を呼び出します。半径はポイント (1/72 インチ) で測定され、負でない値を使用し、値が大きいほどぼかしが強くなります。半径を 0 にすると外観は変わりません。

[Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) 設定は効果の可視範囲を制御します。`false` の場合、ぼかしは元の塗り範囲（アウトラインを含む）にクリップされます。`true` の場合、ぼかしはその範囲を超えて広がる可能性があります。どちらの設定も図形の位置やサイズは変更しません。

以下の比較では、全体で同じ塗り、アウトライン、図形サイズを使用しています。上段は `grow = false`、下段は `grow = true` を使用しています。

![元の四角形と、ぼかし半径 5 と 15 ポイント、grow 無効と有効の比較](shape_blur_comparison.png)

この C# の例は、オレンジ色の四角形に濃い青のアウトラインを付け、5 ポイントのぼかしを適用し、続いて [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) を再度呼び出して 15 ポイントのぼかしに更新します。両方のぼかし状態を保存し、その後 [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) を呼び出してぼかしのない図形を保存します。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

シェイプぼかしは塗りとアウトラインの両方に影響します。ソフトエッジ効果は図形のエッジだけをフェードさせ、影ぼかしは影のみを柔らかくします。画像変換効果は画像コンテンツに対して適用されますが、この例では図形を画像に変換せず、直接図形の EffectFormat にぼかしを適用しています。

## **塗りつぶしオーバーレイの適用**

図形の [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) は基本的な塗りを定義します。[EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) を呼び出して2番目の塗りを追加します。[FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) の [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) を使用してオーバーレイの色を設定します。その [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) プロパティは、2つの塗りの合成方法を制御する [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) の値を受け取ります。

この例では比較のために元の青い四角形を残しています。コピーにコーラル色の実体オーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) を呼び出してオーバーレイを削除し、基本の塗りを表示させます。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

PowerPoint では `Multiply` が青い四角形を暗くし、`Screen` が明るくします。オーバーレイを削除した後、最後の四角形は元のものと一致します。

![PowerPoint の 4 つの四角形（左から右へ）：元の青、Multiply で暗くしたもの、Screen で明るくしたもの、オーバーレイを削除した後の青](fill_overlay_comparison.png)

## **よくある質問**

**同じ図形に複数の効果を適用できますか？**

はい、影、反射、グローなど、異なる効果を単一の図形に組み合わせて、より動的な外観を作り出すことができます。

**どのような図形に効果を適用できますか？**

自動図形、グラフ、表、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまな図形に効果を適用できます。

**グループ化された図形に効果を適用できますか？**

はい、グループ化された図形にも効果を適用できます。効果はグループ全体に適用されます。