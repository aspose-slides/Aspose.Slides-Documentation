---
title: Ajouter des formes de ligne aux présentations en PHP
linktitle: Ligne
type: docs
weight: 50
url: /fr/php-java/line/
keywords:
- ligne
- créer une ligne
- ajouter une ligne
- ligne simple
- configurer la ligne
- personnaliser la ligne
- style de tiret
- pointe de flèche
- PowerPoint
- présentation
- PHP
- Aspose.Slides
description: "Ajoutez des lignes horizontales et des flèches aux diapositives PowerPoint en PHP avec Aspose.Slides for PHP via Java. Personnalisez la largeur des lignes, les motifs de tirets, les couleurs et les pointes de flèche."
---
## **Vue d'ensemble**

Aspose.Slides for PHP via Java vous permet de tracer des lignes sur des diapositives PowerPoint et de les mettre en forme en PHP. Les exemples ci-dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son trait et ses pointes de flèche modifient son apparence.

## **Créer une ligne simple**

Utilisez [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) avec [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) pour dessiner une ligne sur la première diapositive. La ligne commence à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s'étendre horizontalement vers la droite.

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

## **Créer une ligne en forme de flèche**

Utilisez [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) pour styliser la ligne et définir ses extrémités indépendamment. Dans cet exemple, un petit ovale marque l'extrémité gauche et une longue flèche triangulaire pointe vers la droite. Le trait bordeaux a une épaisseur de 10 points, avec une bande épaisse entre deux bandes fines et un motif tiret-point répété.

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

## **Comparer les largeurs des pointes de flèche**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) définit l'épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur définit sa taille le long de la ligne, et la largeur définit sa taille transversalement à la ligne. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) et [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) acceptent chacun une taille relative prédéfinie provenant de [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez mettre en forme. Avec `None`, le réglage de la largeur n'a aucun effet visible à cette extrémité.

Cet exemple trace quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes de flèche changent. La dernière ligne combine une pointe de départ étroite avec une pointe de fin large.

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

De haut en bas, PowerPoint montre deux pointes de flèche étroites, deux pointes de flèche de taille moyenne, deux pointes de flèche larges, et une pointe de flèche gauche étroite associée à une pointe de flèche droite large.

![Quatre lignes horizontales d'égale épaisseur avec des largeurs de pointes de flèche de départ et d'arrivée différentes](arrowhead-widths.png)

## **FAQ**

**Comment puis‑je faire en sorte qu’une ligne reste attachée aux formes lorsqu’elles se déplacent ?**

Utilisez un [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) et [attachez ses extrémités aux formes](/slides/fr/php-java/connector/). Une ligne simple reste en place lorsque les formes se déplacent.

**Comment puis‑je lire le format de ligne que PowerPoint affiche lorsqu’une ligne hérite des paramètres du thème ?**

Lisez les [propriétés effectives](/slides/fr/php-java/shape-effective-properties/). Appelez [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) sur le format de ligne pour lire les paramètres de trait résolus, puis lisez son format de remplissage pour les paramètres de remplissage résolus.

**Puis‑je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) pour [bloquer le déplacement, le redimensionnement ou les deux](/slides/fr/php-java/applying-protection-to-presentation/).