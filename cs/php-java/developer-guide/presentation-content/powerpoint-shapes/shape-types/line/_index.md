---
title: Přidání tvarů čar do prezentací v PHP
linktitle: Čára
type: docs
weight: 50
url: /cs/php-java/line/
aliases:
  - /cs/php-java/Line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- prostá čára
- nakonfigurovat čáru
- přizpůsobit čáru
- styl čáry
- šipka
- PowerPoint
- prezentace
- PHP
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky na snímky PowerPointu v PHP pomocí Aspose.Slides pro PHP přes Java. Přizpůsobte šířku čáry, vzory čárek, barvy a šipky."
---
## **Přehled**

Aspose.Slides pro PHP přes Java vám umožňuje kreslit čáry na snímcích PowerPointu a formátovat je v PHP. Níže uvedené příklady používají stejnou vodorovnou čáru k ukázce, jak se nastavuje její poloha a délka a jak její tah a šipky mění její vzhled.

## **Vytvořit prostou čáru**

Použijte [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) s [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) k vykreslení čáry na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního. Šířka 300 bodů a výška nula způsobí, že se rozšíří vodorovně doprava.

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

## **Vytvořit čáru se šipkou**

Použijte [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) k nastylování čáry a k nezávislému nastavení jejích koncových bodů. V tomto příkladu krátký ovál označuje levý konec a dlouhá trojúhelníková šipka ukazuje doprava. Bordó tah je široký 10 bodů, s tlustým pruhem mezi dvěma tenkými pruhy a opakujícím se vzorem čárka‑tečka.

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

## **Porovnat šířky šipek**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) nastaví tloušťku čáry v bodech. Na každém konci určuje styl šipky tvar, délka nastavuje její velikost podél čáry a šířka nastavuje její velikost napříč čárou. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) a [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) přijímají předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` nebo `Wide`. Vyberte viditelný styl šipky na každém konci, který chcete formátovat. S hodnotou `None` nemá nastavení šířky na tomto konci žádný viditelný efekt.

Tento příklad vykresluje čtyři šestibodové čáry s trojúhelníkovými šipkami střední délky. Mění se pouze šířky šipek. Poslední čára kombinuje úzkou počáteční šipku s širokou koncovou šipkou.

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

Zshora dolů PowerPoint zobrazí dvě úzké šipky, dvě střední šipky, dvě široké šipky a úzkou levou šipku spárovanou s širokou pravou šipkou.

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových šipek](arrowhead-widths.png)

## **Často kladené otázky**

**Jak mohu zajistit, aby čára zůstala připojena k objektům, když se pohybují?**

Použijte [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) a [připojte jeho koncové body k objektům](/slides/cs/php-java/connector/). Prostá čára zůstane na místě, když se objekty pohybují.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazí, když čára dědí nastavení motivu?**

Čtěte [effective properties](/slides/cs/php-java/shape-effective-properties/). Zavolejte [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) na formát čáry pro načtení vyřešených nastavení tahu a poté si přečtěte jeho formát výplně pro vyřešená nastavení výplně.

**Mohu zabránit uživatelům v přesunu nebo změně velikosti čáry?**

Ano. Použijte [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) k [uzamčení přesunu, změny velikosti nebo obojího](/slides/cs/php-java/applying-protection-to-presentation/).