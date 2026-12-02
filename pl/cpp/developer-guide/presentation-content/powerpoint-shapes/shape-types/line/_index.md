---
title: Dodaj kształty linii do prezentacji w C++
linktitle: Linia
type: docs
weight: 50
url: /pl/cpp/line/
keywords:
- linia
- tworzenie linii
- dodawanie linii
- zwykła linia
- konfigurowanie linii
- dostosowywanie linii
- styl kreskowania
- grot strzałki
- PowerPoint
- prezentacja
- C++
- Aspose.Slides
description: "Dodaj poziome linie i strzałki do slajdów PowerPoint w C++ za pomocą Aspose.Slides for C++. Dostosuj szerokość linii, wzory kreskowania, kolory i groty strzałek."
---
## **Przegląd**

Aspose.Slides for C++ umożliwia rysowanie linii na slajdach PowerPoint i ich formatowanie w C++. Poniższe przykłady używają tej samej poziomej linii, aby pokazać, jak ustawia się jej pozycję i długość oraz jak jej obrys i końcówki strzałek zmieniają wygląd.

## **Utwórz prostą linię**

Użyj [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) z [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) , aby narysować linię na pierwszym slajdzie. Linia zaczyna się 50 punktów od lewej krawędzi i 150 punktów od góry. Szerokość 300 punktów i wysokość zero sprawiają, że rozciąga się poziomo w prawo.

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

## **Utwórz linię o kształcie strzałki**

Użyj [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) , aby sformatować linię i niezależnie ustawić jej końcowe punkty. W tym przykładzie krótkie owalne zaznaczenie oznacza lewy koniec, a długi trójkątny grot strzałki wskazuje w prawo. Obramowanie w kolorze bordo ma szerokość 10 punktów, z grubą kreską pomiędzy dwoma cienkimi kreskami i powtarzającym się wzorem kreska-kropka.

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

## **Porównaj szerokości grotów strzałek**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) ustawia grubość linii w punktach. Na każdym końcu styl grotu określa kształt, długość ustawia jego rozmiar wzdłuż linii, a szerokość ustawia jego rozmiar w poprzek linii. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) i [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) przyjmują zdefiniowany rozmiar względny z [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` lub `Wide`. Wybierz widoczny styl grotu na każdym końcu, który chcesz sformatować. Przy `None` ustawienie szerokości nie ma widocznego efektu na tym końcu.

Ten przykład rysuje cztery linie o grubości 6 punktów z trójkątnymi grotami o średniej długości. Zmieniają się jedynie szerokości grotów. Ostatnia linia łączy wąski grot początkowy z szerokim grotsem końcowym.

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

Od góry do dołu PowerPoint pokazuje dwa wąskie groty, dwa średnie groty, dwa szerokie groty oraz wąski grot po lewej stronie sparowany z szerokim grotem po prawej stronie.

![Cztery poziome linie o równej grubości z różnymi szerokościami grotów początkowych i końcowych](arrowhead-widths.png)

## **FAQ**

**Jak sprawić, aby linia pozostała przyłączona do kształtów, gdy się poruszają?**

Użyj [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) i [dołącz jej końcowe punkty do kształtów](/slides/pl/cpp/connector/). Prosta linia pozostaje na miejscu, gdy kształty się poruszają.

**Jak mogę odczytać formatowanie linii wyświetlane przez PowerPoint, gdy linia dziedziczy ustawienia motywu?**

Odczytaj [skuteczne właściwości](/slides/pl/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) dostarcza rozwiązane ustawienia obrysu, a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) dostarcza rozwiązane ustawienia wypełnienia.

**Czy mogę zapobiec przemieszczaniu lub zmianie rozmiaru linii przez użytkowników?**

Tak. Użyj [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) aby [zablokować ruch, zmianę rozmiaru lub oba](/slides/pl/cpp/applying-protection-to-presentation/).