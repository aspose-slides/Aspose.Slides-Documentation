---
title: 使用 Python 管理演示文稿中的 OLE 对象
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh/python-net/manage-ole/
keywords:
- OLE 对象
- 对象链接与嵌入
- 添加 OLE
- 嵌入 OLE
- 添加对象
- 嵌入对象
- 添加文件
- 嵌入文件
- 链接对象
- 链接文件
- 更改 OLE
- OLE 图标
- OLE 标题
- 提取 OLE
- 提取对象
- 提取文件
- PowerPoint
- 演示文稿
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python via .NET 将文件嵌入、链接 Excel 工作簿、更新 OLE 预览，并从 PowerPoint 演示文稿中提取嵌入的文件。"
---
## **介绍**

对象链接与嵌入 (OLE) 允许 PowerPoint 幻灯片包含在其他应用程序中创建的对象，例如来自 Excel 工作簿的图表。嵌入对象将其数据存储在演示文稿中。链接对象引用外部文件。

PowerPoint 可以将对象显示为图标或显示其内容的预览。双击对象时，如果关联的应用程序可用，则会激活它进行编辑。[Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) 将嵌入和链接对象都表示为 [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/)。

## **添加 OLE 对象帧到幻灯片**

要嵌入包含图表的 Excel 工作簿，需将工作簿字节和 `xlsx` 扩展名传递给 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/)。该扩展名标识文件类型，以便 PowerPoint 选择关联的应用程序。在本示例中， [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) 将工作簿放置在第一张幻灯片上，并将帧大小调整为覆盖整张幻灯片。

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

### **添加 链接 OLE 对象帧**

链接重载的 [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) 接受 OLE 类标识符和源文件路径。在此，`Excel.Sheet.12` 标识 Excel 工作簿。示例在第一张幻灯片上放置一个 200 × 150 点的帧，距离顶部和左侧边缘各 20 点。工作簿必须在存储的路径上保持可访问，以便 PowerPoint 打开它。

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **访问 OLE 对象帧**

使用 [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) 读取嵌入 OLE 框中存储的文件。此示例检查第一张幻灯片上的第一个形状，并在存在嵌入数据时打印文件扩展名和字节计数。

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

### **访问 链接 OLE 对象帧属性**

对于链接帧，[is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) 为 `True`，并且 [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) 标识源文件。示例打印第一张幻灯片上第一个形状的存储路径。PPT 演示文稿还可以在 [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/) 中存储相对路径，示例在可用时打印该路径。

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

## **更改 OLE 对象数据**

{{% alert color="info" title="Note" %}}
此示例使用 [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) 编辑嵌入的工作簿。
{{% /alert %}}

示例假设在第一张幻灯片的第一个形状中有一个嵌入的 XLSX 工作簿。它从内存中打开工作簿，在第一张工作表的单元格 E1:E4 中写入标签和三个值，并将工作簿以 XLSX 格式保存回内存。[set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) 替换帧中存储的数据，以便在打开嵌入的工作簿时可看到已编辑的单元格。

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

## **在幻灯片中嵌入其他文件类型**

您还可以嵌入 HTML 文档、PDF 和 ZIP 存档。此示例使用 [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) 将 HTML 文档和 ZIP 存档分别放置在第一张幻灯片的独立帧中。将 [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) 设置为 `True` 可将每个文件显示为图标，读取者可双击以在关联应用程序中打开。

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

## **为嵌入对象设置文件类型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) 中的扩展名描述提供字节的格式。如果第一张幻灯片的第一个形状已经包含一个扩展名不正确的 ZIP 存档，请使用 [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) 来纠正其类型。示例打印当前扩展名，并使用 `zip` 扩展名保存相同的存档字节。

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

## **为嵌入对象设置图标图像和标题**

要自定义嵌入对象的图标，请将演示文稿的图像集合中的图像分配给 [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) 并使用 [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/) 设置标题。示例为第一张幻灯片的第一个形状使用 PNG 图像，并启用 [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) 以显示图标和标题。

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

## **防止 OLE 对象帧被重新调整大小和重新定位**

当 PowerPoint 刷新链接对象的预览时，帧可能会移动或改变大小。将 [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) 设置为 `False` 可请求对该链接进行手动更新。示例在该帧为链接 OLE 帧时，将此设置应用于第一张幻灯片的第一个形状。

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

## **提取嵌入文件**

读取 [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) 以提取原始字节，读取 [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) 以确定输出文件的扩展名。此示例扫描第一张幻灯片的顶层形状，跳过链接对象，并将每个嵌入文件写入当前目录。形状索引用于区分具有相同扩展名的文件。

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

## **列出嵌入和链接的 OLE 对象**

[object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) 属性标识与应用程序关联的 OLE 对象类型。例如，`Word.Document.12` 标识 Word 文档。嵌入文件的扩展名是另一个值。仅凭 ProgID 无法确认存储数据的格式或有效性。

示例扫描 `sample.pptx` 中的每张幻灯片，并通过 [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) 进入嵌套组。对于每个 [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/)，它打印幻灯片编号、[shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/)、[is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) 和原始 ProgID。未知的 ProgID 按原样显示。空的 ProgID 则使最后一列为空。示例仅读取元数据，不提取、打开或激活 OLE 内容。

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

## **常见问题**

**导出 OLE 对象为 PDF 或图像时会显示什么？**

导出时显示的是幻灯片上可见的图标或预览图像。要控制其外观，请在导出前设置自定义预览。要将嵌入的文件作为 PDF 附件包含，请启用 [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/)。此选项默认是禁用的。请参阅 [保留嵌入的 OLE 文件为 PDF 附件](/slides/zh/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 框？**

应用 [形状级别锁定](/slides/zh/python-net/applying-protection-to-presentation/) 以限制移动或调整框大小等操作。

**为什么在打开演示文稿时链接的 Excel 对象会移动或改变大小？**

PowerPoint 可能会使用链接工作表范围的尺寸来刷新预览。为保持尺寸一致，请将帧调整到匹配范围，或将范围缩放到固定帧并提供相应的预览。请参阅 [工作表调整大小的解决方案](/slides/zh/python-net/working-solution-for-worksheet-resizing/)。

**PPTX 演示文稿能否为链接的 OLE 对象存储相对路径？**

相对路径仅在旧的 PPT 格式中可用。对于 PPTX，请使用接收者能够访问的完整路径，或将文件嵌入到演示文稿中。