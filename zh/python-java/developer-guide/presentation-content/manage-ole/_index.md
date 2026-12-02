---
title: 在 Python 中管理演示文稿的 OLE 对象
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh/python-java/manage-ole/
keywords:
- OLE 对象
- 对象链接和嵌入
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
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Python via Java 将文件嵌入、链接 Excel 工作簿、更新 OLE 预览，并从 PowerPoint 演示文稿中提取嵌入的文件。"
---
## **介绍**

对象链接和嵌入 (OLE) 让 PowerPoint 幻灯片能够包含在其他应用程序中创建的对象，例如来自 Excel 工作簿的图表。嵌入对象将其数据存储在演示文稿中。链接对象则引用外部文件。

PowerPoint 可以将对象显示为图标或显示其内容的预览。双击对象可在关联的应用程序可用时激活它进行编辑。[Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) 将嵌入和链接的对象都表示为一个 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)。

## **在幻灯片中添加 OLE 对象框**

要嵌入带有图表的 Excel 工作簿，请将工作簿字节和 `xlsx` 扩展名传递给 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/)。扩展名标识文件类型，以便 PowerPoint 能选择关联的应用程序。在本例中，[addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) 将工作簿放置在第一张幻灯片上，并将框的大小设置为覆盖整张幻灯片。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide_size = presentation.getSlideSize().getSize()

    file_data = Path("book.xlsx").read_bytes()
    file_data = jpype.JArray(jpype.JByte)(file_data)
    data_info = OleEmbeddedDataInfo(file_data, "xlsx")
    frame_width = jpype.JFloat(slide_size.getWidth())
    frame_height = jpype.JFloat(slide_size.getHeight())
    slide.getShapes().addOleObjectFrame(0, 0, frame_width, frame_height, data_info)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **添加链接的 OLE 对象框**

[addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) 的链接重载接受 OLE 类标识符和源文件路径。此处，`Excel.Sheet.12` 标识 Excel 工作簿。示例在第一张幻灯片上放置一个 200 × 150 点的框，距顶部和左侧各 20 点。工作簿必须保持在存储路径可访问，以便 PowerPoint 打开它。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    workbook_path = str(Path("book.xlsx").resolve())
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **访问 OLE 对象框**

使用 [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) 读取嵌入 OLE 框中存储的文件。此示例检查第一张幻灯片上的第一个形状，并在有嵌入数据时打印文件扩展名和字节计数。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def describe_embedded_file(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Embedded file extension: {data.getEmbeddedFileExtension()}, size: {len(file_data)} bytes.")


presentation = Presentation("sample.pptx")
try:
    describe_embedded_file(presentation)
finally:
    presentation.dispose()
```

### **访问链接的 OLE 对象框属性**

对于链接的框，[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) 返回 true，且 [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) 标识源文件。示例打印第一张幻灯片上第一个形状的存储路径。PPT 演示文稿也可以存储相对路径，示例使用 [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) 读取并在可用时打印该路径。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def print_link_paths(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    print(f"Linked file: {frame.getLinkPathLong()}")
    relative_path = frame.getLinkPathRelative()
    if relative_path:
        print(f"Relative path: {relative_path}")


presentation = Presentation("sample.ppt")
try:
    print_link_paths(presentation)
finally:
    presentation.dispose()
```

## **更改 OLE 对象数据**

{{% alert color="info" title="Note" %}}
此示例使用 [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) 编辑嵌入的工作簿。
{{% /alert %}}

示例期望在第一张幻灯片的第一个形状中有一个嵌入的 XLSX 工作簿。它从内存中打开工作簿，在第一个工作表的单元格 E1:E4 中写入标签和三个值，然后以 XLSX 格式将工作簿保存回内存。[setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) 替换框中存储的数据，使编辑后的单元格在打开嵌入工作簿时可用。

```python
import jpype
import asposeslides
import asposecells

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat
from asposecells.api import Workbook
from asposecells.api import SaveFormat as CellsSaveFormat
from java.io import ByteArrayInputStream, ByteArrayOutputStream


def update_workbook(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    extension = data.getEmbeddedFileExtension()
    if str(extension).lower() not in ("xlsx", ".xlsx"):
        print("The embedded file is not an XLSX workbook.")
        return

    input_stream = ByteArrayInputStream(file_data)
    workbook = Workbook(input_stream)
    try:
        cells = workbook.getWorksheets().get(0).getCells()
        cells.get("E1").putValue("E")
        cells.get("E2").putValue(jpype.JInt(12))
        cells.get("E3").putValue(jpype.JInt(14))
        cells.get("E4").putValue(jpype.JInt(15))

        output_stream = ByteArrayOutputStream()
        workbook.save(output_stream, CellsSaveFormat.XLSX)
        updated_bytes = output_stream.toByteArray()
        updated_data = OleEmbeddedDataInfo(updated_bytes, "xlsx")
        frame.setEmbeddedData(updated_data)
    finally:
        workbook.dispose()

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    update_workbook(presentation)
finally:
    presentation.dispose()
```

## **在幻灯片中嵌入其他文件类型**

您还可以嵌入 HTML 文档、PDF 和 ZIP 存档。此示例使用 [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) 将 HTML 文档和 ZIP 存档分别放置在第一张幻灯片的不同框中。使用 `True` 调用 [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) 可将每个文件显示为图标，读者可以双击以在关联的应用程序中打开。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    html_data = Path("sample.html").read_bytes()
    html_data = jpype.JArray(jpype.JByte)(html_data)
    html_data_info = OleEmbeddedDataInfo(html_data, "html")
    html_frame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, html_data_info)
    html_frame.setObjectIcon(True)

    zip_data = Path("sample.zip").read_bytes()
    zip_data = jpype.JArray(jpype.JByte)(zip_data)
    zip_data_info = OleEmbeddedDataInfo(zip_data, "zip")
    zip_frame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zip_data_info)
    zip_frame.setObjectIcon(True)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **设置嵌入对象的文件类型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) 中的扩展名描述提供的字节格式。如果第一张幻灯片上的第一个形状已经包含一个扩展名错误的 ZIP 存档，请使用 [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) 更正其类型。示例打印当前扩展名，并使用 `zip` 扩展名保存相同的存档字节。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat


def correct_archive_extension(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Current embedded file extension: {data.getEmbeddedFileExtension()}")
    archive_data = OleEmbeddedDataInfo(file_data, "zip")
    frame.setEmbeddedData(archive_data)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    correct_archive_extension(presentation)
finally:
    presentation.dispose()
```

## **为嵌入对象设置图标图像和标题**

要自定义嵌入对象的图标，请通过 [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) 返回的图片格式，从演示文稿的图像集合中分配图像，并使用 [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) 设置标题。示例使用 PNG 图像作为第一张幻灯片上第一个形状的图标，并调用 [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) 与 `True` 以显示图标和标题。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_workbook_icon(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    image_data = Path("image.png").read_bytes()
    image_bytes = jpype.JArray(jpype.JByte)(image_data)
    icon_image = presentation.getImages().addImage(image_bytes)
    frame.setObjectIcon(True)
    frame.getSubstitutePictureFormat().getPicture().setImage(icon_image)
    frame.setSubstitutePictureTitle("Embedded workbook")

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_workbook_icon(presentation)
finally:
    presentation.dispose()
```

## **防止 OLE 对象框被重新大小调整和重新定位**

当 PowerPoint 刷新链接对象的预览时，框可能会移动或改变大小。将 [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) 与 `False` 结合使用，可请求对该链接进行手动更新。示例在该框为链接 OLE 框时，将此设置应用于第一张幻灯片上的第一个形状。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_manual_updates(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    frame.setUpdateAutomatic(False)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_manual_updates(presentation)
finally:
    presentation.dispose()
```

## **提取嵌入文件**

读取 [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) 以提取原始字节，并使用 [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) 为输出命名。此示例扫描第一张幻灯片的顶层形状，跳过链接对象，并将每个嵌入文件写入当前目录。形状索引用于区分具有相同扩展名的文件。

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation

presentation = Presentation("sample.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    extracted = 0
    for index in range(shapes.size()):
        frame = shapes.get_Item(index)
        if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
            continue

        data = frame.getEmbeddedData()
        file_data = data.getEmbeddedFileData() if data is not None else None
        if file_data is None or len(file_data) == 0:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = data.getEmbeddedFileExtension()
        suffix = str(extension or "").lstrip(".")
        file_name = f"OLE_object_{index}" + (f".{suffix}" if suffix else "")
        Path(file_name).write_bytes(bytes(file_data))
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
finally:
    presentation.dispose()
```

## **列出嵌入和链接的 OLE 对象**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) 方法标识与应用程序关联的 OLE 对象类型。例如，`Word.Document.12` 标识 Word 文档。嵌入文件的扩展名是另一个值。仅凭 ProgID 无法确认存储数据的格式或有效性。

示例扫描 `sample.pptx` 中的每张幻灯片，并通过 [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) 进入嵌套组。对于每个 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)，它打印幻灯片编号、[shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName)、[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) 和原始 ProgID。陌生的 ProgID 按存储原样显示。空的 ProgID 则使最后一列保持为空。示例仅读取元数据，而不提取、打开或激活 OLE 内容。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GroupShape, OleObjectFrame, Presentation


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, OleObjectFrame):
            prog_id = shape.getObjectProgId()
            print(f"{slide_number} | {shape.getName()} | {shape.isObjectLink()} | {prog_id or ''}")
        elif isinstance(shape, GroupShape):
            report_objects(shape.getShapes(), slide_number)


presentation = Presentation("sample.pptx")
try:
    print("Slide | Shape | IsObjectLink | ObjectProgId")
    for slide in presentation.getSlides():
        report_objects(slide.getShapes(), slide.getSlideNumber())
finally:
    presentation.dispose()
```

## **常见问题**

**导出 OLE 对象为 PDF 或图像时会出现什么？**

导出显示幻灯片上可见的图标或预览图像。要控制其外观，请在导出前设置自定义预览。要将嵌入的文件作为 PDF 附件包含，请使用 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) 并设为 `True`。此选项默认是禁用的。参见 [保留嵌入的 OLE 文件为 PDF 附件](/slides/zh/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 框？**

应用 [形状级锁定](/slides/zh/python-java/applying-protection-to-presentation/) 可限制移动或调整框大小等操作。

**为什么在打开演示文稿时链接的 Excel 对象会移动或改变大小？**

PowerPoint 可能会使用链接工作表范围的尺寸刷新预览。为保持尺寸一致，请将框适配到范围，或将范围缩放到固定框并提供匹配的预览。参见 [工作表大小调整的解决方案](/slides/zh/python-java/working-solution-for-worksheet-resizing/)。

**PPTX 演示文稿可以为链接的 OLE 对象存储相对路径吗？**

相对路径仅在旧的 PPT 格式中可用。对于 PPTX，请使用收件人能够访问的完整路径，或将文件嵌入演示文稿中。