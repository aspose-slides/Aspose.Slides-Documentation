---
title: Ajouter des formes de ligne aux présentations en Python via Java
linktitle: Ligne
type: docs
weight: 50
url: /fr/python-java/line/
keywords:
- ligne
- créer une ligne
- ajouter une ligne
- ligne simple
- configurer la ligne
- personnaliser la ligne
- style de tirets
- pointe de flèche
- PowerPoint
- présentation
- Python
- Aspose.Slides
description: "Ajoutez des lignes horizontales et des flèches aux diapositives PowerPoint en Python avec Aspose.Slides for Python via Java. Personnalisez la largeur des lignes, les motifs de tirets, les couleurs et les pointes de flèche."
---
## **Vue d'ensemble**

Aspose.Slides for Python via Java vous permet de dessiner des lignes sur des diapositives PowerPoint et de les formater en Python. Les exemples ci-dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son trait et ses pointes de flèche modifient son apparence.

## **Créer une ligne simple**

Utilisez [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) avec [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) pour dessiner une ligne sur la première diapositive. La ligne commence à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s'étendre horizontalement vers la droite.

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

## **Créer une ligne à forme de flèche**

Utilisez [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) pour styliser la ligne et définir ses points d'extrémité indépendamment. Dans cet exemple, un petit ovale marque l'extrémité gauche et une longue pointe de flèche triangulaire pointe vers la droite. Le trait marron a une épaisseur de 10 points, avec une bande épaisse entre deux bandes fines et un motif tiret-point répété.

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

## **Comparer les largeurs des pointes de flèche**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) définit l'épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur définit sa taille le long de la ligne, et la largeur définit sa taille transversalement à la ligne. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) et [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) prennent chacun une taille relative prédéfinie parmi [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez formater. Avec `None`, le réglage de la largeur n'a aucun effet visible à cette extrémité.

Cet exemple trace quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes de flèche changent. La dernière ligne combine une pointe de départ étroite avec une pointe d'arrivée large.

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

De haut en bas, PowerPoint affiche deux pointes de flèche étroites, deux pointes de flèche moyennes, deux pointes de flèche larges, et une pointe de flèche gauche étroite associée à une pointe de flèche droite large.

![Quatre lignes horizontales d'épaisseur égale avec des largeurs de pointe de départ et d'arrivée différentes](arrowhead-widths.png)

## **FAQ**

**Comment faire en sorte qu'une ligne reste attachée aux formes lorsqu'elles se déplacent ?**

Utilisez un [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) et [attachez ses points d'extrémité aux formes](/slides/fr/python-java/connector/). Une ligne simple reste en place lorsque les formes se déplacent.

**Comment lire le format de ligne que PowerPoint affiche lorsqu'une ligne hérite des paramètres du thème ?**

Lisez les [propriétés effectives](/slides/fr/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) renvoie les paramètres de trait résolus, y compris les paramètres de remplissage effectifs.

**Puis-je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) pour [verrouiller le déplacement, le redimensionnement ou les deux](/slides/fr/python-java/applying-protection-to-presentation/).