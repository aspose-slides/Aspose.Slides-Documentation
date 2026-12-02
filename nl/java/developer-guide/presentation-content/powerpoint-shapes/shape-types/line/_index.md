---
title: Voeg lijnvormen toe aan presentaties in Java
linktitle: Lijn
type: docs
weight: 50
url: /nl/java/line/
aliases:
  - /nl/java/Line/
keywords:
- lijn
- lijn maken
- lijn toevoegen
- eenvoudige lijn
- lijn configureren
- lijn aanpassen
- stippellijnstijl
- pijlpunt
- PowerPoint
- presentatie
- Java
- Aspose.Slides
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's in Java met Aspose.Slides for Java. Pas de lijndikte, stippelpaden, kleuren en pijlpunten aan."
---
## **Overzicht**

Aspose.Slides for Java stelt u in staat om lijnen op PowerPoint‑dia’s te tekenen en ze in Java op te maken. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijnstijl en pijlpuntjes het uiterlijk veranderen.

## **Maak een eenvoudige lijn**

Gebruik [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) met [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) om een lijn op de eerste dia te tekenen. De lijn begint 50 punten vanaf de linkerrand en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul laten de lijn horizontaal naar rechts uitstrekken.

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

## **Maak een pijlvormige lijn**

Gebruik [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) om de lijn te stijlen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linker uiteinde en een lange driehoekige pijlpunt wijst naar rechts. De kastanjebruine lijnstijl is 10 punten breed, met een dikke streep tussen twee dunne strepen en een herhalend streep-punt-streep-patroon.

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

## **Vergelijk pijlpuntbreedtes**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de pijlpuntstijl de vorm, de lengte bepaalt de grootte langs de lijn, en de breedte bepaalt de grootte over de lijn. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) en [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) nemen elk een voorgedefinieerde relatieve grootte van [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbaar pijlpuntstijl aan elk uiteinde dat u wilt opmaken. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met medium‑lange driehoekige pijlpunten. Alleen de pijlpuntbreedtes veranderen. De laatste lijn combineert een smal startpijlpunt met een breed eindpijlpunt.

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

Van boven naar beneden toont PowerPoint twee smalle pijlpunten, twee medium pijlpunten, twee brede pijlpunten, en een smal linker pijlpunt gekoppeld aan een breed rechter pijlpunt.

![Vier horizontale lijnen van gelijke dikte met verschillende start‑ en eindpijlpuntbreedtes](arrowhead-widths.png)

## **Veelgestelde vragen**

**Hoe kan ik ervoor zorgen dat een lijn aan vormen blijft bevestigd wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/java/connector/). Een eenvoudige lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint weergeeft wanneer een lijn de themainstellingen erft?**

Lees de [effectieve eigenschappen](/slides/nl/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) geeft u de uiteindelijke lijneigenschappen, en [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) geeft u de uiteindelijke opvullingseigenschappen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of van grootte veranderen?**

Ja. Gebruik [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) om [vergrendel verplaatsing, grootte wijzigen of beide](/slides/nl/java/applying-protection-to-presentation/).