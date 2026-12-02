---
title: Dodaj kształty linii do prezentacji na Androidzie
linktitle: Linia
type: docs
weight: 50
url: /pl/androidjava/line/
aliases:
  - /pl/androidjava/Line/
keywords:
- linia
- tworzenie linii
- dodawanie linii
- prosta linia
- konfigurowanie linii
- dostosowywanie linii
- styl przerywany
- zakończenie strzałki
- PowerPoint
- prezentacja
- Android
- Java
- Aspose.Slides
description: "Dodaj linie poziome i strzałki do slajdów PowerPoint na Androidzie przy użyciu Aspose.Slides for Android via Java. Dostosuj szerokość linii, wzory kreskowe, kolory i zakończenia strzałek."
---
## **Przegląd**

Aspose.Slides for Android via Java umożliwia rysowanie linii na slajdach PowerPoint i formatowanie ich w języku Java. Poniższe przykłady używają tej samej linii poziomej, aby pokazać, jak ustawia się jej położenie i długość oraz jak obramowanie i końcówki strzałek zmieniają jej wygląd.

## **Utworzenie prostej linii**

Użyj [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) z [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line), aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zero sprawiają, że rozciąga się poziomo w prawo.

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

## **Utworzenie linii w kształcie strzałki**

Użyj [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) do stylizacji linii i niezależnego ustawiania jej punktów końcowych. W tym przykładzie krótka owalna forma oznacza lewy koniec, a długie trójkątne zakończenie strzałki wskazuje w prawo. Obramowanie w kolorze bordowym ma szerokość 10 punktów, z grubą kreską pomiędzy dwiema cienkimi i powtarzającym się wzorem kreska‑kropka.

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

## **Porównanie szerokości zakończeń strzałek**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) ustawia grubość linii w punktach. Na każdym końcu styl zakończenia strzałki określa kształt, długość ustawia jej rozmiar wzdłuż linii, a szerokość ustawia jej rozmiar w poprzek linii. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) i [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) przyjmują predefiniowany względny rozmiar z [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl zakończenia strzałki na każdym końcu, który chcesz sformatować. Przy `None` ustawienie szerokości nie ma widocznego efektu na danym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi zakończeniami strzałek o średniej długości. Zmieniają się tylko szerokości zakończeń strzałek. Ostatnia linia łączy wąskie początkowe zakończenie strzałki z szerokim końcowym zakończeniem.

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

Od góry do dołu PowerPoint pokazuje dwa wąskie zakończenia strzałek, dwa średnie, dwa szerokie oraz wąskie lewe zakończenie połączone z szerokim prawym zakończeniem.

![Cztery poziome linie o równej grubości z różnymi szerokościami początkowych i końcowych zakończeń strzałek](arrowhead-widths.png)

## **FAQ**

**Jak sprawić, aby linia pozostała przyczepiona do kształtów, gdy się poruszają?**

Użyj [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) i [przyłącz jej punkty końcowe do kształtów](/slides/pl/androidjava/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak mogę odczytać formatowanie linii wyświetlane przez PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Odczytaj [efektywne właściwości](/slides/pl/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) dostarcza rozwiązaną konfigurację obramowania, a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) dostarcza rozwiązaną konfigurację wypełnienia.

**Czy mogę zapobiec użytkownikom przemieszczaniu lub zmienianiu rozmiaru linii?**

Tak. Użyj [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) aby [zablokować przesuwanie, zmianę rozmiaru lub oba](/slides/pl/androidjava/applying-protection-to-presentation/).