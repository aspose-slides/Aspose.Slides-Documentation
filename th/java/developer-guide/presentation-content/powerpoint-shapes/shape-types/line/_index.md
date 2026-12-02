---
title: เพิ่มรูปทรงเส้นให้กับงานนำเสนอใน Java
linktitle: เส้น
type: docs
weight: 50
url: /th/java/line/
aliases:
  - /th/java/Line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าเส้น
- ปรับแต่งเส้น
- สไตล์เส้นประ
- หัวลูกศร
- PowerPoint
- งานนำเสนอ
- Java
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและหัวลูกศรในสไลด์ PowerPoint ด้วย Java ผ่าน Aspose.Slides for Java ปรับความกว้างของเส้น รูปแบบการประ สี และหัวลูกศรให้ตามต้องการ."
---
## **ภาพรวม**

Aspose.Slides for Java ให้คุณวาดเส้นบนสไลด์ PowerPoint และจัดรูปแบบใน Java ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงวิธีตั้งค่าตำแหน่งและความยาวของมันและวิธีที่เส้นขอบและหัวลูกศรเปลี่ยนรูปลักษณ์ของมัน

## **สร้างเส้นธรรมดา**

ใช้ [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) กับ [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) เพื่อวาดเส้นบนสไลด์แรก เส้นเริ่มจากด้านซ้ายห่าง 50 จุดและจากด้านบนห่าง 150 จุด ความกว้าง 300 จุดและความสูงเป็นศูนย์ทำให้มันขยายแนวนอนไปทางขวา

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **สร้างเส้นหัวลูกศร**

ใช้ [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) เพื่อกำหนดสไตล์ให้กับเส้นและตั้งค่าจุดสิ้นสุดของมันอย่างอิสระ ในตัวอย่างนี้ รูปไข่สั้นทำเครื่องหมายที่ปลายซ้ายและหัวลูกศรสามเหลี่ยมยาวชี้ไปทางขวา เส้นขอบสีบอร์นกว้าง 10 จุด มีแถบหนาหนึ่งแถบระหว่างแถบบางสองแถบและรูปแบบจุดประทัด-เส้นประที่ทำซ้ำ

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **เปรียบเทียบความกว้างของหัวลูกศร**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) กำหนดความหนาของเส้นเป็นจุด ที่แต่ละปลาย สไตล์หัวลูกศรกำหนดรูปทรง ความยาวตั้งค่าขนาดของหัวตามเส้นและความกว้างตั้งค่าขนาดของหัวข้ามเส้น [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) และ [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) รับค่าขนาดสัมพัทธ์ที่กำหนดล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกสไตล์หัวลูกศรที่มองเห็นได้ที่แต่ละปลายที่คุณต้องการจัดรูปแบบ หากใช้ `None` การตั้งค่าความกว้างจะไม่มีผลที่มองเห็นได้ที่ปลายนั้น

ตัวอย่างนี้วาดเส้น 6 จุดสี่เส้นที่มีหัวลูกศรสามเหลี่ยมความยาวกลาง โดยเปลี่ยนเฉพาะความกว้างของหัวลูกศรเท่านั้น เส้นสุดท้ายรวมหัวลูกศรเริ่มต้นแคบกับหัวลูกศรสิ้นสุดกว้าง

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

จากบนลงล่าง PowerPoint แสดงหัวลูกศรแคบสองหัว, หัวลูกศรกลางสองหัว, หัวลูกศรกว้างสองหัว, และหัวลูกศรซ้ายแคบคู่กับหัวลูกศรขวากว้าง

![เส้นแนวนอนสี่เส้นที่มีความหนาเท่ากันแต่หัวลูกศรเริ่มต้นและสิ้นสุดที่แตกต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะทำให้เส้นคงติดกับรูปร่างเมื่อพวกมันเคลื่อนที่ได้อย่างไร?**  
ใช้ [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) และ [แนบจุดสิ้นสุดของมันไปยังรูปร่าง](/slides/th/java/connector/). เส้นธรรมดาจะคงที่เมื่อรูปร่างเคลื่อนที่

**ฉันจะอ่านการจัดรูปแบบเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**  
อ่าน [คุณสมบัติที่มีผล](/slides/th/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) ให้การตั้งค่าเส้นขอบที่กำหนดแล้ว และ [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) ให้การตั้งค่าการเติมที่กำหนดแล้ว

**ฉันสามารถป้องกันไม่ให้ผู้ใช้เคลื่อนย้ายหรือปรับขนาดเส้นได้หรือไม่?**  
ใช่. ใช้ [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) เพื่อ [ล็อกการเคลื่อนย้าย, การปรับขนาด หรือทั้งสองอย่าง](/slides/th/java/applying-protection-to-presentation/).