---
title: Quản lý Theme Bản Trình Chiếu PowerPoint trong Python
linktitle: Theme Trình chiếu
type: docs
weight: 10
url: /vi/python-net/presentation-theme/
keywords:
- theme PowerPoint
- theme bản trình chiếu
- theme slide
- đặt theme
- thay đổi theme
- quản lý theme
- theme bên ngoài
- THMX
- màu theme
- bảng màu bổ sung
- font theme
- style theme
- hiệu ứng theme
- PowerPoint
- OpenDocument
- bản trình chiếu
- Python
- Aspose.Slides
description: "Quản lý các theme bản trình chiếu trong Aspose.Slides cho Python qua .NET để tạo, tùy chỉnh và chuyển đổi các tệp PowerPoint với thương hiệu nhất quán."
---
## **Giới thiệu**

Một theme bản trình chiếu định nghĩa một tập hợp phối hợp các màu, phông chữ, kiểu nền, màu nền, đường nét và hiệu ứng. Các đối tượng nhận thức theme tham chiếu tới các định nghĩa chung này thay vì lưu trữ mỗi thuộc tính trực quan dưới dạng giá trị cố định, vì vậy việc thay đổi theme có thể cập nhật nhiều đối tượng cùng một lúc.

Trong Aspose.Slides, theme ở cấp độ bản trình chiếu có sẵn thông qua thuộc tính [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/). Một bản trình chiếu cũng có thể chứa các ghi đè theme ở các cấp thấp hơn. Một master có thể ghi đè theme bản trình chiếu thông qua [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/), một layout có thể ghi đè theme kế thừa của nó thông qua [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/), và một slide riêng lẻ cũng có thể làm điều tương tự. Trong thực tế, theme thực tế cho một slide được xác định qua chuỗi kế thừa này: theme bản trình chiếu, ghi đè master, ghi đè layout và ghi đè slide.

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

Các phần dưới đây trình bày các luồng công việc theme phổ biến nhất: kiểm tra một theme, thay đổi màu và phông chữ, sao chép hoặc áp dụng một theme, cập nhật các kiểu nền và hiệu ứng, và đọc các giá trị thực tế sau khi kế thừa và ghi đè đã được giải quyết.

## **Kiểm tra một Theme**

Đối tượng [MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) cung cấp các thuộc tính [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/), [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/), và [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/). Kiểm tra các bộ sưu tập này trước khi thay đổi chúng đặc biệt hữu ích khi một bản trình chiếu đến từ nguồn bên ngoài vì số lượng và nội dung của các mục kiểu có thể khác nhau.

Ví dụ sau đọc các thuộc tính theme chính và báo cáo có bao nhiêu kiểu nền, màu nền, đường và hiệu ứng được lưu trong theme:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    theme = presentation.master_theme

    print(f"Theme name: {theme.name}")
    print(f"Accent 1: {theme.color_scheme.accent1.color}")
    print(f"Major Latin font: {theme.font_scheme.major.latin_font.font_name}")
    print(f"Minor Latin font: {theme.font_scheme.minor.latin_font.font_name}")
    print(f"Background fill styles: {len(theme.format_scheme.background_fill_styles)}")
    print(f"Fill styles: {len(theme.format_scheme.fill_styles)}")
    print(f"Line styles: {len(theme.format_scheme.line_styles)}")
    print(f"Effect styles: {len(theme.format_scheme.effect_styles)}")
```

Nếu một tệp sử dụng nhiều master, đừng giả định rằng mọi slide đều có cùng theme thực tế. Kiểm tra master liên quan đến slide, và sử dụng luồng công việc theme‑hiệu quả được trình bày sau trong bài viết khi có khả năng tồn tại ghi đè layout hoặc slide.

### **Lấy Kiểu Đổ và Đường cho Một Màu Cụ Thể**

Để so sánh các kiểu theme mà không áp dụng chúng vào hình dạng, gọi [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) trên theme manager của slide. Sử dụng [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) của theme đã tạo để gọi [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) và [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/).

Cả hai phương thức đều sử dụng `style_color` để giải quyết các màu phụ thuộc vào giá trị được cung cấp. Theme có thể áp dụng các biến đổi để tạo ra các sắc thái nhẹ hơn hoặc tối hơn. Các màu cố định có thể giữ nguyên.

Ví dụ sau so sánh các kiểu đổ và đường của theme mặc định trong một bản trình chiếu mới bằng màu đỏ và xanh lam.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.create_theme_effective()
    scheme = theme.format_scheme

    color_type = type(presentation.master_theme.color_scheme.accent1.color)
    for style_color in (color_type.red, color_type.blue):
        print(f"Style color: {style_color.name}")

        for fill in scheme.get_fill_styles(style_color):
            print(f"Fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")

        for line in scheme.get_line_styles(style_color):
            fill = line.fill_format
            print(f"Line width: {line.width} pt, fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")
```

Trong theme mặc định, chuyển từ đỏ sang xanh lam thay đổi các màu đổ đặc, màu dừng gradient và màu đường. Độ dày đường vẫn giữ nguyên ở 0,75, 2 và 3 điểm. Các theme khác có thể cho ra kết quả khác.

Các phương thức này kiểm tra các kiểu theme hiệu quả mà không thay đổi theme hoặc gán kiểu cho hình dạng. Định dạng cục bộ có thể ghi đè các kiểu đó. Để kiểm tra vẻ ngoài cuối cùng của một hình dạng, xem [Shape Effective Properties](/slides/vi/python-net/shape-effective-properties/).

## **Thay Đổi Màu Theme**

Các màu đổ, đường và văn bản nhận thức theme có thể tham chiếu tới một màu logic trong liệt kê [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/). Khi bạn thay đổi mục tương ứng trong [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) của theme, tất cả các đối tượng vẫn tham chiếu tới màu theme đó sẽ được giải quyết dựa trên giá trị mới. Các đối tượng sử dụng màu RGB trực tiếp sẽ không bị thay đổi bởi cập nhật màu theme.

Ví dụ toàn diện sau tạo một hình dạng sử dụng `ACCENT4`, thay đổi màu `accent4` của theme thành màu đỏ, lưu bản trình chiếu, mở lại và in ra màu đổ thực tế:

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 100, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    presentation.master_theme.color_scheme.accent4.color = draw.Color.red

    presentation.save("theme-color.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("theme-color.pptx") as saved_presentation:
    saved_slide = saved_presentation.slides[0]
    saved_shape = saved_slide.shapes[0]
    effective_fill = saved_shape.fill_format.get_effective()
    print(f"Effective fill color: {effective_fill.solid_fill_color}")
```

Vì hình chữ nhật vẫn liên kết với `ACCENT4`, màu hiển thị của nó trở thành màu đỏ sau khi theme được thay đổi. Nếu bạn thay thế màu scheme bằng màu trực tiếp trên hình dạng, các thay đổi sau này đối với `accent4` sẽ không còn ảnh hưởng tới màu đổ đó.

### **Sử Dụng Màu Từ Bảng Màu Bổ Sung**

PowerPoint tạo các biến thể nhẹ hơn và tối hơn từ một màu theme bằng cách áp dụng các biến đổi màu. Aspose.Slides cung cấp các biến đổi này thông qua liệt kê [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/).

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** – Các màu theme chính.

**2** – Các biến thể nhẹ hơn và tối hơn được tạo từ các màu theme chính.

Ví dụ sau tạo sáu hình chữ nhật dựa trên `ACCENT4`, áp dụng các biến đổi ánh sáng cho năm trong số chúng, và lưu kết quả:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape1 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 50, 50)
    shape1.fill_format.fill_type = slides.FillType.SOLID
    shape1.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    shape2 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 70, 50, 50)
    shape2.fill_format.fill_type = slides.FillType.SOLID
    shape2.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.2)
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.8)

    shape3 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 130, 50, 50)
    shape3.fill_format.fill_type = slides.FillType.SOLID
    shape3.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.4)
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.6)

    shape4 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 190, 50, 50)
    shape4.fill_format.fill_type = slides.FillType.SOLID
    shape4.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.6)
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.4)

    shape5 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 250, 50, 50)
    shape5.fill_format.fill_type = slides.FillType.SOLID
    shape5.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape5.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.75)

    shape6 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 310, 50, 50)
    shape6.fill_format.fill_type = slides.FillType.SOLID
    shape6.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape6.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.5)

    presentation.save("theme-color-palette.pptx", slides.export.SaveFormat.PPTX)
```

Các biến thể này vẫn dựa trên màu theme. Nếu `accent4` thay đổi sau này, các màu đã biến đổi sẽ được tính lại từ giá trị `accent4` mới.

### **Ánh Xạ Giá Trị `SchemeColor` tới Các Ô `ColorScheme`**

Liệt kê [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) sử dụng `TEXT1`, `BACKGROUND1`, `TEXT2` và `BACKGROUND2`, trong khi [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) mở ra cùng các ô theme dưới dạng `dark1`, `light1`, `dark2` và `light2`. Ánh xạ là cố định:

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

Đây là các tên thay thế cho cùng các ô theme; chúng không phải là các giá trị được chuyển đổi động từ dạng này sang dạng kia.

## **Thay Đổi Phông Chữ Theme**

Một schema phông chữ theme chứa một bộ phông chữ chính cho tiêu đề và một bộ phụ cho nội dung chính. Các thuộc tính [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) và [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) cung cấp các bộ này.

Các định danh phông chữ theme tương thích PowerPoint có thể được sử dụng trong định dạng văn bản:

* `+mn-lt` – Phông chữ nội dung Latin (Minor Latin Font)
* `+mj-lt` – Phông chữ tiêu đề Latin (Major Latin Font)
* `+mn-ea` – Phông chữ nội dung Đông Á (Minor East Asian Font)
* `+mj-ea` – Phông chữ tiêu đề Đông Á (Major East Asian Font)
* `+mn-cs` – Phông chữ nội dung Script Phức Hợp (Minor Complex Script Font)
* `+mj-cs` – Phông chữ tiêu đề Script Phức Hợp (Major Complex Script Font)

Ví dụ sau tạo một tiêu đề sử dụng phông chữ Latin lớn và một dòng nội dung sử dụng phông chữ Latin phụ. Sau đó thay đổi các phông chữ theme và lưu kết quả:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    heading = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 500, 60)
    heading.text_frame.text = "Theme heading"
    heading.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mj-lt")

    body = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 120, 500, 60)
    body.text_frame.text = "Theme body text"
    body.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mn-lt")

    presentation.master_theme.font_scheme.major.latin_font = slides.FontData("Aptos Display")
    presentation.master_theme.font_scheme.minor.latin_font = slides.FontData("Arial")

    presentation.save("theme-fonts.pptx", slides.export.SaveFormat.PPTX)
```

Tiêu đề sẽ theo phông chữ lớn và nội dung sẽ theo phông chữ phụ. Văn bản có tên phông chữ cụ thể thay vì định danh theme sẽ không tự động chuyển khi schema phông chữ theme thay đổi.

Các bộ phông chữ lớn và phụ cũng có thể chứa các ánh xạ phông chữ cho các hệ thống viết riêng lẻ, chẳng hạn như Cyrillic, Arabic, Japanese, Georgian và Thaana. Để kiểm tra, thêm, thay thế hoặc xóa các ánh xạ này, xem [Script-Specific Theme Fonts](/slides/vi/python-net/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
Để biết thêm thông tin về phông chữ trong bản trình chiếu, xem [PowerPoint Fonts](/slides/vi/python-net/powerpoint-fonts/).
{{% /alert %}}

### **Giải Quyết Tham Chiếu Phông Chữ Theme**

Khi kiểm tra văn bản, [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) có thể chứa một tham chiếu theme như `+mn-lt` thay vì tên họ phông chữ. Gọi [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) với [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) thích hợp để giải quyết tham chiếu đó. Các tiền tố `+mj` và `+mn` chọn bộ phông chữ lớn và phụ; các hậu tố `-lt`, `-ea` và `-cs` chọn các phông chữ Latin, Đông Á và Script Phức Hợp tương ứng.

Lấy theme hiệu quả thông qua [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) trên đối tượng mà theme áp dụng cho văn bản được kiểm tra. Đối với văn bản thường trên một slide, dùng `slide.create_theme_effective` để ngữ cảnh bao gồm theme kế thừa của slide và các ghi đè cục bộ. Khi kiểm tra một layout hoặc master, dùng theme hiệu quả riêng của chúng. Đừng giả định rằng theme của master đầu tiên áp dụng cho mọi slide.

Ví dụ sau tạo một phần văn bản tham chiếu rõ ràng tới phông chữ Latin phụ. Nó khởi tạo một schema phông chữ slide thông qua [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) và đặt họ Latin lớn và phụ thành `Arial` và `Calibri`, làm cho kết quả có thể tái tạo mà không cần tệp đầu vào.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.override_theme
    theme.init_font_scheme_from_inherited()
    theme.font_scheme.major.latin_font = slides.FontData("Arial")
    theme.font_scheme.minor.latin_font = slides.FontData("Calibri")

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 60)
    shape.text_frame.text = "Text using the minor theme font"

    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.latin_font = slides.FontData("+mn-lt")

    font = portion.portion_format.latin_font
    effective_theme = slide.create_theme_effective()
    print(f"{font.font_name} -> {font.get_font_name(effective_theme)}")

    explicit_font = slides.FontData("Verdana")
    print(f"{explicit_font.font_name} -> {explicit_font.get_font_name(effective_theme)}")
```

Kết quả là `+mn-lt -> Calibri` tiếp theo là `Verdana -> Verdana`. Tham chiếu đã lưu vẫn không thay đổi, trong khi một tên họ cụ thể được trả về nguyên trạng. Nếu phần văn bản dùng `+mj-lt`, nó sẽ giải quyết thành `Arial` trong theme này.

Giải quyết một tham chiếu theme xác định họ phông chữ do theme chỉ định. Nó không kiểm tra tính khả dụng của phông chữ hoặc xác định tệp phông chữ cuối cùng được sử dụng sau khi thay thế hoặc fallback glyph trong quá trình render. Xem [Font Selection Sequence](/slides/vi/python-net/font-selection-sequence/) và [Font Substitution](/slides/vi/python-net/font-substitution/) để biết các bước riêng này.

## **Sao Chép hoặc Áp Dụng Một Theme**

Các luồng công việc bên dưới giải quyết các vấn đề liên quan đến theme khác nhau.

### **Áp Dụng Theme Bên Ngoài cho Các Slide Phụ Thuộc Vào Master**

Sử dụng [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) khi bạn có một tệp theme PowerPoint (`.thmx`) và muốn thay đổi kiểu dáng của mọi slide phụ thuộc vào một master cụ thể. Chọn master từ tập hợp [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)), và truyền đường dẫn tệp theme vào phương thức.

Phương thức thực hiện các thao tác sau:

1. Tạo một master slide mới dựa trên master đã chọn.
1. Áp dụng theme bên ngoài cho master mới.
1. Gán master mới cho tất cả các slide trước đây phụ thuộc vào master đã chọn.
1. Trả về [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) mới được tạo.

Ví dụ sau áp dụng theme bên ngoài cho các slide phụ thuộc vào master đầu tiên và lưu bản trình chiếu:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

Theme không hợp lệ, bị hỏng hoặc không được hỗ trợ có thể gây ra [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) hoặc một trong các lớp con liên quan đến định dạng. Xác thực các đường dẫn do người dùng cung cấp, xử lý các lỗi truy cập hệ thống tệp, và chỉ lưu bản trình chiếu sau khi theme đã được áp dụng thành công.

Chỉ những slide phụ thuộc vào master đã chọn mới được gán lại. Các slide liên kết với các master khác giữ nguyên master và theme hiện tại. Các màu, phông chữ, màu nền, đường và hiệu ứng nhận thức theme sẽ được giải quyết dựa trên theme bên ngoài. Các màu, phông chữ, màu nền và các định dạng explícit được gán trực tiếp có thể giữ nguyên. Các ghi đè ở cấp layout và slide cũng có thể có ưu tiên hơn các giá trị kế thừa từ master mới.

Theme có thể tham chiếu tới các phông chữ không có trong môi trường runtime. Để đảm bảo render và xuất đúng, hãy cài đặt các phông chữ cần thiết, cung cấp chúng qua [custom font sources](/slides/vi/python-net/custom-font/), hoặc cấu hình [font substitution](/slides/vi/python-net/font-substitution/).

Đây là một luồng công việc cấp master trực tiếp: phương thức nhận một đường dẫn tới tệp `.thmx` và không yêu cầu tạo thủ công các ghi đè theme ở cấp slide hoặc layout.

### **Áp Dụng Các Theme Bên Ngoài Khác Nhau trong Một Bản Trình Chiếu Đa Master**

Khi master liên quan không được biết trước, hãy lấy nó từ một slide đại diện thông qua [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) và [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/). Lưu lại các tham chiếu master gốc trước khi áp dụng bất kỳ theme nào vì mỗi lần gọi sẽ tạo một master mới trong bản trình chiếu.

Ví dụ sau sử dụng slide từ hai phần để xác định master và áp dụng một theme bên ngoài khác nhau cho mỗi nhóm:

```python
import aspose.slides as slides

with slides.Presentation("multi-master-presentation.pptx") as presentation:
    if len(presentation.slides) < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.slides[0].layout_slide.master_slide
        second_group_master = presentation.slides[4].layout_slide.master_slide

        if first_group_master.slide_id == second_group_master.slide_id:
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.apply_external_theme_to_depending_slides("blue-theme.thmx")
            second_themed_master = second_group_master.apply_external_theme_to_depending_slides("green-theme.thmx")

            print(f"First themed master: {first_themed_master.name}")
            print(f"Second themed master: {second_themed_master.name}")

            presentation.save("multi-master-with-external-themes.pptx", slides.export.SaveFormat.PPTX)
```

Lệnh gọi đầu tiên chỉ ảnh hưởng đến các slide phụ thuộc vào `first_group_master`, và lệnh gọi thứ hai chỉ ảnh hưởng đến các slide phụ thuộc vào `second_group_master`. Các slide thuộc bất kỳ master nào khác sẽ không được thay đổi kiểu.

### **Bảo Tồn Theme Nguồn Khi Di Chuyển Slide**

Nếu bạn muốn di chuyển một slide sang bản trình chiếu khác và giữ nguyên thiết kế gốc, sao chép master nguồn vào bản trình chiếu đích bằng [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/), sau đó sao chép slide bằng [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) và master đã sao chép. Điều này mang theo master, các layout của nó và theme liên quan cùng nhau.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        source_slide = source.slides[0]

        source_master = source_slide.layout_slide.master_slide
        cloned_master = target.masters.add_clone(source_master)
        target.slides.add_clone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", slides.export.SaveFormat.PPTX)
```

Đây là luồng công việc ưu tiên khi slide nguồn phải trông giống hệt ở đích. Chỉ sao chép nội dung lên một master đích không liên quan có thể làm thay đổi các màu, phông chữ, nền và hiệu ứng dựa vào theme.

### **Áp Dụng Giá Trị Theme cho Một Slide Đã Tồn Tại**

Nếu slide mục tiêu phải ở trên master và layout hiện tại, khởi tạo một ghi đè cấp slide từ theme nguồn. Các phương thức [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/), [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/), và [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) sao chép ba thành phần theme chính vào ghi đè.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]

        override_theme = target_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-slide.pptx", slides.export.SaveFormat.PPTX)
```

Điều này thay đổi theme được slide sử dụng mà không ảnh hưởng đến theme kế thừa của các slide khác. Để xóa ghi đè cục bộ và quay lại các giá trị kế thừa, gọi [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/).

### **Áp Dụng Ghi Đè Theme cho Một Layout**

Một ghi đè cấp layout áp dụng cho các slide sử dụng layout đó, trừ khi một slide cụ thể có ghi đè riêng. Các phương thức khởi tạo tương tự có thể được dùng qua [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/) của layout:

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]
        
        override_theme = target_slide.layout_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-layout.pptx", slides.export.SaveFormat.PPTX)
```

Sử dụng theme cấp master hoặc presentation khi nhiều layout và slide cần chia sẻ cùng một thiết kế cơ bản, sử dụng ghi đè layout khi một nhóm layout cần kiểu dáng khác, và chỉ dùng ghi đè slide cho các ngoại lệ thực sự. Quá nhiều ghi đè cấp slide sẽ làm cho các thay đổi theme toàn cục sau này khó dự đoán.

## **Cập Nhật Kiểu Nền Theme**

Các màu nền của theme được lưu trong [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/). PowerPoint có thể trình bày nhiều lựa chọn nền hơn so với số lượng định nghĩa màu nền thực tế trong bộ sưu tập này vì giao diện người dùng có thể kết hợp màu nền theme với màu theme và các tham chiếu kiểu khác.

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

Trước khi sử dụng một kiểu nền, hãy kiểm tra bộ sưu tập đã lưu và [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/) hiện tại. `style_index` dùng `0` cho không có màu nền theme; các giá trị dương là các tham chiếu kiểu nền theme. Điều này khác với việc đánh chỉ số một bộ sưu tập Python trực tiếp, trong đó `[0]` có nghĩa là mục đầu tiên được lưu. Đừng giả định rằng mọi bản trình chiếu đều chứa cùng số lượng kiểu nền.

Ví dụ sau báo cáo số lượng màu nền có sẵn, gán một tham chiếu nền theme cho master đầu tiên, và lưu bản trình chiếu:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:

    background_styles = presentation.master_theme.format_scheme.background_fill_styles
    print(f"Background fill styles: {len(background_styles)}")

    if len(background_styles) == 0:
        raise RuntimeError("The presentation theme does not contain background fill styles.")

    master_slide = presentation.masters[0]
    master_slide.background.type = slides.BackgroundType.THEMED
    master_slide.background.style_index = 1

    presentation.save("theme-background.pptx", slides.export.SaveFormat.PPTX)
```

Kết quả hiển thị phụ thuộc vào mục theme mà master tham chiếu và bất kỳ ghi đè nền nào ở cấp layout hoặc slide. Nếu một slide sử dụng nền riêng, việc chỉ thay đổi nền master có thể không thay đổi slide đó. Sử dụng [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) khi bạn cần biết nền cuối cùng sau khi đã áp dụng kế thừa.

{{% alert color="warning" title="Warning" %}}
Đừng coi `style_index` như một chỉ số bộ sưu tập dựa trên 0. Cũng tránh mã cứng một số kiểu từ một tệp và cho rằng nó sẽ có cùng giao diện trong tệp khác; các định nghĩa kiểu theme là riêng biệt cho mỗi bản trình chiếu.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
Đối với định dạng nền trực tiếp và kế thừa nền, xem [Presentation Background](/slides/vi/python-net/presentation-background/).
{{% /alert %}}

## **Cập Nhật Hiệu Ứng Theme**

Một schema định dạng theme chứa các bộ sưu tập riêng biệt [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/), [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/), và [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/). Các theme Office thường chứa ba mục kiểu chính tương ứng trực quan với định dạng subtle, moderate và intense, nhưng mã nên kiểm tra từng bộ sưu tập thay vì giả định có một số lượng cố định.

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

Khi truy cập các bộ sưu tập này trong Python, chỉ số bộ sưu tập bắt đầu từ 0: `[0]` là kiểu đầu tiên được lưu và `[2]` là kiểu thứ ba. Các chỉ số tham chiếu kiểu của hình dạng là một khái niệm riêng, được mở ra qua [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/). Thay đổi một kiểu theme sẽ ảnh hưởng tới các hình dạng tham chiếu tới kiểu theme đó; các hình dạng có định dạng trực tiếp có thể vẫn giữ nguyên.

Ví dụ sau kiểm tra tồn tại các mục kiểu cần thiết, thay đổi kiểu đường đầu tiên, thay đổi kiểu màu nền thứ ba, bật bóng ngoài trong kiểu hiệu ứng thứ ba, và lưu kết quả:

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("Subtle_Moderate_Intense.pptx") as presentation:
    format_scheme = presentation.master_theme.format_scheme
    if len(format_scheme.line_styles) < 1 or len(format_scheme.fill_styles) < 3 or len(format_scheme.effect_styles) < 3:
        raise RuntimeError("The theme does not contain the style entries required by this example.")

    format_scheme.line_styles[0].fill_format.fill_type = slides.FillType.SOLID
    format_scheme.line_styles[0].fill_format.solid_fill_color.color = draw.Color.red
    format_scheme.fill_styles[2].fill_type = slides.FillType.SOLID
    format_scheme.fill_styles[2].solid_fill_color.color = draw.Color.forest_green
    format_scheme.effect_styles[2].effect_format.enable_outer_shadow_effect()
    format_scheme.effect_styles[2].effect_format.outer_shadow_effect.distance = 10

    presentation.save("theme-effects.pptx", slides.export.SaveFormat.PPTX)
```

Đối với các hình dạng tham chiếu các ô này, kiểu đường theme đầu tiên trở thành màu đỏ, kiểu màu nền theme thứ ba trở thành màu xanh rừng đặc, và kiểu hiệu ứng thứ ba được thêm bóng ngoài với khoảng cách 10 điểm. Kết quả hình ảnh cuối cùng vẫn phụ thuộc vào các ô kiểu mà mỗi hình dạng tham chiếu và liệu định dạng trực tiếp có ghi đè theme hay không.

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **Chọn Kiểu Đổ và Đường Theme cho Một Hình Dạng**

Một hình dạng có thể chọn màu đổ và đường viền một cách độc lập qua [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) và [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/). Đối với cả hai thuộc tính, chỉ số `1` chọn mục đầu tiên trong bộ sưu tập theme tương ứng (`fill_styles[0]` hoặc `line_styles[0]`), và chỉ số `2` chọn mục thứ hai.

Ví dụ sau định nghĩa hai màu đổ (vàng và xanh trời) và hai đường viền (xanh đậm 6 pt và đỏ đậm 12 pt) trong theme mặc định của một bản trình chiếu mới. Nó lưu slide ở ba giai đoạn để bạn có thể so sánh kết quả trong PowerPoint.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    styles = presentation.master_theme.format_scheme

    gold_fill = styles.fill_styles[0]
    gold_fill.fill_type = slides.FillType.SOLID
    gold_fill.solid_fill_color.preset_color = slides.PresetColor.GOLD
    blue_fill = styles.fill_styles[1]
    blue_fill.fill_type = slides.FillType.SOLID
    blue_fill.solid_fill_color.preset_color = slides.PresetColor.SKY_BLUE

    thin_line = styles.line_styles[0]
    thin_line.fill_format.fill_type = slides.FillType.SOLID
    thin_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_BLUE
    thin_line.width = 6
    thick_line = styles.line_styles[1]
    thick_line.fill_format.fill_type = slides.FillType.SOLID
    thick_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_RED
    thick_line.width = 12

    shapes = presentation.slides[0].shapes
    left = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 205, 200, 130)
    right = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 420, 205, 200, 130)
    left.shape_style.fill_style_index = 1
    right.shape_style.fill_style_index = 2
    left.shape_style.line_style_index = 1
    right.shape_style.line_style_index = 1
    presentation.save("01-initial.pptx", slides.export.SaveFormat.PPTX)

    right.shape_style.line_style_index = 2
    presentation.save("02-line-changed.pptx", slides.export.SaveFormat.PPTX)

    gold_fill.solid_fill_color.preset_color = slides.PresetColor.SEA_GREEN
    presentation.save("03-theme-changed.pptx", slides.export.SaveFormat.PPTX)
```

| Kiểu ban đầu | Thay đổi đường viền bên phải | Chỉnh sửa kiểu nền theme đầu tiên |
|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) |

Chọn một kiểu đường khác sẽ chỉ thay đổi đường viền của hình chữ nhật bên phải. Chỉnh sửa kiểu nền theme đầu tiên sẽ cập nhật mọi hình dạng sử dụng nó. Ở đây, chỉ hình chữ nhật bên trái chuyển sang màu xanh lá.

Trên một hình dạng hiện có, một màu đổ cục bộ, màu đường hoặc độ dày đường có thể ghi đè phần đó của kiểu theme. Nếu việc thay đổi chỉ số kiểu không có hiệu ứng nào, hãy kiểm tra [định dạng trực tiếp](/slides/vi/python-net/shape-formatting/) của hình dạng.

## **Xác Định Liệu Một Đổ Đặc Sắc Hiệu Quả Có Sử Dụng Màu Theme Không**

Một màu đổ có thể được lưu trực tiếp trên một đối tượng hoặc kế thừa từ đoạn văn, layout, master, kiểu theme hoặc một mức định dạng khác. Gọi [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) để giải quyết chuỗi phân cấp này thành [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/) bất biến. Đầu tiên kiểm tra [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/). Chỉ khi nó là `FillType.SOLID` thì mới đọc các thuộc tính đổ đặc.

Đối với một đổ đặc, [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) trả về giá trị RGB cuối cùng sau khi kế thừa, tra cứu theme và áp dụng các biến đổi màu. [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) trả về ô [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) logic tương ứng, chẳng hạn `TEXT1` hoặc `ACCENT6`. Giá trị `SchemeColor.NOT_DEFINED` có nghĩa là đổ đặc hiệu quả không dựa trên màu scheme. Trong một luồng công việc nơi các đổ chỉ là màu theme hoặc màu RGB trực tiếp, giá trị này xác định một đổ RGB trực tiếp.

Đừng chỉ dùng giá trị [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) cục bộ để phân loại một đổ. Ví dụ, một phần văn bản có thể không có màu scheme được định nghĩa cục bộ, do đó giá trị cục bộ là `NOT_DEFINED`, trong khi đổ thực tế của nó kế thừa một màu theme và giải quyết thành `TEXT1` hoặc `ACCENT6`. Ngược lại, `solid_fill_scheme_color` cho bạn biết ô theme logic nào đã tạo ra màu thực tế, nhưng không cho biết ô đó đến từ đối tượng, đoạn văn, layout, master hay mức phân cấp nào khác.

Ví dụ sau tải một bản trình chiếu, kiểm tra cả màu đổ của hình dạng và phần văn bản, in từng giá trị RGB cuối cùng và ô scheme tương ứng, và đánh dấu các đổ đặc sẽ không theo dõi thay đổi màu theme:

```python
import aspose.slides as slides


def audit_fill(object_name, local_fill):
    effective_fill = local_fill.get_effective()

    if effective_fill.fill_type != slides.FillType.SOLID:
        print(f"{object_name}: fill type = {effective_fill.fill_type}; not a solid fill.")
        return

    rgb = effective_fill.solid_fill_color
    effective_scheme_color = effective_fill.solid_fill_scheme_color
    local_scheme_color = local_fill.solid_fill_color.scheme_color

    print(f"{object_name}: RGB = #{rgb.r:02X}{rgb.g:02X}{rgb.b:02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")

    if effective_scheme_color == slides.SchemeColor.NOT_DEFINED:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


with slides.Presentation("input.pptx") as presentation:
    for slide_index, slide in enumerate(presentation.slides):
        for shape_index, shape in enumerate(slide.shapes):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.fill_format)

            if isinstance(shape, slides.AutoShape):
                for paragraph_index, paragraph in enumerate(shape.text_frame.paragraphs):
                    for portion_index, portion in enumerate(paragraph.portions):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.portion_format.fill_format)
```

Nhánh `NOT_DEFINED` cung cấp danh sách kiểm tra các đổ đặc sẽ không phản hồi với các thay đổi trong các ô màu theme. Xem lại các đối tượng này khi bản trình chiếu phải tuân theo bảng màu thương hiệu mới. Giá trị RGB được báo vẫn hiển thị hình ảnh hiện tại, trong khi giá trị scheme giải thích liệu hình ảnh đó có liên kết với theme hay không.

Các đối tượng định dạng‑hiệu quả là ảnh chụp nhanh. Sau khi thay đổi theme bản trình chiếu, một ghi đè theme, hoặc bất kỳ định dạng kế thừa nào, gọi lại `get_effective` và đọc một đối tượng `IFillFormatEffectiveData` mới trước khi so sánh hoặc báo cáo màu.

## **Đọc Các Giá Trị Theme Hiệu Quả**

Các đối tượng theme thô cho bạn biết gì đã được định nghĩa ở một cấp độ cụ thể. Các giá trị hiệu quả cho bạn biết slide hoặc hình dạng thực tế sử dụng gì sau khi kế thừa và ghi đè cục bộ đã được giải quyết. Đối với một slide, gọi [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/). Đối với nền, dùng [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/), và đối với màu đổ, dùng [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/).

Ví dụ sau đọc theme hiệu quả, nền và màu đổ của hình dạng đầu tiên từ một slide:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    slide = presentation.slides[0]

    effective_theme = slide.theme_manager.create_theme_effective()
    effective_background = slide.background.get_effective()

    print(f"Effective major Latin font: {effective_theme.font_scheme.major.latin_font.font_name}")
    print(f"Effective minor Latin font: {effective_theme.font_scheme.minor.latin_font.font_name}")
    print(f"Effective background fill type: {effective_background.fill_format.fill_type}")

    if len(slide.shapes) > 0:
        effective_fill = slide.shapes[0].fill_format.get_effective()
        print(f"First shape effective fill type: {effective_fill.fill_type}")
        if effective_fill.fill_type == slides.FillType.SOLID:
            print(f"First shape effective fill color: {effective_fill.solid_fill_color}")
```

Sử dụng dữ liệu hiệu quả để chẩn đoán render, xác thực và so sánh. Nếu bạn chỉ kiểm tra [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/), bạn có thể bỏ lỡ một master, layout, slide hoặc ghi đè hình dạng thay đổi vẻ ngoài cuối cùng.

## **Câu Hỏi Thường Gặp**

**Áp dụng một theme bên ngoài có ảnh hưởng tới mọi slide trong bản trình chiếu không?**

Không. [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) chỉ gán lại các slide phụ thuộc vào master đã chọn. Các slide dùng master khác giữ nguyên theme hiện tại.

**Tôi có thể áp dụng một theme cho một slide duy nhất mà không thay đổi master không?**

Có. Sử dụng [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) của slide và khởi tạo ghi đè theme của nó. Thay đổi sẽ chỉ nằm ở slide đó; các slide khác vẫn kế thừa theme hiện có.

**Cách an toàn nhất để chuyển theme từ một bản trình chiếu sang bản khác là gì?**

Khi di chuyển một slide và bảo tồn giao diện nguồn, sao chép master nguồn vào bản đích và sao chép slide với master đó bằng [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) và [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/). Điều này giữ nguyên master, các layout và theme cùng nhau.

**Làm sao tôi có thể xem các giá trị hiệu quả sau khi kế thừa và ghi đè?**

Sử dụng [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) cho một slide hoặc layout theme và các phương thức dữ liệu‑hiệu quả tương ứng cho các đối tượng định dạng như [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) và [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/). Những API này trả về các giá trị đã được giải quyết sau khi kế thừa và ghi đè được áp dụng.