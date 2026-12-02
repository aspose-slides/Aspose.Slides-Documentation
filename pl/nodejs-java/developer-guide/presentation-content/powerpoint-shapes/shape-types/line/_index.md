---
title: Dodaj kształty linii do prezentacji w JavaScript
linktitle: Linia
type: docs
weight: 50
url: /pl/nodejs-java/line/
keywords:
- linia
- tworzenie linii
- dodawanie linii
- prosta linia
- konfigurowanie linii
- dostosowywanie linii
- styl kreski
- końcówka strzałki
- PowerPoint
- prezentacja
- Node.js
- JavaScript
- Aspose.Slides
description: "Dodaj poziome linie i strzałki do slajdów PowerPoint w JavaScript przy użyciu Aspose.Slides dla Node.js via Java. Dostosuj szerokość linii, wzory przerywania, kolory i końcówki strzałek."
---
## **Przegląd**

Aspose.Slides for Node.js via Java umożliwia rysowanie linii na slajdach PowerPoint i formatowanie ich w JavaScript. Poniższe przykłady używają tej samej linii poziomej, aby pokazać, jak ustawia się jej pozycję i długość oraz jak jej obramowanie i końcówki strzałek zmieniają wygląd.

## **Utworzenie prostej linii**

Użyj [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) z [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line), aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zero powodują, że rozciąga się poziomo w prawo.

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

## **Utworzenie linii ze strzałką**

Użyj [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat), aby sformatować linię i ustawić jej końcowe punkty niezależnie. W tym przykładzie krótka owalna marka oznacza lewy koniec, a długa trójkątna końcówka strzałki wskazuje w prawo. Obramowanie w kolorze kasztanowym ma szerokość 10 punktów, z grubą paską pomiędzy dwoma cienkimi paskami oraz powtarzającym się wzorem kreska-kropka.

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

## **Porównanie szerokości końcówek strzałek**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) ustawia grubość linii w punktach. Na każdym końcu styl końcówki strzałki określa kształt, długość ustawia jej rozmiar wzdłuż linii, a szerokość określa jej rozmiar w poprzek linii. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) i [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) przyjmują każda z góry określony względny rozmiar z [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl końcówki strzałki na każdym końcu, który chcesz sformatować. Przy wartości `None` ustawienie szerokości nie ma widzialnego wpływu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi końcówkami strzałek o średniej długości. Zmieniane są tylko szerokości końcówek strzałek. Ostatnia linia łączy wąską początkową końcówkę strzałki z szeroką końcową końcówką strzałki.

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

Od góry do dołu PowerPoint pokazuje dwie wąskie końcówki strzałek, dwie średnie końcówki strzałek, dwie szerokie końcówki strzałek oraz wąską lewą końcówkę strzałki sparowaną z szeroką prawą końcówką strzałki.

![Cztery poziome linie o równej grubości z różnymi szerokościami końcówek strzałek na początku i na końcu](arrowhead-widths.png)

## **FAQ**

**Jak sprawić, aby linia pozostała przyczepiona do kształtów, gdy się poruszają?**

Użyj [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) i [przyczep jej końce do kształtów](/slides/pl/nodejs-java/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak odczytać formatowanie linii wyświetlane przez PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Przeczytaj [efektywne właściwości](/slides/pl/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) zwraca rozwiązane ustawienia obramowania, a `LineFillFormatEffectiveData` zwraca rozwiązane ustawienia wypełnienia.

**Czy mogę zapobiec użytkownikom przemieszczaniu lub zmianie rozmiaru linii?**

Tak. Użyj [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock), aby [zablokować ruch, zmianę rozmiaru lub oba](/slides/pl/nodejs-java/applying-protection-to-presentation/).