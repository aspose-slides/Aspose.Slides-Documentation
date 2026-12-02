---
title: C++에서 프레젠테이션에 선 모양 추가
linktitle: 선
type: docs
weight: 50
url: /ko/cpp/line/
keywords:
- 선
- 선 만들기
- 선 추가
- 평범한 선
- 선 구성
- 선 맞춤 설정
- 대시 스타일
- 화살표 머리
- PowerPoint
- 프레젠테이션
- C++
- Aspose.Slides
description: "Aspose.Slides for C++를 사용하여 C++에서 PowerPoint 슬라이드에 수평선과 화살표를 추가합니다. 선 너비, 대시 패턴, 색상 및 화살표 머리를 맞춤 설정합니다."
---
## **개요**

Aspose.Slides for C++를 사용하면 PowerPoint 슬라이드에 선을 그리고 C++에서 서식이 가능합니다. 아래 예제는 동일한 수평선을 사용하여 위치와 길이가 설정되는 방법과 스트로크 및 화살표 머리 모양이 외관을 어떻게 변경하는지 보여줍니다.

## **평범한 선 만들기**

첫 번째 슬라이드에 선을 그리려면 [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/)을 [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/)와 함께 사용합니다. 선은 왼쪽 가장자리에서 50포인트, 위쪽에서 150포인트 떨어진 위치에서 시작합니다. 폭이 300포인트이고 높이가 0이므로 오른쪽으로 수평으로 뻗습니다.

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

## **화살표 모양 선 만들기**

[get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/)을 사용하여 선의 스타일을 지정하고 양쪽 끝점을 별도로 설정합니다. 이 예제에서는 짧은 타원이 왼쪽 끝을 표시하고 긴 삼각형 화살표 머리가 오른쪽을 가리킵니다. 적갈색 스트로크는 10포인트 두께이며, 두 개의 얇은 띠 사이에 굵은 띠가 있고 점선-빗금 패턴이 반복됩니다.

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

## **화살표 머리 두께 비교**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/)은 선의 두께를 포인트 단위로 설정합니다. 각 끝에서는 화살표 머리 스타일이 모양을 결정하고, 길이가 선을 따라 크기를 정하며, 폭이 선에 수직으로 크기를 정합니다.  
[set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) 및 [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/)은 각각 [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/)에서 정의된 상대 크기인 `Narrow`, `Medium`, `Wide` 중 하나를 사용합니다. 포맷하려는 각 끝에서 보이는 화살표 머리 스타일을 선택하십시오. `None`을 사용하면 해당 끝에서 폭 설정이 보이지 않습니다.  

이 예제는 중간 길이의 삼각형 화살표 머리를 가진 6포인트 선 네 개를 그립니다. 화살표 머리의 폭만 변경됩니다. 마지막 선은 좁은 시작 화살표 머리와 넓은 끝 화살표 머리를 결합합니다.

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

위에서 아래로 PowerPoint는 두 개의 좁은 화살표 머리, 두 개의 중간 화살표 머리, 두 개의 넓은 화살표 머리, 그리고 좁은 왼쪽 화살표 머리와 넓은 오른쪽 화살표 머리를 보여줍니다.

![시작 및 끝 화살표 머리 폭이 다른 동일 두께의 네 개 수평선](arrowhead-widths.png)

## **FAQ**

**선이 이동할 때 도형에 붙어 있게 하려면 어떻게 해야 하나요?**  
[Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/)를 사용하고 [끝점을 도형에 연결](/slides/ko/cpp/connector/)을 수행합니다. 평범한 선은 도형이 이동해도 제자리에 유지됩니다.

**선이 테마 설정을 상속받을 때 PowerPoint가 표시하는 선 서식을 어떻게 읽을 수 있나요?**  
[효과적인 속성](/slides/ko/cpp/shape-effective-properties/)를 읽습니다. [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/)는 해결된 스트로크 설정을 제공하고, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/)는 해결된 채우기 설정을 제공합니다.

**사용자가 선을 이동하거나 크기를 조정하지 못하도록 할 수 있나요?**  
예. [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/)을 사용하여 [이동, 크기 조정 또는 둘 다 잠그기](/slides/ko/cpp/applying-protection-to-presentation/)을 수행합니다.