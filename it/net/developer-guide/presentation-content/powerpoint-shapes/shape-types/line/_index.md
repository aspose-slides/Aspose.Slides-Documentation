---
title: Aggiungere forme di linea alle presentazioni in .NET
linktitle: Linea
type: docs
weight: 50
url: /it/net/line/
aliases:
  - /it/net/Line/
keywords:
- linea
- creare linea
- aggiungere linea
- linea semplice
- configurare linea
- personalizzare linea
- stile tratteggiato
- punta di freccia
- PowerPoint
- presentazione
- .NET
- C#
- Aspose.Slides
description: Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in C# con Aspose.Slides per .NET. Personalizza larghezza della linea, pattern di tratteggio, colori e punte di freccia.
---
## **Panoramica**

Aspose.Slides per .NET consente di disegnare linee su diapositive PowerPoint e formattarle in C#. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come impostare la sua posizione e lunghezza e come il tratto e le punte delle frecce ne modificano l'aspetto.

## **Crea una linea semplice**

Utilizza [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) con [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal margine sinistro e a 150 punti dall'alto. Una larghezza di 300 punti e un'altezza pari a zero la fanno estendere orizzontalmente verso destra.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Crea una linea con frecce**

Utilizza [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) per formattare la linea e impostare i suoi punti finali in modo indipendente. In questo esempio, un piccolo ovale segna l'estremità sinistra e una lunga freccia triangolare punta verso destra. Il tratto color marrone è largo 10 punti, con una striscia spessa tra due strisce sottili e un pattern tratto‑punto ripetuto.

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

## **Confronta larghezze delle punte delle frecce**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) imposta lo spessore della linea in punti. In ciascuna estremità, lo stile della punta della freccia determina la forma, la lunghezza ne definisce la dimensione lungo la linea e la larghezza ne definisce la dimensione trasversale. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) e [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) accettano ciascuno una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di punta di freccia visibile per ciascuna estremità che desideri formattare. Con `None`, l'impostazione della larghezza non ha effetto visibile su quell'estremità.

Questo esempio disegna quattro linee da 6 punti con punte di freccia triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L'ultima linea combina una punta iniziale stretta con una punta finale larga.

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

Dall'alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta accoppiata a una punta destra larga.

![Quattro linee orizzontali di uguale spessore con diverse larghezze di punte di freccia all'inizio e alla fine](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga collegata alle forme quando si spostano?**

Utilizza un [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) e [collega le sue estremità alle forme](/slides/it/net/connector/). Una linea semplice rimane al suo posto quando le forme si spostano.

**Come posso leggere la formattazione della linea che PowerPoint mostra quando una linea eredita le impostazioni del tema?**

Leggi le [proprietà effettive](/slides/it/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) fornisce le impostazioni di tratto risolte e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) fornisce le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Utilizza [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) per [bloccare lo spostamento, il ridimensionamento o entrambi](/slides/it/net/applying-protection-to-presentation/).