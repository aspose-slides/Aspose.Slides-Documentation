---
title: Lijnvormen toevoegen aan presentaties in .NET
linktitle: Lijn
type: docs
weight: 50
url: /nl/net/line/
aliases:
  - /nl/net/Line/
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
- .NET
- C#
- Aspose.Slides
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's in C# met Aspose.Slides for .NET. Pas de lijndikte, streeppatronen, kleuren en pijlpunten aan."
---
## **Overzicht**

Aspose.Slides for .NET stelt u in staat om lijnen te tekenen op PowerPoint-dia's en ze te formatteren in C#. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijnstijl en pijlpunten het uiterlijk wijzigen.

## **Een eenvoudige lijn maken**

Gebruik [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) met [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) om een lijn op de eerste dia te tekenen. De lijn begint 50 punten vanaf de linkerrand en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul zorgen ervoor dat ze horizontaal naar rechts wordt uitgestrekt.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Een pijlvormige lijn maken**

Gebruik [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) om de lijn vorm te geven en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linker uiteinde en wijst een lange driehoekige pijl naar rechts. De kastanjebruine lijn is 10 punten breed, met een dikke streep tussen twee dunne strepen en een herhalend streep‑stip‑punt‑patroon.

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

## **Vergelijk de breedtes van de pijlpunten**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de pijlpuntstijl de vorm, de lengte bepaalt de grootte langs de lijn, en de breedte bepaalt de grootte over de lijn heen. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) en [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) nemen elk een vooraf gedefinieerde relatieve grootte uit [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbare pijlpuntstijl voor elk uiteinde dat u wilt formatteren. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met driehoekige pijlpunten van gemiddelde lengte. Alleen de breedtes van de pijlpunten veranderen. De laatste lijn combineert een smalle startpijl met een brede eindpijl.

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

Van boven naar beneden toont PowerPoint twee smalle pijlpunten, twee middelgrote pijlpunten, twee brede pijlpunten, en een smalle linker pijlpunt gekoppeld aan een brede rechter pijlpunt.

![Vier horizontale lijnen met gelijke dikte en verschillende start- en eindpijlpuntbreedtes](arrowhead-widths.png)

## **FAQ**

**Hoe kan ik een lijn laten blijven zitten aan vormen wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/net/connector/). Een eenvoudige lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint weergeeft wanneer een lijn de themainstellingen erft?**

Lees de [effectieve eigenschappen](/slides/nl/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) geeft u de opgeloste lijnstijlinstellingen, en [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) geeft u de opgeloste opvulinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of van grootte veranderen?**

Ja. Gebruik [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) om [verplaatsing, grootteverandering of beide](/slides/nl/net/applying-protection-to-presentation/) te vergrendelen.