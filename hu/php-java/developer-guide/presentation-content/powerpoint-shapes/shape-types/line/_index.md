---
title: Vonalalakok hozzáadása a prezentációkhoz PHP-ben
linktitle: Vonal
type: docs
weight: 50
url: /hu/php-java/line/
aliases:
  - /hu/php-java/Line/
keywords:
- vonal
- vonal létrehozása
- vonal hozzáadása
- egyszerű vonal
- vonal konfigurálása
- vonal testreszabása
- szaggatott stílus
- nyílfej
- PowerPoint
- prezentáció
- PHP
- Aspose.Slides
description: "Vízszintes vonalakat és nyilakat adhat hozzá a PowerPoint diához PHP-ben az Aspose.Slides for PHP via Java segítségével. Testreszabhatja a vonal vastagságát, a szaggatott mintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for PHP via Java lehetővé teszi, hogy vonalakat rajzoljunk a PowerPoint diasorokra, és formázzuk őket PHP-ben. Az alábbi példák ugyanazt a vízszintes vonalat használják, hogy megmutassák, hogyan állítható be a pozíciója és hossza, valamint hogyan változtatja meg a vonal megjelenését a vonalstílus és a nyílfejek.

## **Egyszerű vonal létrehozása**

Használja az [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) a [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) segítségével a vonal megrajzolásához az első dián. A vonal 50 ponttal a bal élről és 150 ponttal a tetejétől indul. 300 pont szélesség és nulla magasság miatt vízszintesen jobbra nyúlik.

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

## **Nyíl alakú vonal létrehozása**

Használja a [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) metódust a vonal formázásához és a végpontok független beállításához. Ebben a példában egy rövid ovális jelöli a bal végét, és egy hosszú háromszög alakú nyílfej mutat jobbra. A gesztenyebarna vonal 10 pont széles, vastag csíkkal két vékony csík között, és ismétlődő szaggatott-pontozott mintával.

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

## **Nyílfej szélességek összehasonlítása**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) beállítja a vonal vastagságát pontban. Minden végén a nyílfej stílusa határozza meg a formát, a length beállítja a vonalon való méretét, a width pedig a vonalon keresztül mért méretét. A [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) és a [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) mindegyik egy előre meghatározott relatív méretet vesz a [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` vagy `Wide`. Válasszon látható nyílfej stílust minden végén, amelyet formázni szeretne. A `None` esetén a szélesség beállítás nem lesz látható hatással arra a végre.

Ez a példa négy 6 pontos vonalat rajzol közepes hosszú háromszög alakú nyílfejekkel. Csak a nyílfej szélessége változik. Az utolsó vonal egy keskeny kiinduló nyílfejet egy széles befejező nyílfejjel kombinál.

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

Felülről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy keskeny bal nyílfejet, amely egy széles jobb nyílfejhez párosul, jelenít meg.

![Négy egyenlő vastagságú vízszintes vonal különböző kezdő és befejező nyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan tudom, hogy egy vonal a formákhoz legyen rögzítve, amikor azok mozognak?**

Használjon egy [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) és [csatolja végpontjait a formákhoz](/slides/hu/php-java/connector/). Egy egyszerű vonal a formák mozgásakor helyben marad.

**Hogyan olvashatom el a vonal formázását, amelyet a PowerPoint jelenít meg, amikor egy vonal örökli a témabeállításokat?**

Olvassa el a [hatékony tulajdonságok](/slides/hu/php-java/shape-effective-properties/). Hívja meg a [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) metódust a vonal formátumon, hogy elolvassa a feloldott vonalstílus beállításokat, majd olvassa el a kitöltés formátumát a feloldott kitöltési beállításokhoz.

**Megakadályozhatom-e, hogy a felhasználók áthelyezzék vagy átméretezzék a vonalat?**

Igen. Használja a [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) metódust, hogy [zárolja a mozgatást, az átméretezést vagy mindkettőt](/slides/hu/php-java/applying-protection-to-presentation/).