---
title: Python via Java でプレゼンテーションに線形シェイプを追加
linktitle: 線
type: docs
weight: 50
url: /ja/python-java/line/
keywords:
- 線
- 線の作成
- 線の追加
- 単純な線
- 線の構成
- 線のカスタマイズ
- 破線スタイル
- 矢じり
- PowerPoint
- プレゼンテーション
- Python
- Aspose.Slides
description: "Python via Java 用 Aspose.Slides for Python を使用して、PowerPoint スライドに水平線と矢印を追加します。線幅、破線パターン、色、矢じりをカスタマイズできます。"
---
## **概要**

Aspose.Slides for Python via Java を使用すると、PowerPoint スライド上に線を描画し、Python で書式設定できます。以下の例では同じ水平線を使用して、位置と長さの設定方法、および線のストロークや矢じりが外観をどのように変えるかを示します。

## **単純な線の作成**

[addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) と [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) を使用して、最初のスライドに線を描画します。線は左端から 50 ポイント、上端から 150 ポイントの位置から開始します。幅 300 ポイント、高さ 0 に設定することで、右方向に水平に伸びます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **矢印形状の線の作成**

[getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) を使用して線のスタイルを設定し、端点を個別に指定します。この例では、左端に短い楕円がマークされ、右端に長い三角形の矢じりが向いています。マルーン色のストロークは太さ 10 ポイントで、2 本の細い線の間に太い線があり、破線‑点線のパターンが繰り返されます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **矢じりの幅の比較**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) は線の太さをポイントで設定します。各端点では、矢じりのスタイルが形状を決定し、長さが線に沿った大きさを、幅が線横方向の大きさを決めます。[setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) と [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) は、[LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ `Narrow`、`Medium`、`Wide` のいずれかを取ります。各端で設定したい可視的な矢じりスタイルを選択してください。`None` を使用すると、その端では幅の設定は可視的に影響しません。

この例では、長さが中程度の三角形矢じりを持つ 6 ポイントの線を 4 本描画します。矢じりの幅だけが変わります。最後の線は、開始側が狭い矢じり、終了側が広い矢じりになっています。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

上から下へ、PowerPoint は狭い矢じりが 2 本、中程度の矢じりが 2 本、広い矢じりが 2 本、左側が狭く右側が広い矢じりが組み合わされたものを表示します。

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**線を移動したときに形状に固定したままにするにはどうすればよいですか？**

[Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) と [図形への端点を接続する](/slides/ja/python-java/connector/) を使用します。単純な線は形状が移動しても位置が維持されます。

**テーマ設定を継承した線の書式情報を PowerPoint が表示しているものはどうやって取得できますか？**

[有効なプロパティ](/slides/ja/python-java/shape-effective-properties/) を参照してください。[LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) は、実際に適用されたストローク設定と、実際の塗り設定を返します。

**ユーザーが線を移動またはサイズ変更できないようにすることはできますか？**

はい。[getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) を使用して、[移動、サイズ変更、またはその両方をロックする](/slides/ja/python-java/applying-protection-to-presentation/) を行います。