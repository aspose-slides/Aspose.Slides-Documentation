---
title: Aggiungi forme di linee alle presentazioni in PHP
linktitle: Linea
type: docs
weight: 50
url: /it/php-java/line/
aliases:
  - /it/php-java/Line/
keywords:
- linea
- crea linea
- aggiungi linea
- linea semplice
- configura linea
- personalizza linea
- stile tratteggiato
- punta di freccia
- PowerPoint
- presentazione
- PHP
- Aspose.Slides
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in PHP con Aspose.Slides for PHP via Java. Personalizza larghezza della linea, pattern di tratteggio, colori e punte di freccia."
---
## **Panoramica**

Aspose.Slides for PHP via Java consente di disegnare linee nelle diapositive PowerPoint e formattarle in PHP. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come impostare la posizione e la lunghezza e come il tratto e le punte delle frecce ne modificano l’aspetto.

## **Crea una linea semplice**

Usa [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) con [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal bordo sinistro e a 150 punti dal bordo superiore. Una larghezza di 300 punti e un’altezza pari a zero la fanno estendere orizzontalmente verso destra.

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

## **Crea una linea con freccia**

Usa [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) per formattare la linea e impostare i suoi estremi in modo indipendente. In questo esempio, un piccolo ovale segna l’estremità sinistra e una lunga freccia triangolare punta verso destra. Il tratto color prugna è spesso 10 punti, con una striscia spessa tra due strisce sottili e un modello dash‑dot ripetuto.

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

## **Confronta le larghezze delle punte delle frecce**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) imposta lo spessore della linea in punti. Ad ogni estremità, lo stile della punta della freccia determina la forma, la lunghezza ne imposta la dimensione lungo la linea e la larghezza ne imposta la dimensione trasversale. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) e [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) accettano ciascuno una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di punta della freccia visibile per ciascuna estremità che vuoi formattare. Con `None`, l’impostazione della larghezza non ha effetto visibile su quell’estremità.

Questo esempio disegna quattro linee da 6 punti con punte triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L’ultima linea combina una punta di partenza stretta con una punta di fine larga.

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

Dall’alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta abbinata a una punta destra larga.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga collegata alle forme quando queste si spostano?**

Usa un [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) e [collega le sue estremità alle forme](/slides/it/php-java/connector/). Una linea semplice resta al suo posto quando le forme si spostano.

**Come posso leggere la formattazione della linea che PowerPoint visualizza quando una linea eredita le impostazioni del tema?**

Leggi le [effective properties](/slides/it/php-java/shape-effective-properties/). Chiama [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) sul formato della linea per leggere le impostazioni di tratto risolte, quindi leggi il suo formato di riempimento per le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) per [bloccare lo spostamento, il ridimensionamento o entrambi](/slides/it/php-java/applying-protection-to-presentation/).