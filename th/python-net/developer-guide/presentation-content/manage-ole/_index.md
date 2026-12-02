---
title: จัดการวัตถุ OLE ในงานนำเสนอโดยใช้ Python
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/python-net/manage-ole/
keywords:
- วัตถุ OLE
- การเชื่อมโยงและฝังวัตถุ
- เพิ่ม OLE
- ฝัง OLE
- เพิ่มวัตถุ
- ฝังวัตถุ
- เพิ่มไฟล์
- ฝังไฟล์
- วัตถุที่เชื่อมโยง
- ไฟล์ที่เชื่อมโยง
- แก้ไข OLE
- ไอคอน OLE
- ชื่อ OLE
- สกัด OLE
- สกัดวัตถุ
- สกัดไฟล์
- PowerPoint
- งานนำเสนอ
- Python
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงเวิร์กบุ๊ค Excel, อัปเดตตัวอย่าง OLE, และสกัดไฟล์ที่ฝังไว้จากงานนำเสนอ PowerPoint ด้วย Aspose.Slides for Python via .NET."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุวัตถุที่สร้างในแอปพลิเคชันอื่น เช่น แผนภูมิจากเวิร์กบุ๊คของ Excel วัตถุที่ฝังไว้จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนวัตถุที่เชื่อมโยงจะอ้างอิงถึงไฟล์ภายนอก  

PowerPoint สามารถแสดงวัตถุเป็นไอคอนหรือแสดงตัวอย่างของเนื้อหาภายในได้ การคลิกสองครั้งที่วัตถุจะทำให้มันพร้อมแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) แสดงวัตถุที่ฝังและเชื่อมโยงทั้งสองเป็น [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/)  

## **เพิ่มกรอบวัตถุ OLE ไปยังสไลด์**

เพื่อฝังเวิร์กบุ๊ค Excel ที่มีแผนภูมิ ให้ส่งอาร์เรย์ไบต์ของเวิร์กบุ๊คและส่วนขยาย `xlsx` ไปยัง [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). ส่วนขยายนี้ระบุประเภทไฟล์เพื่อให้ PowerPoint สามารถเลือกแอปพลิเคชันที่เกี่ยวข้องได้ ในตัวอย่างนี้ [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) จะวางเวิร์กบุ๊คบนสไลด์แรกและกำหนดขนาดกรอบให้ครอบคลุมสไลด์  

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

### **เพิ่มกรอบวัตถุ OLE เชื่อมโยง**

การเรียกใช้งานแบบเชื่อมโยงของ [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) รับตัวระบุคลาส OLE และพาธไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุเวิร์กบุ๊ค Excel ตัวอย่างจะวางกรอบขนาด 200 × 150 จุด โดยห่างจากขอบบนและซ้ายของสไลด์แรก 20 จุด เวิร์กบุ๊คต้องสามารถเข้าถึงได้ที่พาธที่เก็บไว้เพื่อให้ PowerPoint สามารถเปิดได้  

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **เข้าถึงกรอบวัตถุ OLE**

ใช้ [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) เพื่ออ่านไฟล์ที่เก็บอยู่ในกรอบ OLE ที่ฝังไว้ ตัวอย่างนี้ตรวจสอบรูปทรงแรกบนสไลด์แรกและพิมพ์ส่วนขยายของไฟล์และจำนวนไบต์เมื่อมีข้อมูลที่ฝังไว้  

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

### **เข้าถึงคุณสมบัติกรอบวัตถุ OLE เชื่อมโยง**

สำหรับกรอบที่เชื่อมโยง, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) มีค่าเป็น `True` และ [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) ระบุไฟล์ต้นทาง ตัวอย่างพิมพ์พาธที่เก็บไว้สำหรับรูปทรงแรกบนสไลด์แรก งานนำเสนอ PPT ยังสามารถเก็บพาธสัมพันธ์ใน [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), ซึ่งตัวอย่างจะแสดงเมื่อมีค่า  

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

## **เปลี่ยนข้อมูลวัตถุ OLE**

{{% alert color="info" title="Note" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) เพื่อแก้ไขเวิร์กบุ๊คที่ฝังไว้  
{{% /alert %}}

ตัวอย่างนี้คาดหวังว่าเวิร์กบุ๊ค XLSX ที่ฝังไว้จะอยู่ในรูปทรงแรกบนสไลด์แรก มันเปิดเวิร์กบุ๊คจากหน่วยความจำ, เขียนป้ายกำกับและค่าสามค่าไปยังเซลล์ E1:E4 บนแผ่นงานแรก, แล้วบันทึกเวิร์กบุ๊คกลับไปยังหน่วยความจำในรูปแบบ XLSX [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) จะแทนที่ข้อมูลที่เก็บอยู่ในกรอบเพื่อให้เซลล์ที่แก้ไขได้พร้อมใช้งานเมื่อเปิดเวิร์กบุ๊คที่ฝังไว้  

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

## **ฝังประเภทไฟล์อื่นในสไลด์**

คุณสามารถฝังเอกสาร HTML, PDF และไฟล์ ZIP ได้เช่นกัน ตัวอย่างนี้ใช้ [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) เพื่อวางเอกสาร HTML และไฟล์ ZIP ในกรอบแยกกันบนสไลด์แรก การตั้งค่า [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) ให้เป็น `True` จะทำให้แต่ละไฟล์แสดงเป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดในแอปพลิเคชันที่เกี่ยวข้อง  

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

## **ตั้งค่าประเภทไฟล์สำหรับวัตถุที่ฝังไว้**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) ระบุรูปแบบของไบต์ที่ให้ไว้ หากรูปทรงแรกบนสไลด์แรกมีไฟล์ ZIP ที่มีส่วนขยายไม่ถูกต้อง ใช้ [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) เพื่อแก้ไขประเภทของมัน ตัวอย่างจะแสดงส่วนขยายปัจจุบันและบันทึกไบต์ของไฟล์เก็บเดียวกันด้วยส่วนขยาย `zip`  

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

## **ตั้งค่าภาพไอคอนและชื่อเรื่องสำหรับวัตถุที่ฝังไว้**

เพื่อปรับแต่งไอคอนของวัตถุที่ฝังไว้ ให้กำหนดภาพจากคอลเลกชันรูปภาพของงานนำเสนอให้กับ [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) และตั้งชื่อเรื่องด้วย [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/) ตัวอย่างนี้ใช้ภาพ PNG สำหรับรูปทรงแรกบนสไลด์แรกและเปิดใช้งาน [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) เพื่อแสดงไอคอนและชื่อเรื่อง  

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

## **ป้องกันไม่ให้กรอบวัตถุ OLE ถูกปรับขนาดและย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชตัวอย่างของวัตถุที่เชื่อมโยง กรอบอาจย้ายตำแหน่งหรือเปลี่ยนขนาด ตั้งค่า [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) เป็น `False` เพื่อขออัปเดตด้วยตนเองสำหรับลิงก์นั้น ตัวอย่างนี้ใช้การตั้งค่านี้กับรูปทรงแรกบนสไลด์แรกเมื่อเป็นกรอบ OLE ที่เชื่อมโยง  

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

## **สกัดไฟล์ที่ฝังไว้**

อ่าน [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) เพื่อสกัดไบต์เดิมและอ่าน [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) เพื่อใช้ตั้งชื่อไฟล์ผลลัพธ์ ตัวอย่างนี้สแกนรูปทรงระดับบนสุดบนสไลด์แรก ข้ามวัตถุที่เชื่อมโยง และเขียนไฟล์ที่ฝังไว้แต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนีรูปทรงช่วยแยกไฟล์ที่มีส่วนขยายเดียวกัน  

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

## **รายการวัตถุ OLE ที่ฝังและเชื่อมโยง**

คุณสมบัติ [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) ระบุประเภทของวัตถุ OLE ที่เชื่อมโยงกับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word ส่วนขยายของไฟล์ที่ฝังไว้เป็นค่าที่แยกออกมา ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่เก็บไว้  

ตัวอย่างนี้สแกนทุกสไลด์ใน `sample.pptx` และตาม [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) ไปยังกลุ่มย่อย สำหรับแต่ละ [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) จะพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ที่ว่างเปล่าจะทำให้คอลัมน์สุดท้ายเป็นค่าว่าง ตัวอย่างนี้อ่านเฉพาะเมทาดาต้าโดยไม่ได้สกัด, เปิด หรือเปิดใช้งานเนื้อหา OLE  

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

## **คำถามที่พบบ่อย**

**อะไรจะปรากฏเมื่อฉันส่งออกวัตถุ OLE เป็น PDF หรือรูปภาพ?**  
การส่งออกจะแสดงไอคอนหรือรูปภาพตัวอย่างที่ปรากฏบนสไลด์ เพื่อควบคุมการแสดงผล ให้ตั้งค่าตัวอย่างแบบกำหนดเองก่อนการส่งออก เพื่อรวมไฟล์ที่ฝังไว้เป็นแนบ PDF ให้เปิดใช้งาน [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/) ตัวเลือกนี้ปิดใช้งานโดยค่าเริ่มต้น ดู [เก็บไฟล์ OLE ที่ฝังไว้เป็นไฟล์แนบ PDF](/slides/th/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)  

**ฉันจะป้องกันการเปลี่ยนแปลงโดยไม่ได้ตั้งใจของกรอบ OLE ใน PowerPoint ได้อย่างไร?**  
ใช้ [shape-level locks](/slides/th/python-net/applying-protection-to-presentation/) เพื่อจำกัดการดำเนินการเช่นการย้ายหรือปรับขนาดของกรอบ  

**ทำไมวัตถุ Excel ที่เชื่อมโยงจึงย้ายตำแหน่งหรือเปลี่ยนขนาดเมื่อฉันเปิดงานนำเสนอ?**  
PowerPoint อาจรีเฟรชตัวอย่างโดยใช้ขนาดของช่วงแผ่นงานที่เชื่อมโยง เพื่อให้ขนาดคงที่ ให้ปรับกรอบให้พอดีกับช่วงหรือปรับสเกลช่วงให้เป็นกรอบคงที่และจัดเตรียมตัวอย่างที่ตรงกัน ดู [วิธีแก้ปัญหาการปรับขนาดแผ่นงาน](/slides/th/python-net/working-solution-for-worksheet-resizing/)  

**งานนำเสนอ PPTX สามารถเก็บพาธสัมพันธ์สำหรับวัตถุ OLE ที่เชื่อมโยงได้หรือไม่?**  
พาธสัมพันธ์มีให้ใช้เฉพาะในรูปแบบ PPT เก่า สำหรับ PPTX ให้ใช้พาธเต็มที่ผู้รับสามารถเข้าถึงได้หรือฝังไฟล์ลงในงานนำเสนอ  