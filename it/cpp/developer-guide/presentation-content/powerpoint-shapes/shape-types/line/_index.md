---
title: Aggiungi forme di linea alle presentazioni in C++
linktitle: Linea
type: docs
weight: 50
url: /it/cpp/line/
keywords:
- linea
- crea linea
- aggiungi linea
- linea semplice
- configura linea
- personalizza linea
- stile tratteggio
- punta di freccia
- PowerPoint
- presentazione
- C++
- Aspose.Slides
description: "Aggiungi linee orizzontali e frecce alle diapositive PowerPoint in C++ con Aspose.Slides per C++. Personalizza spessore della linea, pattern di tratteggio, colori e punte delle frecce."
---
## **Panoramica**

Aspose.Slides per C++ consente di disegnare linee nelle diapositive PowerPoint e formattarle in C++. Gli esempi seguenti utilizzano la stessa linea orizzontale per mostrare come impostare la sua posizione e lunghezza e come il tratto e le punte delle frecce ne modificano l'aspetto.

## **Crea una Linea Semplice**

Usa [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) con [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) per disegnare una linea nella prima diapositiva. La linea inizia a 50 punti dal bordo sinistro e a 150 punti dalla parte superiore. Una larghezza di 300 punti e un'altezza pari a zero la fanno estendere orizzontalmente verso destra.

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

## **Crea una Linea a Forma di Freccia**

Usa [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) per stilizzare la linea e impostare i suoi estremi in modo indipendente. In questo esempio, un piccolo ovale segna l'estremità sinistra e una lunga freccia triangolare punta verso destra. Il tratto color marrone scuro è largo 10 punti, con una striscia spessa tra due strisce sottili e un pattern tratto‑punto ripetuto.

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

## **Confronta le Larghezze delle Punte delle Frecce**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) imposta lo spessore della linea in punti. A ciascuna estremità, lo stile della punta della freccia determina la forma, la lunghezza ne definisce la dimensione lungo la linea e la larghezza ne definisce la dimensione attraverso la linea. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) e [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) accettano ciascuna una dimensione relativa predefinita da [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleziona uno stile di punta di freccia visibile a ciascuna estremità che desideri formattare. Con `None`, l'impostazione della larghezza non ha alcun effetto visibile su quell'estremità.

Questo esempio disegna quattro linee da 6 punti con punte di freccia triangolari di lunghezza media. Solo le larghezze delle punte cambiano. L'ultima linea combina una punta iniziale stretta con una punta finale larga.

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

Dall'alto verso il basso, PowerPoint mostra due punte strette, due punte medie, due punte larghe e una punta sinistra stretta accoppiata a una punta destra larga.

![Quattro linee orizzontali di spessore uguale con diverse larghezze delle punte iniziali e finali](arrowhead-widths.png)

## **FAQ**

**Come posso fare in modo che una linea rimanga collegata alle forme quando vengono spostate?**

Usa un [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) e [collegare le sue estremità alle forme](/slides/it/cpp/connector/). Una linea semplice rimane al suo posto quando le forme si spostano.

**Come posso leggere la formattazione della linea che PowerPoint visualizza quando una linea eredita le impostazioni del tema?**

Leggi le [proprietà effettive](/slides/it/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) fornisce le impostazioni di tratto risolte, e [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) fornisce le impostazioni di riempimento risolte.

**Posso impedire agli utenti di spostare o ridimensionare una linea?**

Sì. Usa [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) per [bloccare spostamento, ridimensionamento o entrambi](/slides/it/cpp/applying-protection-to-presentation/).