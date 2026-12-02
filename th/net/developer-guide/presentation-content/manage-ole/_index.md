---
title: จัดการออบเจ็กต์ OLE ในงานนำเสนอด้วย .NET
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/net/manage-ole/
keywords:
- ออบเจ็กต์ OLE
- การเชื่อมโยงและฝังออบเจ็กต์
- เพิ่ม OLE
- ฝัง OLE
- เพิ่มออบเจ็กต์
- ฝังออบเจ็กต์
- เพิ่มไฟล์
- ฝังไฟล์
- ออบเจ็กต์ที่เชื่อมโยง
- ไฟล์ที่เชื่อมโยง
- เปลี่ยน OLE
- ไอคอน OLE
- ชื่อ OLE
- สกัด OLE
- สกัดออบเจ็กต์
- สกัดไฟล์
- PowerPoint
- งานนำเสนอ
- .NET
- C#
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงหนังสือเวิร์กบุ๊ค Excel, อัปเดตตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากงานนำเสนอ PowerPoint ด้วย Aspose.Slides สำหรับ .NET."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุออบเจ็กต์ที่สร้างในแอปพลิเคชันอื่นได้ เช่น แผนภูมิจากหนังสือเวิร์กบุ๊คของ Excel ออบเจ็กต์แบบฝังจะจัดเก็บข้อมูลไว้ในงานนำเสนอ ส่วนออบเจ็กต์แบบเชื่อมโยงจะอ้างอิงไฟล์ภายนอก  
PowerPoint สามารถแสดงออบเจ็กต์เป็นไอคอนหรือแสดงตัวอย่างของเนื้อหาได้ การคลิกสองครั้งที่ออบเจ็กต์จะเปิดใช้งานเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน [Aspose.Slides สำหรับ .NET](https://products.aspose.com/slides/net/) แสดงทั้งออบเจ็กต์ที่ฝังและเชื่อมโยงเป็น [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **เพิ่มกรอบออบเจ็กต์ OLE ลงในสไลด์**

เพื่อฝังหนังสือเวิร์กบุ๊คของ Excel พร้อมแผนภูมิ ให้ส่งไบต์ของหนังสือเวิร์กและส่วนขยาย `xlsx` ไปที่ [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). ส่วนขยายระบุประเภทไฟล์เพื่อให้ PowerPoint เลือกแอปพลิเคชันที่เกี่ยวข้อง ในตัวอย่างนี้ [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) จะวางหนังสือเวิร์กบนสไลด์แรกและปรับขนาดกรอบให้ครอบคลุมสไลด์

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];
var slideSize = presentation.SlideSize.Size;

var bytes = File.ReadAllBytes("book.xlsx");
var data = new OleEmbeddedDataInfo(bytes, "xlsx");
slide.Shapes.AddOleObjectFrame(0, 0, slideSize.Width, slideSize.Height, data);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

### **เพิ่มกรอบออบเจ็กต์ OLE ที่เชื่อมโยง**

เวอร์ชัน overload ที่เชื่อมโยงของ [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) รับตัวระบุคลาส OLE และเส้นทางไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุหนังสือเวิร์กของ Excel ตัวอย่างจะวางกรอบขนาด 200 × 150 จุด ห่างจากขอบบนและซ้ายของสไลด์แรก 20 จุด หนังสือเวิร์กต้องสามารถเข้าถึงได้ที่เส้นทางที่จัดเก็บไว้เพื่อให้ PowerPoint เปิดได้

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var workbookPath = Path.GetFullPath("book.xlsx");
slide.Shapes.AddOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **เข้าถึงกรอบออบเจ็กต์ OLE**

ใช้ [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) เพื่ออ่านไฟล์ที่จัดเก็บในกรอบ OLE ที่ฝัง ตัวอย่างนี้ตรวจสอบรูปทรงแรกบนสไลด์แรกและพิมพ์ส่วนขยายไฟล์และจำนวนไบต์เมื่อมีข้อมูลฝังอยู่

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Embedded file extension: {data.EmbeddedFileExtension}, size: {bytes.Length} bytes.");
```

### **เข้าถึงคุณสมบัติกรอบออบเจ็กต์ OLE ที่เชื่อมโยง**

สำหรับกรอบที่เชื่อมโยง [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) จะเป็น true และ [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) ระบุไฟล์ต้นทาง ตัวอย่างจะพิมพ์เส้นทางที่จัดเก็บไว้สำหรับรูปทรงแรกบนสไลด์แรก PPT ยังสามารถจัดเก็บเส้นทางสัมพัทธ์ใน [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) ซึ่งตัวอย่างจะแสดงเมื่อมีค่า

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.ppt");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

Console.WriteLine($"Linked file: {frame.LinkPathLong}");
if (!string.IsNullOrEmpty(frame.LinkPathRelative))
{
    Console.WriteLine($"Relative path: {frame.LinkPathRelative}");
}
```

## **เปลี่ยนข้อมูลออบเจ็กต์ OLE**

{{% alert color="info" title="Note" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells สำหรับ .NET](https://docs.aspose.com/cells/net/) เพื่อแก้ไขหนังสือเวิร์กที่ฝัง
{{% /alert %}}

ตัวอย่างนี้คาดว่ามีหนังสือเวิร์ก XLSX ที่ฝังอยู่ในรูปทรงแรกบนสไลด์แรก มันเปิดหนังสือเวิร์กจากหน่วยความจำ เขียนป้ายและค่าสามค่าไปยังเซลล์ E1:E4 บนเวิร์กชีตแรก และบันทึกหนังสือเวิร์กกลับไปยังหน่วยความจำในรูปแบบ XLSX [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) จะทดแทนข้อมูลที่จัดเก็บในกรอบเพื่อให้เซลล์ที่แก้ไขพร้อมใช้งานเมื่อเปิดหนังสือเวิร์กที่ฝัง

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

if (!string.Equals(data.EmbeddedFileExtension?.TrimStart('.'), "xlsx", StringComparison.OrdinalIgnoreCase))
{
    Console.WriteLine("The embedded file is not an XLSX workbook.");
    return;
}

using var input = new MemoryStream(bytes);
using var workbook = new Aspose.Cells.Workbook(input);
var cells = workbook.Worksheets[0].Cells;
cells["E1"].PutValue("E");
cells["E2"].PutValue(12);
cells["E3"].PutValue(14);
cells["E4"].PutValue(15);

using var output = new MemoryStream();
workbook.Save(output, Aspose.Cells.SaveFormat.Xlsx);
var updatedBytes = output.ToArray();
var updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
frame.SetEmbeddedData(updatedData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **ฝังประเภทไฟล์อื่นในสไลด์**

คุณสามารถฝังเอกสาร HTML, PDF และไฟล์ ZIP ได้เช่นกัน ตัวอย่างนี้ใช้ [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) เพื่อวางเอกสาร HTML และไฟล์ ZIP ในกรอบแยกกันบนสไลด์แรก การตั้งค่า [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) เป็น `true` จะแสดงแต่ละไฟล์เป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดในแอปพลิเคชันที่เกี่ยวข้อง

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var htmlBytes = File.ReadAllBytes("sample.html");
var htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
var htmlFrame = slide.Shapes.AddOleObjectFrame(150, 120, 50, 50, htmlData);
htmlFrame.IsObjectIcon = true;

var zipBytes = File.ReadAllBytes("sample.zip");
var zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
var zipFrame = slide.Shapes.AddOleObjectFrame(150, 220, 50, 50, zipData);
zipFrame.IsObjectIcon = true;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **กำหนดประเภทไฟล์สำหรับออบเจ็กต์ที่ฝัง**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) อธิบายรูปแบบของไบต์ที่ให้ หากรูปทรงแรกบนสไลด์แรกมีไฟล์ ZIP ที่มีส่วนขยายไม่ถูกต้อง ให้ใช้ [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) เพื่อแก้ไขประเภท ตัวอย่างจะแสดงส่วนขยายปัจจุบันและบันทึกไบต์ของไฟล์ ZIP เดิมด้วยส่วนขยาย `zip`

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Current embedded file extension: {data.EmbeddedFileExtension}");
var archiveData = new OleEmbeddedDataInfo(bytes, "zip");
frame.SetEmbeddedData(archiveData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **กำหนดภาพไอคอนและชื่อเรื่องสำหรับออบเจ็กต์ที่ฝัง**

เพื่อกำหนดไอคอนสำหรับออบเจ็กต์ที่ฝัง ให้กำหนดรูปภาพจากคอลเลกชันรูปภาพของงานนำเสนอให้กับ [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) และตั้งคำบรรยายด้วย [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) ตัวอย่างนี้ใช้รูป PNG สำหรับรูปทรงแรกบนสไลด์แรกและเปิดใช้งาน [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) เพื่อแสดงไอคอนและคำบรรยาย

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var imageBytes = File.ReadAllBytes("image.png");
var iconImage = presentation.Images.AddImage(imageBytes);
frame.IsObjectIcon = true;
frame.SubstitutePictureFormat.Picture.Image = iconImage;
frame.SubstitutePictureTitle = "Embedded workbook";

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **ป้องกันไม่ให้กรอบออบเจ็กต์ OLE ถูกปรับขนาดและย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชตัวอย่างของออบเจ็กต์ที่เชื่อมโยง กรอบอาจย้ายหรือเปลี่ยนขนาด ตั้งค่า [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) เป็น `false` เพื่อขออัปเดตด้วยตนเองสำหรับลิงก์นั้น ตัวอย่างนี้ใช้การตั้งค่านี้กับรูปทรงแรกบนสไลด์แรกเมื่อเป็นกรอบ OLE ที่เชื่อมโยง

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

frame.UpdateAutomatic = false;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **สกัดไฟล์ที่ฝัง**

อ่าน [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) เพื่อสกัดไบต์ต้นฉบับและ [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) เพื่อกำหนดชื่อไฟล์ผลลัพธ์ ตัวอย่างนี้สแกนรูปทรงระดับบนสุดบนสไลด์แรก ข้ามออบเจ็กต์ที่เชื่อมโยง และเขียนไฟล์ที่ฝังแต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนีรูปทรงจะแยกไฟล์ที่มีส่วนขยายเดียวกัน

```csharp
using System;
using System.IO;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

var extracted = 0;
for (var index = 0; index < shapes.Count; index++)
{
    if (shapes[index] is not IOleObjectFrame frame || frame.IsObjectLink)
        continue;

    var data = frame.EmbeddedData;
    if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
    {
        Console.WriteLine($"Shape {index} contains no embedded file data.");
        continue;
    }

    var extension = data.EmbeddedFileExtension?.TrimStart('.');
    var path = Path.ChangeExtension($"OLE_object_{index}", extension);
    File.WriteAllBytes(path, bytes);
    extracted++;
}

Console.WriteLine($"Extracted {extracted} embedded files.");
```

## **รายการออบเจ็กต์ OLE ที่ฝังและเชื่อมโยง**

คุณสมบัติ [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) ระบุประเภทออบเจ็กต์ OLE ที่เชื่อมโยงกับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word ส่วนขยายไฟล์ที่ฝังเป็นค่าที่แยกออกมา ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่จัดเก็บได้  

ตัวอย่างนี้สแกนทุกสไลด์ใน `sample.pptx` และตาม [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) เข้าไปในกลุ่มซ้อนกัน สำหรับแต่ละ [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) จะพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่จัดเก็บ ProgID ที่ว่างจะทำให้คอลัมน์สุดท้ายเป็นค่าว่าง ตัวอย่างอ่านเฉพาะข้อมูลเมตาโดยไม่สกัด, ไม่เปิด, หรือไม่ทำให้เนื้อหา OLE ทำงาน

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");

Console.WriteLine("Slide | Shape | IsObjectLink | ObjectProgId");
foreach (var slide in presentation.Slides)
{
    ReportObjects(slide.Shapes, slide.SlideNumber);
}

static void ReportObjects(IShapeCollection shapes, int slideNumber)
{
    foreach (var shape in shapes)
    {
        if (shape is IOleObjectFrame frame)
        {
            Console.WriteLine($"{slideNumber} | {shape.Name} | {frame.IsObjectLink} | {frame.ObjectProgId}");
        }
        else if (shape is IGroupShape group)
        {
            ReportObjects(group.Shapes, slideNumber);
        }
    }
}
```

## **FAQ**

**อะไรจะปรากฏเมื่อฉันส่งออกออบเจ็กต์ OLE เป็น PDF หรือรูปภาพ?**  
การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่มองเห็นบนสไลด์ เพื่อควบคุมลักษณะของมัน ให้ตั้งค่าตัวอย่างแบบกำหนดเองก่อนส่งออก หากต้องการรวมไฟล์ที่ฝังเป็นไฟล์แนบ PDF ให้เปิดใช้งาน [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) ตัวเลือกนี้ปิดใช้งานโดยค่าเริ่มต้น ดูที่ [Preserve Embedded OLE Files as PDF Attachments](/slides/th/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**ฉันจะป้องกันการเปลี่ยนแปลงโดยบังเอิญของกรอบ OLE ใน PowerPoint ได้อย่างไร?**  
ใช้ [shape-level locks](/slides/th/net/applying-protection-to-presentation/) เพื่อจำกัดการกระทำ เช่น การย้ายหรือปรับขนาดกรอบ

**ทำไมออบเจ็กต์ Excel ที่เชื่อมโยงถึงย้ายหรือเปลี่ยนขนาดเมื่อฉันเปิดงานนำเสนอ?**  
PowerPoint อาจรีเฟรชตัวอย่างโดยใช้ขนาดของช่วงใบงานที่เชื่อมโยง เพื่อให้ขนาดคงที่ ให้ปรับกรอบให้พอดีกับช่วงหรือปรับขนาดช่วงให้ตรงกับกรอบคงที่และให้ตัวอย่างที่ตรงกัน ดูที่ [Working Solution for Worksheet Resizing](/slides/th/net/working-solution-for-worksheet-resizing/).

**งานนำเสนอ PPTX สามารถจัดเก็บเส้นทางสัมพันธ์สำหรับออบเจ็กต์ OLE ที่เชื่อมโยงได้หรือไม่?**  
เส้นทางสัมพันธ์มีให้ใช้เฉพาะในรูปแบบ PPT เก่าเท่านั้น สำหรับ PPTX ให้ใช้เส้นทางเต็มที่ผู้รับเข้าถึงได้หรือฝังไฟล์ในงานนำเสนอ