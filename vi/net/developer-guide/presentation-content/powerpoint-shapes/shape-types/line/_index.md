---
title: Thêm các hình dạng Đường vào Bài thuyết trình trong .NET
linktitle: Đường
type: docs
weight: 50
url: /vi/net/line/
aliases:
  - /vi/net/Line/
keywords:
- đường
- tạo đường
- thêm đường
- đường đơn giản
- cấu hình đường
- tùy chỉnh đường
- kiểu đường gạch
- đầu mũi tên
- PowerPoint
- bài thuyết trình
- .NET
- C#
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong C# với Aspose.Slides cho .NET. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và đầu mũi tên."
---
## **Tổng quan**

Aspose.Slides for .NET cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng trong C#. Các ví dụ dưới đây sử dụng cùng một đường ngang để minh họa cách đặt vị trí và độ dài của nó, cũng như cách nét vẽ và mũi tên thay đổi giao diện.

## **Tạo Đường Thẳng Đơn Giản**

Sử dụng [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) cùng với [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách mép trái 50 điểm và cách mép trên 150 điểm. Độ rộng 300 điểm và chiều cao bằng 0 khiến nó mở rộng ngang sang bên phải.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Tạo Đường Dạng Mũi Tên**

Sử dụng [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) để tạo kiểu cho đường và đặt các đầu điểm một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một mũi tên tam giác dài chỉ về phía bên phải. Đường viền màu đỏ thẫm có độ rộng 10 điểm, với một sọc dày nằm giữa hai sọc mỏng và mẫu gạch-dấu chấm lặp lại.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **So Sánh Độ Rộng Mũi Tên**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu mũi tên xác định hình dạng, độ dài đặt kích thước của nó dọc theo đường, và độ rộng đặt kích thước của nó ngang qua đường. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) và [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) mỗi cái nhận một kích thước tương đối đã định nghĩa trước từ [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu mũi tên có thể nhìn thấy ở mỗi đầu mà bạn muốn định dạng. Với `None`, thiết lập độ rộng không có hiệu ứng nhìn thấy ở đầu đó.

Ví dụ này vẽ bốn đường có độ dày 6 điểm với mũi tên tam giác có độ dài trung bình. Chỉ độ rộng của mũi tên thay đổi. Đường cuối cùng kết hợp một mũi tên bắt đầu hẹp với một mũi tên kết thúc rộng.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

Từ trên xuống dưới, PowerPoint hiển thị hai mũi tên hẹp, hai mũi tên trung bình, hai mũi tên rộng, và một mũi tên bên trái hẹp kết hợp với một mũi tên bên phải rộng.

![Bốn đường ngang có độ dày bằng nhau với các độ rộng mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **Câu Hỏi Thường Gặp**

**Làm thế nào để tôi giữ cho một đường gắn vào các hình khi chúng di chuyển?**

Sử dụng một [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) và [gắn các đầu điểm của nó vào các hình](/slides/vi/net/connector/). Một đường thẳng đơn giản sẽ giữ vị trí khi các hình di chuyển.

**Làm thế nào tôi có thể đọc định dạng đường mà PowerPoint hiển thị khi một đường kế thừa cài đặt chủ đề?**

Đọc [effective properties](/slides/vi/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) cung cấp cho bạn các cài đặt nét đã được giải quyết, và [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) cung cấp cho bạn các cài đặt tô đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/net/applying-protection-to-presentation/).