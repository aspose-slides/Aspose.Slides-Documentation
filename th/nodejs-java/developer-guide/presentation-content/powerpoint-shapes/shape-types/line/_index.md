---
title: เพิ่มรูปทรงเส้นในงานนำเสนอด้วย JavaScript
linktitle: เส้น
type: docs
weight: 50
url: /th/nodejs-java/line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าเส้น
- ปรับแต่งเส้น
- รูปแบบเส้นประ
- หัวลูกศร
- PowerPoint
- งานนำเสนอ
- Node.js
- JavaScript
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและลูกศรในสไลด์ PowerPoint ด้วย JavaScript ผ่าน Aspose.Slides for Node.js via Java ปรับความกว้างของเส้น รูปแบบเส้นประ สี และหัวลูกศร"
---
## **ภาพรวม**

Aspose.Slides for Node.js via Java ให้คุณวาดเส้นบนสไลด์ PowerPoint และกำหนดรูปแบบใน JavaScript ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงว่าตำแหน่งและความยาวของเส้นถูกตั้งค่าอย่างไรและเส้นขอบและหัวลูกศรเปลี่ยนลักษณะอย่างไร

## **สร้างเส้นตรงธรรมดา**

ใช้ [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) กับ [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) เพื่อวาดเส้นบนสไลด์แรก เส้นเริ่มต้นที่ 50 จุดจากขอบซ้ายและ 150 จุดจากด้านบน ความกว้าง 300 จุดและความสูงศูนย์ทำให้เส้นขยายแนวนอนไปทางขวา

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **สร้างเส้นที่มีหัวลูกศร**

ใช้ [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) เพื่อกำหนดรูปแบบของเส้นและตั้งค่าจุดปลายของเส้นแยกกัน ในตัวอย่างนี้ รูปรีสั้นทำเครื่องหมายที่ปลายด้านซ้ายและหัวลูกศรสามเหลี่ยมยาวชี้ไปทางขวา เส้นขอบสีแดงเข้มกว้าง 10 จุด มีแถบหนาหนึ่งแถบระหว่างสองแถบบางและลวดลายจุดขีดต่อเนื่อง

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **เปรียบเทียบความกว้างของหัวลูกศร**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) กำหนดความหนาของเส้นเป็นหน่วยจุด ที่แต่ละปลายสไตล์หัวลูกศรกำหนดรูปทรง ความยาวกำหนดขนาดตามเส้น และความกว้างกำหนดขนาดข้ามเส้น [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) และ [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) แต่ละฟังก์ชันรับขนาดสัมพัทธ์ที่กำหนดไว้ล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกสไตล์หัวลูกศรที่มองเห็นได้ที่แต่ละปลายที่คุณต้องการกำหนดค่า โดยใช้ `None` ความกว้างจะไม่มีผลต่อปลายนั้น

ตัวอย่างนี้วาดเส้น 4 เส้นที่มีความหนา 6 จุดพร้อมหัวลูกศรสามเหลี่ยมความยาวปานกลาง มีการเปลี่ยนแค่ความกว้างของหัวลูกศรเท่านั้น เส้นสุดท้ายผสานหัวลูกศรเริ่มต้นแบบแคบกับหัวลูกศรสิ้นสุดแบบกว้าง

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

จากบนลงล่าง PowerPoint แสดงหัวลูกศรแคบสองหัว, หัวลูกศรปานกลางสองหัว, หัวลูกศรกว้างสองหัว, และหัวลูกศรด้านซ้ายแบบแคบคู่กับหัวลูกศรด้านขวาแบบกว้าง

![เส้นแนวนอนสี่เส้นที่ความหน่าเท่ากันแต่หัวลูกศรเริ่มต้นและสิ้นสุดมีความกว้างต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะให้เส้นคงเชื่อมต่อกับรูปร่างเมื่อพวกมันเคลื่อนย้ายได้อย่างไร?**

ใช้ [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) และ [ผูกจุดปลายเข้ากับรูปร่าง](/slides/th/nodejs-java/connector/). เส้นธรรมดาจะคงที่เมื่อรูปร่างเคลื่อนย้าย

**ฉันจะอ่านการจัดรูปแบบของเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**

อ่าน [คุณสมบัติที่มีผล](/slides/th/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) ให้การตั้งค่าเส้นขอบที่ประมวลผลแล้ว และ `LineFillFormatEffectiveData` ให้การตั้งค่าสีเติมที่ประมวลผลแล้ว

**ฉันสามารถป้องกันไม่ให้ผู้ใช้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**

Yes. ใช้ [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) เพื่อ [ล็อกการเคลื่อนย้าย, การปรับขนาด หรือทั้งสอง](/slides/th/nodejs-java/applying-protection-to-presentation/).