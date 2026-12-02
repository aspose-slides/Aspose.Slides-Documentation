---
title: Ajouter des formes de ligne aux présentations en .NET
linktitle: Ligne
type: docs
weight: 50
url: /fr/net/line/
keywords:
- ligne
- créer une ligne
- ajouter une ligne
- ligne simple
- configurer une ligne
- personnaliser une ligne
- style de tiret
- pointe de flèche
- PowerPoint
- présentation
- .NET
- C#
- Aspose.Slides
description: "Ajoutez des lignes horizontales et des flèches aux diapositives PowerPoint en C# avec Aspose.Slides for .NET. Personnalisez la largeur de la ligne, les modèles de tirets, les couleurs et les pointes de flèche."
---
## **Aperçu**

Aspose.Slides for .NET vous permet de dessiner des lignes sur des diapositives PowerPoint et de les formater en C#. Les exemples ci‑dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son trait et ses pointes de flèche modifient son apparence.

## **Créer une ligne simple**

Utilisez [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) avec [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) pour dessiner une ligne sur la première diapositive. La ligne commence à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s’étendre horizontalement vers la droite.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Créer une ligne en forme de flèche**

Utilisez [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) pour styliser la ligne et définir ses points d’extrémité indépendamment. Dans cet exemple, un petit ovale marque l’extrémité gauche et une longue flèche triangulaire pointe vers la droite. Le trait marron a une largeur de 10 points, avec une bande épaisse entre deux bandes fines et un motif tiret‑point répété.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Comparer les largeurs des pointes de flèche**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) définit l’épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur définit sa taille le long de la ligne, et la largeur définit sa taille transverse. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) et [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) prennent chacune une taille relative prédéfinie dans [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez formater. Avec `None`, le réglage de largeur n’a aucun effet visible à cette extrémité.

Cet exemple dessine quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes de flèche changent. La dernière ligne combine une pointe de flèche de départ étroite avec une pointe de flèche de fin large.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

De haut en bas, PowerPoint affiche deux pointes de flèche étroites, deux pointes de flèche moyennes, deux pointes de flèche larges, et une pointe de flèche gauche étroite associée à une pointe de flèche droite large.

![Quatre lignes horizontales d’épaisseur égale avec des largeurs de pointes de départ et d’arrivée différentes](arrowhead-widths.png)

## **FAQ**

**Comment faire en sorte qu’une ligne reste attachée aux formes lorsqu’elles se déplacent ?**

Utilisez un [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) et [attachez ses points d’extrémité aux formes](/slides/fr/net/connector/). Une ligne simple reste en place lorsque les formes se déplacent.

**Comment lire le format de ligne que PowerPoint affiche lorsqu’une ligne hérite des paramètres du thème ?**

Lisez les [propriétés effectives](/slides/fr/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) vous fournit les paramètres de trait résolus, et [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) vous fournit les paramètres de remplissage résolus.

**Puis-je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) pour [verrouiller le déplacement, le redimensionnement ou les deux](/slides/fr/net/applying-protection-to-presentation/).