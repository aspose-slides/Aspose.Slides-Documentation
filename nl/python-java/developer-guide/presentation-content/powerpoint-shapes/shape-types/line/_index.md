---
title: Lijnvormen toevoegen aan presentaties in Python via Java
linktitle: Lijn
type: docs
weight: 50
url: /nl/python-java/line/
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
- Python
- Aspose.Slides
description: "Horizontale lijnen en pijlen toevoegen aan PowerPoint-dia's in Python met Aspose.Slides for Python via Java. Pas de lijndikte, streeppatronen, kleuren en pijlpuntjes aan."
---
## **Overzicht**

Aspose.Slides for Python via Java stelt je in staat lijnen te tekenen op PowerPoint‑dia’s en ze te formatteren in Python. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijnstijl en pijlpuntjes het uiterlijk beïnvloeden.

## **Maak een gewone lijn**

Gebruik [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) met [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) om een lijn op de eerste dia te tekenen. De lijn begint 50 punten vanaf de linkerrand en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul zorgen ervoor dat hij horizontaal naar rechts wordt uitgestrekt.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Maak een pijlvormige lijn**

Gebruik [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) om de lijn te stylen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linkerdeel en wijst een lange driehoekige pijlpunt naar rechts. De kastanjebruine lijn is 10 punten breed, met een dikke strook tussen twee dunne stroken en een herhalend streep‑punt‑streep‑patroon.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Vergelijk de breedtes van de pijlpunt**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de pijlpuntstijl de vorm, de lengte bepaalt de grootte langs de lijn, en de breedte bepaalt de grootte over de lijn. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) en [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) nemen elk een vooraf gedefinieerde relatieve grootte uit [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbare pijlpuntstijl voor elk uiteinde dat je wilt formatteren. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met medium‑lange driehoekige pijlpuntjes. Alleen de breedtes van de pijlpuntjes wijzigen. De laatste lijn combineert een smalle startpijlpunt met een brede eindpijlpunt.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Van boven naar beneden toont PowerPoint twee smalle pijlpuntjes, twee medium pijlpuntjes, twee brede pijlpuntjes, en een smalle linker‑pijlpunt gekoppeld aan een brede rechter‑pijlpunt.

![Vier horizontale lijnen met gelijke dikte en verschillende start‑ en eindpijlpuntbreedtes](arrowhead-widths.png)

## **Veelgestelde vragen**

**Hoe kan ik een lijn laten blijven bevestigd aan vormen wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/python-java/connector/). Een gewone lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint weergeeft wanneer een lijn thema‑instellingen erft?**

Lees de [effectieve eigenschappen](/slides/nl/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) retourneert de uiteindelijke lijnstijlinstellingen, inclusief de effectieve vulinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of de grootte wijzigen?**

Ja. Gebruik [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) om [beweging, grootte‑aanpassing, of beide](/slides/nl/python-java/applying-protection-to-presentation/) te vergrendelen.