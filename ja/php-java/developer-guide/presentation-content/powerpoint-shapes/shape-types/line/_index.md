---
title: PHPでプレゼンテーションに線形シェイプを追加
linktitle: 線
type: docs
weight: 50
url: /ja/php-java/line/
keywords:
- 線
- 線を作成
- 線を追加
- 単純な線
- 線を構成
- 線をカスタマイズ
- 破線スタイル
- 矢じり
- PowerPoint
- プレゼンテーション
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java を使用して、PHP で PowerPoint スライドに水平線と矢印を追加します。線の幅、破線パターン、色、矢じりをカスタマイズできます。"
---
## **概要**

Aspose.Slides for PHP via Java を使用すると、PowerPoint のスライド上にラインを描画し、PHP で書式設定できます。以下の例では、同じ水平線を使用して、位置と長さの設定方法、およびストロークと矢じりが外観をどのように変えるかを示します。

## **単純な線の作成**

最初のスライドに線を描画するには、[addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) を [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) と共に使用します。線は左端から 50 ポイント、上端から 150 ポイントの位置から開始します。幅 300 ポイント、高さ 0 に設定すると、右方向に水平に伸びます。

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **矢印形状の線の作成**

線の書式設定と端点の個別設定には [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) を使用します。この例では、左端に短い楕円が、右端に長い三角形の矢じりが配置されています。マルーンの線は太さ 10 ポイントで、2 本の細いストライプの間に太いストライプがあり、破線‑点線のパターンが繰り返されます。

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **矢じりの幅の比較**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) は線の太さをポイントで設定します。各端では、矢じりのスタイルが形状を決定し、長さが線に沿ったサイズを、幅が線に対する横方向のサイズを設定します。[setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) と [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) はそれぞれ、[LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/) から事前定義された相対サイズ `Narrow`、`Medium`、`Wide` のいずれかを取ります。フォーマットしたい各端に表示可能な矢じりスタイルを選択してください。`None` を使用すると、その端では幅の設定は表示されません。

この例では、長さが中程度の三角形矢じりを持つ 6 ポイントの線を 4 本描画します。矢じりの幅だけが変わります。最後の線は、開始端が狭い矢じりで、終了端が太い矢じりになっています。

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

上から下へと、PowerPoint は2本の狭い矢じり、2本の中程度の矢じり、2本の太い矢じり、そして左側が狭く右側が太い矢じりをそれぞれ表示します。

![開始と終了の矢じりの幅が異なる、同じ太さの水平線が4本](arrowhead-widths.png)

## **FAQ**

**線を形状に接続した状態で移動させるにはどうすればよいですか？**

[Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) と [形状に端点を接続する](/slides/ja/php-java/connector/) を使用します。形状が移動しても、単純な線はその位置に留まります。

**線がテーマ設定を継承した場合にPowerPointが表示するライン書式を取得するにはどうすればよいですか？**

まず [有効なプロパティ](/slides/ja/php-java/shape-effective-properties/) を参照してください。ライン書式で [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) を呼び出すと、解決された線の設定を取得でき、その後塗りつぶし書式を読み取って解決された塗りつぶし設定を取得します。

**ユーザーが線を移動またはサイズ変更できないようにするには？**

はい。[getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) を使用して、[移動、サイズ変更、またはその両方をロック](/slides/ja/php-java/applying-protection-to-presentation/) します。