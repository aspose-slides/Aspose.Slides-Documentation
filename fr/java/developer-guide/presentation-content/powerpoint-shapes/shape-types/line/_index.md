---
title: Ajouter des formes de ligne aux présentations en Java
linktitle: Ligne
type: docs
weight: 50
url: /fr/java/line/
keywords:
- ligne
- créer ligne
- ajouter ligne
- ligne simple
- configurer ligne
- personnaliser ligne
- style tiret
- pointe de flèche
- PowerPoint
- présentation
- Java
- Aspose.Slides
description: "Ajouter des lignes horizontales et des flèches aux diapositives PowerPoint en Java avec Aspose.Slides for Java. Personnalisez la largeur des lignes, les motifs de tiret, les couleurs et les pointes de flèche."
---
## **Vue d'ensemble**

Aspose.Slides for Java vous permet de dessiner des lignes sur des diapositives PowerPoint et de les formater en Java. Les exemples ci‑dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son contour et ses pointes de flèche modifient son apparence.

## **Créer une ligne simple**

Utilisez [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) avec [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) pour dessiner une ligne sur la première diapositive. La ligne commence à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s’étendre horizontalement vers la droite.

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

## **Créer une ligne en forme de flèche**

Utilisez [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) pour styliser la ligne et définir ses points d’extrémité de façon indépendante. Dans cet exemple, un petit ovale indique l’extrémité gauche et une longue pointe de flèche triangulaire pointe vers la droite. Le contour marron a une épaisseur de 10 points, avec une bande épaisse entre deux bandes fines et un motif tiret‑point répété.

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

## **Comparer les largeurs des pointes de flèche**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) définit l’épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur définit sa taille le long de la ligne, et la largeur définit sa taille perpendiculairement à la ligne. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) et [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) prennent chacun une taille relative prédéfinie dans [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez formater. Avec `None`, le paramètre de largeur n’a aucun effet visible à cette extrémité.

Cet exemple dessine quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes de flèche changent. La dernière ligne combine une pointe de flèche de départ étroite avec une pointe de flèche finale large.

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

De haut en bas, PowerPoint montre deux pointes de flèche étroites, deux pointes de flèche moyennes, deux pointes de flèche larges, et une pointe de flèche gauche étroite associée à une pointe de flèche droite large.

![Quatre lignes horizontales d’épaisseur égale avec des largeurs de pointes de flèche de départ et d’arrivée différentes](arrowhead-widths.png)

## **FAQ**

**Comment faire en sorte qu’une ligne reste attachée aux formes lorsqu’elles se déplacent ?**

Utilisez un [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) et [attach its endpoints to the shapes](/slides/fr/java/connector/). Une ligne simple reste en place lorsque les formes se déplacent.

**Comment lire le format de ligne que PowerPoint affiche lorsqu’une ligne hérite des paramètres du thème ?**

Lisez les [effective properties](/slides/fr/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) vous fournit les paramètres de contour résolus, et [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) vous fournit les paramètres de remplissage résolus.

**Puis-je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) pour [lock movement, resizing, or both](/slides/fr/java/applying-protection-to-presentation/).