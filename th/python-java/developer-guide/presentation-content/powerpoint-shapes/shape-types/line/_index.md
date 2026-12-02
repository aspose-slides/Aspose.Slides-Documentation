---
title: เพิ่มรูปทรงเส้นในงานนำเสนอด้วย Python ผ่าน Java
linktitle: เส้น
type: docs
weight: 50
url: /th/python-java/line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าเส้น
- ปรับแต่งเส้น
- สไตล์จุดประสาน
- หัวศร
- PowerPoint
- งานนำเสนอ
- Python
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและหัวศรลงในสไลด์ PowerPoint ด้วย Python โดยใช้ Aspose.Slides for Python ผ่าน Java. ปรับความกว้างของเส้น, รูปแบบจุดประสาน, สี, และหัวศรตามต้องการ."
---
## **ภาพรวม**

Aspose.Slides for Python via Java ให้คุณวาดเส้นบนสไลด์ PowerPoint และจัดรูปแบบเส้นเหล่านั้นด้วย Python ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงวิธีการกำหนดตำแหน่งและความยาวของเส้น รวมถึงวิธีที่เส้นและหัวลูกศรเปลี่ยนรูปแบบการแสดงผลของมัน.

## **สร้างเส้นธรรมดา**

ใช้ [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) พร้อมกับ [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) เพื่อวาดเส้นบนสไลด์แรก เส้นจะเริ่มที่ห่างจากขอบซ้าย 50 พอยต์และจากด้านบน 150 พอยต์ ความกว้าง 300 พอยต์และความสูงศูนย์ทำให้เส้นขยายในแนวนอนไปทางขวา.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **สร้างเส้นรูปหัวศร**

ใช้ [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) เพื่อกำหนดสไตล์ของเส้นและตั้งค่าจุดสิ้นสุดอย่างอิสระ ตัวอย่างนี้มีวงรีสั้นทำเครื่องหมายที่ปลายซ้ายและหัวศรสามเหลี่ยมยาวชี้ไปทางขวา เส้นสีแดงเลือดหมูกว้าง 10 พอยต์ โดยมีแถบหนาหนึ่งแถบอยู่ระหว่างแถบบางสองแถบและลวดลายจุดประสานซ้ำ.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **เปรียบเทียบความกว้างของหัวศร**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) กำหนดความหนาของเส้นเป็นพอยต์ ที่แต่ละปลายสไตล์หัวศรกำหนดรูปร่าง ความยาวกำหนดขนาดตามแนวเส้น และความกว้างกำหนดขนาดแนวขวางของหัวศร [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) และ [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) รับค่าขนาดสัมพันธ์ที่กำหนดไว้ล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกสไตล์หัวศรที่มองเห็นได้ที่แต่ละปลายที่ต้องการจัดรูปแบบ หากตั้งเป็น `None` ความกว้างจะไม่มีผลต่อปลายนั้น.

ตัวอย่างนี้วาดเส้น 4 เส้นที่มีความหนา 6 พอยต์พร้อมหัวศรสามเหลี่ยมความยาวปานกลาง มีการเปลี่ยนแปลงเฉพาะความกว้างของหัวศรเท่านั้น เส้นสุดท้ายรวมหัวศรเริ่มต้นแบบแคบกับหัวศรสิ้นสุดแบบกว้าง.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpage.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

จากบนลงล่าง PowerPoint แสดงหัวศรแคบสองหัว, หัวศรปานกลางสองหัว, หัวศรกว้างสองหัว, และหัวศรซ้ายแคบหนึ่งหัวที่จับคู่กับหัวศรขวากว้างหนึ่งหัว.

![เส้นแนวนอนสี่เส้นที่มีความหนาเท่ากันแต่หัวศรเริ่มต้นและสิ้นสุดที่มีความกว้างต่างกัน](arrowhead-widths.png)

## **FAQ**

**ฉันจะทำให้เส้นคงที่ต่อรูปร่างเมื่อมันเคลื่อนที่ได้อย่างไร?**

ใช้ [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) และ [attach its endpoints to the shapes](/slides/th/python-java/connector/) เส้นธรรมดาจะคงอยู่ที่ตำแหน่งเมื่อรูปร่างเคลื่อนที่.

**ฉันจะอ่านการจัดรูปแบบเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**

อ่าน [effective properties](/slides/th/python-java/shape-effective-properties/) [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) คืนค่าการตั้งค่าเส้นที่ได้รับการแก้ไขรวมถึงการตั้งค่าการเติมที่มีประสิทธิภาพ.

**ฉันสามารถป้องกันไม่ให้ผู้ใช้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**

ได้. ใช้ [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) เพื่อ [lock movement, resizing, or both](/slides/th/python-java/applying-protection-to-presentation/).