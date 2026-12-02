---
title: Lägg till linjeformer i presentationer i PHP
linktitle: Linje
type: docs
weight: 50
url: /sv/php-java/line/
aliases:
  - /sv/php-java/Line/
keywords:
- linje
- skapa linje
- lägg till linje
- vanlig linje
- konfigurera linje
- anpassa linje
- streckstil
- pilspets
- PowerPoint
- presentation
- PHP
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar på PowerPoint-bilder i PHP med Aspose.Slides för PHP via Java. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides för PHP via Java låter dig rita linjer på PowerPoint‑bilder och formatera dem i PHP. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd sätts och hur dess linjefärg och pilspetsar ändrar dess utseende.

## **Skapa en enkel linje**

Använd [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) med [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) för att rita en linje på den första bilden. Linjen startar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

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

## **Skapa en pilformad linje**

Använd [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) för att stilssätta linjen och sätta dess ändpunkter oberoende. I detta exempel markerar en kort oval den vänstra änden och en lång triangulär pilspets pekar åt höger. Den maroon‑färgade linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett upprepande streck‑punkt‑mönster.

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

## **Jämför pilspetsbredd**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) sätter linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsens stil formen, längden sätter dess storlek längs linjen, och bredden sätter dess storlek tvärs över linjen. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) och [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) tar var för sig en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil för varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt på den änden.

Detta exempel ritar fyra 6‑punktslinjer med triangulära pilspetsar av medellängd. Endast pilspetsbredden ändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Från topp till botten visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar och en smal vänsterpilspets tillsammans med en bred högerpilspets.

![Fyra horisontella linjer med lika tjocklek men olika start- och slutpilspetsbredd](arrowhead-widths.png)

## **Vanliga frågor**

**Hur kan jag få en linje att förbli fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) och [attach its endpoints to the shapes](/slides/sv/php-java/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa linjens formatering som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effective properties](/slides/sv/php-java/shape-effective-properties/). Anropa [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) på linjeformatet för att läsa de lösta linjefärg‑inställningarna, läs sedan dess fyllningsformat för de lösta fyllningsinställningarna.

**Kan jag hindra användare från att flytta eller ändra storlek på en linje?**

Ja. Använd [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) för att [lock movement, resizing, or both](/slides/sv/php-java/applying-protection-to-presentation/).