---
title: Linienformen zu Präsentationen in Java hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/java/line/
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
- Java
- Aspose.Slides
description: "Fügen Sie PowerPoint-Folien in Java mit Aspose.Slides für Java horizontale Linien und Pfeile hinzu. Passen Sie die Linienstärke, Strichmuster, Farben und Pfeilspitzen an."
---
## **Überblick**

Aspose.Slides für Java ermöglicht es Ihnen, Linien auf PowerPoint‑Folien zu zeichnen und sie in Java zu formatieren. Die nachfolgenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie ihre Position und Länge festgelegt werden und wie ihre Kontur und Pfeilspitzen ihr Aussehen verändern.

## **Eine einfache Linie erstellen**

Verwenden Sie [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) mit [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von null lassen sie horizontal nach rechts erstrecken.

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

## **Eine pfeilförmige Linie erstellen**

Verwenden Sie [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) , um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel kennzeichnet ein kurzer Oval das linke Ende und ein langer dreieckiger Pfeilkopf zeigt nach rechts. Die kastanienfarbene Kontur ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholten Strich‑Punkt‑Muster.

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

## **Pfeilkopfbreiten vergleichen**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Pfeilkopfstil die Form, die Länge legt die Größe entlang der Linie fest, und die Breite legt die Größe quer zur Linie fest. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) und [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) nehmen jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie an jedem Ende einen sichtbaren Pfeilkopfstil, den Sie formatieren möchten. Mit `None` hat die Breiten‑Einstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier Linien mit 6 Punkten und mittel­langen dreieckigen Pfeilköpfen. Nur die Pfeilkopfbreiten ändern sich. Die letzte Linie kombiniert einen schmalen Anfangspfeilkopf mit einem breiten Endpfeilkopf.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilköpfe, zwei mittlere Pfeilköpfe, zwei breite Pfeilköpfe und einen schmalen linken Pfeilkopf in Kombination mit einem breiten rechten Pfeilkopf.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Start‑ und Endpfeilkopfbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich dafür sorgen, dass eine Linie an Formen befestigt bleibt, wenn diese bewegt werden?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) und [befestigen Sie ihre Endpunkte an den Formen](/slides/de/java/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn sich die Formen bewegen.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie Theme‑Einstellungen erbt?**

Lesen Sie die [effektiven Eigenschaften](/slides/de/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) liefert die aufgelösten Kontureinstellungen und [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) liefert die aufgelösten Fülleinstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) um [Verschieben, Größeneinstellung oder beides sperren](/slides/de/java/applying-protection-to-presentation/).