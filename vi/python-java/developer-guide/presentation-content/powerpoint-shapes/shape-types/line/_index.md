---
title: Thêm các hình dạng Đường vào bản trình bày trong Python qua Java
linktitle: Đường
type: docs
weight: 50
url: /vi/python-java/line/
keywords:
- đường
- tạo đường
- thêm đường
- đường thẳng
- cấu hình đường
- tùy chỉnh đường
- kiểu gạch ngang
- mũi tên
- PowerPoint
- bản trình bày
- Python
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong Python bằng Aspose.Slides cho Python qua Java. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và mũi tên."
---
## **Tổng quan**

Aspose.Slides for Python qua Java cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng trong Python. Các ví dụ bên dưới sử dụng cùng một đường ngang để minh họa cách thiết lập vị trí và độ dài của nó cũng như cách nét vẽ và mũi tên thay đổi giao diện.

## **Tạo Đường thẳng Đơn giản**

Sử dụng [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) với [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách lề trái 50 điểm và cách trên 150 điểm. Độ rộng 300 điểm và chiều cao bằng 0 khiến nó kéo dài theo chiều ngang sang phải.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Tạo Đường thẳng Hình Mũi tên**

Sử dụng [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) để định dạng đường và đặt các đầu điểm một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một mũi tên tam giác dài chỉ về phía bên phải. Đường viền màu nâu đỏ có độ rộng 10 điểm, với một sọc dày nằm giữa hai sọc mỏng và mẫu gạch‑chấm lặp lại.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **So sánh Độ rộng Mũi tên**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu mũi tên xác định hình dạng, chiều dài đặt kích thước dọc theo đường, và độ rộng đặt kích thước ngang đường. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) và [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) mỗi đều nhận một kích thước tương đối được định sẵn từ [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu mũi tên có thể nhìn thấy ở mỗi đầu mà bạn muốn định dạng. Với `None`, thiết lập độ rộng không có ảnh hưởng nào nhìn thấy ở đầu đó.

Ví dụ này vẽ bốn đường có độ dày 6 điểm với các mũi tên tam giác độ dài trung bình. Chỉ độ rộng mũi tên được thay đổi. Đường cuối cùng kết hợp một mũi tên đầu mỏng với một mũi tên cuối rộng.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Từ trên xuống dưới, PowerPoint hiển thị hai mũi tên mỏng, hai mũi tên trung bình, hai mũi tên rộng, và một mũi tên bên trái mỏng kết hợp với một mũi tên bên phải rộng.

![Bốn đường ngang có độ dày đồng đều với các độ rộng mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **Câu hỏi thường gặp**

**Làm thế nào để một đường giữ được kết nối với các hình khi chúng di chuyển?**

Sử dụng một [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) và [gắn các đầu điểm của nó vào các hình](/slides/vi/python-java/connector/). Một đường thẳng đơn giản sẽ ở nguyên vị trí khi các hình di chuyển.

**Làm thế nào để tôi đọc định dạng đường mà PowerPoint hiển thị khi một đường kế thừa cài đặt chủ đề?**

Đọc [các thuộc tính hiệu quả](/slides/vi/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) trả về các thiết lập nét đã được xác định, bao gồm các thiết lập tô đầy hiệu quả.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/python-java/applying-protection-to-presentation/).