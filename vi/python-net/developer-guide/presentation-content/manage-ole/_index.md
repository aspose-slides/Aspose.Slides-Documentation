---
title: Quản lý các đối tượng OLE trong bản trình chiếu bằng Python
linktitle: Quản lý OLE
type: docs
weight: 40
url: /vi/python-net/manage-ole/
keywords:
- đối tượng OLE
- Liên kết và Nhúng Đối tượng
- thêm OLE
- nhúng OLE
- thêm đối tượng
- nhúng đối tượng
- thêm tệp
- nhúng tệp
- đối tượng liên kết
- tệp liên kết
- thay đổi OLE
- biểu tượng OLE
- tiêu đề OLE
- trích xuất OLE
- trích xuất đối tượng
- trích xuất tệp
- PowerPoint
- bản trình chiếu
- Python
- Aspose.Slides
description: "Nhúng tệp, liên kết workbook Excel, cập nhật bản xem trước OLE và trích xuất tệp đã nhúng từ các bản trình chiếu PowerPoint bằng Aspose.Slides cho Python qua .NET."
---
## **Giới thiệu**

Object Linking and Embedding (OLE) cho phép một slide PowerPoint chứa một đối tượng được tạo trong ứng dụng khác, chẳng hạn biểu đồ từ một workbook Excel. Đối tượng được nhúng lưu trữ dữ liệu của nó trong bản trình chiếu. Đối tượng được liên kết tham chiếu tới một tệp bên ngoài.

PowerPoint có thể hiển thị đối tượng dưới dạng biểu tượng hoặc hiển thị bản xem trước nội dung của nó. Nhấp đúp vào đối tượng sẽ kích hoạt chế độ chỉnh sửa khi ứng dụng liên quan có sẵn. [Aspose.Slides cho Python thông qua .NET](https://products.aspose.com/slides/python-net/) đại diện cho cả đối tượng được nhúng và liên kết dưới dạng một [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Thêm Khung Đối Tượng OLE vào Slide**

Để nhúng một workbook Excel có biểu đồ, truyền byte của workbook và phần mở rộng `xlsx` cho [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Đuôi mở rộng xác định loại tệp để PowerPoint có thể chọn ứng dụng liên quan. Trong ví dụ này, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) đặt workbook lên slide đầu tiên và điều chỉnh kích thước khung để phủ toàn slide.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    slide_size = presentation.slide_size.size

    file_bytes = Path("book.xlsx").read_bytes()
    data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "xlsx")
    slide.shapes.add_ole_object_frame(0, 0, slide_size.width, slide_size.height, data)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

### **Thêm Khung Đối Tượng OLE Liên Kết**

Phiên bản chịu trách nhiệm cho liên kết của [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) nhận một định danh lớp OLE và đường dẫn tới tệp nguồn. Ở đây, `Excel.Sheet.12` xác định một workbook Excel. Ví dụ đặt một khung 200 × 150 điểm, cách 20 điểm từ mép trên và trái của slide đầu tiên. Workbook phải vẫn có thể truy cập tại đường dẫn đã lưu để PowerPoint mở được.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Truy Cập Khung Đối Tượng OLE**

Sử dụng [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) để đọc tệp được lưu trong một khung OLE được nhúng. Ví dụ này kiểm tra hình dạng đầu tiên trên slide đầu tiên và in ra phần mở rộng tệp và số byte khi dữ liệu được nhúng có sẵn.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Embedded file extension: {data.embedded_file_extension}, size: {len(file_bytes)} bytes.")
```

### **Truy Cập Thuộc Tính Khung Đối Tượng OLE Liên Kết**

Đối với một khung được liên kết, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) có giá trị `True` và [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) xác định tệp nguồn. Ví dụ in ra đường dẫn đã lưu cho hình dạng đầu tiên trên slide đầu tiên. Một bản trình chiếu PPT cũng có thể lưu một đường dẫn tương đối trong [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), mà ví dụ sẽ in ra khi có.

```python
import aspose.slides as slides

with slides.Presentation("sample.ppt") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        print(f"Linked file: {frame.link_path_long}")
        if frame.link_path_relative:
            print(f"Relative path: {frame.link_path_relative}")
```

## **Thay Đổi Dữ Liệu Đối Tượng OLE**

{{% alert color="info" title="Note" %}}
Ví dụ này sử dụng [Aspose.Cells cho Python thông qua .NET](https://docs.aspose.com/cells/python-net/) để chỉnh sửa workbook được nhúng.
{{% /alert %}}

Ví dụ yêu cầu một workbook XLSX được nhúng trong hình dạng đầu tiên trên slide đầu tiên. Nó mở workbook từ bộ nhớ, ghi một nhãn và ba giá trị vào các ô E1:E4 trên worksheet đầu tiên, và lưu lại workbook về bộ nhớ ở định dạng XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) thay thế dữ liệu được lưu trong khung để các ô đã chỉnh sửa có sẵn khi workbook được nhúng được mở.

```python
from io import BytesIO

import aspose.cells as cells
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        elif (data.embedded_file_extension or "").lstrip(".").lower() != "xlsx":
            print("The embedded file is not an XLSX workbook.")
        else:
            workbook = cells.Workbook(BytesIO(file_bytes))
            worksheet_cells = workbook.worksheets[0].cells
            worksheet_cells.get("E1").put_value("E")
            worksheet_cells.get("E2").put_value(12)
            worksheet_cells.get("E3").put_value(14)
            worksheet_cells.get("E4").put_value(15)

            output = BytesIO()
            workbook.save(output, cells.SaveFormat.XLSX)
            updated_bytes = output.getvalue()
            updated_data = slides.dom.ole.OleEmbeddedDataInfo(updated_bytes, "xlsx")
            frame.set_embedded_data(updated_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Nhúng Các Loại Tệp Khác vào Slide**

Bạn cũng có thể nhúng tài liệu HTML, PDF và các tệp ZIP. Ví dụ này sử dụng [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) để đặt một tài liệu HTML và một tệp ZIP vào các khung riêng biệt trên slide đầu tiên. Đặt [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) thành `True` sẽ hiển thị mỗi tệp dưới dạng biểu tượng mà người đọc có thể nhấp đúp để mở trong ứng dụng liên quan.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    html_bytes = Path("sample.html").read_bytes()
    html_data = slides.dom.ole.OleEmbeddedDataInfo(html_bytes, "html")
    html_frame = slide.shapes.add_ole_object_frame(150, 120, 50, 50, html_data)
    html_frame.is_object_icon = True

    zip_bytes = Path("sample.zip").read_bytes()
    zip_data = slides.dom.ole.OleEmbeddedDataInfo(zip_bytes, "zip")
    zip_frame = slide.shapes.add_ole_object_frame(150, 220, 50, 50, zip_data)
    zip_frame.is_object_icon = True

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Đặt Loại Tệp cho Đối Tượng Được Nhúng**

Đuôi mở rộng trong [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) mô tả định dạng của các byte được cung cấp. Nếu hình dạng đầu tiên trên slide đầu tiên đã chứa một tệp ZIP với phần mở rộng không đúng, hãy sử dụng [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) để sửa loại của nó. Ví dụ in ra phần mở rộng hiện tại và lưu lại các byte của cùng một tệp ZIP với phần mở rộng `zip`.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Current embedded file extension: {data.embedded_file_extension}")
            archive_data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "zip")
            frame.set_embedded_data(archive_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Đặt Hình Ảnh Biểu Tượng và Tiêu Đề cho Đối Tượng Được Nhúng**

Để tùy chỉnh biểu tượng cho một đối tượng được nhúng, gán một hình ảnh từ bộ sưu tập hình ảnh của bản trình chiếu cho [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) và đặt chú thích bằng [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Ví dụ sử dụng hình PNG cho hình dạng đầu tiên trên slide đầu tiên và bật [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) để hiển thị biểu tượng và chú thích.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        image_bytes = Path("image.png").read_bytes()
        icon_image = presentation.images.add_image(image_bytes)
        frame.is_object_icon = True
        frame.substitute_picture_format.picture.image = icon_image
        frame.substitute_picture_title = "Embedded workbook"

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Ngăn Khung Đối Tượng OLE bị Thay Đổi Kích Thước và Vị Trí**

Khi PowerPoint làm mới bản xem trước của đối tượng được liên kết, khung có thể di chuyển hoặc thay đổi kích thước. Đặt [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) thành `False` để yêu cầu cập nhật thủ công cho liên kết đó. Ví dụ áp dụng thiết lập này cho hình dạng đầu tiên trên slide đầu tiên khi nó là một khung OLE được liên kết.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        frame.update_automatic = False

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Trích Xuất Các Tệp Được Nhúng**

Đọc [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) để trích xuất các byte gốc và [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) để đặt tên cho đầu ra. Ví dụ này quét các hình dạng cấp cao nhất trên slide đầu tiên, bỏ qua các đối tượng được liên kết, và ghi mỗi tệp được nhúng vào thư mục hiện tại. Chỉ số hình dạng phân biệt các tệp có cùng phần mở rộng.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes

    extracted = 0
    for index, frame in enumerate(shapes):
        if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
            continue

        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = (data.embedded_file_extension or "").lstrip(".")
        filename = f"OLE_object_{index}.{extension}" if extension else f"OLE_object_{index}"
        Path(filename).write_bytes(file_bytes)
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
```

## **Liệt Kê Các Đối Tượng OLE Được Nhúng và Liên Kết**

Thuộc tính [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) xác định loại đối tượng OLE liên kết với một ứng dụng. Ví dụ, `Word.Document.12` xác định một tài liệu Word. Phần mở rộng tệp được nhúng là một giá trị riêng biệt. ProgID một mình không thể xác nhận định dạng hay tính hợp lệ của dữ liệu đã lưu.

Ví dụ quét mọi slide trong `sample.pptx` và theo [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) vào các nhóm lồng nhau. Đối với mỗi [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/), nó in ra số slide, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), và ProgID gốc. Một ProgID không quen sẽ hiển thị như đã lưu. Một ProgID rỗng để cột cuối cùng trống. Ví dụ chỉ đọc siêu dữ liệu, mà không trích xuất, mở, hoặc kích hoạt nội dung OLE.

```python
import aspose.slides as slides


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, slides.OleObjectFrame):
            print(f"{slide_number} | {shape.name} | {shape.is_object_link} | {shape.object_prog_id or ''}")
        elif isinstance(shape, slides.GroupShape):
            report_objects(shape.shapes, slide_number)


with slides.Presentation("sample.pptx") as presentation:
    print("Slide | Shape | is_object_link | object_prog_id")
    for slide in presentation.slides:
        report_objects(slide.shapes, slide.slide_number)
```

## **FAQ**

**Điều gì sẽ hiển thị khi tôi xuất một đối tượng OLE sang PDF hoặc hình ảnh?**

Xuất ra sẽ hiển thị biểu tượng hoặc hình ảnh xem trước hiện trên slide. Để kiểm soát cách hiển thị, hãy đặt một bản xem trước tùy chỉnh trước khi xuất. Để bao gồm tệp được nhúng như một tệp đính kèm PDF, bật [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Tùy chọn này mặc định bị tắt. Xem [Bảo Vệ Các Tệp OLE Được Nhúng dưới dạng Tệp Đính Kèm PDF](/slides/vi/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Làm thế nào tôi có thể ngăn ngừa thay đổi vô ý đối với khung OLE trong PowerPoint?**

Áp dụng [shape-level locks](/slides/vi/python-net/applying-protection-to-presentation/) để hạn chế các hành động như di chuyển hoặc thay đổi kích thước khung.

**Tại sao một đối tượng Excel được liên kết lại di chuyển hoặc thay đổi kích thước khi tôi mở bản trình chiếu?**

PowerPoint có thể làm mới bản xem trước bằng cách sử dụng kích thước của vùng bảng tính được liên kết. Để giữ kích thước nhất quán, hãy vừa khung với vùng hoặc tỷ lệ vùng vào khung cố định và cung cấp một bản xem trước phù hợp. Xem [Working Solution for Worksheet Resizing](/slides/vi/python-net/working-solution-for-worksheet-resizing/).

**Bản trình chiếu PPTX có thể lưu một đường dẫn tương đối cho đối tượng OLE được liên kết không?**

Đường dẫn tương đối chỉ có sẵn trong định dạng PPT cũ hơn. Đối với PPTX, hãy sử dụng đường dẫn đầy đủ mà người nhận có thể truy cập hoặc nhúng tệp vào bản trình chiếu.