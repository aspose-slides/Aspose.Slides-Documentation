---
title: Linienformen zu Präsentationen in PHP hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/php-java/line/
keywords:
- Linie
- Linie erstellen
- Linie hinzufügen
- einfache Linie
- Linie konfigurieren
- Linie anpassen
- Strichstil
- Pfeilspitze
- PowerPoint
- Präsentation
- PHP
- Aspose.Slides
description: "Fügen Sie horizontale Linien und Pfeile zu PowerPoint-Folien in PHP mit Aspose.Slides für PHP via Java hinzu. Passen Sie die Linienstärke, Strichmuster, Farben und Pfeilspitzen an."
---
## **Übersicht**

Aspose.Slides für PHP via Java ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in PHP. Die nachfolgenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie deren Position und Länge festgelegt werden und wie die Kontur und die Pfeilspitzen ihr Aussehen ändern.

## **Erstelle eine einfache Linie**

Verwenden Sie [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) mit [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von null lassen sie horizontal nach rechts ausdehnen.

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

## **Erstelle eine pfeilförmige Linie**

Verwenden Sie [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel markiert ein kurzer Oval das linke Ende und ein langer dreieckiger Pfeilkopf zeigt nach rechts. Die kastanienfarbene Kontur ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem sich wiederholenden Strich-Punkt-Muster.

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

## **Vergleiche die Breiten von Pfeilspitzen**

Setzt [setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) die Dicke der Linie in Punkten. An jedem Ende bestimmt der Pfeilspitzenstil die Form, die Länge legt die Größe entlang der Linie fest und die Breite definiert die Größe quer zur Linie. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) und [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) verwenden jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie an jedem Ende einen sichtbaren Pfeilspitzenstil, den Sie formatieren möchten. Bei `None` hat die Bildeinstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier 6-Punkt-Linien mit mittelgroßen dreieckigen Pfeilspitzen. Nur die Breiten der Pfeilspitzen ändern sich. Die letzte Linie kombiniert eine schmale Anfangspfeilspitze mit einer breiten Endpfeilspitze.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze zusammen mit einer breiten rechten Pfeilspitze.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs- und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich dafür sorgen, dass eine Linie an Formen befestigt bleibt, wenn diese sich bewegen?**  
Verwenden Sie einen [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) und [verbinden Sie dessen Endpunkte mit den Formen](/slides/de/php-java/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn sich die Formen bewegen.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie Theme‑Einstellungen erbt?**  
Lesen Sie die [effektive Eigenschaften](/slides/de/php-java/shape-effective-properties/). Rufen Sie [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) im Linienformat auf, um die aufgelösten Kontureinstellungen zu lesen, und lesen Sie anschließend dessen Füllformat für die aufgelösten Fülleinstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**  
Ja. Verwenden Sie [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock), um [Bewegung, Größenänderung oder beides](/slides/de/php-java/applying-protection-to-presentation/) zu sperren.