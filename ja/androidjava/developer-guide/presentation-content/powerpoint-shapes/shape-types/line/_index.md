---
title: "Android でプレゼンテーションにラインシェイプを追加"
linktitle: "ライン"
type: docs
weight: 50
url: /ja/androidjava/line/
keywords:
- "線"
- "線の作成"
- "線の追加"
- "単純な線"
- "線の設定"
- "線のカスタマイズ"
- "破線スタイル"
- "矢尻"
- "PowerPoint"
- "プレゼンテーション"
- "Android"
- "Java"
- "Aspose.Slides"
description: "Aspose.Slides for Android via Java を使用して、Android 上の PowerPoint スライドに水平線と矢印を追加します。線幅、破線パターン、色、矢尻をカスタマイズできます。"
---
## **概要**

Aspose.Slides for Android via Java を使用すると、PowerPoint スライド上に線を描画し、Java で書式設定できます。以下の例では、同じ水平線を使用して、位置と長さの設定方法、および線の太さと矢尻が外観をどのように変えるかを示しています。

## **単純な線の作成**

Use [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) with [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) to draw a line on the first slide. The line starts 50 points from the left edge and 150 points from the top. A width of 300 points and a height of zero make it extend horizontally to the right.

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

## **矢印形状の線の作成**

Use [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) to style the line and set its endpoints independently. In this example, a short oval marks the left end and a long triangular arrowhead points to the right. The maroon stroke is 10 points wide, with a thick stripe between two thin stripes and a repeating dash-dot pattern.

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

## **矢尻の幅の比較**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) sets the thickness of the line in points. At each end, the arrowhead style determines the shape, the length sets its size along the line, and the width sets its size across the line. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) and [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) each take a predefined relative size from [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, or `Wide`. Select a visible arrowhead style at each end you want to format. With `None`, the width setting has no visible effect at that end.

This example draws four 6-point lines with medium-length triangular arrowheads. Only the arrowhead widths change. The last line combines a narrow starting arrowhead with a wide ending arrowhead.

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

上から下へ、PowerPoint は2つの狭い矢尻、2つの中程度の矢尻、2つの広い矢尻、そして左が狭く右が広い矢尻をそれぞれ表示します。

![等しい太さで開始と終了の矢尻幅が異なる4本の水平線](arrowhead-widths.png)

## **FAQ**

**線を図形に結合したまま移動させるにはどうすればよいですか？**

Use a [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) and [図形に端点を結合する](/slides/ja/androidjava/connector/). A plain line stays in place when the shapes move.

**PowerPoint がテーマ設定を継承したときに表示する線の書式情報を取得するには？**

Read the [実効プロパティ](/slides/ja/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) gives you the resolved stroke settings, and [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) gives you the resolved fill settings.

**ユーザーが線を移動またはサイズ変更できないようにするには？**

Yes. Use [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) to [移動、サイズ変更、またはその両方をロックする](/slides/ja/androidjava/applying-protection-to-presentation/).