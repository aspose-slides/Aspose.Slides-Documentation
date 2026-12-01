---
title: ".NET で WordArt エフェクトを作成および適用する"
linktitle: "WordArt"
type: docs
weight: 110
url: /ja/net/wordart/
keywords:
- WordArt
- WordArt の作成
- WordArt テンプレート
- WordArt エフェクト
- 影エフェクト
- 反射エフェクト
- 発光エフェクト
- WordArt 変形
- 3D エフェクト
- 外側影エフェクト
- 内側影エフェクト
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET で WordArt エフェクトを作成およびカスタマイズします。このステップバイステップガイドは、開発者が C# でプロフェッショナルなテキストを使用してプレゼンテーションを強化するのに役立ちます。"
---
## **概要**

WordArt エフェクトを使用すると、塗りつぶし、輪郭、影、反射、発光、変形、3D 書式設定でテキストを装飾できます。本記事では、Microsoft Office をインストールせずに Aspose.Slides for .NET を使用して PowerPoint プレゼンテーションでこれらのエフェクトを作成およびカスタマイズする方法を説明します。

## **シンプルな WordArt テンプレートを作成し、テキストに適用する**

以下の例は、テキスト、フォント、パターン塗りつぶし、輪郭を設定してシンプルな WordArt スタイルを構築します。

各例は新しいプレゼンテーションを作成し、最初のスライドに矩形を追加します。入力ファイルは不要です。最初の例ではテキストを「Aspose.Slides」に設定します。形状の位置とサイズはポイント単位で測定されます。

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;

var portion = textFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
```

フォントを Arial Black、サイズ 36 ポイントに設定して書式を目立たせます。

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;
```

前景色を濃いオレンジ、背景色を白にした[SmallGrid](https://reference.aspose.com/slides/net/aspose.slides/patternstyle/) パターンを適用し、幅 1 ポイントの黒いテキスト輪郭を追加します。

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.FillFormat.FillType = FillType.Pattern;
portion.PortionFormat.FillFormat.PatternFormat.ForeColor.Color = Color.DarkOrange;
portion.PortionFormat.FillFormat.PatternFormat.BackColor.Color = Color.White;
portion.PortionFormat.FillFormat.PatternFormat.PatternStyle = PatternStyle.SmallGrid;

portion.PortionFormat.LineFormat.Width = 1;
portion.PortionFormat.LineFormat.FillFormat.FillType = FillType.Solid;
portion.PortionFormat.LineFormat.FillFormat.SolidFillColor.Color = Color.Black;
```

結果のテキスト:

![シンプルな WordArt テンプレート](WordArt_template.png)

## **他の WordArt エフェクトを適用する**

以下の例は、影、反射、発光、変形、3D エフェクトをテキストに適用する方法を示します。

### **外側影エフェクトを適用する**

外側影はテキストの背後に影を配置して奥行きを付加します。色、方向、距離、ぼかし半径、スケール、ゆがみをカスタマイズできます。

この例は[EnableOuterShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableoutershadoweffect/) を呼び出し、ぼかし半径 4 ポイント、方向 230 度、距離 30 ポイントの黒い影を設定します。スケール 100 は影サイズを保持し、水平ゆがみで 20 度傾けます。アルファ変換で不透明度を 32% に設定します。

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableOuterShadowEffect();
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.Black;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleVertical = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.BlurRadius = 4;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Direction = 230;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Distance = 30;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewHorizontal = 20;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewVertical = 0;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.32f);
```

結果のテキスト:

![外側影エフェクト](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- 外側影とプリセット影を同時に使用すると、外側影のみが適用されます。
- 外側影と内側影を同時に使用すると、PowerPoint のバージョンにより結果が異なります。たとえば PowerPoint 2013 では効果が二重になり、PowerPoint 2007 では外側影のみが適用されます。
{{% /alert %}}

### **反射エフェクトを適用する**

反射はテキストの鏡像コピーを作成します。位置、スケール、ぼかし、不透明度を調整して外観を制御できます。

この例は[EnableReflectionEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablereflectioneffect/) を呼び出し、垂直方向に反転させスケールを -100% に設定します。ぼかし半径 0.5 ポイント、距離 4.72 ポイントを使用します。不透明度は反射の位置 0% から 60% の間で 60% から 0.9% に減少します。

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableReflectionEffect();
portion.PortionFormat.EffectFormat.ReflectionEffect.BlurRadius = 0.5;
portion.PortionFormat.EffectFormat.ReflectionEffect.Distance = 4.72;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartPosAlpha = 0f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndPosAlpha = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.Direction = 90;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleVertical = -100;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartReflectionOpacity = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndReflectionOpacity = 0.9f;
portion.PortionFormat.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.BottomLeft;
```

結果のテキスト:

![反射エフェクト](reflection_effect.png)

グラデーション位置、 不透明度値、 フェード角度のビジュアル比較については、[Control the Reflection Fade](/slides/ja/net/shape-effect/#control-the-reflection-fade) を参照してください。

### **発光エフェクトを適用する**

発光はテキストの周囲に柔らかいカラー輪郭を追加します。色、不透明度、半径を調整して効果を制御できます。

この例は[EnableGlowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablegloweffect/) を呼び出し、赤い発光を不透明度 54%、半径 7 ポイントで適用します。

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableGlowEffect();
portion.PortionFormat.EffectFormat.GlowEffect.Color.Color = System.Drawing.Color.Red;
portion.PortionFormat.EffectFormat.GlowEffect.Color.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.54f);
portion.PortionFormat.EffectFormat.GlowEffect.Radius = 7;
```

結果のテキスト:

![発光エフェクト](glow_effect.png)

### **WordArt 変形を適用する**

WordArt 変形はテキストブロックを曲げたり、伸ばしたり、ゆがめたりします。

[Transform](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/transform/) を [ArchUpPour](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) に設定して、テキストフレーム全体を上向きに曲げます。

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";
textFrame.TextFrameFormat.Transform = TextShapeType.ArchUpPour;
```

結果のテキスト:

![WordArt 変形](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for .NET には、事前定義された[変形タイプ](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) が用意されています。
{{% /alert %}}

### **シェイプとテキストに 3D エフェクトを適用する**

シェイプやテキストに 3D エフェクトを適用できます。ベベル、押し出し、照明、カメラ設定が外観を制御します。

以下の例は[ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/threedformat/) を使用して、矩形に円形ベベル、オレンジ色の押し出し、暗赤色の輪郭を追加します。ベベルの寸法、押し出し高さ、輪郭幅、奥行きはすべてポイント単位です。プラスチック素材、Z 軸回転 40 度のバランス照明、遠近カメラが外観を定義します。

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
autoShape.TextFrame.Text = "Aspose.Slides";

autoShape.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelBottom.Height = 10.5;
autoShape.ThreeDFormat.BevelBottom.Width = 10.5;

autoShape.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelTop.Height = 12.5;
autoShape.ThreeDFormat.BevelTop.Width = 11;

autoShape.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
autoShape.ThreeDFormat.ExtrusionHeight = 6;

autoShape.ThreeDFormat.ContourColor.Color = Color.DarkRed;
autoShape.ThreeDFormat.ContourWidth = 1.5;

autoShape.ThreeDFormat.Depth = 3;

autoShape.ThreeDFormat.Material = MaterialPresetType.Plastic;

autoShape.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
autoShape.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
autoShape.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

autoShape.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

結果のシェイプ:

![シェイプ 3D エフェクト](shape_3D_effect.png)

この例は[TextFrameFormat.ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/threedformat/) を使用してテキストにも同様の 3D 書式を適用します。小さなベベルが文字のエッジを形作り、押し出しと照明がテキストに奥行きを与えます。

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";

textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Height = 3.5;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Width = 3.5;

textFrame.TextFrameFormat.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Height = 4;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Width = 4;

textFrame.TextFrameFormat.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
textFrame.TextFrameFormat.ThreeDFormat.ExtrusionHeight = 6;

textFrame.TextFrameFormat.ThreeDFormat.ContourColor.Color = Color.DarkRed;
textFrame.TextFrameFormat.ThreeDFormat.ContourWidth = 1.5;

textFrame.TextFrameFormat.ThreeDFormat.Depth = 3;

textFrame.TextFrameFormat.ThreeDFormat.Material = MaterialPresetType.Plastic;

textFrame.TextFrameFormat.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

textFrame.TextFrameFormat.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

結果のテキスト:

![テキスト 3D エフェクト](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
テキストまたはシェイプへの 3D エフェクトの適用と、それらエフェクト間の相互作用は特定の規則に従います。テキストとそれを含むシェイプの両方がシーンを持つ場合を考えてみましょう。3D エフェクトはオブジェクトの 3D 表現とそれが配置されるシーンを含みます。

- シェイプとテキストの両方にシーンが設定されている場合、シェイプのシーンが優先され、テキストのシーンは無視されます。
- シェイプに独自のシーンがなく 3D 表現だけがある場合、テキストのシーンが使用されます。
- シェイプに 3D エフェクトが全くない場合、フラットとして扱われ、3D エフェクトはテキストのみに適用されます。

これらの動作は[ThreeDFormat.LightRig](https://reference.aspose.com/slides/net/aspose.slides/threedformat/lightrig/) と[ThreeDFormat.Camera](https://reference.aspose.com/slides/net/aspose.slides/threedformat/camera/) プロパティに関連しています。
{{% /alert %}}

テキストをフラットに保ちつつシェイプの 3D 書式を維持する方法については、[Keep Text Flat on a 3D Shape](/slides/ja/net/3d-presentation/) で両設定の比較と完全な C# サンプルをご確認ください。

## **FAQ**

**異なるフォントやスクリプト（例: アラビア語、中国語）でも WordArt エフェクトは使用できますか？**

はい、Aspose.Slides for .NET は Unicode をサポートし、主要なフォントとスクリプトすべてで動作します。影、塗りつぶし、輪郭などの WordArt エフェクトは言語に関係なく適用できますが、フォントの利用可能性と描画はシステムフォントに依存する場合があります。

**スライドマスターの要素にも WordArt エフェクトを適用できますか？**

はい、マスタースライド上の形状（タイトルプレースホルダー、フッター、背景テキストなど）にも WordArt エフェクトを適用できます。マスターのレイアウトを変更すると、関連付けられたすべてのスライドに反映されます。

**WordArt エフェクトはプレゼンテーションのファイルサイズに影響しますか？**

やや影響します。影、発光、グラデーション塗りつぶしなどのエフェクトは、追加の書式メタデータによりファイルサイズを僅かに増加させますが、差は通常無視できる程度です。

**プレゼンテーションを保存せずに WordArt エフェクトの結果をプレビューできますか？**

はい、[ISlide.GetImage](https://reference.aspose.com/slides/net/aspose.slides/islide/getimage/) を使用して WordArt を含むスライドを画像（PNG、JPEG など）にレンダリングしたり、[IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) で個別の形状を画像化したりできます。これにより、保存やエクスポート前にメモリ上または画面上で結果をプレビューできます。