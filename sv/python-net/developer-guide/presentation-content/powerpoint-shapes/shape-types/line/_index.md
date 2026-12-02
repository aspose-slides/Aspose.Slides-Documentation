---
title: Lägg till linjeformer i presentationer i Python
linktitle: Linje
type: docs
weight: 50
url: /sv/python-net/line/
keywords:
- linje
- skapa linje
- lägg till linje
- enkel linje
- konfigurera linje
- anpassa linje
- streckstil
- pilspets
- PowerPoint
- presentation
- Python
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar i PowerPoint-bilder i Python med Aspose.Slides för Python via .NET. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides for Python via .NET låter dig rita linjer på PowerPoint‑bilder och formatera dem i Python. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd ställs in samt hur dess linjefärg och pilspetsar förändrar dess utseende.

## **Skapa en enkel linje**

Använd [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) med [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) för att rita en linje på den första bilden. Linjen börjar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Skapa en pilformad linje**

Använd [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) för att formatera linjen och ställa in dess ändpunkter oberoende av varandra. I detta exempel markerar en kort oval vänster ände och en lång triangulär pilspets pekar åt höger. Den kastanjfärgade linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett upprepande streck‑punkt‑mönster.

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

## **Jämför pilspetsbredd**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) anger linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsstilen formen, längden bestämmer dess storlek längs linjen, och bredden bestämmer dess storlek tvärs över linjen. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) och [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) använder var och en en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` eller `WIDE`. Välj en synlig pilspetsstil för varje ände du vill formatera. Med `NONE` har breddinställningen ingen synlig effekt på den änden.

Detta exempel ritar fyra 6‑punkts linjer med triangulära pilspetsar av medellängd. Endast pilspetsbredden ändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Från topp till botten visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar och en smal vänsterpilspets ihopparad med en bred högerpilspets.

![Fyra horisontella linjer med lika tjocklek men olika start- och slutpilspetsbredd](arrowhead-widths.png)

## **FAQ**

**Hur kan jag få en linje att förbli fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) och [attach its endpoints to the shapes](/slides/sv/python-net/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa linjens formatering som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effective properties](/slides/sv/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) ger dig de lösta linjefärginställningarna, och [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) ger dig de lösta fyllnadsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) för att [lock movement, resizing, or both](/slides/sv/python-net/applying-protection-to-presentation/).