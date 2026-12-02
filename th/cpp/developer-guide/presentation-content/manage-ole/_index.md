---
title: จัดการวัตถุ OLE ในการนำเสนอด้วย C++
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/cpp/manage-ole/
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
- หัวข้อ OLE
- สกัด OLE
- สกัดวัตถุ
- สกัดไฟล์
- PowerPoint
- การนำเสนอ
- C++
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงเวิร์กบุ๊ค Excel, อัปเดตภาพตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากการนำเสนอ PowerPoint ด้วย Aspose.Slides สำหรับ C++."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุอ็อบเจ็กต์ที่สร้างในแอปพลิเคชันอื่นได้ เช่น แผนภูมิจากเวิร์กบุ๊ค Excel การฝังอ็อบเจ็กต์จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนอ็อบเจ็กต์ที่เชื่อมโยงจะอ้างอิงไปยังไฟล์ภายนอก

PowerPoint สามารถแสดงอ็อบเจ็กต์เป็นไอคอนหรือแสดงตัวอย่างของเนื้อหาได้ การคลิกสองครั้งที่อ็อบเจ็กต์จะเปิดใช้งานเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) แทนที่อ็อบเจ็กต์ที่ฝังและที่เชื่อมโยงเป็น [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/).

## **เพิ่มกรอบวัตถุ OLE ลงในสไลด์**

เพื่อฝังเวิร์กบุ๊ค Excel ที่มีแผนภูมิ ให้ส่งไบต์ของเวิร์กบุ๊คและส่วนขยาย `xlsx` ไปที่ [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/). ส่วนขยายบ่งบอกประเภทไฟล์เพื่อให้ PowerPoint สามารถเลือกแอปพลิเคชันที่เกี่ยวข้องได้ ในตัวอย่างนี้ [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) จะวางเวิร์กบุ๊คบนสไลด์แรกและปรับขนาดกรอบให้ครอบคลุมสไลด์

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <drawing/size_f.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slideSize = presentation->get_SlideSize()->get_Size();
auto slide = presentation->get_Slide(0);

auto fileData = File::ReadAllBytes(u"book.xlsx");
auto dataInfo = MakeObject<OleEmbeddedDataInfo>(fileData, u"xlsx");
slide->get_Shapes()->AddOleObjectFrame(0, 0, slideSize.get_Width(), slideSize.get_Height(), dataInfo);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

### **เพิ่มกรอบวัตถุ OLE ที่เชื่อมโยง**

เวอร์ชันที่เชื่อมโยงของ [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) รับตัวระบุคลาส OLE และเส้นทางไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุเวิร์กบุ๊ค Excel ตัวอย่างจะวางกรอบขนาด 200 × 150 พ้อยท์ โดยเว้น 20 พ้อยท์จากขอบบนและซ้ายของสไลด์แรก เวิร์กบุ๊คต้องยังคงเข้าถึงได้ตามเส้นทางที่เก็บไว้เพื่อให้ PowerPoint สามารถเปิดได้

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto workbookPath = Path::GetFullPath(u"book.xlsx");
slide->get_Shapes()->AddOleObjectFrame(20, 20, 200, 150, u"Excel.Sheet.12", workbookPath);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **เข้าถึงกรอบวัตถุ OLE**

ใช้ [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) เพื่ออ่านไฟล์ที่เก็บอยู่ในกรอบ OLE ที่ฝัง ตัวอย่างนี้ตรวจสอบรูปทรงแรกบนสไลด์แรกและพิมพ์ส่วนขยายของไฟล์และจำนวนไบต์เมื่อมีข้อมูลที่ฝังอยู่

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Embedded file extension: " << data->get_EmbeddedFileExtension() << L", size: " << bytes->get_Length() << L" bytes." << std::endl;
```

### **เข้าถึงคุณสมบัติของกรอบวัตถุ OLE ที่เชื่อมโยง**

สำหรับกรอบที่เชื่อมโยง [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) จะคืนค่า `true` และ [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) ระบุไฟล์ต้นทาง ตัวอย่างพิมพ์เส้นทางที่เก็บไว้สำหรับรูปทรงแรกบนสไลด์แรก PPT สามารถเก็บเส้นทางสัมพันธ์ใน [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/) ได้ด้วย ซึ่งตัวอย่างจะพิมพ์เมื่อมีค่า

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.ppt");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

std::wcout << L"Linked file: " << frame->get_LinkPathLong() << std::endl;
if (!String::IsNullOrEmpty(frame->get_LinkPathRelative()))
{
    std::wcout << L"Relative path: " << frame->get_LinkPathRelative() << std::endl;
}
```

## **เปลี่ยนข้อมูลวัตถุ OLE**

{{% alert color="info" title="Note" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) เพื่อแก้ไขเวิร์กบุ๊คที่ฝัง
{{% /alert %}}

ตัวอย่างนี้คาดหวังว่ามีเวิร์กบุ๊ค XLSX ที่ฝังอยู่ในรูปทรงแรกของสไลด์แรก เปิดเวิร์กบุ๊คจากหน่วยความจำ เขียนป้ายกำกับและค่าสามค่าไปที่เซลล์ E1:E4 ในแผ่นงานแรก แล้วบันทึกเวิร์กบุ๊คกลับไปยังหน่วยความจำในรูปแบบ XLSX [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) จะทำการแทนที่ข้อมูลที่เก็บอยู่ในกรอบเพื่อให้เซลล์ที่แก้ไขแล้วพร้อมใช้งานเมื่อเปิดเวิร์กบุ๊คที่ฝัง

```cpp
#include "Aspose.Cells/Cell.h"
#include "Aspose.Cells/Cells.h"
#include "Aspose.Cells/Initializer.h"
#include "Aspose.Cells/OoxmlSaveOptions.h"
#include "Aspose.Cells/SaveFormat.h"
#include "Aspose.Cells/U16String.h"
#include "Aspose.Cells/Vector.h"
#include "Aspose.Cells/Workbook.h"
#include "Aspose.Cells/Worksheet.h"
#include "Aspose.Cells/WorksheetCollection.h"
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <vector>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
if (!extension.Equals(u"xlsx", StringComparison::OrdinalIgnoreCase))
{
    std::cout << "The embedded file is not an XLSX workbook." << std::endl;
    return;
}

Aspose::Cells::Startup();
{
    Aspose::Cells::Vector<uint8_t> input(bytes->data().data(), bytes->get_Length());
    Aspose::Cells::Workbook workbook(input);
    auto cells = workbook.GetWorksheets().Get(0).GetCells();
    cells.Get(0, 4).PutValue(Aspose::Cells::U16String("E"));
    cells.Get(1, 4).PutValue(12);
    cells.Get(2, 4).PutValue(14);
    cells.Get(3, 4).PutValue(15);

    Aspose::Cells::OoxmlSaveOptions options(Aspose::Cells::SaveFormat::Xlsx);
    auto output = workbook.Save(options);
    auto updatedBytes = MakeArray<uint8_t>(std::vector<uint8_t>(output.GetData(), output.GetData() + output.GetLength()));
    auto updatedData = MakeObject<OleEmbeddedDataInfo>(updatedBytes, u"xlsx");
    frame->SetEmbeddedData(updatedData);
}
Aspose::Cells::Cleanup();

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **ฝังประเภทไฟล์อื่นในสไลด์**

คุณสามารถฝังเอกสาร HTML, PDF, และไฟล์ ZIP ได้ ตัวอย่างนี้ใช้ [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) เพื่อวางเอกสาร HTML และไฟล์ ZIP ในกรอบแยกกันบนสไลด์แรก การเรียก [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) ด้วย `true` จะแสดงแต่ละไฟล์เป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดในแอปพลิเคชันที่เกี่ยวข้อง

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto htmlData = File::ReadAllBytes(u"sample.html");
auto htmlDataInfo = MakeObject<OleEmbeddedDataInfo>(htmlData, u"html");
auto htmlOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 120, 50, 50, htmlDataInfo);
htmlOleFrame->set_IsObjectIcon(true);

auto zipData = File::ReadAllBytes(u"sample.zip");
auto zipDataInfo = MakeObject<OleEmbeddedDataInfo>(zipData, u"zip");
auto zipOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 220, 50, 50, zipDataInfo);
zipOleFrame->set_IsObjectIcon(true);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **กำหนดประเภทไฟล์สำหรับวัตถุที่ฝัง**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) บรรยายรูปแบบของไบต์ที่ให้ หากรูปทรงแรกบนสไลด์แรกมีไฟล์ ZIP ที่มีส่วนขยายไม่ถูกต้อง ให้ใช้ [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) เพื่อแก้ไขประเภท ตัวอย่างพิมพ์ส่วนขยายปัจจุบันและบันทึกไบต์ของไฟล์เดียวกันด้วยส่วนขยาย `zip`

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Current embedded file extension: " << data->get_EmbeddedFileExtension() << std::endl;
auto archiveData = MakeObject<OleEmbeddedDataInfo>(bytes, u"zip");
frame->SetEmbeddedData(archiveData);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **ตั้งค่าภาพไอคอนและหัวข้อสำหรับวัตถุที่ฝัง**

เพื่อปรับแต่งไอคอนสำหรับวัตถุที่ฝัง ให้กำหนดภาพจากคอลเลกชันภาพของงานนำเสนอให้กับรูปภาพในรูปแบบที่คืนจาก [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) และตั้งชื่อหัวข้อด้วย [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/). ตัวอย่างใช้ภาพ PNG สำหรับรูปทรงแรกบนสไลด์แรกและเรียก [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) ด้วย `true` เพื่อแสดงไอคอนและหัวเรื่อง

```cpp
#include <DOM/IImageCollection.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IPictureFillFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlidesPicture.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto imageBytes = File::ReadAllBytes(u"image.png");
auto iconImage = presentation->get_Images()->AddImage(imageBytes);
frame->set_IsObjectIcon(true);
frame->get_SubstitutePictureFormat()->get_Picture()->set_Image(iconImage);
frame->set_SubstitutePictureTitle(u"Embedded workbook");

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **ป้องกันกรอบวัตถุ OLE ไม่ให้ถูกปรับขนาดและย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชตัวอย่างของวัตถุที่เชื่อมโยง กรอบอาจย้ายหรือเปลี่ยนขนาด เรียก [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) ด้วย `false` เพื่อขออัปเดตด้วยตนเองสำหรับลิงก์นั้น ตัวอย่างใช้การตั้งค่านี้กับรูปทรงแรกบนสไลด์แรกเมื่อเป็นกรอบ OLE ที่เชื่อมโยง

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

frame->set_UpdateAutomatic(false);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **สกัดไฟล์ที่ฝัง**

อ่าน [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) เพื่อสกัดไบต์ดั้งเดิมและ [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) เพื่อตั้งชื่อไฟล์ผลลัพธ์ ตัวอย่างสแกนรูปทรงระดับบนของสไลด์แรก ข้ามวัตถุที่เชื่อมโยง และเขียนไฟล์ที่ฝังแต่ละไฟล์ไปยังไดเรกทอรีปัจจุบัน ดัชนีรูปทรงช่วยแยกไฟล์ที่มีส่วนขยายเดียวกัน

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/io/file.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto extracted = 0;
for (auto index = 0; index < shapes->get_Count(); ++index)
{
    auto frame = AsCast<IOleObjectFrame>(shapes->idx_get(index));
    if (!frame || frame->get_IsObjectLink())
        continue;

    auto data = frame->get_EmbeddedData();
    auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
    if (!bytes || bytes->get_Length() == 0)
    {
        std::cout << "Shape " << index << " contains no embedded file data." << std::endl;
        continue;
    }

    auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
    auto path = Path::ChangeExtension(String::Format(u"OLE_object_{0}", index), extension);
    File::WriteAllBytes(path, bytes);
    ++extracted;
}

std::cout << "Extracted " << extracted << " embedded files." << std::endl;
```

## **รายการวัตถุ OLE ที่ฝังและเชื่อมโยง**

เมธอด [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) ระบุประเภทวัตถุ OLE ที่เชื่อมโยงกับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word ส่วนขยายไฟล์ที่ฝังเป็นค่าที่แยกจากกัน ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่เก็บได้

ตัวอย่างสแกนทุกสไลด์ใน `sample.pptx` และตาม [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) เข้าไปในกลุ่มย่อย สำหรับแต่ละ [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/) จะพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/), [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/), และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ว่างจะทำให้คอลัมน์สุดท้ายเป็นค่าว่าง ตัวอย่างอ่านเฉพาะเมตาดาต้าโดยไม่สกัด, ไม่เปิด, หรือไม่เปิดใช้งานเนื้อหา OLE

```cpp
#include <DOM/IGroupShape.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

auto reportObjects = [](const auto& self, const SharedPtr<IShapeCollection>& shapes, int slideNumber) -> void
{
    for (auto index = 0; index < shapes->get_Count(); ++index)
    {
        auto shape = shapes->idx_get(index);
        if (auto frame = AsCast<IOleObjectFrame>(shape))
        {
            std::wcout << slideNumber << L" | " << shape->get_Name() << L" | " << std::boolalpha << frame->get_IsObjectLink() << L" | " << frame->get_ObjectProgId() << std::endl;
        }
        else if (auto group = AsCast<IGroupShape>(shape))
        {
            self(self, group->get_Shapes(), slideNumber);
        }
    }
};

std::wcout << L"Slide | Shape | IsObjectLink | ObjectProgId" << std::endl;
for (auto index = 0; index < presentation->get_Slides()->get_Count(); ++index)
{
    auto slide = presentation->get_Slide(index);
    reportObjects(reportObjects, slide->get_Shapes(), slide->get_SlideNumber());
}
```

## **คำถามที่พบบ่อย**

**อะไรจะปรากฏเมื่อฉันส่งออกวัตถุ OLE ไปเป็น PDF หรือรูปภาพ?**  
การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่มองเห็นบนสไลด์ เพื่อควบคุมการแสดงผล ให้ตั้งค่าตัวอย่างแบบกำหนดเองก่อนส่งออก หากต้องการรวมไฟล์ที่ฝังเป็นไฟล์แนบ PDF ให้เรียก [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) ด้วย `true` ตัวเลือกนี้ปิดใช้งานโดยค่าเริ่มต้น ดู [รักษาไฟล์ OLE ที่ฝังเป็นไฟล์แนบ PDF](/slides/th/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)

**ฉันจะป้องกันการเปลี่ยนแปลงโดยไม่ได้ตั้งใจของกรอบ OLE ใน PowerPoint อย่างไร?**  
ใช้ [การล็อกระดับรูปทรง](/slides/th/cpp/applying-protection-to-presentation/) เพื่อจำกัดการกระทำ เช่น การย้ายหรือปรับขนาดกรอบ

**ทำไมวัตถุ Excel ที่เชื่อมโยงถึงย้ายหรือเปลี่ยนขนาดเมื่อฉันเปิดงานนำเสนอ?**  
PowerPoint อาจรีเฟรชตัวอย่างโดยใช้ขนาดของช่วงแผ่นงานที่เชื่อมโยง เพื่อให้ขนาดคงที่ ให้ปรับกรอบให้พอดีกับช่วงหรือสเกลช่วงให้เป็นกรอบคงที่และจัดเตรียมตัวอย่างที่ตรงกัน ดู [วิธีการทำงานสำหรับการปรับขนาด Worksheet](/slides/th/cpp/working-solution-for-worksheet-resizing/)

**งานนำเสนอ PPTX สามารถเก็บเส้นทางสัมพันธ์สำหรับวัตถุ OLE ที่เชื่อมโยงได้หรือไม่?**  
เส้นทางสัมพันธ์มีให้ใช้เฉพาะในรูปแบบ PPT เก่าเท่านั้น สำหรับ PPTX ให้ใช้เส้นทางเต็มที่ผู้รับสามารถเข้าถึงได้หรือฝังไฟล์ลงในงานนำเสนอ