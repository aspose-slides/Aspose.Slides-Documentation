---
title: Lijnvormen toevoegen aan presentaties in JavaScript
linktitle: Lijn
type: docs
weight: 50
url: /nl/nodejs-java/line/
keywords:
- lijn
- lijn maken
- lijn toevoegen
- eenvoudige lijn
- lijn configureren
- lijn aanpassen
- streepstijl
- pijlpunt
- PowerPoint
- presentatie
- Node.js
- JavaScript
- Aspose.Slides
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's in JavaScript met Aspose.Slides voor Node.js via Java. Pas de lijndikte, streeppatronen, kleuren en pijlpuntjes aan."
---
## **Overzicht**

Aspose.Slides for Node.js via Java stelt je in staat om lijnen op PowerPoint-dia's te tekenen en ze te formatteren in JavaScript. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de contour en pijlpuntjes het uiterlijk wijzigen.

## **Maak een eenvoudige lijn**

Gebruik [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) met [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) om een lijn op de eerste dia te tekenen. De lijn begint 50 punten vanaf de linkerrand en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul zorgt ervoor dat deze horizontaal naar rechts reikt.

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

## **Maak een pijlvormige lijn**

Gebruik [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) om de lijn te stijlen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linkerdeel en wijst een lange driehoekige pijlpunt naar rechts. De kastanjebruine contour is 10 punten breed, met een dikke streep tussen twee dunne strepen en een herhalend streep-punt-streep-punt patroon.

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

## **Vergelijk de breedtes van pijlpuntjes**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de stijl van de pijlpunt de vorm, de lengte stelt de grootte langs de lijn in en de breedte stelt de grootte over de lijn in. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) en [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) nemen elk een vooraf gedefinieerde relatieve grootte van [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbare pijlpuntstijl aan elk uiteinde dat je wilt formatteren. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met middelgrote driehoekige pijlpuntjes. Alleen de breedtes van de pijlpuntjes veranderen. De laatste lijn combineert een smalle startpijlpunt met een brede eindpijlpunt.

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

Van boven naar beneden toont PowerPoint twee smalle pijlpuntjes, twee middelgrote pijlpuntjes, twee brede pijlpuntjes, en een smalle linker‑pijlpunt naast een brede rechter‑pijlpunt.

![Vier horizontale lijnen van gelijke dikte met verschillende begin- en eindpijlpuntbreedtes](arrowhead-widths.png)

## **FAQ**

**Hoe kan ik een lijn laten blijven bevestigd aan vormen wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/nodejs-java/connector/). Een eenvoudige lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint weergeeft wanneer een lijn themainstellingen erft?**

Lees de [effective properties](/slides/nl/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) geeft je de opgeloste contourinstellingen, en `LineFillFormatEffectiveData` geeft je de opgeloste vulinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of van grootte veranderen?**

Ja. Gebruik [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) om [verplaatsing, grootteverandering of beide te vergrendelen](/slides/nl/nodejs-java/applying-protection-to-presentation/).