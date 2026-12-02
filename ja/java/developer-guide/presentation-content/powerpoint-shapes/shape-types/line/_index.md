---
title: Java でプレゼンテーションに線形シェイプを追加
linktitle: 線
type: docs
weight: 50
url: /ja/java/line/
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
- Java
- Aspose.Slides
description: "Aspose.Slides for Java を使用して、Java で PowerPoint スライドに水平線と矢印を追加します。線の幅、破線パターン、色、矢じりをカスタマイズできます。"
---
## **概要**

Aspose.Slides for Java を使用すると、PowerPoint のスライド上に線を描画し、Java でフォーマットできます。以下の例は同じ水平線を使用して、位置と長さの設定方法、および線のストロークと矢じりが外観をどのように変えるかを示しています。

## **単純な線を作成**

最初のスライドに線を描画するには、[addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) と [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) を使用します。線は左端から 50 ポイント、上端から 150 ポイントの位置から開始します。幅 300 ポイント、高さ 0 に設定すると、右方向に水平に伸びます。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **矢印形状の線を作成**

線のスタイルを設定し、端点を個別に設定するには、[getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) を使用します。この例では、左端に短い楕円があり、右端に長い三角形の矢じりが右向きに配置されています。栗色のストロークは幅 10 ポイントで、2 本の細いストライプの間に太いストライプがあり、破線点線のパターンが繰り返されます。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **矢じりの幅を比較**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) は線の太さ（ポイント）を設定します。各端では、矢じりのスタイルが形状を決定し、長さは線に沿ったサイズ、幅は線に対する横幅を設定します。[setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) と [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) はそれぞれ、[LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ（`Narrow`、`Medium`、`Wide`）を取得します。フォーマットしたい各端の表示可能な矢じりスタイルを選択します。`None` を使用すると、その端では幅の設定は視覚的に影響しません。

この例では、太さ 6 ポイントの線を 4 本描画し、長さが中程度の三角形矢じりを使用します。矢じりの幅だけが変わります。最後の線は、開始側が狭い矢じり、終了側が広い矢じりを組み合わせています。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

上から下へ順に、PowerPoint は狭い矢じりが 2 本、中程度の矢じりが 2 本、広い矢じりが 2 本、左側が狭く右側が広い矢じりを表示します。

![等しい太さの水平線 4 本と、開始と終了の矢じり幅が異なるもの](arrowhead-widths.png)

## **よくある質問**

**線が移動する際に形状に接続されたままにするにはどうすればよいですか？**

[Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) と [形状に端点を接続する](/slides/ja/java/connector/) を使用します。単純な線は形状が移動してもその位置にとどまります。

**線がテーマ設定を継承したときにPowerPointが表示する線の書式を読むにはどうすればよいですか？**

[有効なプロパティ](/slides/ja/java/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) は解決されたストローク設定を提供し、[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) は解決された塗り設定を提供します。

**ユーザーが線を移動またはサイズ変更できないようにすることはできますか？**

はい。[getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) を使用して、[移動、サイズ変更、またはその両方をロックする](/slides/ja/java/applying-protection-to-presentation/)。