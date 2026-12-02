---
title: Thêm các hình đường vào bản trình chiếu trong JavaScript
linktitle: Đường
type: docs
weight: 50
url: /vi/nodejs-java/line/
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
- bản trình chiếu
- Node.js
- JavaScript
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong JavaScript bằng Aspose.Slides cho Node.js qua Java. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và đầu mũi tên."
---
## **Tổng quan**

Aspose.Slides for Node.js via Java cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng bằng JavaScript. Các ví dụ dưới đây sử dụng cùng một đường ngang để hiển thị cách đặt vị trí và độ dài của nó và cách nét vẽ và đầu mũi tên thay đổi giao diện.

## **Tạo một Đường Thẳng Đơn Giản**

Sử dụng [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) với [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách cạnh trái 50 điểm và cách mép trên 150 điểm. Độ rộng 300 điểm và chiều cao bằng không khiến nó kéo dài theo chiều ngang sang phải.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Tạo một Đường Hình Mũi Tên**

Sử dụng [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) để tạo kiểu cho đường và đặt các điểm cuối một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một đầu mũi tên tam giác dài chỉ về phía phải. Đường viền màu nâu đỏ rộng 10 điểm, với một sọc dày giữa hai sọc mỏng và mẫu gạch-dấu chấm lặp lại.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **So Sánh Độ Rộng Đầu Mũi Tên**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu đầu mũi tên quyết định hình dạng, độ dài đặt kích thước dọc theo đường, và độ rộng đặt kích thước ngang qua đường. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) và [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) mỗi cái lấy một kích thước tương đối đã định nghĩa trước từ [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu đầu mũi tên có thể hiển thị ở mỗi đầu mà bạn muốn định dạng. Với `None`, thiết lập độ rộng không có ảnh hưởng hiển thị ở đầu đó.

Ví dụ này vẽ bốn đường 6 điểm với đầu mũi tên tam giác chiều dài trung bình. Chỉ độ rộng của đầu mũi tên thay đổi. Đường cuối cùng kết hợp một đầu mũi tên bắt đầu hẹp với một đầu mũi tên kết thúc rộng.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Từ trên xuống dưới, PowerPoint hiển thị hai đầu mũi tên hẹp, hai đầu mũi tên trung bình, hai đầu mũi tên rộng, và một đầu mũi tên trái hẹp kết hợp với một đầu mũi tên phải rộng.

![Bốn đường ngang có độ dày bằng nhau với các độ rộng đầu mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **Câu hỏi thường gặp**

**Làm sao để một đường vẫn gắn vào các hình khi chúng di chuyển?**

Sử dụng một [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) và [gắn các điểm cuối của nó vào các hình](/slides/vi/nodejs-java/connector/). Một đường thẳng đơn giản sẽ giữ vị trí khi các hình di chuyển.

**Làm sao tôi có thể đọc định dạng đường mà PowerPoint hiển thị khi một đường thừa kế cài đặt chủ đề?**

Đọc các [các thuộc tính hiệu quả](/slides/vi/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) cung cấp cho bạn các cài đặt nét vẽ đã được giải quyết, và `LineFillFormatEffectiveData` cung cấp các cài đặt nền đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/nodejs-java/applying-protection-to-presentation/).