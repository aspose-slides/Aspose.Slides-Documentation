---
title: เพิ่มรูปทรงเส้นในงานนำเสนอด้วย Python
linktitle: เส้น
type: docs
weight: 50
url: /th/python-net/line/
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
- งานนำเสนอ
- Python
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและลูกศรลงในสไลด์ PowerPoint ด้วย Python ผ่าน .NET ของ Aspose.Slides for Python. ปรับความกว้างของเส้น, รูปแบบเส้นประ, สี และหัวศรให้เหมาะสม."
---
## **ภาพรวม**

Aspose.Slides for Python via .NET ให้คุณวาดเส้นบนสไลด์ PowerPoint และจัดรูปแบบเส้นเหล่านั้นด้วย Python ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงวิธีการกำหนดตำแหน่งและความยาวของเส้น รวมถึงวิธีการเปลี่ยนลักษณะของเส้นและหัวลูกศร

## **สร้างเส้นธรรมดา**

ใช้ [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) ร่วมกับ [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) เพื่อวาดเส้นบนสไลด์แรก เส้นเริ่มจาก 50 จุดจากขอบซ้ายและ 150 จุดจากด้านบน ความกว้าง 300 จุดและความสูงเป็นศูนย์ทำให้เส้นขยายแนวนอนไปทางขวา

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **สร้างเส้นหัวศร**

ใช้ [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) เพื่อจัดรูปแบบเส้นและกำหนดจุดสิ้นสุดของเส้นแยกกัน ในตัวอย่างนี้ รูปไข่สั้นทำเครื่องหมายที่ปลายซ้าย และหัวศรรูปสามเหลี่ยมยาวชี้ไปทางขวา เส้นสีแดงม่วงมีความกว้าง 10 จุด มีแถบหนาหนึ่งแถบระหว่างแถบบางสองแถบและมีลวดลาย dash‑dot ที่ทำซ้ำ

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **เปรียบเทียบความกว้างของหัวศร**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) กำหนดความหนาของเส้นเป็นจุด ที่แต่ละปลาย สไตล์หัวศรกำหนดรูปทรง ความยาวกำหนดขนาดตามแนวเส้น และความกว้างกำหนดขนาดข้ามแนวเส้น [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) และ [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) แต่ละตัวรับค่าขนาดสัมพันธ์ที่กำหนดไว้ล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM`, หรือ `WIDE` เลือกสไตล์หัวศรที่มองเห็นได้ที่แต่ละปลายที่คุณต้องการกำหนดค่า หากตั้งเป็น `NONE` การตั้งค่าความกว้างจะไม่มีผลต่อการแสดงผลที่ปลายนั้น

ตัวอย่างนี้วาดเส้น 4 เส้นที่มีความหนา 6 จุดพร้อมหัวศรทรงสามเหลี่ยมความยาวปานกลาง เพียงความกว้างของหัวศรที่เปลี่ยนแปลง เส้นสุดท้ายผสมหัวศรเริ่มต้นแบบแคบกับหัวศรสิ้นสุดแบบกว้าง

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

จากบนลงล่าง PowerPoint แสดงหัวศรแคบสองหัว, หัวศรปานกลางสองหัว, หัวศรกว้างสองหัว, และหัวศรซ้ายแคบคู่กับหัวศรขวากว้าง

![เส้นแนวนอนสี่เส้นที่มีความหนาเท่ากันแต่หัวศรเริ่มต้นและสิ้นสุดมีความกว้างต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะทำให้เส้นคงติดกับรูปทรงเมื่อพวกมันเคลื่อนที่ได้อย่างไร?**

ใช้ [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) และ [แนบจุดปลายของมันกับรูปทรง](/slides/th/python-net/connector/) เส้นธรรมดาจะคงตำแหน่งเมื่อรูปทรงเคลื่อนที่

**ฉันจะอ่านการจัดรูปแบบเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**

อ่าน [effective properties](/slides/th/python-net/shape-effective-properties/) [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) ให้ข้อมูลการตั้งค่าส Stroke ที่สรุปแล้ว และ [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) ให้ข้อมูลการตั้งค่า Fill ที่สรุปแล้ว

**ฉันสามารถป้องกันไม่ให้ผู้ใช้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**

ได้ ใช้ [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) เพื่อ [ล็อกการเคลื่อนย้าย, การปรับขนาด, หรือทั้งสอง](/slides/th/python-net/applying-protection-to-presentation/)