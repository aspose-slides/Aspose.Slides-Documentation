---
title: Thêm hình dạng Đường vào Bản trình chiếu trong Java
linktitle: Đường
type: docs
weight: 50
url: /vi/java/line/
aliases:
  - /vi/java/Line/
keywords:
- đường
- tạo đường
- thêm đường
- đường đơn
- cấu hình đường
- tùy chỉnh đường
- kiểu gạch
- đầu mũi tên
- PowerPoint
- bản trình chiếu
- Java
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong Java với Aspose.Slides for Java. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và đầu mũi tên."
---
## **Tổng quan**

Aspose.Slides for Java cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng bằng Java. Các ví dụ dưới đây sử dụng cùng một đường ngang để minh họa cách đặt vị trí và độ dài của nó cũng như cách nét vẽ và đầu mũi tên thay đổi giao diện.

## **Tạo Đường Thẳng Đơn Giản**

Sử dụng [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) với [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách lề trái 50 điểm và cách mép trên 150 điểm. Chiều rộng 300 điểm và chiều cao bằng không khiến nó kéo dài theo chiều ngang sang bên phải.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Tạo Đường Thẳng Dạng Mũi Tên**

Sử dụng [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) để định dạng đường và đặt các đầu điểm một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một đầu mũi tên tam giác dài chỉ về phía bên phải. Nét vẽ màu nâu đỏ có độ rộng 10 điểm, với một sọc dày nằm giữa hai sọc mỏng và mẫu gạch-dấu chấm lặp lại.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **So Sánh Độ Rộng Đầu Mũi Tên**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu đầu mũi tên xác định hình dạng, độ dài đặt kích thước dọc theo đường, và độ rộng đặt kích thước ngang qua đường. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) và [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) mỗi thứ nhận một kích thước tương đối được định sẵn từ [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu đầu mũi tên hiển thị ở mỗi đầu mà bạn muốn định dạng. Với `None`, cài đặt độ rộng sẽ không có hiệu ứng nhìn thấy được ở đầu đó.

Ví dụ này vẽ bốn đường có độ dày 6 điểm với đầu mũi tên tam giác độ dài trung bình. Chỉ độ rộng của đầu mũi tên thay đổi. Đường cuối cùng kết hợp một đầu mũi tên bắt đầu hẹp với một đầu mũi tên kết thúc rộng.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Từ trên xuống dưới, PowerPoint hiển thị hai đầu mũi tên hẹp, hai đầu mũi tên trung bình, hai đầu mũi tên rộng, và một đầu mũi tên bên trái hẹp kết hợp với một đầu mũi tên bên phải rộng.

![Bốn đường ngang có độ dày đồng đều với độ rộng đầu mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **FAQ**

**Làm sao để tôi giữ cho một đường thẳng gắn vào các hình dạng khi chúng di chuyển?**

Sử dụng một [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) và [đính các đầu của nó vào các hình dạng](/slides/vi/java/connector/). Một đường thẳng đơn giản sẽ ở yên vị trí khi các hình dạng di chuyển.

**Làm sao tôi có thể đọc định dạng đường mà PowerPoint hiển thị khi một đường thẳng kế thừa cài đặt chủ đề?**

Đọc các [thuộc tính hiệu lực](/slides/vi/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) cung cấp cho bạn các cài đặt nét đã được giải quyết, và [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) cung cấp cho bạn các cài đặt tô đầy đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/java/applying-protection-to-presentation/).