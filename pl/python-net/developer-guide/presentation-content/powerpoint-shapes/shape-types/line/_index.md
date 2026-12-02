---
title: Dodaj kształty linii do prezentacji w Pythonie
linktitle: Linia
type: docs
weight: 50
url: /pl/python-net/line/
keywords:
- linia
- tworzenie linii
- dodawanie linii
- prosta linia
- konfigurowanie linii
- dostosowywanie linii
- styl kreski
- grot strzałki
- PowerPoint
- prezentacja
- Python
- Aspose.Slides
description: "Dodaj poziome linie i strzałki do slajdów PowerPoint w języku Python przy użyciu Aspose.Slides for Python via .NET. Dostosuj szerokość linii, style przerywania, kolory i groty strzałek."
---
## **Przegląd**

Aspose.Slides for Python via .NET umożliwia rysowanie linii na slajdach PowerPoint i formatowanie ich w języku Python. Poniższe przykłady używają tej samej poziomej linii, aby pokazać, jak ustawia się jej pozycję i długość oraz jak jej obrys i końcówki strzałek zmieniają jej wygląd.

## **Utwórz prostą linię**

Użyj [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) z [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/), aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zerowa powodują, że rozciąga się poziomo w prawo.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Utwórz linię ze strzałką**

Użyj [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/), aby stylizować linię i ustawić jej końcowe punkty niezależnie. W tym przykładzie krótka owalna forma oznacza lewy koniec, a długi trójkątny grot strzałki wskazuje w prawo. Obrys w kolorze bordowym ma szerokość 10 punktów, z grubą paską pomiędzy dwoma cienkimi paskami oraz powtarzającym się wzorcem kreska-kropka.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Porównaj szerokości grotów strzałek**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) ustawia grubość linii w punktach. Na każdym końcu styl grotu określa kształt, długość ustawia jego rozmiar wzdłuż linii, a szerokość ustawia jego rozmiar w poprzek linii. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) i [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) przyjmują każda z góry określony względny rozmiar z [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` lub `WIDE`. Wybierz widoczny styl grotu na każdym końcu, który chcesz sformatować. Przy wartości `NONE` ustawienie szerokości nie ma widzialnego efektu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi grotami o średniej długości. Zmieniane są tylko szerokości grotów. Ostatnia linia łączy wąski grot początkowy z szerokim grotem końcowym.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Od góry do dołu PowerPoint wyświetla dwa wąskie groty, dwa średnie groty, dwa szerokie groty oraz wąski grot po lewej stronie połączony z szerokim grotem po prawej stronie.

![Cztery poziome linie o równej grubości z różnymi szerokościami grotów początkowych i końcowych](arrowhead-widths.png)

## **Najczęściej zadawane pytania**

**Jak mogę sprawić, aby linia pozostała połączona z kształtami, gdy się przemieszczają?**

Użyj [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) i [dołącz jej końcowe punkty do kształtów](/slides/pl/python-net/connector/). Prosta linia pozostaje na miejscu, gdy kształty się przemieszczają.

**Jak mogę odczytać formatowanie linii wyświetlane przez PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Przeczytaj [właściwości efektywne](/slides/pl/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) dostarcza rozwiązaną konfigurację obrysu, a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) dostarcza rozwiązaną konfigurację wypełnienia.

**Czy mogę zapobiec przemieszczaniu lub zmianie rozmiaru linii?**

Tak. Użyj [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) aby [zablokować ruch, zmianę rozmiaru lub oba](/slides/pl/python-net/applying-protection-to-presentation/).