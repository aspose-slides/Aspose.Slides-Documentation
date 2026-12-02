---
title: Thêm Hình Dáng Đường Vào Bản Trình Chiếu trong PHP
linktitle: Đường
type: docs
weight: 50
url: /vi/php-java/line/
aliases:
  - /vi/php-java/Line/
keywords:
- đường
- tạo đường
- thêm đường
- đường thẳng
- cấu hình đường
- tùy chỉnh đường
- kiểu gạch nối
- đầu mũi tên
- PowerPoint
- bản trình chiếu
- PHP
- Aspose.Slides
description: "Thêm các đường ngang và mũi tên vào các slide PowerPoint trong PHP bằng Aspose.Slides cho PHP thông qua Java. Tùy chỉnh độ rộng đường, mẫu gạch, màu sắc và đầu mũi tên."
---
## **Tổng quan**

Aspose.Slides cho PHP thông qua Java cho phép bạn vẽ các đường trên các slide PowerPoint và định dạng chúng trong PHP. Các ví dụ dưới đây sử dụng cùng một đường ngang để hiển thị cách đặt vị trí và độ dài của nó và cách nét vẽ và mũi tên thay đổi giao diện.

## **Tạo một Đường Thẳng Đơn**

Sử dụng [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) với [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) để vẽ một đường trên slide đầu tiên. Đường bắt đầu cách mép trái 50 điểm và cách mép trên 150 điểm. Chiều rộng 300 điểm và chiều cao bằng không khiến nó kéo dài ngang sang phải.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Tạo Đường Dạng Mũi Tên**

Sử dụng [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) để định dạng đường và đặt các điểm cuối một cách độc lập. Trong ví dụ này, một hình bầu dục ngắn đánh dấu đầu bên trái và một mũi tên tam giác dài chỉ về phía bên phải. Nét vẽ màu nâu sẫm có độ rộng 10 điểm, với một sọc dày nằm giữa hai sọc mỏng và một mẫu gạch‑chấm lặp lại.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **So sánh Độ rộng Mũi tên**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) thiết lập độ dày của đường tính bằng điểm. Ở mỗi đầu, kiểu mũi tên xác định hình dạng, độ dài đặt kích thước dọc theo đường, và độ rộng đặt kích thước ngang qua đường. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) và [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) mỗi cái nhận một kích thước tương đối được định sẵn từ [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, hoặc `Wide`. Chọn một kiểu mũi tên có thể nhìn thấy ở mỗi đầu mà bạn muốn định dạng. Với `None`, cài đặt độ rộng không có hiệu ứng hiển thị ở đầu đó.

Ví dụ này vẽ bốn đường 6 điểm với mũi tên tam giác độ dài trung bình. Chỉ độ rộng của mũi tên thay đổi. Đường cuối cùng kết hợp mũi tên bắt đầu hẹp với một mũi tên kết thúc rộng.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Từ trên xuống dưới, PowerPoint hiển thị hai mũi tên hẹp, hai mũi tên trung bình, hai mũi tên rộng, và một mũi tên trái hẹp kết hợp với một mũi tên phải rộng.

![Bốn đường ngang có độ dày bằng nhau với độ rộng mũi tên bắt đầu và kết thúc khác nhau](arrowhead-widths.png)

## **Câu hỏi thường gặp**

**Làm thế nào để tôi làm cho một đường vẫn gắn vào các hình khi chúng di chuyển?**

Sử dụng [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) và [gắn các điểm cuối của nó vào các hình](/slides/vi/php-java/connector/). Một đường thẳng đơn sẽ giữ nguyên vị trí khi các hình di chuyển.

**Làm sao tôi có thể đọc định dạng đường mà PowerPoint hiển thị khi một đường kế thừa cài đặt chủ đề?**

Đọc [các thuộc tính thực tế](/slides/vi/php-java/shape-effective-properties/). Gọi [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) trên định dạng đường để đọc các cài đặt nét đã được giải quyết, sau đó đọc định dạng tô màu của nó để lấy các cài đặt tô màu đã được giải quyết.

**Tôi có thể ngăn người dùng di chuyển hoặc thay đổi kích thước một đường không?**

Có. Sử dụng [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) để [khóa việc di chuyển, thay đổi kích thước, hoặc cả hai](/slides/vi/php-java/applying-protection-to-presentation/).