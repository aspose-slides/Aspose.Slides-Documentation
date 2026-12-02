---
title: Voeg lijnvormen toe aan presentaties in C++
linktitle: Lijn
type: docs
weight: 50
url: /nl/cpp/line/
keywords:
- lijn
- lijn maken
- lijn toevoegen
- eenvoudige lijn
- lijn configureren
- lijn aanpassen
- streepstijl
- pijlpunt
- PowerPoint
- presentatie
- C++
- Aspose.Slides
description: "Voeg horizontale lijnen en pijlen toe aan PowerPoint-dia's in C++ met Aspose.Slides for C++. Pas de lijndikte, streep-patronen, kleuren en pijlpuntjes aan."
---
## **Overzicht**

Aspose.Slides for C++ laat je lijnen tekenen op PowerPoint-dia's en ze formatteren in C++. De onderstaande voorbeelden gebruiken dezelfde horizontale lijn om te laten zien hoe de positie en lengte worden ingesteld en hoe de lijnstijl en pijlpuntjes het uiterlijk wijzigen.

## **Maak een eenvoudige lijn**

Gebruik [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) met [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) om een lijn te tekenen op de eerste dia. De lijn begint 50 punten vanaf de linkerrand en 150 punten vanaf de bovenkant. Een breedte van 300 punten en een hoogte van nul zorgt ervoor dat hij horizontaal naar rechts uitstrekt.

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

## **Maak een pijlvormige lijn**

Gebruik [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) om de lijn te stijlen en de eindpunten onafhankelijk in te stellen. In dit voorbeeld markeert een korte ovaal het linkereinde en wijst een lange driehoekige pijlpunt naar rechts. De bordeauxkleurige lijn is 10 punten breed, met een dikke streep tussen twee dunne strepen en een herhalend streep‑punt‑streep‑patroon.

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

## **Vergelijk pijlpuntbreedtes**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) stelt de dikte van de lijn in punten in. Aan elk uiteinde bepaalt de stijl van de pijlpunt de vorm, de lengte zet de grootte langs de lijn, en de breedte bepaalt de grootte over de lijn. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) en [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) nemen elk een vooraf gedefinieerde relatieve grootte uit [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` of `Wide`. Selecteer een zichtbare pijlpuntstijl aan elk uiteinde dat je wilt formatteren. Met `None` heeft de breedte‑instelling geen zichtbaar effect aan dat uiteinde.

Dit voorbeeld tekent vier lijnen van 6 punten met middellange driehoekige pijlpuntjes. Alleen de breedtes van de pijlpuntjes veranderen. De laatste lijn combineert een smalle startpijlpunt met een brede eindpijlpunt.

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

Van boven naar beneden toont PowerPoint twee smalle pijlpuntjes, twee medium pijlpuntjes, twee brede pijlpuntjes, en een smalle linkerpijlpunt gekoppeld aan een brede rechterpijlpunt.

![Vier horizontale lijnen met gelijke dikte en verschillende start- en eindpijlpuntbreedtes](arrowhead-widths.png)

## **Veelgestelde vragen**

**Hoe kan ik een lijn blijven koppelen aan vormen wanneer ze bewegen?**

Gebruik een [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) en [koppel de eindpunten aan de vormen](/slides/nl/cpp/connector/). Een eenvoudige lijn blijft op zijn plaats wanneer de vormen bewegen.

**Hoe kan ik de lijnopmaak lezen die PowerPoint weergeeft wanneer een lijn themainstellingen erft?**

Lees de [effectieve eigenschappen](/slides/nl/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) geeft je de uiteindelijke lijnstijlinstellingen, en [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) geeft je de uiteindelijke vulinstellingen.

**Kan ik voorkomen dat gebruikers een lijn verplaatsen of de grootte wijzigen?**

Ja. Gebruik [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) om [verplaatsing, groottewijziging of beide](/slides/nl/cpp/applying-protection-to-presentation/) te vergrendelen.