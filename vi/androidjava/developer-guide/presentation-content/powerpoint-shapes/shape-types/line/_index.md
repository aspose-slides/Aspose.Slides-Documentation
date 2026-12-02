---
title: Thêm các Hình Dòng vào Bản Trình Chiếu trên Android
linktitle: Dòng
type: docs
weight: 50
url: /vi/androidjava/line/
aliases:
  - /vi/androidjava/Line/
keywords:
- đường
- tạo đường
- thêm đường
- đường thẳng
- cấu hình đường
- tùy chỉnh đường
- kiểu gạch
- mũi tên
- PowerPoint
- bản trình chiếu
- Android
- Java
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trên Android bằng Aspose.Slides for Android via Java. Tùy chỉnh độ rộng của đường, mẫu gạch, màu sắc và mũi tên."
---
## **Overview**

Aspose.Slides for Android via Java cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng bằng Java. Các ví dụ dưới đây sử dụng cùng một đường ngang để minh họa cách đặt vị trí và độ dài, cũng như cách nét vẽ và mũi tên thay đổi diện mạo của nó.

## **Create a Plain Line**

Sử dụng [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) với [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách cạnh trái 50 điểm và cách cạnh trên 150 điểm. Chiều rộng 300 điểm và chiều cao bằng 0 khiến nó kéo dài theo chiều ngang sang bên phải.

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

## **Create an Arrow-Shaped Line**

Sử dụng [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) để định dạng đường và đặt các đầu một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một mũi tên tam giác dài chỉ về phía bên phải. Nét vẽ màu nâu đỏ rộng 10 điểm, với một dải dày nằm giữa hai dải mỏng và mẫu gạch‑chấm lặp lại.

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

## **Compare Arrowhead Widths**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) đặt độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu mũi tên quyết định hình dạng, độ dài xác định kích thước dọc theo đường, và độ rộng xác định kích thước ngang đường. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) và [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) mỗi cái nhận một kích thước tương đối được định sẵn từ [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu mũi tên có thể nhìn thấy ở mỗi đầu mà bạn muốn định dạng. Với `None`, cài đặt độ rộng không có tác động hiển thị ở đầu đó.

Ví dụ này vẽ bốn đường 6 điểm với mũi tên tam giác độ dài trung bình. Chỉ có độ rộng của mũi tên thay đổi. Đường cuối cùng kết hợp một mũi tên bắt đầu hẹp với một mũi tên kết thúc rộng.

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

Từ trên xuống dưới, PowerPoint hiển thị hai mũi tên hẹp, hai mũi tên trung bình, hai mũi tên rộng, và một mũi tên trái hẹp kết hợp với một mũi tên phải rộng.

![Bốn đường ngang có độ dày bằng nhau với các độ rộng mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **FAQ**

**Làm thế nào để tôi giữ cho một đường luôn gắn vào các hình khi chúng di chuyển?**

Sử dụng một [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) và [đính kèm các đầu của nó vào các hình](/slides/vi/androidjava/connector/). Một đường thẳng giữ nguyên vị trí khi các hình di chuyển.

**Làm thế nào để tôi đọc định dạng đường mà PowerPoint hiển thị khi một đường kế thừa cài đặt chủ đề?**

Đọc [các thuộc tính thực tế](/slides/vi/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) cung cấp cho bạn các thiết lập nét đã được giải quyết, và [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) cung cấp cho bạn các thiết lập tô đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/androidjava/applying-protection-to-presentation/).