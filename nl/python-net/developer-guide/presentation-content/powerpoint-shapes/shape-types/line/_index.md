---
title: Voeg lijnvormen toe aan presentaties in Python
linktitle: Lijn
type: docs
weight: 50
url: /nl/python-net/line/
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
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's in Python met Aspose.Slides for Python via .NET. Pas lijndikte, streep-patronen, kleuren en pijlpuntjes aan."
---
## **Overzicht**

Aspose.Slides for Python via .NET stelt u in staat lijnen te tekenen op PowerPoint‑dia's en ze te formatteren in Python. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijnstijl en pijlpuntjes hun uiterlijk wijzigen.

## **Maak een eenvoudige lijn**

Gebruik [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) met [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) om een lijn op de eerste dia te tekenen. De lijn begint 50 punten vanaf de linkerkant en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul laten de lijn horizontaal naar rechts uitbreiden.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Maak een pijlvormige lijn**

Gebruik [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) om de lijn te stijlen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linkereinde en een lange driehoekige pijl wijst naar rechts. De kastanjebruine lijnstijl is 10 punten breed, met een dikke strook tussen twee dunne stroken en een herhalend streep‑stippunt‑patroon.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Vergelijk pijlpuntbreedtes**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de pijlpuntstijl de vorm, de lengte stelt de grootte langs de lijn in, en de breedte bepaalt de grootte over de lijn. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) en [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) nemen elk een vooraf gedefinieerde relatieve grootte uit [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` of `WIDE`. Selecteer een zichtbare pijlpuntstijl aan elk uiteinde dat u wilt formatteren. Met `NONE` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met middelgrote driehoekige pijlpuntjes. Alleen de pijlpuntbreedtes veranderen. De laatste lijn combineert een smalle beginnende pijlpunt met een brede eindpijlpunt.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Van boven naar beneden toont PowerPoint twee smalle pijlpuntjes, twee middelgrote pijlpuntjes, twee brede pijlpuntjes en een smalle linkerpijlpunt die is gekoppeld aan een brede rechterpijlpunt.

![Vier horizontale lijnen met gelijke dikte en verschillende start‑ en eindpijlpuntbreedtes](arrowhead-widths.png)

## **FAQ**

**Hoe kan ik ervoor zorgen dat een lijn verbonden blijft met vormen wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/python-net/connector/). Een eenvoudige lijn blijft op zijn plaats wanneer de vormen zich verplaatsen.

**Hoe kan ik de lijnopmaak uitlezen die PowerPoint weergeeft wanneer een lijn thema‑instellingen erft?**

Lees de [effective properties](/slides/nl/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) geeft u de uiteindelijke lijneigenschappen, en [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) geeft u de uiteindelijke vulinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of de grootte wijzigen?**

Ja. Gebruik [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) om [verplaatsing, grootte‑verandering of beide](/slides/nl/python-net/applying-protection-to-presentation/) te vergrendelen.