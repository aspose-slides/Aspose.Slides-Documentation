---
title: Dodaj kształty linii do prezentacji w Javie
linktitle: Linia
type: docs
weight: 50
url: /pl/java/line/
aliases:
  - /pl/java/Line/
keywords:
- linia
- utwórz linię
- dodaj linię
- prosta linia
- konfiguruj linię
- dostosuj linię
- styl przerywany
- grot strzałki
- PowerPoint
- prezentacja
- Java
- Aspose.Slides
description: "Dodaj poziome linie i strzałki do slajdów PowerPoint w Javie za pomocą Aspose.Slides for Java. Dostosuj szerokość linii, wzory przerywania, kolory i groty strzałek."
---
## **Przegląd**

Aspose.Slides for Java umożliwia rysowanie linii na slajdach PowerPoint oraz formatowanie ich w języku Java. Poniższe przykłady używają tej samej linii poziomej, aby pokazać, jak ustawia się jej pozycję i długość oraz jak jej obramowanie i groty strzałek zmieniają wygląd.

## **Utwórz prostą linię**

Użyj [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) z [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line), aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zero sprawiają, że rozciąga się poziomo w prawo.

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

## **Utwórz linię ze strzałką**

Użyj [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) do wystylizowania linii i ustawienia jej końcówek niezależnie. W tym przykładzie krótka owalna forma oznacza lewy koniec, a długi trójkątny grot strzałki wskazuje w prawo. Bordowy obrys ma szerokość 10 punktów, z grubą kreską pomiędzy dwiema cienkimi kreskami oraz powtarzającym się wzorem kreska‑kropka.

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

## **Porównaj szerokości grotu strzały**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) ustawia grubość linii w punktach. Na każdym końcu styl grotu określa kształt, długość ustawia jego wymiar wzdłuż linii, a szerokość ustawia wymiar w poprzek linii. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) i [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) przyjmują zdefiniowany wcześniej względny rozmiar z [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl grotu na każdym końcu, który chcesz sformatować. Przy `None` ustawienie szerokości nie ma widocznego efektu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi grotami średniej długości. Zmieniane są tylko szerokości grotów. Ostatnia linia łączy wąski grot początkowy z szerokim grotem końcowym.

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

Od góry do dołu PowerPoint pokazuje dwa wąskie groty, dwa średnie groty, dwa szerokie groty oraz wąski grot po lewej stronie sparowany z szerokim grotem po prawej.

![Cztery poziome linie o równej grubości z różnymi szerokościami grotów początkowych i końcowych](arrowhead-widths.png)

## **FAQ**

**Jak sprawić, aby linia pozostawała przyczepiona do kształtów, gdy są przemieszczane?**

Użyj [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) oraz [przytwierdź jej końcówki do kształtów](/slides/pl/java/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak odczytać formatowanie linii wyświetlane przez PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Przeczytaj [właściwości efektywne](/slides/pl/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) zwraca rozwiązane ustawienia obramowania, a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) zwraca rozwiązane ustawienia wypełnienia.

**Czy mogę uniemożliwić użytkownikom przemieszczanie lub zmianę rozmiaru linii?**

Tak. Użyj [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) aby [zablokować ruch, zmianę rozmiaru lub oba](/slides/pl/java/applying-protection-to-presentation/).