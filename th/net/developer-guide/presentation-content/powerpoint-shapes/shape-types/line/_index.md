---
title: เพิ่มรูปทรงเส้นให้กับการนำเสนอใน .NET
linktitle: เส้น
type: docs
weight: 50
url: /th/net/line/
aliases:
  - /th/net/Line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าลักษณะเส้น
- ปรับแต่งเส้น
- สไตล์จุดประจาย
- หัวศร
- PowerPoint
- การนำเสนอ
- .NET
- C#
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและหัวศรลงในสไลด์ PowerPoint ด้วย C# และ Aspose.Slides สำหรับ .NET. ปรับความกว้างของเส้น, รูปแบบจุดประจาย, สี, และหัวศร."
---
## **ภาพรวม**

Aspose.Slides for .NET ให้คุณวาดเส้นบนสไลด์ PowerPoint และกำหนดรูปแบบใน C#. ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงวิธีการตั้งค่าตำแหน่งและความยาวของเส้น รวมถึงวิธีการที่สไตล์เส้นและหัวลูกศรเปลี่ยนลักษณะของมัน

## **สร้างเส้นธรรมดา**

ใช้ [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) พร้อมกับ [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) เพื่อวาดเส้นบนสไลด์แรก เส้นจะเริ่มจากตำแหน่ง 50 จุดจากขอบซ้ายและ 150 จุดจากด้านบน ความกว้าง 300 จุดและความสูงเป็นศูนย์ทำให้เส้นขยายไปในแนวนอนทางขวา

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **สร้างเส้นหัวศร**

ใช้ [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) เพื่อกำหนดสไตล์ของเส้นและตั้งค่าจุดสิ้นสุดแยกกัน ในตัวอย่างนี้ ววงรีสั้นทำเครื่องหมายที่ด้านซ้ายและหัวศรสามเหลี่ยมยาวชี้ไปทางขวา เส้นสีแดงเข้มมีความกว้าง 10 จุด, มีเส้นแนวหนาตรงกลางระหว่างเส้นแนวบางสองเส้นและรูปแบบจุดขีด-จุดที่ทำซ้ำ

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **เปรียบเทียบความกว้างของหัวศร**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) กำหนดความหนาของเส้นเป็นจุด ที่แต่ละด้าน สไตล์หัวศรกำหนดรูปทรง ความยาวกำหนดขนาดตามเส้น และความกว้างกำหนดขนาดข้ามเส้น [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) และ [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) แต่ละตัวรับค่าขนาดสัมพัทธ์ที่กำหนดไว้ล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกสไตล์หัวศรที่มองเห็นได้ที่แต่ละด้านที่ต้องการกำหนดค่า ด้วยค่า `None` ความกว้างจะไม่มีผลที่มองเห็นได้ที่ด้านนั้น

ตัวอย่างนี้วาดเส้น 4 เส้นที่มีความหนา 6 จุดพร้อมหัวศรสามเหลี่ยมความยาวปานกลาง เพียงความกว้างของหัวศรเท่านั้นที่เปลี่ยนแปลง เส้นสุดท้ายรวมหัวศรเริ่มต้นแบบแคบกับหัวศรจบแบบกว้าง

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

จากบนลงล่าง PowerPoint แสดงหัวศรแคบสองหัว, หัวศรปานกลางสองหัว, หัวศรกว้างสองหัว, และหัวศรด้านซ้ายแบบแคบที่จับคู่กับหัวศรด้านขวาแบบกว้าง

![เส้นแนวนอนสี่เส้นที่มีความหนาเท่ากันแต่หัวศรเริ่มต้นและจบที่มีความกว้างต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะทำให้เส้นคงติดกับรูปร่างเมื่อพวกมันเคลื่อนที่ได้อย่างไร?**

ใช้ [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) และ [เชื่อมต่อจุดสิ้นสุดของมันกับรูปทรง](/slides/th/net/connector/). เส้นธรรมดาจะคงที่เมื่อรูปทรงเคลื่อนที่

**ฉันจะอ่านการจัดรูปแบบของเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**

อ่าน [คุณสมบัติที่มีผล](/slides/th/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) ให้ค่าการกำหนดเส้นที่ได้สรุปแล้ว และ [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) ให้ค่าการกำหนดการเติมที่ได้สรุปแล้ว

**ฉันสามารถป้องกันไม่ให้ผู้ใช้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**

ใช่. ใช้ [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) เพื่อ [ล็อกการเคลื่อนที่, การปรับขนาด, หรือทั้งสอง](/slides/th/net/applying-protection-to-presentation/).