---
title: Ajouter des formes de ligne aux présentations en C++
linktitle: Ligne
type: docs
weight: 50
url: /fr/cpp/line/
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
- C++
- Aspose.Slides
description: "Ajoutez des lignes horizontales et des flèches aux diapositives PowerPoint en C++ avec Aspose.Slides for C++. Personnalisez la largeur des lignes, les motifs de tirets, les couleurs et les pointes de flèche."
---
## **Aperçu**

Aspose.Slides for C++ vous permet de dessiner des lignes sur des diapositives PowerPoint et de les formater en C++. Les exemples ci‑dessous utilisent la même ligne horizontale pour montrer comment sa position et sa longueur sont définies et comment son trait et ses pointes de flèche modifient son apparence.

## **Créer une ligne simple**

Utilisez [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) avec [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) pour dessiner une ligne sur la première diapositive. La ligne débute à 50 points du bord gauche et à 150 points du haut. Une largeur de 300 points et une hauteur de zéro la font s’étendre horizontalement vers la droite.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **Créer une ligne en forme de flèche**

Utilisez [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) pour styliser la ligne et définir ses extrémités indépendamment. Dans cet exemple, un petit ovale marque l’extrémité gauche et une longue pointe de flèche triangulaire pointe vers la droite. Le trait bordeaux a une largeur de 10 points, avec une bande épaisse entre deux bandes fines et un motif tiret‑point répété.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **Comparer les largeurs de pointe de flèche**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) définit l’épaisseur de la ligne en points. À chaque extrémité, le style de la pointe de flèche détermine la forme, la longueur définit sa taille le long de la ligne, et la largeur définit sa taille transversalement. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) et [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) prennent chacun une taille relative prédéfinie dans [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ou `Wide`. Sélectionnez un style de pointe de flèche visible à chaque extrémité que vous souhaitez formater. Avec `None`, le paramètre de largeur n’a aucun effet visible à cette extrémité.

Cet exemple trace quatre lignes de 6 points avec des pointes de flèche triangulaires de longueur moyenne. Seules les largeurs des pointes de flèche changent. La dernière ligne combine une pointe de départ étroite avec une pointe d’arrivée large.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

De haut en bas, PowerPoint affiche deux pointes de flèche étroites, deux pointes de flèche moyennes, deux pointes de flèche larges, et une pointe de flèche gauche étroite associée à une pointe de flèche droite large.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**Comment faire en sorte qu’une ligne reste attachée aux formes lorsqu’elles se déplacent ?**

Utilisez un [Connecteur](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) et [attachez ses extrémités aux formes](/slides/fr/cpp/connector/). Une ligne simple reste en place lorsque les formes se déplacent.

**Comment lire le format de ligne que PowerPoint affiche lorsqu’une ligne hérite des paramètres du thème ?**

Lisez les [propriétés effectives](/slides/fr/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) vous fournit les paramètres de trait résolus, et [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) vous fournit les paramètres de remplissage résolus.

**Puis-je empêcher les utilisateurs de déplacer ou de redimensionner une ligne ?**

Oui. Utilisez [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) pour [verrouiller le déplacement, le redimensionnement ou les deux](/slides/fr/cpp/applying-protection-to-presentation/).