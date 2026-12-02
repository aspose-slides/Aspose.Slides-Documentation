---
title: 在 C++ 中向簡報加入線條形狀
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/cpp/line/
keywords:
- 線條
- 建立線條
- 新增線條
- 純線條
- 設定線條
- 自訂線條
- 虛線樣式
- 箭頭
- PowerPoint
- 簡報
- C++
- Aspose.Slides
description: "在 C++ 中使用 Aspose.Slides for C++ 向 PowerPoint 投影片加入水平線條和箭頭。自訂線條寬度、虛線樣式、顏色與箭頭。"
---
## **概述**

Aspose.Slides for C++ 讓您在 PowerPoint 投影片上繪製線條並以 C++ 進行格式設定。下列範例使用相同的水平線來說明如何設定其位置與長度，以及其筆劃與箭頭端點如何改變外觀。

## **建立純線條**

使用 [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) 搭配 [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) 在第一張投影片上繪製線條。線條從左邊緣起算 50 點，從頂部起算 150 點。寬度為 300 點，高度為 0，讓它水平向右延伸。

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

## **建立帶箭頭的線條**

使用 [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) 來設定線條樣式並獨立設定其端點。在此範例中，左端以短橢圓標記，右端以長三角形箭頭指向右側。暗紅色筆劃寬度為 10 點，具有兩條細條之間的粗條，以及重複的虛線點線模式。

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

## **比較箭頭寬度**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) 設定線條的粗細（單位為點）。在每個端點，箭頭樣式決定形狀，長度決定沿線的大小，寬度決定橫跨線條的大小。  
[set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) 與 [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) 各自從 [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/) 取得預先定義的相對尺寸：`Narrow`、`Medium` 或 `Wide`。在每個要格式化的端點選擇可見的箭頭樣式。若設定為 `None`，寬度設定在該端不會產生可見效果。  

此範例繪製四條 6 點的線條，使用中等長度的三角形箭頭。僅更改箭頭寬度。最後一條線結合了窄的起始箭頭與寬的結束箭頭。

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

從上到下，PowerPoint 顯示兩個窄的箭頭、兩個中等的箭頭、兩個寬的箭頭，以及一個左側窄箭頭與右側寬箭頭的組合。

![四條等寬的水平線，具有不同的起始與結束箭頭寬度](arrowhead-widths.png)

## **常見問題**

**如何在形狀移動時保持線條附著？**

使用 [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) 並 [將其端點附加至形狀](/slides/zh-hant/cpp/connector/)。純線條在形狀移動時仍保持原位。

**如何讀取 PowerPoint 在線條繼承主題設定時所顯示的線條格式？**

閱讀 [有效屬性](/slides/zh-hant/cpp/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) 為您提供解析後的筆劃設定，而 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) 為您提供解析後的填充設定。

**我可以防止使用者移動或調整線條大小嗎？**

可以。使用 [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) 來 [鎖定移動、調整大小或兩者](/slides/zh-hant/cpp/applying-protection-to-presentation/)。