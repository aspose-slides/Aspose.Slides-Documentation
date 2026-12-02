---
title: .NET でプレゼンテーションに線形状を追加
linktitle: 線
type: docs
weight: 50
url: /ja/net/line/
keywords:
- 線
- 線の作成
- 線の追加
- プレーン線
- 線の構成
- 線のカスタマイズ
- 破線スタイル
- 矢じり
- PowerPoint
- プレゼンテーション
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET を使用して、C# で PowerPoint スライドに水平線と矢印を追加します。線の幅、破線パターン、色、矢じりをカスタマイズできます。"
---
## **概要**

Aspose.Slides for .NET を使用すると、PowerPoint スライド上に線を描画し、C# で書式設定できます。以下の例では、同じ水平線を使用して、位置と長さの設定方法、および線のストロークや矢じりが外観をどのように変えるかを示します。

## **単純な線の作成**

最初のスライドに線を描画するには、[AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) と [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) を使用します。線は左端から 50 ポイント、上端から 150 ポイントの位置で開始します。幅を 300 ポイント、高さを 0 に設定することで、右方向に水平に伸びます。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **矢印形状の線の作成**

線のスタイルを設定し、両端を個別に指定するには [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) を使用します。この例では、左端に短い楕円が、右端に長い三角形の矢じりが表示されます。マルーン色のストロークは幅 10 ポイントで、2 本の細いストライプの間に太いストライプがあり、破線と点線のパターンが繰り返されます。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **矢じりの幅の比較**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) は線の太さをポイントで設定します。各端では、矢じりのスタイルが形状を決定し、長さが線に沿ったサイズを、幅が線に対しての横幅を設定します。[BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) と [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) はそれぞれ、[LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ（`Narrow`、`Medium`、`Wide`）を取得します。フォーマットしたい各端の表示可能な矢じりスタイルを選択します。`None` を使用すると、その端では幅の設定は表示されません。

この例では、6 ポイントの線を 4 本描画し、矢じりは中程度の長さの三角形にしています。矢じりの幅だけが変わります。最後の線は、開始端が狭い矢じり、終了端が太い矢じりになっています。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

上から下へと、PowerPoint は、狭い矢じりが 2 本、中程度の矢じりが 2 本、広い矢じりが 2 本、そして左側が狭く右側が広い矢じりの組み合わせを表示します。

![開始端と終了端の矢じり幅が異なる、同じ太さの水平線が4本](arrowhead-widths.png)

## **よくある質問**

**線が形状の移動に追従するようにするにはどうすればよいですか？**

[Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) と [attach its endpoints to the shapes](/slides/ja/net/connector/) を使用します。形状が移動しても、プレーンな線は位置を保ちます。

**線がテーマ設定を継承したときに PowerPoint が表示する書式設定を取得するにはどうすればよいですか？**

[effective properties](/slides/ja/net/shape-effective-properties/) を読み取ります。[ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) は解決されたストローク設定を提供し、[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) は解決された塗り設定を提供します。

**ユーザーが線を移動またはサイズ変更できないようにすることはできますか？**

はい。[AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) を使用して、[lock movement, resizing, or both](/slides/ja/net/applying-protection-to-presentation/) を行います。