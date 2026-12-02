---
title: Thêm các hình dạng đường vào bản trình bày trong C++
linktitle: Đường
type: docs
weight: 50
url: /vi/cpp/line/
keywords:
- đường
- tạo đường
- thêm đường
- đường thẳng
- cấu hình đường
- tùy chỉnh đường
- kiểu gạch
- đầu mũi tên
- PowerPoint
- bản trình bày
- C++
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong C++ bằng Aspose.Slides cho C++. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và đầu mũi tên."
---
## **Tổng quan**

Aspose.Slides for C++ cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng trong C++. Các ví dụ dưới đây sử dụng cùng một đường ngang để minh họa cách đặt vị trí và độ dài cũng như cách nét vẽ và đầu mũi tên thay đổi ngoại hình của nó.

## **Tạo một Đường Thẳng Đơn**

Sử dụng [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) cùng với [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) để vẽ một đường trên slide đầu tiên. Đường bắt đầu 50 điểm cách mép trái và 150 điểm cách mép trên. Độ rộng 300 điểm và chiều cao bằng không làm cho nó mở rộng theo chiều ngang sang phải.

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

## **Tạo một Đường Dạng Mũi Tên**

Sử dụng [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) để định dạng đường và đặt các điểm cuối một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một đầu mũi tên tam giác dài chỉ về phía bên phải. Đường viền màu nâu đỏ có độ rộng 10 điểm, với một dải dày nằm giữa hai dải mỏng và mẫu gạch-dấu chấm lặp lại.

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

## **So sánh độ rộng đầu mũi tên**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu đầu mũi tên quyết định hình dạng, độ dài đặt kích thước dọc theo đường, và độ rộng đặt kích thước ngang qua đường. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) và [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) mỗi cái nhận một kích thước tương đối đã định nghĩa trước từ [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu đầu mũi tên có thể nhìn thấy ở mỗi đầu mà bạn muốn định dạng. Với `None`, thiết lập độ rộng không có hiệu quả nhìn thấy ở đầu đó.

Ví dụ này vẽ bốn đường 6 điểm với đầu mũi tên tam giác trung bình dài. Chỉ độ rộng của đầu mũi tên thay đổi. Đường cuối cùng kết hợp một đầu mũi tên đầu hẹp với một đầu mũi tên cuối rộng.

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

Từ trên xuống dưới, PowerPoint hiển thị hai đầu mũi tên hẹp, hai đầu mũi tên trung bình, hai đầu mũi tên rộng, và một đầu mũi tên bên trái hẹp kết hợp với một đầu mũi tên bên phải rộng.

![Bốn đường ngang có độ dày bằng nhau với các độ rộng đầu mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **Câu hỏi thường gặp**

**Làm thế nào để tôi có thể giữ một đường luôn gắn vào các hình dạng khi chúng di chuyển?**

Sử dụng một [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) và [đính kèm các đầu điểm của nó vào các hình dạng](/slides/vi/cpp/connector/). Một đường thẳng đơn sẽ giữ nguyên vị trí khi các hình dạng di chuyển.

**Làm thế nào tôi có thể đọc định dạng đường mà PowerPoint hiển thị khi một đường thừa kế cài đặt chủ đề?**

Đọc [các thuộc tính hiệu quả](/slides/vi/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) cung cấp cho bạn các cài đặt nét đã được giải quyết, và [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) cung cấp cho bạn các cài đặt tô đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) để [khóa di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/cpp/applying-protection-to-presentation/).