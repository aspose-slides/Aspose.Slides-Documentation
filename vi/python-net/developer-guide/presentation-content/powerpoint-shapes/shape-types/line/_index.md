---
title: "Thêm các Hình dạng Đường vào Bản trình chiếu trong Python"
linktitle: "Đường"
type: docs
weight: 50
url: /vi/python-net/line/
keywords:
- "đường"
- "tạo đường"
- "thêm đường"
- "đường thẳng đơn"
- "định dạng đường"
- "tùy chỉnh đường"
- "kiểu gạch đứt"
- "mũi tên"
- "PowerPoint"
- "bản trình chiếu"
- "Python"
- "Aspose.Slides"
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong Python bằng Aspose.Slides for Python via .NET. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và mũi tên."
---
## **Tổng quan**
Aspose.Slides for Python via .NET cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng trong Python. Các ví dụ dưới đây sử dụng cùng một đường ngang để hiển thị cách thiết lập vị trí và độ dài của nó và cách nét vẽ và mũi tên thay đổi giao diện.

## **Tạo Đường Thẳng Đơn**
Sử dụng [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) với [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách mép trái 50 điểm và cách mép trên 150 điểm. Độ rộng 300 điểm và chiều cao bằng không làm cho nó kéo dài theo chiều ngang sang phải.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Tạo Đường Dạng Mũi Tên**
Sử dụng [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) để định dạng đường và thiết lập các điểm cuối một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một mũi tên tam giác dài chỉ về phía bên phải. Đường viền màu nâu đỏ có độ rộng 10 điểm, với một dải dày nằm giữa hai dải mỏng và một mẫu dash-dot lặp lại.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **So sánh Độ Rộng Mũi Tên**
[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu mũi tên xác định hình dạng, độ dài đặt kích thước của nó dọc theo đường, và độ rộng đặt kích thước của nó ngang qua đường. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) và [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) mỗi cái lấy một kích thước tương đối được định trước từ [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM`, hoặc `WIDE`. Chọn một kiểu mũi tên có thể nhìn thấy ở mỗi đầu mà bạn muốn định dạng. Với `NONE`, cài đặt độ rộng không có tác dụng nhìn thấy ở đầu đó.

Ví dụ này vẽ bốn đường 6 điểm với mũi tên tam giác độ dài trung bình. Chỉ độ rộng của mũi tên thay đổi. Đường cuối cùng kết hợp một mũi tên bắt đầu hẹp với một mũi tên kết thúc rộng.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Từ trên xuống dưới, PowerPoint hiển thị hai mũi tên hẹp, hai mũi tên trung bình, hai mũi tên rộng, và một mũi tên trái hẹp kèm theo một mũi tên phải rộng.

![Bốn đường ngang có độ dày bằng nhau với các độ rộng mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **Câu hỏi thường gặp**
**Làm sao tôi có thể giữ cho một đường luôn gắn vào các hình khi chúng di chuyển?**
Sử dụng một [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) và [gắn các điểm cuối của nó vào các hình](/slides/vi/python-net/connector/). Một đường thẳng đơn sẽ giữ nguyên vị trí khi các hình di chuyển.

**Làm sao tôi có thể đọc định dạng đường mà PowerPoint hiển thị khi một đường kế thừa cài đặt theme?**
Đọc [các thuộc tính hiệu quả](/slides/vi/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) cung cấp cho bạn các cài đặt nét vẽ đã được giải quyết, và [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) cung cấp cho bạn các cài đặt đổ màu đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**
Đúng. Sử dụng [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/python-net/applying-protection-to-presentation/).