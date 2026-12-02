---
title: Vonal alakzatok hozzáadása prezentációkhoz C++-ban
linktitle: Vonal
type: docs
weight: 50
url: /hu/cpp/line/
keywords:
- vonal
- vonal létrehozása
- vonal hozzáadása
- egyszerű vonal
- vonal konfigurálása
- vonal testreszabása
- szaggatott stílus
- nyílfej
- PowerPoint
- prezentáció
- C++
- Aspose.Slides
description: "Vízszintes vonalakat és nyilakat adjon hozzá PowerPoint diákhoz C++-ban az Aspose.Slides for C++ segítségével. Testreszabhatja a vonal szélességét, a szaggatott mintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for C++ lehetővé teszi, hogy vonalakat rajzoljon a PowerPoint diákra, és formázza őket C++‑ban. Az alábbi példák ugyanazt a vízszintes vonalat használják, hogy bemutassák, hogyan állítható be a pozíciója és hossza, valamint hogyan változtatja meg a vonal megjelenését a körvonal és a nyílfejek.

## **Egyszerű vonal létrehozása**

Használja a [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) funkciót a [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) típussal, hogy vonalat rajzoljon az első diára. A vonal 50 ponttal a bal szegélytől és 150 ponttal a tetejétől indul. 300 pont szélesség és nulla magasság teszi lehetővé, hogy vízszintesen jobbra nyúljon.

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

## **Nyílszerű vonal létrehozása**

Használja a [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) metódust a vonal stilizálásához és a végpontok önálló beállításához. Ebben a példában egy rövid ovális jelöli a bal végét, és egy hosszú háromszög alakú nyílfej mutat jobbra. A bordó színű körvonal 10 pont széles, egy vastag csík található a két vékony csík között, és ismétlődő vonal-pont minta van.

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

## **Nyílfej szélességek összehasonlítása**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) állítja be a vonal vastagságát pontokban. Minden végén a nyílfej stílusa határozza meg a formát, a hossz a vonalon mért méretét, a szélesség pedig a vonalon keresztül mért méretét. A [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) és a [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) előre meghatározott relatív méretet vesznek a [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` vagy `Wide`. Válasszon látható nyílfej stílust minden végén, amelyet formázni szeretne. A `None` esetén a szélesség beállítás nem jár látható hatással az adott végén.

Ez a példa négy, 6 pont vastagságú vonalat rajzol közepes hosszú háromszög alakú nyílfejekkel. Csak a nyílfej szélessége változik. Az utolsó vonal egy keskeny kezdő nyílfejet egy széles befejező nyílfejjel kombinál.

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

Felülről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy keskeny bal nyílfejet egy széles jobb nyílfejjel párosítva mutat.

![Négy egyenlő vastagságú vízszintes vonal különböző kezdő és befejező nyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan tudom, hogy egy vonal a formákkal együtt maradjon, amikor azok mozognak?**

Használjon egy [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) elemet, és [csatlakoztassa a végeit a formákhoz](/slides/hu/cpp/connector/). Egy egyszerű vonal a helyén marad, amikor a formák mozognak.

**Hogyan olvashatom a vonal formázását, amelyet a PowerPoint jelenít meg, amikor a vonal örökli a témabeállításokat?**

Olvassa el a [effective properties](/slides/hu/cpp/shape-effective-properties/) oldal tartalmát. Az [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) megadja a feloldott körvonal beállításokat, és az [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) a feloldott kitöltési beállításokat.

**Megakadályozhatom, hogy a felhasználók mozgatják vagy átméretezzék a vonalat?**

Igen. Használja a [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) metódust, hogy [lezárja a mozgatást, átméretezést vagy mindkettőt](/slides/hu/cpp/applying-protection-to-presentation/).