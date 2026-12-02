---
title: 在 C++ 中向演示文稿添加线形状
linktitle: 线条
type: docs
weight: 50
url: /zh/cpp/line/
keywords:
- 线
- 创建线
- 添加线
- 普通线
- 配置线
- 自定义线
- 破折号样式
- 箭头
- PowerPoint
- 演示文稿
- C++
- Aspose.Slides
description: "使用 Aspose.Slides for C++ 在 PowerPoint 幻灯片中添加水平线和箭头。自定义线宽、虚线模式、颜色和箭头。"
---
## **概述**

Aspose.Slides for C++ 允许在 PowerPoint 幻灯片上绘制线条并使用 C++ 对其进行格式化。以下示例使用相同的水平线来演示如何设置其位置和长度，以及如何通过笔画和箭头形状改变外观。

## **创建普通线条**

使用 [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) 与 [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) 在第一张幻灯片上绘制线条。该线条左侧距离边缘 50 点，顶部距离 150 点。宽度为 300 点、高度为零，使其水平向右延伸。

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

## **创建带箭头的线条**

使用 [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) 为线条设置样式，并独立设置其端点。在本例中，左端使用短椭圆标记，右端使用长三角形箭头指向右侧。暗红色笔画宽度为 10 点，包含两条细线之间的一条粗线，并采用重复的点划线模式。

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

## **比较箭头宽度**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) 以点为单位设置线条的粗细。每个端点的箭头样式决定形状，长度决定沿线的大小，宽度决定横跨线条的大小。[set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) 和 [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) 均从 [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/) 中获取预定义的相对大小：`Narrow`、`Medium` 或 `Wide`。在每个端点选择要格式化的可见箭头样式。使用 `None` 时，宽度设置在该端点无可见效果。

此示例绘制了四条 6 点粗的线条，使用中等长度的三角形箭头。仅更改箭头宽度。最后一条线将窄起始箭头与宽结束箭头组合。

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

从上到下，PowerPoint 显示两个窄箭头、两个中等箭头、两个宽箭头，以及一个左窄右宽的箭头组合。

![四条等粗水平线，起始和结束箭头宽度不同](arrowhead-widths.png)

## **常见问题**

**如何在形状移动时保持线条与其连接？**

使用 [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) 并 [将其端点附加到形状](/slides/zh/cpp/connector/)。普通线条在形状移动时保持位置不变。

**当线条继承主题设置时，如何读取 PowerPoint 显示的线条格式？**

读取 [有效属性](/slides/zh/cpp/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) 提供解析后的笔画设置，[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) 提供解析后的填充设置。

**如何防止用户移动或调整线条大小？**

可以。使用 [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) 来 [锁定移动、调整大小或两者](/slides/zh/cpp/applying-protection-to-presentation/)。