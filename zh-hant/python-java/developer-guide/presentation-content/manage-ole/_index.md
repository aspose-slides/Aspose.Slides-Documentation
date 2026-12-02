---
title: 在 Python 中管理簡報的 OLE 物件
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh-hant/python-java/manage-ole/
keywords:
- OLE 物件
- 物件連結與嵌入
- 新增 OLE
- 嵌入 OLE
- 新增物件
- 嵌入物件
- 新增檔案
- 嵌入檔案
- 連結物件
- 連結檔案
- 變更 OLE
- OLE 圖示
- OLE 標題
- 擷取 OLE
- 擷取物件
- 擷取檔案
- PowerPoint
- 簡報
- Python
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Python via Java 將檔案嵌入、連結 Excel 活頁簿、更新 OLE 預覽，並從 PowerPoint 簡報中擷取嵌入的檔案。"
---
## **簡介**

Object Linking and Embedding (OLE) 允許 PowerPoint 投影片包含由其他應用程式建立的物件，例如來自 Excel 活頁簿的圖表。嵌入式物件將其資料儲存在簡報中；連結式物件則指向外部檔案。

PowerPoint 可以將物件顯示為圖示或顯示其內容的預覽。雙擊物件時，若相關應用程式可用，會啟動該物件以進行編輯。[Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) 會將嵌入與連結的物件皆表示為一個 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)。

## **將 OLE 物件框架加入投影片**

若要嵌入帶圖表的 Excel 活頁簿，將活頁簿位元組和 `xlsx` 副檔名傳遞給 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/)。副檔名用於辨識檔案類型，以便 PowerPoint 選擇相關應用程式。在此範例中， [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) 會將活頁簿放置於第一張投影片，並將框架大小調整為覆蓋整張投影片。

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

### **加入連結的 OLE 物件框架**

[addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) 的連結重載接受 OLE 類別識別碼以及來源檔案的路徑。此處 `Excel.Sheet.12` 代表 Excel 活頁簿。範例在第一張投影片上放置一個 200 × 150 點的框架，距上緣與左緣各 20 點。必須保留活頁簿於已儲存的路徑，PowerPoint 才能開啟它。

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

## **存取 OLE 物件框架**

使用 [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) 讀取嵌入 OLE 框架中儲存的檔案。本範例檢查第一張投影片的第一個圖形，當嵌入資料可用時，印出檔案副檔名與位元組大小。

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

### **存取連結 OLE 物件框架屬性**

對於連結框架，[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) 會返回 true，而 [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) 會取得來源檔案的完整路徑。範例印出第一張投影片第一個圖形的儲存路徑。PPT 簡報也可以儲存相對路徑，範例會使用 [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) 讀取該相對路徑，並在可用時印出。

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

## **變更 OLE 物件資料**

{{% alert color="info" title="Note" %}}
此範例使用 [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) 來編輯嵌入的活頁簿。
{{% /alert %}}

範例假設第一張投影片的第一個圖形中已嵌入一個 XLSX 活頁簿。它會從記憶體中開啟該活頁簿，於第一個工作表的 E1:E4 儲存格寫入標籤與三個數值，然後以 XLSX 格式將活頁簿儲存回記憶體。使用 [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) 取代框架中儲存的資料，使編輯後的儲存格在開啟嵌入活頁簿時可見。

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

## **在投影片中嵌入其他檔案類型**

您亦可嵌入 HTML 文件、PDF 與 ZIP 壓縮檔。此範例使用 [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) 在第一張投影片的不同框架中放置 HTML 文件與 ZIP 壓縮檔。呼叫 [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) 並傳入 `True`，即可將每個檔案顯示為圖示，讓閱讀者可雙擊以於相關應用程式中開啟。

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

## **設定嵌入物件的檔案類型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) 中的副檔名說明所提供位元組的格式。如果第一張投影片的第一個圖形已包含副檔名不正確的 ZIP 壓縮檔，可使用 [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) 修正其類型。範例會印出目前的副檔名，並以 `zip` 副檔名儲存相同的壓縮檔位元組。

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

## **為嵌入物件設定圖示影像與標題**

若要自訂嵌入物件的圖示，請透過 [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) 取得的圖片格式，從簡報的影像集合中指派影像，並使用 [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) 設定說明文字。範例使用 PNG 影像作為第一張投影片第一個圖形的圖示，並以 `True` 呼叫 [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) 來顯示圖示與說明。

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

## **防止 OLE 物件框架被重新調整大小或重新定位**

當 PowerPoint 重新整理連結物件的預覽時，框架可能會移動或變更大小。將 [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) 設為 `False`，即可要求手動更新該連結。範例對第一張投影片的第一個圖形（若為連結 OLE 框架）套用此設定。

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

## **擷取嵌入檔案**

使用 [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) 取得原始位元組，並使用 [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) 取得輸出檔名。本範例掃描第一張投影片的頂層圖形，略過連結物件，並將每個嵌入檔案寫入當前目錄。圖形索引可用來區分具有相同副檔名的檔案。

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

## **列出嵌入與連結的 OLE 物件**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) 方法可辨識與特定應用程式相關的 OLE 物件類型。例如，`Word.Document.12` 代表 Word 文件。嵌入檔案的副檔名則為另一個值。僅憑 ProgID 無法驗證儲存資料的格式或有效性。

範例會掃描 `sample.pptx` 中的每一張投影片，針對 [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) 進入巢狀群組。對於每個 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)，印出投影片編號、[shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName)、[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) 與原始 ProgID。未辨識的 ProgID 會原樣顯示，空的 ProgID 則留下最後一欄空白。此範例僅讀取中繼資料，未提取、開啟或啟動 OLE 內容。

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

## **常見問題 (FAQ)**

**匯出 OLE 物件為 PDF 或影像時會顯示什麼？**

匯出時會顯示投影片上可見的圖示或預覽影像。若要控制其外觀，請在匯出前設定自訂預覽。若要將嵌入的檔案作為 PDF 附件包含，請以 `True` 呼叫 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData)。此選項預設為停用。請參閱 [Preserve Embedded OLE Files as PDF Attachments](/slides/zh-hant/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外變更 OLE 框架？**

套用 [shape-level locks](/slides/zh-hant/python-java/applying-protection-to-presentation/) 以限制移動或調整大小等操作。

**為什麼連結的 Excel 物件在開啟簡報時會移動或變更大小？**

PowerPoint 可能會使用連結工作表範圍的尺寸重新整理預覽。為保持尺寸一致，請將框架調整為匹配範圍，或將範圍縮放至固定框架並提供相符的預覽。請參閱 [Working Solution for Worksheet Resizing](/slides/zh-hant/python-java/working-solution-for-worksheet-resizing/)。

**PPTX 簡報能否為連結的 OLE 物件儲存相對路徑？**

相對路徑僅在舊版 PPT 格式中支援。對於 PPTX，請使用收件者可存取的完整路徑，或將檔案嵌入簡報中。