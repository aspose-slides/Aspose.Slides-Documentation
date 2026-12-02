---
title: Ajouter des formes de ligne aux présentations en JavaScript
linktitle: Ligne
type: docs
weight: 50
url: /fr/nodejs-java/line/
keywords:
- ligne
- créer ligne
- ajouter ligne
- ligne simple
- configurer ligne
- personnaliser ligne
- style de tiret
- pointe de flèche
- PowerPoint
- présentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Ajoutez des lignes horizontales et des flèches aux diapositives PowerPoint en JavaScript avec Aspose.Slides for Node.js via Java. Personnalisez la largeur des lignes, les motifs de tirets, les couleurs et les pointes de flèche."
---
## **Vue d'ensemble**

Aspose.Slides for Node.js via Java vous permet de tracer des lignes sur des diapositives PowerPoint et de les formater en JavaScript. Les exemples ci‑dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son contour et ses flèches modifient son apparence.

## **Créer une ligne simple**

Utilisez [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) avec [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) pour dessiner une ligne sur la première diapositive. La ligne commence à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s’étendre horizontalement vers la droite.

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

## **Créer une ligne en forme de flèche**

Utilisez [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) pour styliser la ligne et définir ses points d’extrémité indépendamment. Dans cet exemple, un petit ovale marque l’extrémité gauche et une longue flèche triangulaire pointe vers la droite. Le contour bordeaux a une épaisseur de 10 points, avec une bande épaisse entre deux bandes fines et un motif tiret‑point répété.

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

## **Comparer les largeurs des pointes de flèche**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) définit l’épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur définit sa taille le long de la ligne, et la largeur définit sa taille à travers la ligne. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) et [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) prennent chacun une taille relative prédéfinie dans [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez formater. Avec `None`, le réglage de largeur n’a aucun effet visible à cette extrémité.

Cet exemple trace quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes de flèche varient. La dernière ligne combine une pointe de départ étroite avec une pointe d’arrivée large.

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

De haut en bas, PowerPoint montre deux pointes de flèche étroites, deux pointes moyennes, deux pointes larges, et une pointe étroite à gauche associée à une pointe large à droite.

![Quatre lignes horizontales d’épaisseur égale avec des largeurs de pointes de départ et d’arrivée différentes](arrowhead-widths.png)

## **FAQ**

**Comment faire en sorte qu’une ligne reste attachée aux formes lorsqu’elles se déplacent ?**

Utilisez un [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) et [attachez ses extrémités aux formes](/slides/fr/nodejs-java/connector/). Une ligne simple reste en place lorsque les formes se déplacent.

**Comment lire le format de ligne que PowerPoint affiche lorsqu’une ligne hérite des paramètres du thème ?**

Lisez les [propriétés effectives](/slides/fr/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) vous donne les paramètres de contour résolus, et `LineFillFormatEffectiveData` vous donne les paramètres de remplissage résolus.

**Puis-je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) pour [verrouiller le déplacement, le redimensionnement ou les deux](/slides/fr/nodejs-java/applying-protection-to-presentation/).