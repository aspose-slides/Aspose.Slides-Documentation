---
title: Lijnvormen toevoegen aan presentaties in PHP
linktitle: Lijn
type: docs
weight: 50
url: /nl/php-java/line/
aliases:
  - /nl/php-java/Line/
keywords:
- lijn
- lijn maken
- lijn toevoegen
- gewone lijn
- lijn configureren
- lijn aanpassen
- streepstijl
- pijlpunt
- PowerPoint
- presentatie
- PHP
- Aspose.Slides
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's in PHP met Aspose.Slides voor PHP via Java. Pas de lijndikte, streeppatronen, kleuren en pijlpuntjes aan."
---
## **Overzicht**

Aspose.Slides for PHP via Java stelt u in staat lijnen te tekenen op PowerPoint‑dia’s en ze te formatteren in PHP. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijnstijl en pijlpuntjes het uiterlijk wijzigen.

## **Maak een gewone lijn**

Gebruik [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) met [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) om een lijn te tekenen op de eerste dia. De lijn begint 50 punten van de linkerrand en 150 punten van de bovenkant. Een breedte van 300 punten en een hoogte van nul zorgt ervoor dat hij horizontaal naar rechts wordt uitgestrekt.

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

## **Maak een pijlvormige lijn**

Gebruik [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) om de lijn te stijlen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovale vorm het linker uiteinde en wijst een lange driehoekige pijlpunt naar rechts. De kastanjebruine lijn is 10 punten breed, met een dikke streep tussen twee dunne strepen en een herhalend dash‑dot‑patroon.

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

## **Vergelijk pijlpuntbreedtes**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de pijlpuntstijl de vorm, de lengte bepaalt de grootte langs de lijn, en de breedte bepaalt de grootte over de lijn. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) en [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) nemen elk een vooraf gedefinieerde relatieve grootte uit [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbare pijlpuntstijl aan elk uiteinde dat u wilt formatteren. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met middelgrote driehoekige pijlpuntjes. Alleen de pijlpuntbreedtes wijzigen. De laatste lijn combineert een smalle startpijlpunt met een brede eindpijlpunt.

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

Van boven naar beneden toont PowerPoint twee smalle pijlpuntjes, twee middelgrote pijlpuntjes, twee brede pijlpuntjes, en een smal linker pijlpuntje gekoppeld aan een breed rechter pijlpuntje.

![Vier horizontale lijnen van gelijke dikte met verschillende start- en eindpijlpuntbreedtes](arrowhead-widths.png)

## **FAQ**

**Hoe kan ik ervoor zorgen dat een lijn aan vormen bevestigd blijft wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/php-java/connector/). Een gewone lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint weergeeft wanneer een lijn thema‑instellingen erft?**

Lees de [effectieve eigenschappen](/slides/nl/php-java/shape-effective-properties/). Roep [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) aan op de lijnopmaak om de uiteindelijke lijnstijlinstellingen uit te lezen, lees vervolgens het opvulformaat voor de uiteindelijke opvulinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of de grootte wijzigen?**

Ja. Gebruik [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) om [beweging, groottewijziging of beide te vergrendelen](/slides/nl/php-java/applying-protection-to-presentation/).