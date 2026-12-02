---
title: Přidání tvarů čar do prezentací v C++
linktitle: Čára
type: docs
weight: 50
url: /cs/cpp/line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- jednoduchá čára
- nastavit čáru
- přizpůsobit čáru
- styl čárování
- hrot šipky
- PowerPoint
- prezentace
- C++
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky do snímků PowerPointu v C++ pomocí Aspose.Slides pro C++. Přizpůsobte šířku čáry, vzory čárek, barvy a hroty šipek."
---
## **Přehled**

Aspose.Slides for C++ vám umožňuje kreslit čáry na snímcích PowerPointu a formátovat je v C++. Níže uvedené příklady používají stejnou vodorovnou čáru k ukázce, jak se nastavuje její poloha a délka a jak její tah a šipky mění vzhled.

## **Vytvořit jednoduchou čáru**

Použijte [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) s [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) k nakreslení čáry na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního okraje. Šířka 300 bodů a výška nula způsobí, že se rozprostře horizontálně doprava.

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

## **Vytvořit čáru se šipkou**

Použijte [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) k stylování čáry a k nastavení jejích koncových bodů nezávisle. V tomto příkladu krátké oválové označení označuje levý konec a dlouhý trojúhelníkový hrot šipky směřuje doprava. Šedohnědý tah má šířku 10 bodů, s tlustým pruhom mezi dvěma tenkými pruhy a opakujícím se vzorem čerch a tečky.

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

## **Porovnat šířky hrotů šipek**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) nastavuje tloušťku čáry v bodech. Na každém konci určuje styl hrotu šipky tvar, délka nastavuje její velikost podél čáry a šířka její velikost napříč čárou. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) a [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) přijímají předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` nebo `Wide`. Vyberte viditelný styl hrotu šipky na každém konci, který chcete formátovat. S hodnotou `None` nemá nastavení šířky na daném konci žádný viditelný účinek.

Tento příklad vykresluje čtyři čáry o šířce 6 bodů s trojúhelníkovými hroty šipek střední délky. Mění se pouze šířky hrotů. Poslední čára kombinuje úzký počáteční hrot s širokým koncovým hrotem.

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

Odshora dolů PowerPoint zobrazuje dva úzké hroty, dva střední hroty, dva široké hroty a úzký levý hrot spárovaný se širokým pravým hrotem.

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových hrotů šipek](arrowhead-widths.png)

## **FAQ**

**Jak mohu zajistit, aby čára zůstala připojena k tvarům, když se pohybují?**

Použijte [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) a [attach its endpoints to the shapes](/slides/cs/cpp/connector/). Jednoduchá čára zůstane na místě, když se tvary pohybují.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Přečtěte [effective properties](/slides/cs/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) vám poskytne rozpoznaná nastavení tahu a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) vám poskytne rozpoznaná nastavení výplně.

**Mohu zabránit uživatelům v přesunu nebo změně velikosti čáry?**

Ano. Použijte [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) k [lock movement, resizing, or both](/slides/cs/cpp/applying-protection-to-presentation/).