---
title: Vonalalakzatok hozzáadása prezentációkhoz .NET-ben
linktitle: Vonal
type: docs
weight: 50
url: /hu/net/line/
aliases:
  - /hu/net/Line/
keywords:
- vonal
- vonal létrehozása
- vonal hozzáadása
- egyszerű vonal
- vonal konfigurálása
- vonal testreszabása
- vonalstílus
- nyílfej
- PowerPoint
- prezentáció
- .NET
- C#
- Aspose.Slides
description: "Vízszintes vonalakat és nyilakat adhat hozzá a PowerPoint diához C#-ben az Aspose.Slides for .NET segítségével. Testreszabhatja a vonalvastagságot, a vonalmintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for .NET lehetővé teszi vonalak rajzolását PowerPoint diákra és formázását C#‑ban. Az alábbi példák ugyanazt a vízszintes vonalat használják, hogy bemutassák a pozíció és a hossz beállítását, valamint hogy a vonal színvonala és nyílfejei hogyan változtatják a megjelenést.

## **Egyszerű vonal létrehozása**

Használja az [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) függvényt a [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) típussal egy vonal rajzolásához az első dián. A vonal 50 pont távolságra kezdődik a bal szegélytől, és 150 pont távolságra a tetejétől. 300 pont szélesség és nulla magasság teszi lehetővé, hogy vízszintesen jobbra nyúljon.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Nyílformájú vonal létrehozása**

Használja a [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) osztályt a vonal stílusozásához és a végpontok önálló beállításához. Ebben a példában egy rövid ovális jelöli a bal végét, míg egy hosszú háromszög alakú nyílfej jobbra mutat. A mángó színű vonal 10 pont vastag, egy vastag csíkot tartalmaz két vékony csík között, valamint egy ismétlődő pont‑vonal‑pont mintát.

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

## **Nyílfej szélességek összehasonlítása**

A [Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) a vonal vastagságát pontban állítja be. Minden végén a nyílfej stílusa határozza meg a formát, a hossz a nyíl méretét állítja be a vonal mentén, a szélesség pedig a nyíl méretét a vonal keresztirányában. A [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) és az [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) mindkettő egy előre definiált relatív méretet vesz a [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/)‑ből: `Narrow`, `Medium` vagy `Wide`. Válasszon látható nyílfej stílust minden végén, amelyet formázni szeretne. A `None` esetén a szélesség beállítás nem lesz látható hatással az adott végén.

Ez a példa négy 6 pontos vonalat rajzol közepes hosszú háromszög alakú nyílfejekkel. Csak a nyílfej szélességek változnak. Az utolsó vonal egy keskeny kezdő nyílfejet kombinál egy széles záró nyílfejjel.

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

Fentről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy bal oldali keskeny nyílfejet egy jobb oldali széles nyílfejjel jelenít meg.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **GYIK**

**Hogyan biztosíthatom, hogy a vonal a formákkal együtt mozogjon?**

Használjon egy [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/)-t, és [csatolja a végpontjait a formákhoz](/slides/hu/net/connector/). Egy egyszerű vonal a formák mozgatása közben a helyén marad.

**Hogyan olvashatom ki a vonal formázását, amikor a PowerPoint a téma beállításait örökli?**

Olvassa el a [hatékony tulajdonságokat](/slides/hu/net/shape-effective-properties/). Az [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) a feloldott vonalbeállításokat adja, az [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) pedig a feloldott kitöltési beállításokat.

**Megakadályozhatom a felhasználók számára a vonal mozgatását vagy átméretezését?**

Igen. Használja az [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) elemet a [mozgatás, átméretezés vagy mindkettő lezárásához](/slides/hu/net/applying-protection-to-presentation/).