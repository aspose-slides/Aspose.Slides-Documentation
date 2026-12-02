---
title: Python でプレゼンテーションに線シェイプを追加
linktitle: 線
type: docs
weight: 50
url: /ja/python-net/line/
keywords:
- 線
- 線の作成
- 線の追加
- 単純な線
- 線の設定
- 線のカスタマイズ
- 破線スタイル
- 矢じり
- PowerPoint
- プレゼンテーション
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET を使用して、Python で PowerPoint スライドに水平線と矢印を追加します。線の幅、破線パターン、色、矢じりをカスタマイズできます。"
---
## **概要**

Aspose.Slides for Python via .NET を使用すると、PowerPoint スライド上に線を描画し、Python で書式設定できます。以下の例では、同じ水平線を使用して、位置と長さの設定方法、およびストロークと矢じりが外観をどのように変えるかを示します。

## **単純な線の作成**

最初のスライドに線を描画するには、[add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) と [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) を使用します。線は左端から 50 ポイント、上端から 150 ポイントの位置から開始します。幅 300 ポイント、高さ 0 に設定すると、右方向に水平に伸びます。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **矢印形状の線の作成**

[line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) を使用して線のスタイルを設定し、端点を個別に設定します。この例では、左端に短い楕円があり、右端に長い三角形の矢じりが右を指しています。マルーン色のストロークは幅 10 ポイントで、2 本の細いストライプの間に太いストライプがあり、破線点線のパターンが繰り返されます。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **矢じり幅の比較**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) は線の太さ（ポイント）を設定します。各端では、矢じりのスタイルが形状を決定し、長さが線に沿ったサイズ、幅が線に対して横方向のサイズを設定します。[begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) と [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) はそれぞれ、[LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ（`NARROW`、`MEDIUM`、`WIDE`）を取得します。フォーマットしたい各端の表示可能な矢じりスタイルを選択してください。`NONE` を使用すると、その端では幅設定は視覚的に影響しません。

この例では、太さ 6 ポイントの線を 4 本描画し、中央長さの三角形矢じりを使用します。矢じりの幅だけが変わります。最後の線は、狭い開始矢じりと広い終了矢じりを組み合わせています。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

上から下へ順に、PowerPoint は 2 つの狭い矢じり、2 つの中程度の矢じり、2 つの広い矢じり、そして狭い左矢じりと広い右矢じりの組み合わせを表示します。

![開始および終了矢じりの幅が異なる、同じ太さの水平線 4 本](arrowhead-widths.png)

## **よくある質問**

**形状が移動したときに線を形状に固定するにはどうすればよいですか？**

[コネクタ](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) を使用し、[端点を形状に接続](/slides/ja/python-net/connector/) します。プレーンラインは形状が移動しても位置が維持されます。

**線がテーマ設定を継承したときに PowerPoint が表示する線の書式設定を取得するにはどうすればよいですか？**

[有効なプロパティ](/slides/ja/python-net/shape-effective-properties/) を読み取ります。[ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) で解決されたストローク設定を取得でき、[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) で解決された塗り設定を取得できます。

**ユーザーが線を移動またはサイズ変更するのを防げますか？**

はい。[auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) を使用して、[移動、サイズ変更、またはその両方をロック](/slides/ja/python-net/applying-protection-to-presentation/) します。