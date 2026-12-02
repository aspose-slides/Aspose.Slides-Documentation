---
title: Linienformen zu Präsentationen in .NET hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/net/line/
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
- .NET
- C#
- Aspose.Slides
description: "Horizontalen Linien und Pfeile zu PowerPoint-Folien in C# mit Aspose.Slides für .NET hinzufügen. Linienbreite, Strichmuster, Farben und Pfeilspitzen anpassen."
---
## **Übersicht**

Aspose.Slides für .NET ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in C#. Die nachfolgenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie Position und Länge festgelegt werden und wie die Kontur und Pfeilspitzen ihr Aussehen verändern.

## **Eine einfache Linie erstellen**

Verwenden Sie [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) zusammen mit [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von Null lassen sie horizontal nach rechts ausdehnen.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Eine pfeilförmige Linie erstellen**

Verwenden Sie [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel kennzeichnet ein kurzes Oval das linke Ende und ein langer dreieckiger Pfeilspitze zeigt nach rechts. Die kastanienfarbene Kontur ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholenden Strich‑Punkt‑Muster.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Pfeilspitzenbreiten vergleichen**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Stil der Pfeilspitze die Form, die Länge legt ihre Größe entlang der Linie fest und die Breite legt ihre Größe senkrecht zur Linie fest. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) und [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) übernehmen jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie an jedem Ende einen sichtbaren Pfeilspitzenstil, den Sie formatieren möchten. Bei `None` hat die Breiteneinstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier 6‑Punkte‑Linien mit mittellangen dreieckigen Pfeilspitzen. Nur die Breiten der Pfeilspitzen ändern sich. Die letzte Linie kombiniert eine schmale Anfangspfeilspitze mit einer breiten Endpfeilspitze.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze zusammen mit einer breiten rechten Pfeilspitze.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs‑ und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich dafür sorgen, dass eine Linie an Formen haften bleibt, wenn diese verschoben werden?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) und [schließen Sie seine Endpunkte an die Formen an](/slides/de/net/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn sich die Formen bewegen.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie die Designeinstellungen erbt?**

Lesen Sie die [effektiven Eigenschaften](/slides/de/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) liefert die aufgelösten Kontureinstellungen, und [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) liefert die aufgelösten Fülleinstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/), um [Bewegung, Größenänderung oder beides zu sperren](/slides/de/net/applying-protection-to-presentation/).