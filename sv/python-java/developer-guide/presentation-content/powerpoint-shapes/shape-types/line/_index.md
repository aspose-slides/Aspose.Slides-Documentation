---
title: Lägg till linjeformer i presentationer i Python via Java
linktitle: Linje
type: docs
weight: 50
url: /sv/python-java/line/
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
- Python
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar till PowerPoint‑bilder i Python med Aspose.Slides för Python via Java. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides för Python via Java låter dig rita linjer på PowerPoint‑bilder och formatera dem i Python. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd sätts och hur dess linjefärg och pilspetsar ändrar dess utseende.

## **Skapa en enkel linje**

Använd [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) med [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) för att rita en linje på den första bilden. Linjen börjar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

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

## **Skapa en pilformad linje**

Använd [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) för att formatera linjen och sätta dess ändpunkter oberoende av varandra. I det här exemplet markerar en kort oval den vänstra änden och en lång trekantig pilspets pekar åt höger. Den vinbruna linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett upprepande streck‑punkt‑mönster.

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

## **Jämför pilarspetsbredd**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) sätter linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsens stil formen, längden bestämmer dess storlek längs linjen, och bredden bestämmer dess storlek tvärs över linjen. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) och [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) tar var och en en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil för varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt på den änden.

Det här exemplet ritar fyra 6‑punktslinjer med medellånga trekantiga pilspetsar. Endast pilspetsbredden förändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Från topp till botten visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar samt en smal vänsterpilspets ihopparad med en bred högerpilspets.

![Fyra horisontella linjer med lika tjocklek men olika start- och slutpilspetsbredd](arrowhead-widths.png)

## **Vanliga frågor**

**Hur kan jag få en linje att förbli fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) och [fäst dess ändpunkter till formerna](/slides/sv/python-java/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa av linjens formatering som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effektiva egenskaperna](/slides/sv/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) returnerar de lösta linjefärgsinställningarna, inklusive de effektiva fyllnadsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) för att [låsa förflyttning, storleksändring eller båda](/slides/sv/python-java/applying-protection-to-presentation/).