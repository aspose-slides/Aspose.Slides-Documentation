---
title: Lägg till linjeformer i presentationer i C++
linktitle: Linje
type: docs
weight: 50
url: /sv/cpp/line/
keywords:
- linje
- skapa linje
- lägga till linje
- enkel linje
- konfigurera linje
- anpassa linje
- streckstil
- pilspets
- PowerPoint
- presentation
- C++
- Aspose.Slides
description: "Lägg till horisontella linjer och pilar i PowerPoint‑bilder i C++ med Aspose.Slides för C++. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides for C++ låter dig rita linjer på PowerPoint‑bilder och formatera dem i C++. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd ställs in samt hur dess linjeföring och pilspetsar ändrar dess utseende.

## **Skapa en enkel linje**

Använd [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) med [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) för att rita en linje på den första bilden. Linjen börjar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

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

## **Skapa en pilformad linje**

Använd [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) för att stilisera linjen och sätta dess ändpunkter oberoende. I det här exemplet markerar en kort oval den vänstra änden och en lång triangulär pilspets pekar åt höger. Den vinbruna linjeföringen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett upprepande streck‑punkt‑mönster.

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

## **Jämför bredd på pilspetsar**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) anger linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsens stil formen, längden anger dess storlek längs linjen och bredden anger dess storlek tvärs över linjen. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) och [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) tar var för sig en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil vid varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt på den änden.

Det här exemplet ritar fyra linjer på 6 punkter med triangulära pilspetsar av medellängd. Endast pilspetsarnas bredd förändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Från toppen till botten visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar samt en smal vänsterpilspets ihopparad med en bred högerpilspets.

![Fyra horisontella linjer med lika tjocklek men olika start- och slutpilspetsbredder](arrowhead-widths.png)

## **Vanliga frågor**

**Hur kan jag få en linje att förbli fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) och [fäst dess ändpunkter till formerna](/slides/sv/cpp/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa linjens formatering som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effektiva egenskaperna](/slides/sv/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) ger dig de lösta linjeföringsinställningarna, och [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) ger dig de lösta fyllningsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) för att [låsa rörelse, storleksändring eller båda](/slides/sv/cpp/applying-protection-to-presentation/).