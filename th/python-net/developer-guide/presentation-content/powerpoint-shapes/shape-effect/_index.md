---
title: ใช้เอฟเฟกต์รูปทรงในงานนำเสนอด้วย Python
linktitle: เอฟเฟกต์รูปทรง
type: docs
weight: 30
url: /th/python-net/shape-effect
keywords:
- เอฟเฟกต์รูปทรง
- เอฟเฟกต์เงา
- เอฟเฟกต์การสะท้อน
- เอฟเฟกต์แสงเรืองแสง
- เอฟเฟกต์ขอบนุ่ม
- รูปแบบเอฟเฟกต์
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "แปลงไฟล์ PPT, PPTX และ ODP ของคุณด้วยเอฟเฟกต์รูปทรงขั้นสูงโดยใช้ Aspose.Slides สำหรับ Python—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในไม่กี่วินาที."
---
## **บทนำ**

ขณะที่เอฟเฟกต์ใน PowerPoint สามารถใช้ทำให้รูปทรงเด่นขึ้น แต่ก็แตกต่างจาก [การเติม](/slides/th/python-net/shape-formatting/#gradient-fill) หรือขอบ การใช้เอฟเฟกต์ PowerPoint คุณสามารถสร้างการสะท้อนที่โน้มน้าวใจบนรูปทรง กระจายแสงเรืองรอบรูปทรง ฯลฯ

![เอฟเฟกต์รูปทรง](shape-effect.png)

PowerPoint มีเอฟเฟกต์หกประเภทที่สามารถนำไปใช้กับรูปทรงได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟกต์กับรูปทรงได้

บางการผสมผสานของเอฟเฟกต์ดูดีกว่าการผสมอื่น ๆ ด้วยเหตุนี้ PowerPoint มีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset โดยพื้นฐานคือการผสมที่ดูดีของสองหรือหลายเอฟเฟกต์ การเลือก Preset จะทำให้คุณไม่ต้องเสียเวลาในการทดสอบหรือผสมเอฟเฟกต์ต่าง ๆ เพื่อหาแนวการผสมที่เหมาะสม

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) ที่ให้คุณใช้เอฟเฟกต์เดียวกันกับรูปทรงในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟกต์เงา**

Aspose.Slides for Python via .NET รองรับเงานอกและเงาภายในสำหรับรูปทรง คุณสามารถปรับแต่งสี, ทิศทาง, ระยะทางและรัศมีการเบลนด์ให้ตรงกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด่นขึ้นจากพื้นหลังสไลด์ เงาจะต่อออกนอกขอบของรูปทรง ทำให้ดูเหมือนรูปทรงลอยขึ้นเหนือสไลด์ ปรับสี, ทิศทาง, ระยะทางและรัศมีการเบลนด์ให้สอดคล้องกับแสงและสไตล์ของเทมเพลตของคุณ

โค้ด Python นี้แสดงวิธีใช้ [เอฟเฟ็กต์เงานอก](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) กับสี่เหลี่ยมผืนผ้า:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![เอฟเฟกต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางเงาเมื่อรูปร่างหมุน**

โดยค่าเริ่มต้น [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) เป็น `True` ทำให้เงาหมุนตามรูปทรง เพื่อให้รูปทรงที่มีการหมุนต่างกันดูเหมือนได้รับแสงจากทิศเดียวกัน ให้ตั้งค่าคุณสมบัตินี้เป็น `False` และกำหนด [ทิศทาง](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) เดียวกันให้กับเงา

ตัวอย่างสร้างลูกศรสองลูกที่มีเงาสีเทาเลื่อน 42 จุดไปทางขวา (`direction = 0`) แล้วทำสำเนาสไลด์และหมุนทั้งสองลูกศร 90° ตามเข็มนาฬิกา

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

บนสไลด์ที่สอง ลูกศรซ้ายทำเงาตกลงด้านล่าง ส่วนลูกศขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งค่าไว้ยังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90°. เงาทั้งสองเริ่มจากด้านขวา หลังการหมุน เงาย้ายไปด้านล่างของลูกศรซ้ายและคงอยู่ทางด้านขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาใน**

เมื่อทำสำเนาการออกแบบของเทมเพลต ให้ใช้เงาในเพื่อให้การ์ดหรือแผงดูเหมือนถูกฝังเข้าไป เงานอกขยายออกนอกรูปทรงและทำให้ดูลอยขึ้น ในขณะเดียวกันเงาในจะทำให้ขอบภายในเงามืดลง

เรียก [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) แล้วกำหนดค่า [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) ค่ารัศมีการเบลนด์ที่ใหญ่จะทำให้ขอบนุ่มขึ้น

ตัวอย่าง Python นี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![สี่เหลี่ยมผืนผ้าสีฟ้าอ่อนพร้อมเงาใน](inner_shadow_effect.png)

เพื่อเอาเงาในออกให้เรียก [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) บนรูปแบบเอฟเฟกต์ของรูปทรง

### **ใช้ เปลี่ยน และลบเงา Preset**

เรียก [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) แล้วตั้งค่า [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) ของเงาเป็นค่าประเภท [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) เพื่อสลับสไตล์ ให้เปลี่ยน Preset บนรูปทรงเดียวกัน เรียก [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) เพื่อลบเงาโดยคงการเติมและขอบไว้

ตัวอย่างนี้แสดงสี่ขั้นตอนเคียงข้างกันในสไลด์เดียว มันทำสำเนาสี่เหลี่ยมก่อนแต่ละการเปลี่ยนแปลงเพื่อให้คุณเปรียบเทียบผลลัพธ์ ทั้งสองเงาเลื่อน 10 จุด ทิศทาง 225° จะทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม และ 45° จะทำให้เงาที่สองอยู่ด้านล่างขวา

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillFormat.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| ต้นฉบับ | Preset แรก | Preset ที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![Top-left drop shadow](preset_shadow_top_left.png) | ![Bottom-right drop shadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **ใช้เอฟเฟ็กต์การสะท้อน**

เพื่อใช้เอฟเฟ็กต์การสะท้อนใน Aspose.Slides for Python via .NET คุณสามารถเพิ่มการสะท้อนคล้ายกระจกให้กับรูปทรง ปรับพารามิเตอร์เช่นระยะทาง, ความโปร่งใสและขนาด เอฟเฟ็กต์นี้ช่วยยกระดับความสวยงามของงานนำเสนอโดยทำให้รูปทรงดูเป็นมืออาชีพและหรูหรามากขึ้น ใช้งานง่ายด้วยโค้ดไม่กี่บรรทัด ทำให้สามารถประยุกต์ใช้ได้เร็วบนหลายองค์ประกอบเพื่อความสอดคล้องของการออกแบบ

โค้ด Python นี้แสดงวิธีใช้ [เอฟเฟ็กต์การสะท้อน](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) กับรูปทรง:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![เอฟเฟ็กต์การสะท้อน](reflection_effect.png)

### **ควบคุมการจางของการสะท้อน**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) และ [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) ระบุ **ตำแหน่ง** ที่การจางเริ่มและสิ้นสุด เป็นเปอร์เซ็นต์ของระยะทางตามไล่ระดับสี [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) และ [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) ระบุ **ความทึบ** ของการสะท้อนที่ตำแหน่งเหล่านั้น ตัวอย่างเช่น เมื่อกำหนดตำแหน่งเป็น 0% และ 50% และความทึบเป็น 80% และ 0% การสะท้อนจะเริ่มที่ความทึบ 80% แล้วค่อยโปร่งใสเต็มที่เมื่อครึ่งหนึ่งของไล่ระดับสี

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) กำหนดมุมที่การสะท้อนเลื่อนออกจากรูปทรง [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) กำหนดมุมที่ความทึบเปลี่ยน ตัวอย่างวางการสะท้อนทั้งห้าไว้ด้านล่างสี่เหลี่ยมของแต่ละรูปและคงขนาด, ระยะและการเบลนด์เท่าเดิม

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![ห้าสี่เหลี่ยมมีป้ายกำกับในแถวเดียวกัน การสะท้อนสี่อันแรกจางลงด้านล่างและอันสุดท้ายจางไปทางขวา](reflection_fade.png)

การอธิบายแสดงการตั้งค่าห้าแบบจากซ้ายไปขวา

- **พื้นฐาน.** ความทึบลดจาก 80% เป็น 0% ทั้งความสูงของการสะท้อน
- **เริ่มช้ากว่า.** ครึ่งบนคงความทึบ 80% การจางเริ่มที่ครึ่งล่าง
- **จบเร็วกว่า.** การสะท้อนถึง 0% ความทึบที่ครึ่งล่าง ทำให้ครึ่งล่างโปร่งใส
- **ความทึบต่างกัน.** การจางครอบความสูงเต็ม เริ่มที่ความทึบ 50% และจบที่ 25% ทำให้ขอบล่างยังมองเห็นได้
- **จางแนวนอน.** เปรียบเทียบสี่เหลี่ยมสุดท้ายกับพื้นฐานที่ซ้ายสุด ทั้งสองการสะท้อนเลื่อนลงที่ 90° การเปลี่ยนมุมจางจาก 90° เป็น 0° จะทำให้ไล่ระดับสีหันไปทางขวา

## **ใช้เอฟเฟ็กต์แสงเรืองแสง**

เพื่อใช้เอฟเฟ็กต์แสงเรืองแสงกับรูปทรงใน Aspose.Slides for Python via .NET คุณสามารถเพิ่มออร่าซอฟต์และสว่างไสวรอบรูปทรง ปรับคุณสมบัติเช่นสีและขนาด เอฟเฟ็กต์นี้ช่วยทำให้รูปทรงเด่นและเพิ่มองค์ประกอบภาพที่น่าสนใจให้กับงานนำเสนอ ใช้งานง่ายด้วยโค้ดขั้นต่ำ ทำให้รูปแบบสไลด์ดูดีขึ้นโดยรวม

โค้ด Python นี้แสดงวิธีใช้ [เอฟเฟ็กต์แสงเรืองแสง](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) กับรูปทรง:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![เอฟเฟ็กต์แสงเรืองแสง](glow_effect.png)

## **ใช้เอฟเฟกต์ขอบนุ่ม**

เพื่อใช้เอฟเฟต์ขอบนุ่มใน Aspose.Slides for Python via .NET คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลนด์รอบขอบของรูปทรง เอฟเฟ็กต์นี้เพิ่มลุคที่ละเอียดอ่อนและเรียบหรู เหมาะกับการออกแบบที่ต้องการลุคอ่อนนุ่ม คุณสามารถปรับพารามิเตอร์เช่นรัศมีเพื่อให้ได้เอฟเฟ็กต์ที่ต้องการในรูปทรงต่าง ๆ ของงานนำเสนอ

โค้ด Python นี้แสดงวิธีใช้ [ขอบนุ่ม](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) กับรูปทรง:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![เอฟเฟ็กต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟกต์เบลอ**

ใช้เบลอรูปทรงเพื่อทำให้การเติมและขอบของรูปทรงนุ่มลงในขณะที่ยังคงรูปทรงแก้ไขได้ เรียก [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) บนรูปแบบเอฟเฟกต์ของรูปทรง รัศมีวัดเป็นจุด (1/72 นิ้ว): ใช้ค่าที่ไม่เป็นลบ ค่าที่ใหญ่กว่าจะทำให้เบลอแรงขึ้น รัศมีศูนย์จะทำให้ลักษณะเดิมไม่เปลี่ยน

การตั้งค่า [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) ควบคุมขอบเขตที่มองเห็นของเอฟเฟกต์ เมื่อ `False` เบลอจะถูกตัดให้เข้ากับขอบเขตที่วาดเดิมรวมถึงขอบ เมื่อ `True` เบลอสามารถขยายเกินขอบเขตเหล่านั้นได้ การตั้งค่าใด ๆ ไม่เปลี่ยนตำแหน่งหรือขนาดของรูปทรง

การเปรียบเทียบด้านล่างใช้การเติม, ขอบและขนาดรูปทรงเดียวกันทั้งหมด แถวบนใช้ `grow = False` แถวล่างใช้ `grow = True`

![สี่เหลี่ยมต้นฉบับเปรียบเทียบกับรัศมีเบลอ 5 และ 15 จุด พร้อม grow ปิดและเปิดใช้งาน](shape_blur_comparison.png)

ตัวอย่าง Python นี้สร้างสี่เหลี่ยมส้มพร้อมขอบสีน้ำเงินเข้ม ใช้เบลอ 5 จุด แล้วอัปเดตเป็นเบลอ 15 จุดโดยเรียก [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) อีกครั้ง บันทึกสถานะเบลอทั้งสอง แล้วเรียก [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) แล้วบันทึกรูปทรงโดยไม่มีเบลอ

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

การเบลอรูปทรงส่งผลต่อการเติมและขอบพร้อมกัน เอฟเฟกต์ขอบนุ่มทำให้ขอบรูปทรงจางลง ในขณะที่เบลอเงาเพียงทำให้เงาอ่อนลง เอฟเฟกต์การแปลงภาพทำงานบนเนื้อหาภาพ; ตัวอย่างนี้ใช้เบลอโดยตรงกับรูปแบบเอฟเฟกต์ของรูปทรงโดยไม่ต้องแปลงรูปทรงเป็นภาพ

## **ใช้การซ้อนเติม**

[fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) ของรูปทรงกำหนดการเติมพื้นฐาน เรียก [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) เพื่อเพิ่มการเติมที่สอง ใช้ [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) ของ [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) เพื่อตั้งค่าสีซ้อน การตั้งค่า [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) รับค่า [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) ที่ควบคุมวิธีการรวมของการเติมทั้งสอง

ตัวอย่างคงสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ ใช้การซ้อนสีปะการังเข้มบนสำเนา แล้วเปลี่ยนโหมดผสมบนสำเนาถัดไป ครั้งสุดท้ายเรียก [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) เพื่อลบการซ้อนและเปิดเผยการเติมพื้นฐาน

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

ใน PowerPoint `MULTIPLY` ทำให้สี่เหลี่ยมสีน้ำเงินเข้มขึ้นและ `SCREEN` ทำให้สว่างขึ้น หลังจากลบการซ้อนสี่เหลี่ยมสุดท้ายจะแสดงเหมือนต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีน้ำเงินต้นฉบับ, ทำให้มืดด้วย Multiply, ทำให้สว่างด้วย Screen, และสีน้ำเงินอีกครั้งหลังลบการซ้อน](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้เอฟเฟกต์หลาย ๆ อย่างกับรูปทรงเดียวกันได้หรือไม่?**

ได้ คุณสามารถผสมเอฟเฟกต์ต่าง ๆ เช่น เงา, การสะท้อนและแสงเรืองแสงบนรูปทรงเดียวกันเพื่อให้ลุคดูไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟกต์กับรูปทรงใดได้บ้าง?**

คุณสามารถใช้เอฟเฟกต์กับรูปทรงหลากหลายรวมถึงออโต้ช็อป, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟกต์กับรูปทรงที่จัดกลุ่มไว้ได้หรือไม่?**

ได้ คุณสามารถใช้เอฟเฟกต์กับรูปทรงที่จัดกลุ่มไว้ได้ เอฟเฟกต์จะถูกนำไปใช้กับกลุ่มทั้งหมด