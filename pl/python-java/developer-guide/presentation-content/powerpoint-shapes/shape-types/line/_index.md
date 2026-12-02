---
title: Dodaj kształty linii do prezentacji w Pythonie przy użyciu Java
linktitle: Linia
type: docs
weight: 50
url: /pl/python-java/line/
keywords:
- linia
- tworzenie linii
- dodaj linię
- prosta linia
- konfiguracja linii
- dostosowanie linii
- styl przerywanego
- grota strzałki
- PowerPoint
- prezentacja
- Python
- Aspose.Slides
description: "Dodaj poziome linie i strzałki do slajdów PowerPoint w Pythonie przy użyciu Aspose.Slides for Python via Java. Dostosuj szerokość linii, wzory przerywania, kolory i groty strzałek."
---
## **Przegląd**

Aspose.Slides for Python via Java pozwala rysować linie na slajdach PowerPoint i formatować je w Pythonie. Poniższe przykłady używają tej samej poziomej linii, aby pokazać, jak ustawia się jej pozycję i długość oraz jak jej styl i końcówki strzałek zmieniają jej wygląd.

## **Utwórz prostą linię**

Użyj [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) z [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line), aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zero sprawiają, że rozciąga się poziomo w prawo.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Utwórz linię w kształcie strzałki**

Użyj [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat), aby sformatować linię i ustawić jej końcowe punkty niezależnie. W tym przykładzie krótka owalna figura oznacza lewy koniec, a długi trójkątny grot strzałki wskazuje w prawo. Ciemny, bordowy obrys ma szerokość 10 punktów, z grubą kreską pomiędzy dwiema cienkimi oraz powtarzającym się wzorem kreska‑kropka.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Porównaj szerokości grotów strzałek**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) ustawia grubość linii w punktach. Na każdym końcu styl grotu określa kształt, długość ustawia jego rozmiar wzdłuż linii, a szerokość ustawia jego rozmiar w poprzek linii. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) i [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) pobierają każda zdefiniowany z góry względny rozmiar z [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl grotu na każdym końcu, który chcesz sformatować. Przy `None` ustawienie szerokości nie ma widocznego efektu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi grotami o średniej długości. Zmieniają się tylko szerokości grotów. Ostatnia linia łączy wąski grot początkowy z szerokim grotowym końcowym.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Od góry do dołu PowerPoint pokazuje dwa wąskie groty, dwa średnie groty, dwa szerokie groty oraz wąski grot po lewej stronie sparowany z szerokim grotem po prawej stronie.

![Cztery poziome linie o równej grubości z różnymi szerokościami grotów początkowych i końcowych](arrowhead-widths.png)

## **FAQ**

**Jak mogę sprawić, że linia pozostanie przyłączona do kształtów, gdy się poruszają?**

Użyj [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) i [dołącz jej końcowe punkty do kształtów](/slides/pl/python-java/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak mogę odczytać formatowanie linii, które PowerPoint wyświetla, gdy linia dziedziczy ustawienia motywu?**

Przeczytaj [efektywne właściwości](/slides/pl/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) zwraca rozwiązane ustawienia obrysu, łącznie z efektywnymi ustawieniami wypełnienia.

**Czy mogę uniemożliwić użytkownikom przesuwanie lub zmienianie rozmiaru linii?**

Tak. Użyj [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock), aby [zablokować ruch, zmianę rozmiaru lub oba](/slides/pl/python-java/applying-protection-to-presentation/).