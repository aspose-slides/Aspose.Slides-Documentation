---
title: Lijnvormen toevoegen aan presentaties op Android
linktitle: Lijn
type: docs
weight: 50
url: /nl/androidjava/line/
aliases:
  - /nl/androidjava/Line/
keywords:
- lijn
- lijn maken
- lijn toevoegen
- eenvoudige lijn
- lijn configureren
- lijn aanpassen
- streepstijl
- pijlkop
- PowerPoint
- presentatie
- Android
- Java
- Aspose.Slides
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's op Android met Aspose.Slides for Android via Java. Pas de lijndikte, streeppatronen, kleuren en pijlkoppen aan."
---
## **Overzicht**

Aspose.Slides for Android via Java stelt u in staat lijnen te tekenen op PowerPoint‑dia’s en ze te formatteren in Java. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijn en pijlpuntjes het uiterlijk wijzigen.

## **Een eenvoudige lijn maken**

Gebruik [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) met [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) om een lijn te tekenen op de eerste dia. De lijn begint 50 punten vanaf de linkerrand en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul zorgen ervoor dat hij horizontaal naar rechts loopt.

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

## **Een lijn met pijlvorm maken**

Gebruik [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) om de stijl van de lijn aan te passen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linkeruiteinde en wijst een lange driehoekige pijlkop naar rechts. De kastanjebruine lijn is 10 punten breed, met een dikke streep tussen twee dunne strepen en een herhalend streep‑punt‑patroon.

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

## **Vergelijk pijlkopbreedtes**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de stijl van de pijlkop de vorm, de lengte bepaalt de grootte langs de lijn, en de breedte bepaalt de grootte over de lijn. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) en [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) nemen elk een vooraf gedefinieerde relatieve grootte uit [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbare pijlkopstijl voor elk uiteinde dat u wilt opmaken. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met middelgrote driehoekige pijlhoofdjes. Alleen de breedtes van de pijlhoofdjes wijzigen. De laatste lijn combineert een smalle startpijl met een brede eindpijl.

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

Van boven naar beneden toont PowerPoint twee smalle pijlhoofdjes, twee middelgrote, twee brede en een smalle linker pijlhoofd die is gekoppeld aan een brede rechter pijlhoofd.

![Vier horizontale lijnen met gelijke dikte maar verschillende breedtes van start- en eindpijlhoofdjes](arrowhead-widths.png)

## **FAQ**

**Hoe kan ik een lijn laten bevestigen aan vormen wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) en [koppel de eindpunten ervan aan de vormen](/slides/nl/androidjava/connector/). Een eenvoudige lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint toont wanneer een lijn thema‑instellingen overerft?**

Lees de [effective properties](/slides/nl/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) geeft u de uiteindelijke lijninstellingen, en [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) geeft u de uiteindelijke vullingsinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of van grootte veranderen?**

Ja. Gebruik [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) om [beweging, grootteverandering of beide](/slides/nl/androidjava/applying-protection-to-presentation/) te vergrendelen.