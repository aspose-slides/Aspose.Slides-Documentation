---
title: Quản lý Chủ đề Trình chiếu trong PHP
linktitle: Chủ đề Trình chiếu
type: docs
weight: 10
url: /vi/php-java/presentation-theme/
keywords:
- chủ đề PowerPoint
- chủ đề trình chiếu
- chủ đề slide
- đặt chủ đề
- thay đổi chủ đề
- quản lý chủ đề
- chủ đề bên ngoài
- THMX
- màu chủ đề
- bảng màu bổ sung
- phông chủ đề
- kiểu chủ đề
- hiệu ứng chủ đề
- PowerPoint
- OpenDocument
- trình chiếu
- PHP
- Aspose.Slides
description: "Quản lý chủ đề trình chiếu trong Aspose.Slides cho PHP thông qua Java để tạo, tùy chỉnh và chuyển đổi các tệp PowerPoint với thương hiệu nhất quán."
---
## **Giới thiệu**

Một chủ đề trình chiếu xác định một tập hợp phối hợp gồm các màu, phông chữ, kiểu nền, tô màu, đường nét và hiệu ứng. Các đối tượng nhận thức chủ đề tham chiếu đến các định nghĩa chia sẻ này thay vì lưu trữ mỗi thuộc tính trực quan dưới dạng giá trị cố định, vì vậy việc thay đổi chủ đề có thể cập nhật nhiều đối tượng cùng một lúc.

Trong Aspose.Slides, chủ đề ở mức trình chiếu có sẵn thông qua [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/). Một trình chiếu cũng có thể chứa các ghi đè chủ đề ở các cấp thấp hơn. Một master có thể ghi đè chủ đề trình chiếu thông qua [MasterThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/masterthememanager/), trong khi một layout hoặc một slide riêng lẻ có thể ghi đè chủ đề kế thừa của nó thông qua [BaseOverrideThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/). Trong thực tiễn, chủ đề thực tế cho một slide được xác định qua chuỗi kế thừa này: chủ đề trình chiếu, ghi đè master, ghi đè layout và ghi đè slide.

![Các thành phần chủ đề: màu, phông chữ, kiểu nền và hiệu ứng](theme-constituents.png)

Các phần bên dưới hiển thị các quy trình làm việc với chủ đề phổ biến nhất: kiểm tra một chủ đề, thay đổi màu và phông chữ, sao chép hoặc áp dụng một chủ đề, cập nhật kiểu nền và hiệu ứng, và đọc các giá trị thực tế sau khi kế thừa và ghi đè đã được giải quyết.

## **Kiểm tra Chủ đề**

Đối tượng [MasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) cung cấp lược đồ màu, lược đồ phông và lược đồ định dạng của chủ đề thông qua [MasterTheme::getColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/), [MasterTheme::getFontScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) và [MasterTheme::getFormatScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/). Kiểm tra các bộ sưu tập này trước khi thay đổi chúng đặc biệt hữu ích khi một trình chiếu đến từ nguồn bên ngoài vì số lượng và nội dung của các mục style có thể khác nhau.

Ví dụ sau đọc các thuộc tính chủ đề chính và báo cáo có bao nhiêu kiểu nền, tô, đường và hiệu ứng được lưu trong chủ đề:

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $theme = $presentation->getMasterTheme();

    echo "Theme name: " . $theme->getName() . PHP_EOL;
    echo "Accent 1: " . $theme->getColorScheme()->getAccent1()->getColor() . PHP_EOL;
    echo "Major Latin font: " . $theme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Minor Latin font: " . $theme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Background fill styles: " . java_values($theme->getFormatScheme()->getBackgroundFillStyles()->size()) . PHP_EOL;
    echo "Fill styles: " . java_values($theme->getFormatScheme()->getFillStyles()->size()) . PHP_EOL;
    echo "Line styles: " . java_values($theme->getFormatScheme()->getLineStyles()->size()) . PHP_EOL;
    echo "Effect styles: " . java_values($theme->getFormatScheme()->getEffectStyles()->size()) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

Nếu một tệp sử dụng nhiều master, đừng giả định rằng mọi slide đều có cùng chủ đề thực tế. Kiểm tra master liên kết với slide, và sử dụng quy trình làm việc chủ đề thực tế được trình bày sau trong bài viết này khi có thể có các ghi đè layout hoặc slide.

### **Lấy Kiểu Tô và Đường Hiệu Quả cho Một Màu Cụ Thể**

Để so sánh các kiểu chủ đề mà không áp dụng chúng lên các hình, gọi [createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/#createThemeEffective) trên trình quản lý chủ đề của slide. Sử dụng `getFormatScheme` của chủ đề kết quả để gọi `getFillStyles` và `getLineStyles`.

Cả hai phương thức đều sử dụng `styleColor` để giải quyết các màu phụ thuộc vào giá trị đã cung cấp. Chủ đề có thể áp dụng các biến đổi để tạo các sắc thái nhẹ hơn hoặc đậm hơn. Các màu cố định có thể không thay đổi.

Ví dụ sau so sánh các kiểu tô và đường của chủ đề mặc định của một trình chiếu mới bằng màu đỏ và xanh lam.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->createThemeEffective();
    $scheme = $theme->getFormatScheme();

    foreach ([java("java.awt.Color")->RED, java("java.awt.Color")->BLUE] as $styleColor) {
        echo "Style color: " . $styleColor . PHP_EOL;

        $fillIterator = $scheme->getFillStyles($styleColor)->iterator();
        while (java_values($fillIterator->hasNext())) {
            $fill = $fillIterator->next();
            $fillType = java_values($fill->getFillType());
            echo "Fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }

        $lineIterator = $scheme->getLineStyles($styleColor)->iterator();
        while (java_values($lineIterator->hasNext())) {
            $line = $lineIterator->next();
            $fill = $line->getFillFormat();
            $fillType = java_values($fill->getFillType());
            echo "Line width: " . java_values($line->getWidth()) . " pt, fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Trong chủ đề mặc định, chuyển từ đỏ sang xanh lam làm thay đổi các màu tô đặc, màu dừng gradient và màu đường. Độ rộng đường vẫn giữ nguyên ở 0.75, 2 và 3 điểm. Các chủ đề khác có thể cho ra kết quả khác.

Các phương thức này kiểm tra các kiểu chủ đề thực tế mà không thay đổi chủ đề hoặc gán kiểu cho các hình. Định dạng cục bộ có thể ghi đè các kiểu đó. Để kiểm tra giao diện cuối cùng của một hình, xem [Shape Effective Properties](/slides/vi/php-java/shape-effective-properties/).

## **Thay đổi Màu Chủ đề**

Các tô, đường và văn bản nhận thức chủ đề có thể tham chiếu đến một màu logic từ liệt kê [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/). Khi bạn thay đổi mục tương ứng trong [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/), tất cả các đối tượng vẫn tham chiếu tới màu chủ đề đó sẽ được giải quyết dựa trên giá trị mới. Các đối tượng sử dụng màu RGB trực tiếp sẽ không bị thay đổi bởi cập nhật màu chủ đề.

Ví dụ toàn diện sau tạo một hình sử dụng `Accent4`, thay đổi màu `Accent4` của chủ đề thành màu đỏ, lưu trình chiếu, mở lại và in màu tô hiệu quả:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 100, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $shape->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $presentation->getMasterTheme()->getColorScheme()->getAccent4()->setColor(java("java.awt.Color")->RED);

    $presentation->save("theme-color.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$savedPresentation = new Presentation("theme-color.pptx");
try {
    $savedSlide = $savedPresentation->getSlides()->get_Item(0);

    $savedShape = $savedSlide->getShapes()->get_Item(0);
    $effectiveColor = $savedShape->getFillFormat()->getEffective()->getSolidFillColor();
    echo sprintf("Effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
} finally {
    $savedPresentation->dispose();
}
```

Vì hình chữ nhật vẫn liên kết với `Accent4`, màu hiển thị của nó trở thành đỏ sau khi chủ đề được thay đổi. Nếu bạn thay thế màu scheme bằng màu trực tiếp trên hình, các thay đổi sau này đối với `Accent4` sẽ không còn ảnh hưởng tới tô đó.

### **Sử dụng Màu từ Bảng Bổ Sung**

PowerPoint tạo các biến thể nhẹ hơn và đậm hơn từ một màu chủ đề bằng cách áp dụng các biến đổi màu. Aspose.Slides cung cấp các biến đổi này thông qua liệt kê [ColorTransformOperation](https://reference.aspose.com/slides/php-java/aspose.slides/colortransformoperation/).

![Các màu chủ đề chính và các màu nhẹ hơn, đậm hơn được tạo từ bảng bổ sung](additional-palette-colors.png)

**1** - Các màu chủ đề chính.

**2** - Các biến thể nhẹ hơn và đậm hơn được tạo từ các màu chủ đề chính.

Ví dụ sau tạo sáu hình chữ nhật dựa trên `Accent4`, áp dụng biến đổi độ sáng cho năm hình và lưu kết quả:

```php
use aspose\slides\ColorTransformOperation;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape1 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 50, 50);
    $shape1->getFillFormat()->setFillType(FillType::Solid);
    $shape1->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $shape2 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 70, 50, 50);
    $shape2->getFillFormat()->setFillType(FillType::Solid);
    $shape2->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.2);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.8);

    $shape3 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 130, 50, 50);
    $shape3->getFillFormat()->setFillType(FillType::Solid);
    $shape3->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.6);

    $shape4 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 190, 50, 50);
    $shape4->getFillFormat()->setFillType(FillType::Solid);
    $shape4->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.6);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.4);

    $shape5 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 250, 50, 50);
    $shape5->getFillFormat()->setFillType(FillType::Solid);
    $shape5->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape5->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.75);

    $shape6 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 310, 50, 50);
    $shape6->getFillFormat()->setFillType(FillType::Solid);
    $shape6->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape6->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.5);

    $presentation->save("theme-color-palette.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Các biến thể này vẫn dựa trên màu chủ đề. Nếu `Accent4` thay đổi sau này, các màu đã biến đổi sẽ được tính lại từ giá trị `Accent4` mới.

### **Ánh xạ Giá trị `SchemeColor` tới Các Vị Trí `ColorScheme`**

Liệt kê [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) sử dụng `Text1`, `Background1`, `Text2` và `Background2`, trong khi [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/) cung cấp các vị trí chủ đề tương tự dưới dạng `Dark1`, `Light1`, `Dark2` và `Light2`. Ánh xạ này cố định:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Đây là các tên thay thế cho cùng một vị trí chủ đề; chúng không phải là giá trị được chuyển đổi động từ dạng này sang dạng khác.

## **Thay đổi Phông Chủ đề**

Một lược đồ phông chủ đề chứa một bộ phông chính cho tiêu đề và một bộ phông phụ cho nội dung. Các phương thức [FontScheme::getMajor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) và [FontScheme::getMinor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) cung cấp các bộ này.

Các định danh phông chủ đề tương thích PowerPoint có thể được sử dụng trong định dạng văn bản:

* `+mn-lt` - Phông Body Latin (Phông phụ Latin)
* `+mj-lt` - Phông Heading Latin (Phông chính Latin)
* `+mn-ea` - Phông Body East Asian (Phông phụ East Asian)
* `+mj-ea` - Phông Heading East Asian (Phông chính East Asian)
* `+mn-cs` - Phông Body Complex Script (Phông phụ Complex Script)
* `+mj-cs` - Phông Heading Complex Script (Phông chính Complex Script)

Ví dụ sau tạo một tiêu đề sử dụng phông Latin chính và một dòng nội dung sử dụng phông Latin phụ. Sau đó thay đổi các phông chủ đề và lưu kết quả:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $heading = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 40, 500, 60);
    $heading->getTextFrame()->setText("Theme heading");
    $heading->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mj-lt"));

    $body = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 120, 500, 60);
    $body->getTextFrame()->setText("Theme body text");
    $body->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $presentation->getMasterTheme()->getFontScheme()->getMajor()->setLatinFont(new FontData("Aptos Display"));
    $presentation->getMasterTheme()->getFontScheme()->getMinor()->setLatinFont(new FontData("Arial"));

    $presentation->save("theme-fonts.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Tiêu đề tuân theo phông chính và nội dung tuân theo phông phụ. Văn bản có tên phông cụ thể thay vì định danh chủ đề sẽ không tự động chuyển khi lược đồ phông chủ đề thay đổi.

Các bộ phông chính và phụ cũng có thể chứa các ánh xạ phông cho từng hệ viết riêng, như Cyrillic, Arabic, Japanese, Georgian và Thaana. Để kiểm tra, thêm, thay thế hoặc xóa các ánh xạ này, xem [Script-Specific Theme Fonts](/slides/vi/php-java/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
Để biết thêm thông tin về phông trong trình chiếu, xem [PowerPoint Fonts](/slides/vi/php-java/powerpoint-fonts/).
{{% /alert %}}

### **Giải quyết Tham chiếu Phông Chủ đề**

Khi kiểm tra văn bản, [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) có thể trả về một tham chiếu chủ đề như `+mn-lt` thay vì tên họ phông. Gọi [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) với dữ liệu chủ đề thực tế thích hợp để giải quyết tham chiếu đó. Tiền tố `+mj` và `+mn` chọn bộ phông chính và phụ; hậu tố `-lt`, `-ea` và `-cs` chọn phông Latin, East Asian và Complex Script tương ứng.

Lấy chủ đề thực tế qua [Slide::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) trên đối tượng có chủ đề áp dụng cho văn bản được kiểm tra. Đối với văn bản thường trên một slide, gọi phương thức này trên slide để ngữ cảnh bao gồm chủ đề kế thừa của slide và các ghi đè cục bộ. Khi kiểm tra một layout hoặc master, sử dụng chủ đề thực tế riêng của chúng. Đừng giả định rằng chủ đề của master đầu tiên áp dụng cho mọi slide.

Ví dụ sau tạo một đoạn văn bản tham chiếu rõ ràng tới phông Latin phụ. Nó khởi tạo một lược đồ phông slide qua [OverrideTheme::initFontSchemeFromInherited](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) và đặt các họ phông Latin chính và phụ thành `Arial` và `Calibri`, khiến kết quả có thể tái tạo mà không cần tệp đầu vào.

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->getOverrideTheme();
    $theme->initFontSchemeFromInherited();
    $theme->getFontScheme()->getMajor()->setLatinFont(new FontData("Arial"));
    $theme->getFontScheme()->getMinor()->setLatinFont(new FontData("Calibri"));

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 60);
    $shape->getTextFrame()->setText("Text using the minor theme font");

    $portion = $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $font = $portion->getPortionFormat()->getLatinFont();
    $effectiveTheme = $slide->createThemeEffective();
    echo $font->getFontName() . " -> " . $font->getFontName($effectiveTheme) . PHP_EOL;

    $explicitFont = new FontData("Verdana");
    echo $explicitFont->getFontName() . " -> " . $explicitFont->getFontName($effectiveTheme) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

Kết quả là `+mn-lt -> Calibri` tiếp theo là `Verdana -> Verdana`. Tham chiếu đã lưu không thay đổi, trong khi tên họ phông cụ thể được trả về nguyên vẹn. Nếu đoạn văn bản sử dụng `+mj-lt`, nó sẽ giải quyết thành `Arial` trong chủ đề này.

Giải quyết một tham chiếu chủ đề xác định họ phông được chủ đề chỉ định. Nó không kiểm tra tính khả dụng của phông hoặc xác định tệp phông cuối cùng được sử dụng sau khi thay thế hoặc fallback glyph trong quá trình render. Xem [Font Selection Sequence](/slides/vi/php-java/font-selection-sequence/) và [Font Substitution](/slides/vi/php-java/font-substitution/) cho các bước riêng biệt đó.

## **Sao chép hoặc Áp dụng Chủ đề**

Các quy trình dưới đây giải quyết các vấn đề liên quan đến chủ đề khác nhau.

### **Áp dụng Chủ đề Ngoại vị cho Các Slide Phụ Thuộc vào Master**

Sử dụng [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) khi bạn có tệp chủ đề PowerPoint (`.thmx`) và muốn thay đổi kiểu dáng mọi slide phụ thuộc vào một master cụ thể. Chọn master từ bộ sưu tập [Presentation::getMasters](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) được biểu diễn bởi [MasterSlideCollection](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/), và truyền đường dẫn tệp chủ đề vào phương thức.

Phương thức thực hiện các thao tác sau:

1. Tạo một master slide mới dựa trên master đã chọn.
1. Áp dụng chủ đề ngoại vị vào master mới.
1. Gán master mới cho tất cả các slide trước đây phụ thuộc vào master đã chọn.
1. Trả về đối tượng [MasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) mới tạo.

Ví dụ sau áp dụng một chủ đề ngoại vị cho các slide phụ thuộc vào master đầu tiên và lưu trình chiếu:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $selectedMaster = $presentation->getMasters()->get_Item(0);
    $themedMaster = $selectedMaster->applyExternalThemeToDependingSlides("corporate-theme.thmx");

    echo "Created master: " . java_values($themedMaster->getName()) . PHP_EOL;

    $presentation->save("presentation-with-external-theme.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Một chủ đề không hợp lệ, bị hỏng hoặc không được hỗ trợ có thể gây ra [PptxReadException](https://reference.aspose.com/slides/php-java/aspose.slides/pptxreadexception/). Kiểm tra tính hợp lệ của đường dẫn do người dùng cung cấp, xử lý các lỗi truy cập hệ thống tệp, và lưu trình chiếu chỉ sau khi chủ đề đã được áp dụng thành công.

Chỉ các slide phụ thuộc vào master đã chọn mới được gán lại. Các slide liên kết với các master khác giữ nguyên master và chủ đề hiện tại. Các màu, phông, tô, đường, nền và hiệu ứng nhận thức chủ đề được giải quyết dựa trên chủ đề ngoại vị. Các màu, phông, tô và các định dạng rõ ràng được gán trực tiếp có thể không thay đổi. Các ghi đè ở mức layout và slide cũng có thể chiếm ưu thế so với các giá trị kế thừa từ master mới.

Chủ đề có thể tham chiếu tới các phông không có sẵn trong môi trường runtime. Để đảm bảo render và xuất đồng nhất, hãy cài đặt các phông cần thiết, cung cấp chúng qua [custom font sources](/slides/vi/php-java/custom-font/), hoặc cấu hình [font substitution](/slides/vi/php-java/font-substitution/).

Đây là một quy trình làm việc trực tiếp ở mức master: phương thức nhận đường dẫn tệp `.thmx` và không yêu cầu tạo thủ công các ghi đè chủ đề ở mức slide hoặc layout.

### **Áp dụng Các Chủ đề Ngoại vị Khác nhau trong Trình chiếu Nhiều Master**

Khi master liên quan không xác định trước, lấy nó từ một slide đại diện qua [Slide::getLayoutSlide](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) và [LayoutSlide::getMasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslide/). Lưu trữ các tham chiếu master gốc trước khi áp dụng bất kỳ chủ đề nào vì mỗi lần gọi sẽ tạo một master mới trong trình chiếu.

Ví dụ sau sử dụng các slide từ hai phần để xác định master của chúng và áp dụng một chủ đề ngoại vị khác nhau cho mỗi nhóm:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (java_values($presentation->getSlides()->size()) < 5) {
        echo "The presentation does not contain the expected representative slides." . PHP_EOL;
    } else {
        $firstGroupMaster = $presentation->getSlides()->get_Item(0)->getLayoutSlide()->getMasterSlide();
        $secondGroupMaster = $presentation->getSlides()->get_Item(4)->getLayoutSlide()->getMasterSlide();

        if (java_values($firstGroupMaster->getSlideId()) === java_values($secondGroupMaster->getSlideId())) {
            echo "The representative slides use the same master." . PHP_EOL;
        } else {
            $firstThemedMaster = $firstGroupMaster->applyExternalThemeToDependingSlides("blue-theme.thmx");
            $secondThemedMaster = $secondGroupMaster->applyExternalThemeToDependingSlides("green-theme.thmx");

            echo "First themed master: " . java_values($firstThemedMaster->getName()) . PHP_EOL;
            echo "Second themed master: " . java_values($secondThemedMaster->getName()) . PHP_EOL;

            $presentation->save("multi-master-with-external-themes.pptx", SaveFormat::Pptx);
        }
    }
} finally {
    $presentation->dispose();
}
```

Lần gọi đầu tiên chỉ ảnh hưởng tới các slide phụ thuộc vào `$firstGroupMaster`, và lần gọi thứ hai chỉ ảnh hưởng tới các slide phụ thuộc vào `$secondGroupMaster`. Các slide thuộc bất kỳ master nào khác sẽ không được thay đổi kiểu.

### **Bảo tồn Chủ đề Nguồn Khi Di chuyển Slides**

Nếu bạn muốn chuyển một slide sang trình chiếu khác và giữ nguyên thiết kế gốc, sao chép master nguồn vào trình chiếu đích bằng [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/), sau đó sao chép slide bằng [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/) và master đã sao chép. Thao tác này mang theo master, các layout và chủ đề liên quan cùng nhau.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $sourceSlide = $source->getSlides()->get_Item(0);

        $sourceMaster = $sourceSlide->getLayoutSlide()->getMasterSlide();
        $clonedMaster = $target->getMasters()->addClone($sourceMaster);

        $target->getSlides()->addClone($sourceSlide, $clonedMaster, true);

        $target->save("theme-preserved.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

Đây là quy trình được khuyên dùng khi slide nguồn phải trông giống hệt ở đích. Chỉ sao chép nội dung lên một master đích không liên quan có thể thay đổi các màu, phông, nền và hiệu ứng dựa trên chủ đề.

### **Áp dụng Giá trị Chủ đề cho Một Slide Đã Tồn tại**

Nếu slide đích phải giữ nguyên master và layout hiện tại, khởi tạo một ghi đè ở mức slide từ chủ đề nguồn. Các phương thức [OverrideTheme::initColorSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/), [OverrideTheme::initFontSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) và [OverrideTheme::initFormatSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) sao chép ba thành phần chính của chủ đề vào ghi đè.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);

        $overrideTheme = $targetSlide->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-slide.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

Điều này thay đổi chủ đề được sử dụng bởi slide đó mà không ảnh hưởng tới chủ đề mà các slide khác kế thừa. Để xóa ghi đè cục bộ và quay lại giá trị kế thừa, gọi [OverrideTheme::clear](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/).

### **Áp dụng Ghi đè Chủ đề cho Một Layout**

Một ghi đè ở mức layout áp dụng cho các slide sử dụng layout đó, trừ khi một slide cụ thể có ghi đè riêng. Các phương thức khởi tạo tương tự có thể được sử dụng qua [LayoutSlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslidethememanager/):

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);
        
        $overrideTheme = $targetSlide->getLayoutSlide()->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-layout.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

Sử dụng một chủ đề ở mức master hoặc trình chiếu khi nhiều layout và slide cần chia sẻ cùng một thiết kế cơ bản, sử dụng ghi đè layout khi một nhóm layout cần kiểu dáng khác nhau, và sử dụng ghi đè slide chỉ cho các ngoại lệ thực sự. Quá nhiều ghi đè ở mức slide khiến các thay đổi chủ đề toàn cục sau này khó dự đoán.

## **Cập nhật Kiểu Nền Chủ đề**

Các tô nền của chủ đề được lưu trong [FormatScheme::getBackgroundFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/). PowerPoint có thể hiển thị nhiều lựa chọn nền hơn so với số lượng định nghĩa tô thực tế được lưu trong bộ sưu tập này bởi vì UI có thể kết hợp các tô chủ đề với màu chủ đề và các tham chiếu style khác.

![Bộ sưu tập kiểu nền PowerPoint cho một chủ đề trình chiếu](presentation-design_8.png)

Trước khi sử dụng một kiểu nền, kiểm tra bộ sưu tập đã lưu và [Background::getStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/background/) hiện tại. Một chỉ mục kiểu `0` nghĩa là không có tô chủ đề; các giá trị dương là các tham chiếu kiểu nền chủ đề. Điều này khác với việc đánh số bộ sưu tập PHP trực tiếp, trong đó `get_Item(0)` là mục đầu tiên được lưu. Đừng giả định rằng mọi trình chiếu đều chứa cùng số lượng kiểu tô nền.

Ví dụ sau báo cáo số lượng tô nền có sẵn, gán một tham chiếu nền chủ đề cho master đầu tiên, và lưu trình chiếu:

```php
use aspose\slides\BackgroundType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("input.pptx");
try {
    $backgroundStyleCount = java_values($presentation->getMasterTheme()->getFormatScheme()->getBackgroundFillStyles()->size());
    echo "Background fill styles: " . $backgroundStyleCount . PHP_EOL;
    if ($backgroundStyleCount === 0) {
        throw new RuntimeException("The presentation theme does not contain background fill styles.");
    }

    $masterSlide = $presentation->getMasters()->get_Item(0);
    $masterSlide->getBackground()->setType(BackgroundType::Themed);
    $masterSlide->getBackground()->setStyleIndex(1);

    $presentation->save("theme-background.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Kết quả hiển thị phụ thuộc vào mục nhập chủ đề mà master tham chiếu và bất kỳ ghi đè nền nào ở mức layout hoặc slide. Nếu một slide sử dụng nền riêng, chỉ thay đổi nền master có thể không thay đổi slide đó. Sử dụng [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) khi bạn cần biết nền cuối cùng sau khi kế thừa đã được áp dụng.

{{% alert color="warning" title="Warning" %}}
Đừng xem chỉ mục kiểu như một chỉ mục bộ sưu tập bắt đầu từ 0. Ngoài ra, tránh mã hóa cứng một số kiểu từ một tệp và cho rằng nó sẽ có cùng giao diện trong tệp khác; các định nghĩa style chủ đề là riêng biệt cho mỗi trình chiếu.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
Đối với định dạng nền trực tiếp và kế thừa nền, xem [Presentation Background](/slides/vi/php-java/presentation-background/).
{{% /alert %}}

## **Cập nhật Hiệu ứng Chủ đề**

Một lược đồ định dạng chủ đề chứa các bộ sưu tập riêng biệt cho tô, đường và hiệu ứng được mở ra qua [FormatScheme::getFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/), [FormatScheme::getLineStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/), và [FormatScheme::getEffectStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/). Các chủ đề Office thường chứa ba mục style chính tương ứng với định dạng nhẹ, trung bình và mạnh, nhưng mã nên kiểm tra từng bộ sưu tập thay vì giả định một số lượng cố định.

![Hiệu ứng chủ đề nhẹ, trung bình và mạnh được áp dụng cho cùng một hình](presentation-design_10.png)

Khi truy cập các bộ sưu tập này trong PHP, chỉ mục bộ sưu tập bắt đầu từ 0: `get_Item(0)` là style đầu tiên được lưu và `get_Item(2)` là style thứ ba. Các chỉ số tham chiếu style của hình là một khái niệm riêng, được mở ra qua [ShapeStyle](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/). Thay đổi một style chủ đề ảnh hưởng tới các hình tham chiếu style đó; các hình với định dạng trực tiếp có thể không đổi.

Ví dụ sau kiểm tra sự tồn tại của các mục style cần thiết, thay đổi style đường đầu tiên, thay đổi style tô thứ ba, bật bóng ngoài trong style hiệu ứng thứ ba, và lưu kết quả:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    $formatScheme = $presentation->getMasterTheme()->getFormatScheme();
    if (java_values($formatScheme->getLineStyles()->size()) < 1 || java_values($formatScheme->getFillStyles()->size()) < 3 || java_values($formatScheme->getEffectStyles()->size()) < 3) {
        throw new RuntimeException("The theme does not contain the style entries required by this example.");
    }

    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->setFillType(FillType::Solid);
    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->RED);
    $formatScheme->getFillStyles()->get_Item(2)->setFillType(FillType::Solid);
    $formatScheme->getFillStyles()->get_Item(2)->getSolidFillColor()->setColor(new Java("java.awt.Color", 34, 139, 34));
    $effectFormat = $formatScheme->getEffectStyles()->get_Item(2)->getEffectFormat();
    $effectFormat->enableOuterShadowEffect();
    $effectFormat->getOuterShadowEffect()->setDistance(10.0);

    $presentation->save("theme-effects.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Đối với các hình tham chiếu các vị trí này, style đường đầu tiên của chủ đề trở nên đỏ, style tô thứ ba trở nên xanh rừng đặc, và style hiệu ứng thứ ba có bóng ngoài với khoảng cách 10 điểm. Kết quả hình ảnh cuối cùng vẫn phụ thuộc vào mỗi hình tham chiếu vị trí nào và liệu định dạng trực tiếp có ghi đè lên chủ đề hay không.

![Các style hiệu ứng chủ đề sau khi thay đổi đường, tô và cài đặt bóng](presentation-design_11.png)

## **Chọn Kiểu Tô và Đường Chủ đề cho Một Hình**

Một hình có thể chọn tô và viền độc lập qua [ShapeStyle::setFillStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setFillStyleIndex) và [ShapeStyle::setLineStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setLineStyleIndex). Đối với mỗi phương thức, chỉ mục `1` chọn mục đầu tiên trong bộ sưu tập chủ đề tương ứng (`get_Item(0)`), và chỉ mục `2` chọn mục thứ hai (`get_Item(1)`).

Ví dụ sau thiết lập hai kiểu tô (vàng và xanh trời) và hai kiểu đường (xanh đậm 6 pt và đỏ đậm 12 pt) trong chủ đề mặc định của một trình chiếu mới. Nó lưu slide ở ba giai đoạn để bạn có thể so sánh kết quả trong PowerPoint.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $styles = $presentation->getMasterTheme()->getFormatScheme();

    $goldFill = $styles->getFillStyles()->get_Item(0);
    $goldFill->setFillType(FillType::Solid);
    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 255, 215, 0));
    $blueFill = $styles->getFillStyles()->get_Item(1);
    $blueFill->setFillType(FillType::Solid);
    $blueFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 135, 206, 235));

    $thinLine = $styles->getLineStyles()->get_Item(0);
    $thinLine->getFillFormat()->setFillType(FillType::Solid);
    $thinLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 0, 0, 139));
    $thinLine->setWidth(6);
    $thickLine = $styles->getLineStyles()->get_Item(1);
    $thickLine->getFillFormat()->setFillType(FillType::Solid);
    $thickLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 139, 0, 0));
    $thickLine->setWidth(12);

    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();
    $left = $shapes->addAutoShape(ShapeType::Rectangle, 100, 205, 200, 130);
    $right = $shapes->addAutoShape(ShapeType::Rectangle, 420, 205, 200, 130);
    $left->getShapeStyle()->setFillStyleIndex(1);
    $right->getShapeStyle()->setFillStyleIndex(2);
    $left->getShapeStyle()->setLineStyleIndex(1);
    $right->getShapeStyle()->setLineStyleIndex(1);
    $presentation->save("01-initial.pptx", SaveFormat::Pptx);

    $right->getShapeStyle()->setLineStyleIndex(2);
    $presentation->save("02-line-changed.pptx", SaveFormat::Pptx);

    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 46, 139, 87));
    $presentation->save("03-theme-changed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Kiểu ban đầu | Thay đổi viền phải | Chỉnh sửa kiểu tô đầu tiên |
|:---:|:---:|:---:|
| ![Hình chữ nhật vàng và xanh trời với viền mỏng xanh đậm tương ứng](theme-style-initial.png) | ![Hình chữ nhật xanh trời giờ có viền dày đỏ đậm](theme-style-line-changed.png) | ![Hình chữ nhật bên trái giờ xanh và cả hai viền không thay đổi](theme-style-fill-changed.png) |

Chọn một kiểu đường khác chỉ thay đổi viền của hình bên phải. Chỉnh sửa kiểu tô đầu tiên của chủ đề cập nhật mọi hình sử dụng nó. Ở đây, chỉ hình chữ nhật bên trái chuyển sang màu xanh.

Trên một hình đã tồn tại, một màu tô địa phương, màu đường hoặc độ rộng đường có thể ghi đè phần đó của style chủ đề. Nếu việc thay đổi chỉ mục style không có hiệu ứng trực quan, kiểm tra [định dạng trực tiếp](/slides/vi/php-java/shape-formatting/) của hình.

## **Xác định Liệu Một Tô Đặc Rắn Hiệu Quả Có Sử Dụng Màu Chủ đề Hay Không**

Một tô có thể được lưu trực tiếp trên đối tượng hoặc kế thừa từ đoạn văn, layout, master, style chủ đề hoặc một cấp định dạng khác. Gọi [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) để giải quyết chuỗi này thành dữ liệu tô hiệu quả không thay đổi. Đầu tiên kiểm tra kết quả `getFillType`. Chỉ khi nó là `FillType::Solid` mới đọc các thuộc tính tô đặc.

Đối với tô đặc, `getSolidFillColor` trả về giá trị RGB cuối cùng sau khi kế thừa, tra cứu chủ đề và áp dụng các biến đổi màu. Phương thức `getSolidFillSchemeColor` trả về vị trí logic [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) tương ứng, chẳng hạn `Text1` hoặc `Accent6`. Giá trị `SchemeColor::NotDefined` nghĩa là tô đặc hiệu quả không dựa trên màu scheme. Trong quy trình mà các tô chỉ là màu chủ đề hoặc màu RGB trực tiếp, giá trị này xác định một tô RGB trực tiếp.

Đừng chỉ dựa vào giá trị địa phương [ColorFormat::getSchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/colorformat/) để phân loại một tô. Ví dụ, một đoạn văn bản có thể không có màu scheme được định nghĩa cục bộ, do đó giá trị địa phương là `NotDefined`, trong khi tô hiệu quả của nó kế thừa một màu chủ đề và giải quyết thành `Text1` hoặc `Accent6`. Ngược lại, `getSolidFillSchemeColor` cho biết vị trí logic nào tạo ra màu hiệu quả, nhưng không cho biết vị trí đó đến từ đối tượng, đoạn văn, layout, master hay cấp độ định dạng nào.

Ví dụ sau tải một trình chiếu, kiểm tra cả tô hình và tô đoạn văn bản, in mỗi giá trị RGB cuối cùng và scheme color liên quan, và đánh dấu các tô đặc sẽ không theo dõi thay đổi màu chủ đề:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SchemeColor;

$auditFill = function (string $objectName, $localFill): void {
    $effectiveFill = $localFill->getEffective();

    if (java_values($effectiveFill->getFillType()) != FillType::Solid) {
        echo $objectName . ": fill type = " . java_values($effectiveFill->getFillType()) . "; not a solid fill." . PHP_EOL;
        return;
    }

    $rgb = $effectiveFill->getSolidFillColor();
    $effectiveSchemeColor = java_values($effectiveFill->getSolidFillSchemeColor());
    $localSchemeColor = java_values($localFill->getSolidFillColor()->getSchemeColor());

    echo sprintf("%s: RGB = #%02X%02X%02X", $objectName, java_values($rgb->getRed()), java_values($rgb->getGreen()), java_values($rgb->getBlue())) . PHP_EOL;
    echo $objectName . ": local scheme = " . $localSchemeColor . ", effective scheme = " . $effectiveSchemeColor . PHP_EOL;

    if ($effectiveSchemeColor == SchemeColor::NotDefined) {
        echo $objectName . ": direct RGB or another non-scheme fill; audit as theme-independent." . PHP_EOL;
    } else {
        echo $objectName . ": theme-dependent through " . $effectiveSchemeColor . "." . PHP_EOL;
    }
};

$autoShapeClass = new JavaClass("com.aspose.slides.AutoShape");
$presentation = new Presentation("input.pptx");
try {
    $slideCount = java_values($presentation->getSlides()->size());
    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);

        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            $shapeName = "Slide " . ($slideIndex + 1) . ", shape " . ($shapeIndex + 1);
            $auditFill($shapeName, $shape->getFillFormat());

            if (java_instanceof($shape, $autoShapeClass)) {
                $paragraphCount = java_values($shape->getTextFrame()->getParagraphs()->getCount());
                for ($paragraphIndex = 0; $paragraphIndex < $paragraphCount; $paragraphIndex++) {
                    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item($paragraphIndex);

                    $portionCount = java_values($paragraph->getPortions()->getCount());
                    for ($portionIndex = 0; $portionIndex < $portionCount; $portionIndex++) {
                        $portion = $paragraph->getPortions()->get_Item($portionIndex);
                        $portionName = $shapeName . ", paragraph " . ($paragraphIndex + 1) . ", portion " . ($portionIndex + 1);
                        $auditFill($portionName, $portion->getPortionFormat()->getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Nhánh `NotDefined` cung cấp danh sách kiểm tra các tô đặc sẽ không phản hồi với các thay đổi trong các vị trí màu chủ đề. Xem xét các đối tượng này khi một trình chiếu phải tuân theo bảng màu thương hiệu mới. Giá trị RGB được báo vẫn cho thấy giao diện hiện tại, trong khi giá trị scheme giải thích liệu giao diện đó có liên quan đến chủ đề hay không.

Các đối tượng định dạng hiệu quả là ảnh chụp. Sau khi thay đổi chủ đề trình chiếu, một ghi đè chủ đề, hoặc bất kỳ định dạng kế thừa nào, gọi lại `getEffective` và đọc dữ liệu tô mới trước khi so sánh hoặc báo cáo màu.

## **Đọc Các Giá trị Chủ đề Hiệu Quả**

Các đối tượng chủ đề thô cho bạn biết những gì được định nghĩa ở một cấp độ nhất định. Các giá trị hiệu quả cho bạn biết slide hoặc hình thực sự sử dụng gì sau khi kế thừa và ghi đè cục bộ được giải quyết. Đối với một slide, gọi [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/). Đối với nền, sử dụng [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/), và đối với tô, sử dụng [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/).

Ví dụ sau đọc chủ đề hiệu quả, nền và tô của hình đầu tiên từ một slide:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $effectiveTheme = $slide->getThemeManager()->createThemeEffective();
    $effectiveBackground = $slide->getBackground()->getEffective();

    echo "Effective major Latin font: " . $effectiveTheme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective minor Latin font: " . $effectiveTheme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective background fill type: " . java_values($effectiveBackground->getFillFormat()->getFillType()) . PHP_EOL;

    if (java_values($slide->getShapes()->size()) > 0) {
        $effectiveFill = $slide->getShapes()->get_Item(0)->getFillFormat()->getEffective();
        echo "First shape effective fill type: " . java_values($effectiveFill->getFillType()) . PHP_EOL;
        if (java_values($effectiveFill->getFillType()) == FillType::Solid) {
            $effectiveColor = $effectiveFill->getSolidFillColor();
            echo sprintf("First shape effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

Sử dụng dữ liệu hiệu quả cho chẩn đoán render, xác thực và so sánh. Nếu bạn chỉ kiểm tra [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/), bạn có thể bỏ qua một master, layout, slide hoặc ghi đè hình thay đổi giao diện cuối cùng.

## **Câu hỏi thường gặp**

**Áp dụng một chủ đề ngoại vị có ảnh hưởng tới mọi slide trong trình chiếu không?**

Không. [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) chỉ gán lại các slide phụ thuộc vào master đã chọn. Các slide sử dụng các master khác giữ nguyên chủ đề hiện tại.

**Tôi có thể áp dụng một chủ đề cho một slide duy nhất mà không thay đổi master không?**

Có. Sử dụng [SlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/slidethememanager/) của slide và khởi tạo ghi đè chủ đề của nó. Thay đổi sẽ chỉ tồn tại trên slide đó; các slide khác tiếp tục kế thừa chủ đề hiện tại.

**Cách an toàn nhất để mang một chủ đề từ trình chiếu này sang trình chiếu khác là gì?**

Khi di chuyển một slide và giữ nguyên giao diện nguồn, sao chép master nguồn vào đích và sao chép slide với master đó bằng [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) và [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/). Điều này giữ nguyên master, các layout và chủ đề cùng nhau.

**Làm sao tôi có thể xem các giá trị hiệu quả sau khi kế thừa và ghi đè?**

Sử dụng [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) cho một slide hoặc layout theme và các phương thức dữ liệu hiệu quả tương ứng cho các đối tượng định dạng như [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) và [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/). Những API này trả về các giá trị đã được giải quyết sau khi áp dụng kế thừa và ghi đè.