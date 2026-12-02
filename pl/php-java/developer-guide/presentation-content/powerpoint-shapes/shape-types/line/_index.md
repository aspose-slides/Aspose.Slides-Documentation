---
title: Dodaj kształty linii do prezentacji w PHP
linktitle: Linia
type: docs
weight: 50
url: /pl/php-java/line/
aliases:
  - /pl/php-java/Line/
keywords:
- linia
- tworzenie linii
- dodaj linię
- prosta linia
- konfigurowanie linii
- dostosowanie linii
- styl kreskowy
- grot strzałki
- PowerPoint
- prezentacja
- PHP
- Aspose.Slides
description: "Dodaj poziome linie i strzałki do slajdów PowerPoint w PHP przy użyciu Aspose.Slides for PHP via Java. Dostosuj szerokość linii, wzory kreskowania, kolory i groty strzałek."
---
## **Przegląd**

Aspose.Slides for PHP via Java pozwala rysować linie na slajdach PowerPoint i formatować je w PHP. Poniższe przykłady używają tej samej linii poziomej, aby pokazać, jak ustawiana jest jej pozycja i długość oraz jak jej obrys i końcówki strzałek zmieniają jej wygląd.

## **Utwórz prostą linię**

Użyj [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) z [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line), aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od górnej. Szerokość 300 punktów i wysokość zero powodują, że rozciąga się poziomo w prawo.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Utwórz linię ze strzałką**

Użyj [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat), aby sformatować linię i ustawić jej końcowe punkty niezależnie. W tym przykładzie krótka owalna figura oznacza lewy koniec, a długi trójkątny groń strzałki wskazuje w prawo. Obrys w kolorze kasztanowym ma szerokość 10 punktów, z grubą linią między dwiema cienkimi oraz powtarzającym się wzorem kreska‑kropka.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Porównaj szerokości grotu strzałki**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) ustawia grubość linii w punktach. Na każdym końcu styl grotu strzałki określa kształt, długość ustawia jego rozmiar wzdłuż linii, a szerokość ustawia jego rozmiar w poprzek linii. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) i [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) przyjmują zdefiniowany wcześniej względny rozmiar z [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl grotu strzałki na każdym końcu, który chcesz sformatować. Przy `None` ustawienie szerokości nie ma widzialnego efektu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi grotami strzałek średniej długości. Zmieniają się tylko szerokości grotów strzałek. Ostatnia linia łączy wąski grot początkowy z szerokim grotami końcowymi.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Od góry do dołu PowerPoint wyświetla dwa wąskie groty strzałek, dwa średnie groty, dwa szerokie groty oraz wąski grot po lewej stronie sparowany z szerokim grotą po prawej stronie.

![Cztery poziome linie o równej grubości z różnymi szerokościami grotów początkowych i końcowych](arrowhead-widths.png)

## **FAQ**

**Jak mogę sprawić, że linia pozostanie przyłączona do kształtów, gdy się poruszają?**

Użyj [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) i [przyczep jej końcówki do kształtów](/slides/pl/php-java/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak mogę odczytać formatowanie linii wyświetlane przez PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Odczytaj [efektywne właściwości](/slides/pl/php-java/shape-effective-properties/). Wywołaj [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) na formacie linii, aby odczytać rozwiązane ustawienia obrysu, a następnie odczytaj jej format wypełnienia, aby uzyskać rozwiązane ustawienia wypełnienia.

**Czy mogę uniemożliwić użytkownikom przesuwanie lub zmianę rozmiaru linii?**

Tak. Użyj [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock), aby [zablokować ruch, zmianę rozmiaru lub oba](/slides/pl/php-java/applying-protection-to-presentation/).