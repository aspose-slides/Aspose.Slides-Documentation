---
title: เพิ่มรูปทรงเส้นในงานนำเสนอด้วย C++
linktitle: เส้น
type: docs
weight: 50
url: /th/cpp/line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าเส้น
- ปรับแต่งเส้น
- สไตล์เส้นประ
- หัวศร
- PowerPoint
- งานนำเสนอ
- C++
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและหัวศรลงในสไลด์ PowerPoint ด้วย C++ ด้วย Aspose.Slides for C++. ปรับแต่งความกว้างของเส้น แบบเส้นประ สี และหัวศร"
---
## **ภาพรวม**

Aspose.Slides for C++ ให้คุณวาดเส้นบนสไลด์ PowerPoint และจัดรูปแบบใน C++ ตัวอย่างด้านล่างใช้เส้นราบเดียวกันเพื่อแสดงวิธีการตั้งตำแหน่งและความยาวของเส้น รวมถึงการเปลี่ยนแปลงลักษณะของขอบและหัวศร

## **สร้างเส้นธรรมดา**

ใช้ [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) กับ [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) เพื่อวาดเส้นบนสไลด์แรก เส้นเริ่มที่ 50 พอยต์จากขอบซ้ายและ 150 พอยต์จากด้านบน ความกว้าง 300 พอยต์และความสูงศูนย์ทำให้เส้นขยายออกทางขวาในแนวนอน

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **สร้างเส้นรูปร่างศร**

ใช้ [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) เพื่อจัดสไตล์ให้กับเส้นและตั้งค่าจุดสิ้นสุดอย่างอิสระ ในตัวอย่างนี้ รูปไข่สั้นทำเครื่องหมายที่ปลายซ้ายและหัวศรสามเหลี่ยมยาวชี้ไปทางขวา เส้นสีแดงเข้มมีความกว้าง 10 พอยต์ มีแถบหนาหนึ่งแถบระหว่างแถบบางสองแถบและรูปแบบ dash‑dot วนซ้ำ

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **เปรียบเทียบความกว้างของหัวศร**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) กำหนดความหนาของเส้นเป็นพอยต์ ที่แต่ละปลาย สไตล์หัวศรจะกำหนดรูปทรง ความยาวกำหนดขนาดตามเส้น และความกว้างกำหนดขนาดข้ามเส้น [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) และ [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) รับค่าขนาดสัมพัทธ์ที่กำหนดไว้จาก [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกสไตล์หัวศรที่มองเห็นได้ที่แต่ละปลายที่ต้องการจัดรูปแบบ หากตั้งค่าเป็น `None` ความกว้างจะไม่มีผลต่อปลายนั้น

ตัวอย่างนี้วาดเส้น 4 เส้นที่ความหนา 6 พอยต์พร้อมหัวศรสามเหลี่ยมความยาวปานกลาง เพียงความกว้างของหัวศรที่เปลี่ยนแปลง เส้นสุดท้ายรวมหัวศรเริ่มต้นแบบแคบกับหัวศรสิ้นสุดแบบกว้าง

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

จากบนลงล่าง PowerPoint แสดงหัวศรแคบสองหัว, หัวศรปานกลางสองหัว, หัวศรกว้างสองหัว, และหัวศรซ้ายแบบแคบคู่กับหัวศรขวาแบบกว้าง

![เส้นแนวนอนสี่เส้นที่ความหนาเท่ากันพร้อมหัวศรเริ่มต้นและสิ้นสุดที่กว้างต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะทำให้เส้นค้างอยู่กับรูปร่างเมื่อพวกมันเคลื่อนที่ได้อย่างไร?**

ใช้ [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) และ [attach its endpoints to the shapes](/slides/th/cpp/connector/) เส้นธรรมดาจะคงที่เมื่อรูปร่างเคลื่อนที่

**ฉันจะอ่านรูปแบบของเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**

อ่าน [effective properties](/slides/th/cpp/shape-effective-properties/) [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) ให้ข้อมูลการตั้งค่าขอบที่ได้รับการแก้ไขแล้ว และ [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) ให้ข้อมูลการตั้งค่าการเติมที่ได้รับการแก้ไขแล้ว

**ฉันสามารถป้องกันผู้ใช้ไม่ให้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**

ได้ ใช้ [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) เพื่อ [lock movement, resizing, or both](/slides/th/cpp/applying-protection-to-presentation/)