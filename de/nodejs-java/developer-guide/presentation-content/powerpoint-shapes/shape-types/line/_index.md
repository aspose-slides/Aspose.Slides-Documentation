---
title: Linienformen zu Präsentationen in JavaScript hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/nodejs-java/line/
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Fügen Sie horizontalen Linien und Pfeilen zu PowerPoint-Folien in JavaScript mit Aspose.Slides für Node.js über Java hinzu. Passen Sie Linienbreite, Strichmuster, Farben und Pfeilspitzen an."
---
## **Übersicht**

Aspose.Slides für Node.js über Java ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in JavaScript. Die nachfolgenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie ihre Position und Länge festgelegt werden und wie ihr Strich und die Pfeilspitzen ihr Aussehen verändern.

## **Erstelle eine einfache Linie**

Verwende [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) mit [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von null lassen sie horizontal nach rechts erstrecken.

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

## **Erstelle eine pfeilförmige Linie**

Verwende [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel markiert ein kurzer Oval das linke Ende und eine lange dreieckige Pfeilspitze weist nach rechts. Der kastanienfarbene Strich ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholenden Strich‑Punkt‑Muster.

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

## **Vergleiche die Breite von Pfeilspitzen**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Pfeilspitzenstil die Form, die Länge legt die Größe entlang der Linie fest und die Breite legt die Größe senkrecht zur Linie fest. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) und [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) verwenden jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie für jedes Ende einen sichtbaren Pfeilspitzenstil aus, den Sie formatieren möchten. Mit `None` hat die Breiteneinstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier 6‑Punkte‑Linien mit mittelgroßen dreieckigen Pfeilspitzen. Nur die Breite der Pfeilspitzen ändert sich. Die letzte Linie kombiniert eine schmale Anfangspfeilspitze mit einer breiten Endpfeilspitze.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze zusammen mit einer breiten rechten Pfeilspitze.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs‑ und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich verhindern, dass eine Linie sich von Formen löst, wenn diese verschoben werden?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) und [verbinden Sie seine Endpunkte mit den Formen](/slides/de/nodejs-java/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn sich die Formen bewegen.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie Theme‑Einstellungen erbt?**

Lesen Sie die [effektiven Eigenschaften](/slides/de/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) liefert die aufgelösten Stricheinstellungen und `LineFillFormatEffectiveData` liefert die aufgelösten Füllungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock), um [Bewegung, Größenänderung oder beides sperren](/slides/de/nodejs-java/applying-protection-to-presentation/).