---
title: Linieformen zu Präsentationen in Python via Java hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/python-java/line/
keywords:
- Linie
- Linie erstellen
- Linie hinzufügen
- einfache Linie
- Linie konfigurieren
- Linie anpassen
- Strichstil
- Pfeilspitze
- PowerPoint
- Präsentation
- Python
- Aspose.Slides
description: "Fügen Sie horizontale Linien und Pfeile zu PowerPoint-Folien in Python mit Aspose.Slides for Python via Java hinzu. Passen Sie Linienbreite, Strichmuster, Farben und Pfeilspitzen an."
---
## **Übersicht**

Aspose.Slides for Python via Java ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in Python. Die nachstehenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie ihre Position und Länge festgelegt werden und wie ihre Kontur und Pfeilspitzen ihr Aussehen verändern.

## **Einfache Linie erstellen**

Verwenden Sie [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) mit [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von null lassen sie horizontal nach rechts ausdehnen.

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

## **Pfeilförmige Linie erstellen**

Verwenden Sie [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel markiert ein kurzer Oval das linke Ende und ein langer dreieckiger Pfeilspitze zeigt nach rechts. Die kastanienfarbene Kontur ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholenden Strich‑Punkt‑Muster.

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

## **Pfeilspitzenbreiten vergleichen**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Pfeilspitzenstil die Form, die Länge legt ihre Größe entlang der Linie fest und die Breite ihre Größe quer zur Linie. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) und [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) nehmen jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie für jedes Ende, das Sie formatieren möchten, einen sichtbaren Pfeilspitzenstil aus. Bei `None` hat die Breiteneinstellung an diesem Ende keine sichtbare Wirkung.

Dieses Beispiel zeichnet vier 6‑Punkt‑Linien mit mittel­langen dreieckigen Pfeilspitzen. Nur die Breiten der Pfeilspitzen ändern sich. Die letzte Linie kombiniert eine schmale Anfangspfeilspitze mit einer breiten Endpfeilspitze.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze, die mit einer breiten rechten Pfeilspitze kombiniert ist.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs- und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich eine Linie an Formen befestigen, wenn sie sich bewegen?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) und [befestigen Sie seine Endpunkte an den Formen](/slides/de/python-java/connector/). Eine einfache Linie bleibt an ihrer Position, wenn sich die Formen bewegen.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie Theme‑Einstellungen erbt?**

Lesen Sie die [effektive Eigenschaften](/slides/de/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) gibt die aufgelösten Kontureinstellungen zurück, einschließlich der effektiven Füllungseinstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock), um [Bewegung, Größenänderung oder beides zu sperren](/slides/de/python-java/applying-protection-to-presentation/).