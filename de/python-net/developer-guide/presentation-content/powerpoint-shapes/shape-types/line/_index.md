---
title: Linienformen zu Präsentationen in Python hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/python-net/line/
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
description: "Fügen Sie horizontale Linien und Pfeile zu PowerPoint-Folien in Python mit Aspose.Slides für Python via .NET hinzu. Passen Sie Linienbreite, Strichmuster, Farben und Pfeilspitzen an."
---
## **Übersicht**

Aspose.Slides for Python via .NET ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in Python. Die nachstehenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie ihre Position und Länge festgelegt werden und wie ihre Kontur und Pfeilspitzen ihr Aussehen verändern.

## **Eine einfache Linie erstellen**

Verwenden Sie [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) mit [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von null lassen sie horizontal nach rechts ausdehnen.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Eine pfeilförmige Linie erstellen**

Verwenden Sie [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel markiert ein kurzer Oval das linke Ende und ein langer dreieckiger Pfeilkopf zeigt nach rechts. Die kastanienfarbene Kontur ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholenden Strich‑Punkt‑Muster.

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

## **Pfeilspitzenbreiten vergleichen**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Pfeilspitzentyp die Form, die Länge legt ihre Größe entlang der Linie fest und die Breite legt ihre Größe über die Linie hinweg fest. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) und [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) übernehmen jeweils eine vordefinierte relative Größe von [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` oder `WIDE`. Wählen Sie für jedes Ende einen sichtbaren Pfeilspitzentyp, den Sie formatieren möchten. Bei `NONE` hat die Breiten‑Einstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier 6‑Punkte‑Linien mit mittel‑langen dreieckigen Pfeilspitzen. Nur die Breiten der Pfeilspitzen ändern sich. Die letzte Linie kombiniert eine schmale Anfangspfeilspitze mit einer breiten Endpfeilspitze.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze zusammen mit einer breiten rechten Pfeilspitze.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs‑ und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich dafür sorgen, dass eine Linie an Formen befestigt bleibt, wenn diese verschoben werden?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) und [verbinden Sie seine Endpunkte mit den Formen](/slides/de/python-net/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn die Formen verschoben werden.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie den Theme‑Einstellungen erbt?**

Lesen Sie die [effektive Eigenschaften](/slides/de/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) liefert Ihnen die aufgelösten Kontureinstellungen und [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) liefert Ihnen die aufgelösten Füllungseinstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/), um [Bewegung, Größenänderung oder beides zu sperren](/slides/de/python-net/applying-protection-to-presentation/).