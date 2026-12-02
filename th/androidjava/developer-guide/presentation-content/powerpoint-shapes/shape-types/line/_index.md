---
title: เพิ่มรูปทรงเส้นในงานนำเสนอบน Android
linktitle: เส้น
type: docs
weight: 50
url: /th/androidjava/line/
aliases:
  - /th/androidjava/Line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าเส้น
- ปรับแต่งเส้น
- รูปแบบเส้นประ
- หัวศร
- PowerPoint
- การนำเสนอ
- Android
- Java
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและหัวศรลงในสไลด์ PowerPoint บน Android ด้วย Aspose.Slides for Android via Java. ปรับความกว้างของเส้น, รูปแบบเส้นประ, สี, และหัวศรตามต้องการ."
---
## **ภาพรวม**

Aspose.Slides for Android via Java ให้คุณวาดเส้นบนสไลด์ PowerPoint และจัดรูปแบบด้วย Java ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงวิธีการตั้งตำแหน่งและความยาวของเส้น และวิธีที่เส้นขอบและหัวลูกศรกำหนดลักษณะของมัน

## **สร้างเส้นธรรมดา**

ใช้ [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) กับ [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) เพื่อวาดเส้นบนสไลด์แรก เส้นเริ่มจาก 50 พอยท์จากขอบซ้ายและ 150 พอยท์จากขอบบน ความกว้าง 300 พอยท์และความสูงเป็นศูนย์ทำให้เส้นขยายในแนวนอนไปทางขวา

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

## **สร้างเส้นรูปหัวศร**

ใช้ [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) เพื่อจัดรูปแบบเส้นและตั้งค่าจุดสิ้นสุดของเส้นอย่างอิสระ ในตัวอย่างนี้ รูปวงรีสั้นทำเครื่องหมายที่ปลายซ้ายและหัวศรสามเหลี่ยมยาวชี้ไปทางขวา เส้นขอบสีบานเย็นมีความกว้าง 10 พอยท์ โดยมีแถบหนาตัวหนึ่งระหว่างแถบบางสองแถบและรูปแบบเส้นจุด-ขีด-จุดที่ทำซ้ำ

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

## **เปรียบเทียบความกว้างของหัวศร**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) กำหนดความหนของเส้นเป็นพอยท์ ที่แต่ละปลายรูปแบบหัวศรกำหนดรูปร่าง ความยาวกำหนดขนาดตามแนวเส้น และความกว้างกำหนดขนาดตามทิศทางขวางของเส้น  
[setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) และ [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) รับขนาดสัมพัทธ์ที่กำหนดไว้ล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกสไตล์หัวศรที่มองเห็นได้ที่แต่ละปลายที่คุณต้องการจัดรูปแบบ หากตั้งค่าเป็น `None` การกำหนดความกว้างจะไม่มีผลที่ปลายนั้น  

ตัวอย่างนี้วาดเส้นสี่เส้นที่มีความหนา 6 พอยท์พร้อมหัวศรสามเหลี่ยมความยาวกลาง โดยเปลี่ยนเฉพาะความกว้างของหัวศร เส้นสุดท้ายรวมหัวศรเริ่มต้นแบบแคบกับหัวศรสิ้นสุดแบบกว้าง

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

จากบนลงล่าง PowerPoint แสดงหัวศรแคบสองหัว, หัวศรกลางสองหัว, หัวศรกว้างสองหัว, และหัวศรซ้ายแคบหนึ่งหัวที่จับคู่กับหัวศรขวากว้างหนึ่งหัว

![เส้นแนวนอนสี่เส้นที่มีความหนาเท่ากันพร้อมความกว้างของหัวศรเริ่มต้นและสิ้นสุดที่แตกต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะทำให้เส้นติดกับรูปร่างเมื่อพวกมันย้ายได้อย่างไร?**  
ใช้ [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) และ [แนบจุดสิ้นสุดของมันไปยังรูปร่าง](/slides/th/androidjava/connector/) เส้นธรรมดาจะคงอยู่ในตำแหน่งเมื่อรูปร่างย้าย

**ฉันจะอ่านการจัดรูปแบบเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**  
อ่าน [คุณสมบัติที่ใช้จริง](/slides/th/androidjava/shape-effective-properties/) [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) ให้ข้อมูลการตั้งค่าเส้นที่ได้รับการแก้ไข และ [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) ให้ข้อมูลการตั้งค่าเติมที่ได้รับการแก้ไข

**ฉันสามารถป้องกันผู้ใช้ไม่ให้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**  
ใช่ ใช้ [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) เพื่อ [ล็อกการเคลื่อนย้าย, การปรับขนาด หรือทั้งสองอย่าง](/slides/th/androidjava/applying-protection-to-presentation/).