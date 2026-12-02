---
title: Linienformen zu Präsentationen auf Android hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/androidjava/line/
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
- Android
- Java
- Aspose.Slides
description: "Fügen Sie horizontale Linien und Pfeile zu PowerPoint-Folien auf Android mit Aspose.Slides für Android via Java hinzu. Passen Sie Linienbreite, Strichmuster, Farben und Pfeilspitzen an."
---
## **Übersicht**

Aspose.Slides für Android via Java ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in Java. Die nachstehenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie ihre Position und Länge festgelegt werden und wie Strichstärke und Pfeilspitzen ihr Aussehen verändern.

## **Eine einfache Linie erstellen**

Verwenden Sie [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) mit [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von null lassen sie horizontal nach rechts ausdehnen.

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

## **Eine Linie mit Pfeilspitze erstellen**

Verwenden Sie [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel markiert ein kurzer Oval das linke Ende und ein langer dreieckiger Pfeilspitze zeigt nach rechts. Der kastanienfarbene Strich ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholenden Strich‑Punkt‑Muster.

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

## **Pfeilspitzenbreiten vergleichen**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Pfeilspitzenstil die Form, die Länge legt ihre Größe entlang der Linie fest und die Breite legt ihre Größe quer zur Linie fest. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) und [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) verwenden jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie an jedem Ende einen sichtbaren Pfeilspitzenstil aus, den Sie formatieren möchten. Mit `None` hat die Breiten‑Einstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier 6‑Punkte‑Linien mit mittel­langen dreieckigen Pfeilspitzen. Nur die Breiten der Pfeilspitzen ändern sich. Die letzte Linie kombiniert eine schmale Anfangspfeilspitze mit einer breiten Endpfeilspitze.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze zusammen mit einer breiten rechten Pfeilspitze.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs- und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich eine Linie an Formen befestigt halten, wenn sie sich bewegen?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) und [verbinden Sie seine Endpunkte mit den Formen](/slides/de/androidjava/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn sich die Formen bewegen.

**Wie kann ich die von PowerPoint angezeigte Linienformatierung auslesen, wenn eine Linie Theme‑Einstellungen erbt?**

Lesen Sie die [effektiven Eigenschaften](/slides/de/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) liefert die aufgelösten Strich‑Einstellungen und [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) liefert die aufgelösten Füll‑Einstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--), um [Bewegung, Größenänderung oder beides sperren](/slides/de/androidjava/applying-protection-to-presentation/).