---
title: JavaScript でプレゼンテーションに線形シェイプを追加
linktitle: 線
type: docs
weight: 50
url: /ja/nodejs-java/line/
keywords:
- 線
- 線を作成
- 線を追加
- シンプルな線
- 線を構成
- 線をカスタマイズ
- 破線スタイル
- 矢尻
- PowerPoint
- プレゼンテーション
- Node.js
- JavaScript
- Aspose.Slides
description: "JavaScript で Aspose.Slides for Node.js via Java を使用して、PowerPoint スライドに水平線と矢印を追加します。線の幅、破線パターン、色、矢尻をカスタマイズできます。"
---
## **概要**

Aspose.Slides for Node.js via Java は、PowerPoint スライド上に線を描画し、JavaScript で書式設定できるようにします。以下の例では、同じ水平線を使用して、位置と長さの設定方法、および線のストロークと矢尻が外観をどのように変えるかを示しています。

## **シンプルな線の作成**

最初のスライドに線を描画するには、[addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) と [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) を使用します。線は左端から 50 ポイント、上端から 150 ポイントの位置から開始します。幅 300 ポイント、高さ 0 に設定することで、右方向に水平に延びます。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **矢印形状の線の作成**

線の書式設定と端点を個別に設定するには、[getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) を使用します。この例では、左端に短い楕円が、右端に長い三角形の矢尻が配置されています。マルーン色のストロークは幅 10 ポイントで、2 本の細いストライプの間に太いストライプがあり、破線‑点線のパターンが繰り返されます。

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **矢尻の幅の比較**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) は線の太さ（ポイント）を設定します。各端では、矢尻のスタイルが形状を決定し、長さが線に沿ったサイズ、幅が線に対する横幅を設定します。[setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) と [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) はそれぞれ [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ（`Narrow`、`Medium`、`Wide`）を指定します。フォーマットしたい各端で表示される矢尻のスタイルを選択してください。`None` を使用すると、その端では幅の設定は表示上の効果を持ちません。

この例では、長さが中程度の三角形矢尻を持つ 6 ポイントの線を 4 本描画しています。矢尻の幅だけが変化します。最後の線は、開始端が狭く、終了端が広い矢尻を組み合わせています。

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

上から下へと、PowerPoint は、狭い矢尻が 2 本、中程度の矢尻が 2 本、広い矢尻が 2 本、左が狭く右が広い矢尻が組み合わさったものを表示します。

![開始端と終了端の矢尻幅が異なる、同じ太さの水平線が4本](arrowhead-widths.png)

## **よくある質問**

**形状が移動したときに線を形状に結び付けたままにするにはどうすればよいですか？**

[Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) と [端点を形状に接続する](/slides/ja/nodejs-java/connector/) を使用します。シンプルな線は、形状が移動しても位置が固定されます。

**線がテーマ設定を継承したときにPowerPointが表示する線の書式設定を読み取るにはどうすればよいですか？**

[有効なプロパティ](/slides/ja/nodejs-java/shape-effective-properties/) を読み取ります。[LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) は解決されたストローク設定を提供し、`LineFillFormatEffectiveData` は解決された塗り設定を提供します。

**ユーザーが線を移動またはサイズ変更できないようにすることは可能ですか？**

はい。[getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) を使用して、[移動、サイズ変更、またはその両方をロックする](/slides/ja/nodejs-java/applying-protection-to-presentation/)。