---
title: Linienformen zu Präsentationen in C++ hinzufügen
linktitle: Linie
type: docs
weight: 50
url: /de/cpp/line/
keywords:
- Linie
- Linie erstellen
- Linie hinzufügen
- Einfache Linie
- Linie konfigurieren
- Linie anpassen
- Strichstil
- Pfeilspitze
- PowerPoint
- Präsentation
- C++
- Aspose.Slides
description: "Fügen Sie horizontale Linien und Pfeile zu PowerPoint-Folien in C++ mit Aspose.Slides für C++ hinzu. Passen Sie Linienbreite, Strichmuster, Farben und Pfeilspitzen an."
---
## **Übersicht**

Aspose.Slides für C++ ermöglicht das Zeichnen von Linien auf PowerPoint‑Folien und deren Formatierung in C++. Die nachstehenden Beispiele verwenden dieselbe horizontale Linie, um zu zeigen, wie Position und Länge festgelegt werden und wie die Kontur und die Pfeilspitzen ihr Aussehen verändern.

## **Einfache Linie erstellen**

Verwenden Sie [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) mit [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/), um eine Linie auf der ersten Folie zu zeichnen. Die Linie beginnt 50 Punkte vom linken Rand und 150 Punkte vom oberen Rand. Eine Breite von 300 Punkten und eine Höhe von Null lassen sie horizontal nach rechts verlaufen.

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

## **Eine pfeilförmige Linie erstellen**

Verwenden Sie [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/), um die Linie zu formatieren und ihre Endpunkte unabhängig festzulegen. In diesem Beispiel markiert ein kurzer Oval das linke Ende und eine lange dreieckige Pfeilspitze zeigt nach rechts. Die kastanienfarbene Kontur ist 10 Punkte breit, mit einem dicken Streifen zwischen zwei dünnen Streifen und einem wiederholten Strich‑Punkt‑Muster.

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

## **Pfeilspitzenbreiten vergleichen**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) legt die Dicke der Linie in Punkten fest. An jedem Ende bestimmt der Pfeilspitzenstil die Form, die Länge legt ihre Größe entlang der Linie fest und die Breite legt ihre Größe quer zur Linie fest. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) und [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) verwenden jeweils eine vordefinierte relative Größe aus [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` oder `Wide`. Wählen Sie einen sichtbaren Pfeilspitzenstil an jedem Ende, das Sie formatieren möchten. Bei `None` hat die Breiten‑Einstellung an diesem Ende keine sichtbare Auswirkung.

Dieses Beispiel zeichnet vier 6‑Punkte‑Linien mit mittellangen dreieckigen Pfeilspitzen. Nur die Breiten der Pfeilspitzen ändern sich. Die letzte Linie kombiniert eine schmale Ausgangspfeilspitze mit einer breiten Endpfeilspitze.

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

Von oben nach unten zeigt PowerPoint zwei schmale Pfeilspitzen, zwei mittlere Pfeilspitzen, zwei breite Pfeilspitzen und eine schmale linke Pfeilspitze, die mit einer breiten rechten Pfeilspitze gepaart ist.

![Vier horizontale Linien gleicher Dicke mit unterschiedlichen Anfangs‑ und Endpfeilspitzenbreiten](arrowhead-widths.png)

## **FAQ**

**Wie kann ich eine Linie an Formen befestigt lassen, wenn sie sich bewegen?**

Verwenden Sie einen [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) und [ihre Endpunkte an den Formen befestigen](/slides/de/cpp/connector/). Eine einfache Linie bleibt an Ort und Stelle, wenn sich die Formen bewegen.

**Wie kann ich die Linienformatierung auslesen, die PowerPoint anzeigt, wenn eine Linie Theme‑Einstellungen übernimmt?**

Lesen Sie die [effektiven Eigenschaften](/slides/de/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) gibt Ihnen die aufgelösten Kontureinstellungen, und [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) gibt Ihnen die aufgelösten Fülleinstellungen.

**Kann ich verhindern, dass Benutzer eine Linie verschieben oder die Größe ändern?**

Ja. Verwenden Sie [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) um [Bewegung, Größenänderung oder beides sperren](/slides/de/cpp/applying-protection-to-presentation/).