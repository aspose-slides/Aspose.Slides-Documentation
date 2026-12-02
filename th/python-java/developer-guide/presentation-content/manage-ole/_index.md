---
title: จัดการวัตถุ OLE ในการนำเสนอด้วย Python
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/python-java/manage-ole/
keywords:
- วัตถุ OLE
- การเชื่อมโยงและฝังวัตถุ
- เพิ่ม OLE
- ฝัง OLE
- เพิ่มวัตถุ
- ฝันวัตถุ
- เพิ่มไฟล์
- ฝังไฟล์
- วัตถุที่เชื่อมโยง
- ไฟล์ที่เชื่อมโยง
- เปลี่ยน OLE
- ไอคอน OLE
- ชื่อ OLE
- สกัด OLE
- สกัดวัตถุ
- สกัดไฟล์
- PowerPoint
- การนำเสนอ
- Python
- Java
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงเวิร์กบุ๊ก Excel, อัปเดตตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากการนำเสนอ PowerPoint ด้วย Aspose.Slides for Python via Java."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุออบเจกต์ที่สร้างจากแอปพลิเคชันอื่นได้ เช่น แผนภูมิจากเวิร์กบุ๊ก Excel ออบเจกต์ที่ฝังไว้จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนออบเจกต์ที่เชื่อมโยงจะอ้างอิงไฟล์ภายนอก

PowerPoint สามารถแสดงออบเจกต์เป็นไอคอนหรือแสดงตัวอย่างเนื้อหาได้ การคลิกสองครั้งที่ออบเจกต์จะเปิดใช้งานเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) แสดงออบเจกต์ที่ฝังและเชื่อมโยงทั้งสองเป็น [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **เพิ่มกรอบ OLE Object ลงในสไลด์**

หากต้องการฝังเวิร์กบุ๊ก Excel พร้อมแผนภูมิ ให้ส่งไบต์ของเวิร์กบุ๊กและนามสกุล `xlsx` ไปยัง [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). นามสกุลนี้ระบุประเภทไฟล์เพื่อให้ PowerPoint สามารถเลือกแอปพลิเคชันที่เกี่ยวข้องได้ ในตัวอย่างนี้ [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) วางเวิร์กบุ๊กบนสไลด์แรกและปรับขนาดกรอบให้ครอบคลุมสไลด์.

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

### **เพิ่มกรอบ OLE Object เชื่อมโยง**

การ overload ที่เชื่อมโยงของ [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) รับตัวระบุคลาส OLE และพาธไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุเวิร์กบุ๊ก Excel ตัวอย่างนี้วางกรอบขนาด 200 × 150 พอยท์ ห่างจากขอบบนและซ้ายของสไลด์แรก 20 พอยท์ เวิร์กบุ๊กต้องยังคงสามารถเข้าถึงได้ที่พาธที่เก็บไว้เพื่อให้ PowerPoint เปิดได้.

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

## **เข้าถึงกรอบ OLE Object**

ใช้ [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) เพื่ออ่านไฟล์ที่เก็บในกรอบ OLE ที่ฝังอยู่ ตัวอย่างนี้ตรวจสอบรูปร่างแรกบนสไลด์แรกและพิมพ์นามสกุลไฟล์และจำนวนไบต์เมื่อมีข้อมูลที่ฝังอยู่.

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

### **เข้าถึงคุณสมบัติกรอบ OLE Object เชื่อมโยง**

สำหรับกรอบที่เชื่อมโยง [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) จะคืนค่า true และ [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) ระบุไฟล์ต้นทาง ตัวอย่างนี้พิมพ์พาธที่เก็บไว้ของรูปร่างแรกบนสไลด์แรก PPT ยังสามารถเก็บพาธสัมพัทธ์ได้ ซึ่งตัวอย่างอ่านด้วย [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) และพิมพ์เมื่อมี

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

## **เปลี่ยนข้อมูล OLE Object**

{{% alert color="info" title="Note" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) เพื่อแก้ไขเวิร์กบุ๊กที่ฝังอยู่.
{{% /alert %}}

ตัวอย่างนี้คาดว่าจะมีเวิร์กบุ๊ก XLSX ที่ฝังอยู่ในรูปร่างแรกบนสไลด์แรก โปรแกรมเปิดเวิร์กบุ๊กจากหน่วยความจำ เขียนป้ายและค่าสามค่าไปยังเซลล์ E1:E4 บนแผ่นงานแรก แล้วบันทึกเวิร์กบุ๊กกลับไปยังหน่วยความจำในรูปแบบ XLSX [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) จะทดแทนข้อมูลที่เก็บอยู่ในกรอบเพื่อให้เซลล์ที่แก้ไขพร้อมใช้งานเมื่อเปิดเวิร์กบุ๊กที่ฝังอยู่.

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

## **ฝังไฟล์ประเภทอื่นในสไลด์**

คุณยังสามารถฝังเอกสาร HTML, PDF, และไฟล์ ZIP ได้ ตัวอย่างนี้ใช้ [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) เพื่อวางเอกสาร HTML และไฟล์ ZIP ในกรอบแยกกันบนสไลด์แรก การเรียก [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) ด้วยค่า `True` จะทำให้แต่ละไฟล์แสดงเป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดในแอปพลิเคชันที่เชื่อมโยง.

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

## **กำหนดประเภทไฟล์สำหรับออบเจกต์ที่ฝัง**

นามสกุลใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) ระบุรูปแบบของไบต์ที่ให้ หากรูปร่างแรกบนสไลด์แรกมีไฟล์ ZIP ที่มีนามสกุลไม่ถูกต้อง ให้ใช้ [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) เพื่อแก้ไขประเภท ตัวอย่างนี้พิมพ์นามสกุลปัจจุบันและบันทึกไบต์ของไฟล์ ZIP เดิมด้วยนามสกุล `zip`.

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

## **ตั้งค่าภาพไอคอนและหัวข้อสำหรับออบเจกต์ที่ฝัง**

เพื่อปรับแต่งไอคอนสำหรับออบเจกต์ที่ฝัง ให้กำหนดภาพจากคอลเลกชันภาพของงานนำเสนอผ่านรูปแบบภาพที่คืนค่าจาก [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) และตั้งค่าชื่อเรื่องด้วย [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). ตัวอย่างนี้ใช้ภาพ PNG สำหรับรูปร่างแรกบนสไลด์แรกและเรียก [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) ด้วยค่า `True` เพื่อแสดงไอคอนและชื่อเรื่อง.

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

## **ป้องกันไม่ให้กรอบ OLE Object ถูกปรับขนาดและย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชตัวอย่างของออบเจกต์ที่เชื่อมโยง กรอบอาจย้ายหรือเปลี่ยนขนาดได้ ให้เรียก [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) ด้วยค่า `False` เพื่อขอการอัปเดตด้วยตนเองสำหรับลิงก์นั้น ตัวอย่างนี้ตั้งค่านี้ให้กับรูปร่างแรกบนสไลด์แรกเมื่อตรงกับกรอบ OLE ที่เชื่อมโยง.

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

## **สกัดไฟล์ที่ฝัง**

อ่าน [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) เพื่อสกัดไบต์เดิมและ [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) เพื่อกำหนดชื่อไฟล์ผลลัพธ์ ตัวอย่างนี้สแกนรูปร่างระดับบนสุดบนสไลด์แรก ข้ามออบเจกต์ที่เชื่อมโยง และเขียนไฟล์ที่ฝังแต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนีรูปร่างแยกไฟล์ที่มีนามสกุลเดียวกัน.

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

## **รายการ OLE Object ที่ฝังและเชื่อมโยง**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) ระบุประเภทออบเจกต์ OLE ที่เชื่อมโยงกับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word นามสกุลไฟล์ที่ฝังเป็นค่าที่แยกต่างหาก ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่เก็บได้.

ตัวอย่างนี้สแกนทุกสไลด์ใน `sample.pptx` และตาม [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) เข้าไปในกลุ่มย่อย สำหรับแต่ละ [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) มันพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink), และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ว่างจะทำให้คอลัมน์สุดท้ายเป็นช่องว่าง ตัวอย่างนี้อ่านเฉพาะข้อมูลเมตา โดยไม่สกัด เปิด หรือเปิดใช้งานเนื้อหา OLE.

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

## **FAQ**

**อะไรปรากฏเมื่อฉันส่งออก OLE object เป็น PDF หรือรูปภาพ?**

การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่มองเห็นบนสไลด์ เพื่อควบคุมการแสดงผล ให้ตั้งค่าตัวอย่างแบบกำหนดเองก่อนส่งออก หากต้องการรวมไฟล์ที่ฝังเป็นไฟล์แนบใน PDF ให้เรียก [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) ด้วยค่า `True` ตัวเลือกนี้ปิดใช้งานโดยค่าเริ่มต้น ดูที่ [Preserve Embedded OLE Files as PDF Attachments](/slides/th/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**ฉันจะป้องกันการเปลี่ยนแปลงโดยไม่ได้ตั้งใจของกรอบ OLE ใน PowerPoint ได้อย่างไร?**

ใช้ [shape-level locks](/slides/th/python-java/applying-protection-to-presentation/) เพื่อจำกัดการกระทำเช่นการย้ายหรือปรับขนาดกรอบ

**ทำไมออบเจกต์ Excel ที่เชื่อมโยงถึงย้ายหรือเปลี่ยนขนาดเมื่อฉันเปิดงานนำเสนอ?**

PowerPoint อาจรีเฟรชตัวอย่างโดยใช้ขนาดของช่วงเวิร์กชีตที่เชื่อมโยง เพื่อคงขนาดให้สม่ำเสมอ ให้ปรับกรอบให้พอดีกับช่วงหรือสเกลช่วงให้เข้ากับกรอบคงที่และจัดตัวอย่างที่ตรงกัน ดูที่ [Working Solution for Worksheet Resizing](/slides/th/python-java/working-solution-for-worksheet-resizing/).

**งานนำเสนอ PPTX สามารถเก็บพาธสัมพัทธ์สำหรับ OLE object ที่เชื่อมโยงได้หรือไม่?**

พาธสัมพัทธ์มีเฉพาะในรูปแบบ PPT เก่า สำหรับ PPTX ให้ใช้พาธเต็มที่ผู้รับสามารถเข้าถึงได้ หรือฝังไฟล์ไว้ในงานนำเสนอ.