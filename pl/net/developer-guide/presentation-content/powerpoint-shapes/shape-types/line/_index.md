---
title: Dodawanie kształtów linii do prezentacji w .NET
linktitle: Linia
type: docs
weight: 50
url: /pl/net/line/
aliases:
  - /pl/net/Line/
keywords:
- linia
- tworzenie linii
- dodawanie linii
- prosta linia
- konfigurowanie linii
- personalizacja linii
- styl kreskowy
- końcówka strzałki
- PowerPoint
- prezentacja
- .NET
- C#
- Aspose.Slides
description: "Dodawaj poziome linie i strzałki do slajdów PowerPoint w C# przy użyciu Aspose.Slides for .NET. Dostosuj szerokość linii, wzory kresek, kolory i końcówki strzałek."
---
## **Przegląd**

Aspose.Slides for .NET umożliwia rysowanie linii na slajdach PowerPoint i formatowanie ich w C#. Poniższe przykłady używają tej samej poziomej linii, aby pokazać, jak ustawia się jej pozycję i długość oraz jak jej obrys i końcówki strzałek zmieniają jej wygląd.

## **Utwórz prostą linię**

Użyj [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) z [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zero powodują, że rozciąga się poziomo w prawo.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Utwórz linię ze strzałką**

Użyj [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) aby sformatować linię i ustawić jej końcowe punkty niezależnie. W tym przykładzie krótka owalna figura oznacza lewy koniec, a długa trójkątna strzałka wskazuje w prawo. Obrys w kolorze bordo ma szerokość 10 punktów, z grubą kreską pomiędzy dwoma cienkimi kreskami oraz powtarzającym się wzorem kreska‑kropka.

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

## **Porównaj szerokości końcówek strzałek**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) ustawia grubość linii w punktach. Na każdym końcu styl końcówki strzałki określa kształt, długość ustawia jej rozmiar wzdłuż linii, a szerokość – jej rozmiar w poprzek linii. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) i [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) przyjmują zdefiniowany rozmiar względny z [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl końcówki strzałki na każdym końcu, który chcesz sformatować. Przy `None` ustawienie szerokości nie ma widocznego wpływu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi strzałkami o średniej długości. Zmieniają się tylko szerokości końcówek strzałek. Ostatnia linia łączy wąską początkową końcówkę strzałki ze szeroką końcową końcówką.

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

Od góry do dołu PowerPoint pokazuje dwie wąskie końcówki strzałek, dwie średnie, dwie szerokie oraz wąską lewą końcówkę sparowaną z szeroką prawą końcówką.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **Najczęściej zadawane pytania**

**Jak sprawić, aby linia pozostawała przyczepiona do kształtów, gdy się poruszają?**

Użyj [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) i [dołącz jego końcowe punkty do kształtów](/slides/pl/net/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak mogę odczytać formatowanie linii wyświetlane w PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Przeczytaj [właściwości efektywne](/slides/pl/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) dostarcza rozwiązywane ustawienia obrysu, a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) dostarcza rozwiązywane ustawienia wypełnienia.

**Czy mogę uniemożliwić użytkownikom przemieszczanie lub zmianę rozmiaru linii?**

Tak. Użyj [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) aby [zablokować przemieszczanie, zmianę rozmiaru lub oba](/slides/pl/net/applying-protection-to-presentation/).