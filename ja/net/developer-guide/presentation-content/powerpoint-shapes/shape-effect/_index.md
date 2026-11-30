---
title: ".NET でプレゼンテーションのシェイプ効果を適用する"
linktitle: "シェイプ効果"
type: docs
weight: 30
url: /ja/net/shape-effect/
keywords:
- "シェイプ効果"
- "影効果"
- "反射効果"
- "光彩効果"
- "ソフトエッジ効果"
- "エフェクトフォーマット"
- "PowerPoint"
- "プレゼンテーション"
- ".NET"
- "C#"
- "Aspose.Slides"
description: "Aspose.Slides for .NET を使用して高度なシェイプ効果で PPT と PPTX ファイルを変換し、数秒でインパクトのあるプロフェッショナルなスライドを作成します。"
---
## **導入**

PowerPoint の効果はシェイプを目立たせるために使用できますが、[fills](/slides/ja/net/shape-formatting/#gradient-fill) や輪郭とは異なります。PowerPoint の効果を使用すると、シェイプにリアルな反射を作成したり、シェイプの光彩を広げたりできます。

![シェイプ効果](shape-effect.png)

PowerPoint はシェイプに適用できる 6 つの効果を提供します。シェイプに 1 つまたは複数の効果を適用できます。

効果の組み合わせによって見栄えが異なります。そのため、PowerPoint には **Preset** のオプションがあります。Preset オプションは、実質的に 2 つ以上の効果の組み合わせとして事前に見栄えの良いものが定義されています。プリセットを選択すれば、さまざまな効果を試したり組み合わせたりして最適な組み合わせを探す手間が省けます。

Aspose.Slides は、[EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) クラスのプロパティとメソッドを提供し、PowerPoint プレゼンテーションのシェイプに同じ効果を適用できます。

## **影効果を適用する**

Aspose.Slides for .NET はシェイプの外側影と内側影をサポートします。色、方向、距離、ぼかし半径をカスタマイズしてプレゼンテーションのデザインに合わせることができます。

### **外側の影を適用する**

外側の影を使用すると、カードやパネルがスライドの背景に対して際立ちます。影はシェイプのエッジを超えて広がり、シェイプがスライド上に浮き上がっているように見えます。色、方向、距離、ぼかし半径を調整してテンプレートの照明やスタイリングに合わせてください。

この C# コードは、長方形に[outer shadow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) を適用する方法を示しています:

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

#### **シェイプ回転時の影の方向を制御する**

デフォルトでは、[RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) は `true` で、影はシェイプとともに回転します。異なる回転角のシェイプを同じ方向から照らすようにしたい場合は、このプロパティを `false` に設定し、影の [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) を同じ値にします。

例では、右側にオフセットされた灰色の影（`Direction = 0`）を持つ 2 本の矢印を作成し、スライドを複製して両矢印を時計回りに 90° 回転させます。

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

![90°回転前後のPowerPoint描画。両方の影は右側から始まり、回転後、左矢印の影は下に、右矢印の影は右のままです。](arrow-shadow-rotation.png)

### **内部影を適用する**

テンプレートのビジュアルスタイルを再現する際には、内部影を使用してカードやパネルに埋め込まれたような外観を与えます。外側の影はシェイプの外側に広がり浮き上がって見えるのに対し、内部影はエッジの内部を陰影付けします。

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) を呼び出し、[InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) を設定します。値が大きいほどエッジがソフトになります。

この C# 例は、淡い青のカードに濃い灰色の内部影を付けて PPTX ファイルとして保存します:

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

![内部影付きのライトブルー長方形](inner_shadow_effect.png)

内部影を削除するには、シェイプの EffectFormat で [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) を呼び出します。

### **プリセット影の適用、変更、削除**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) を呼び出し、[Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) に名前付きの [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) を設定します。スタイルを切り替えるには、同じシェイプでプリセットを変更します。[DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) を呼び出すと、塗りつぶしと輪郭は保持したまま影だけを削除できます。

この例では、各段階で長方形のコピーを保持しています。両方の影は 10 ポイントずつオフセットされています。225° の方向は最初の影を長方形の左上に配置し、45° の方向は二番目の影を右下に配置します。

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

| 元 | 最初のプリセット | 二番目のプリセット | 削除後 |
| :---: | :---: | :---: | :---: |
| ![影なし](preset_shadow_original.png) | ![左上ドロップシャドウ](preset_shadow_top_left.png) | ![右下ドロップシャドウ](preset_shadow_bottom_right.png) | ![削除後の影なし](preset_shadow_removed.png) |

## **反射効果を適用する**

Aspose.Slides for .NET で反射効果を適用するには、シェイプに鏡面のような反射を追加し、距離、透明度、サイズなどのパラメータを調整します。この効果はシェイプに洗練された外観を与え、プレゼンテーションの美的品質を向上させます。シンプルなコードで簡単に実装でき、複数要素に一貫したデザインを迅速に適用できます。

この C# コードは、シェイプに[reflection effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) を適用する方法を示しています:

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

## **光彩効果を適用する**

Aspose.Slides for .NET でシェイプに光彩効果を適用するには、シェイプの周囲に柔らかく光るオーラを追加し、色やサイズなどのプロパティを調整します。この効果はシェイプを際立たせ、プレゼンテーションに魅力的で目を引くビジュアル要素を加えます。最小限のコードで簡単に実装でき、スライド全体の見た目を向上させます。

この C# コードは、シェイプに[glow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) を適用する方法を示しています:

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

![光彩効果](glow_effect.png)

## **ソフトエッジ効果を適用する**

Aspose.Slides for .NET でソフトエッジ効果を適用すると、シェイプのエッジ周辺に滑らかでぼかされた遷移を作り出せます。この効果はより微妙で洗練された外観を加え、柔らかく穏やかなデザインが必要な場合に最適です。半径などのパラメータを簡単に調整して、プレゼンテーション内のさまざまなシェイプに望む効果を実現できます。

この C# コードは、シェイプに[soft edges](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) を適用する方法を示しています:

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

## **ぼかし効果を適用する**

シェイプぼかしを使用すると、シェイプの塗りつぶしと輪郭をソフトにしながら、シェイプ自体は編集可能なままにできます。シェイプの EffectFormat で [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) を呼び出します。半径はポイント単位 (1/72 インチ) で測定され、非負の値を使用し、値が大きいほどぼかしが強くなります。半径が 0 の場合は外観は変わりません。

[Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) 設定は効果の可視領域を制御します。`false` の場合、ぼかしは元の描画領域 (輪郭を含む) にクリップされます。`true` の場合、ぼかしはその領域を超えて広がります。どちらの設定もシェイプの位置やサイズは変更しません。

以下の比較は、同じ塗りつぶし、輪郭、シェイプサイズを使用しています。上段は `grow = false`、下段は `grow = true` です。

![ぼかし半径 5 ポイントと 15 ポイントの比較（grow 無効・有効）](shape_blur_comparison.png)

この C# 例は、オレンジの長方形に濃い青の輪郭を付け、5 ポイントのぼかしを適用し、続いて同じ長方形に 15 ポイントのぼかしを適用するために再度 [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) を呼び出します。両方のぼかし状態を保存した後、[DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) を呼び出してぼかしなしのシェイプを保存します。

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

シェイプぼかしは塗りつぶしと輪郭の両方に影響します。ソフトエッジ効果はシェイプのエッジをフェードさせ、影ぼかしは影のみをソフトにします。画像変換効果は画像コンテンツに対して動作しますが、この例はシェイプを画像に変換せずに直接シェイプの EffectFormat にぼかしを適用しています。

## **塗りつぶしオーバーレイを適用する**

シェイプの[FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) はベースの塗りつぶしを定義します。[EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) を呼び出すと、2 番目の塗りつぶしを追加できます。[FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) の [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) を使用してオーバーレイの色を設定します。その [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) プロパティは、2 つの塗りつぶしの合成方法を制御する [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) の値を受け取ります。

例では比較用に元の青い長方形を保持し、コピーにソリッドコーラルのオーバーレイを適用し、次のコピーではブレンドモードだけを変更します。最後のコピーでは [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) を呼び出してオーバーレイを削除し、ベースの塗りつぶしを表示させます。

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

PowerPoint では `Multiply` が青い長方形を暗くし、`Screen` が明るくします。オーバーレイを削除した後、最後の長方形は元のものと一致します。

![PowerPoint で左から右へ並んだ 4 つの長方形：元の青、Multiply で暗くしたもの、Screen で明るくしたもの、オーバーレイ削除後に再び青になるもの](fill_overlay_comparison.png)

## **よくある質問**

**同じシェイプに複数の効果を適用できますか？**

はい、影、反射、光彩などのさまざまな効果を組み合わせて、シェイプにより動的な外観を付けることができます。

**どのシェイプに効果を適用できますか？**

オートシェイプ、グラフ、表、画像、SmartArt オブジェクト、OLE オブジェクトなど、さまざまなシェイプに効果を適用できます。

**グループ化されたシェイプに効果を適用できますか？**

はい、グループ化されたシェイプ全体に効果を適用できます。効果はグループ全体に適用されます。