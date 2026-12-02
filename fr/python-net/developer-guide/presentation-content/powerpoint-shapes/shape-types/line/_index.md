---
title: Ajouter des formes de ligne aux présentations en Python
linktitle: Ligne
type: docs
weight: 50
url: /fr/python-net/line/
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
- Python
- Aspose.Slides
description: "Ajoutez des lignes horizontales et des flèches aux diapositives PowerPoint en Python avec Aspose.Slides for Python via .NET. Personnalisez la largeur des lignes, les motifs de tirets, les couleurs et les pointes de flèche."
---
## **Aperçu**

Aspose.Slides for Python via .NET vous permet de dessiner des lignes sur des diapositives PowerPoint et de les formater en Python. Les exemples ci‑dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son contour et ses pointes de flèche modifient son apparence.

## **Créer une ligne simple**

Utilisez [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) avec [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) pour dessiner une ligne sur la première diapositive. La ligne commence à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s’étendre horizontalement vers la droite.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Créer une ligne en forme de flèche**

Utilisez [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) pour styliser la ligne et définir ses extrémités indépendamment. Dans cet exemple, un petit ovale marque l’extrémité gauche et une longue pointe de flèche triangulaire indique la direction vers la droite. Le contour bordeaux a une épaisseur de 10 points, avec une bande épaisse entre deux bandes fines et un motif point‑trait répété.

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

## **Comparer les largeurs des pointes de flèche**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) définit l’épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur fixe sa taille le long de la ligne et la largeur fixe sa taille perpendiculairement à la ligne. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) et [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) prennent chacun une taille relative prédéfinie dans [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/) : `NARROW`, `MEDIUM` ou `WIDE`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez formater. Avec `NONE`, le réglage de la largeur n’a aucun effet visible à cette extrémité.

Cet exemple dessine quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes varient. La dernière ligne combine une pointe de départ étroite avec une pointe d’arrivée large.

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

De haut en bas, PowerPoint montre deux pointes étroites, deux pointes moyennes, deux pointes larges, puis une pointe gauche étroite associée à une pointe droite large.

![Quatre lignes horizontales d’épaisseur égale avec des largeurs de pointes de départ et d’arrivée différentes](arrowhead-widths.png)

## **FAQ**

**Comment puis-je faire en sorte qu'une ligne reste attachée aux formes lorsqu'elles se déplacent ?**

Utilisez un [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) et [attach its endpoints to the shapes](/slides/fr/python-net/connector/). Une ligne simple reste en place lorsque les formes bougent.

**Comment puis‑je lire le formatage de la ligne que PowerPoint affiche lorsqu’une ligne hérite des paramètres du thème ?**

Lisez les [effective properties](/slides/fr/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) vous fournit les paramètres de contour résolus, et [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) vous fournit les paramètres de remplissage résolus.

**Puis‑je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) pour [lock movement, resizing, or both](/slides/fr/python-net/applying-protection-to-presentation/).