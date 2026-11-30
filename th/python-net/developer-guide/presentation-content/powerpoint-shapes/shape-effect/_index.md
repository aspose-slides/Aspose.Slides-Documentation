---
title: ใช้เอฟเฟกต์รูปร่างในงานนำเสนอด้วย Python
linktitle: เอฟเฟกต์รูปร่าง
type: docs
weight: 30
url: /th/python-net/shape-effect
keywords:
- เอฟเฟกต์รูปร่าง
- เอฟเฟกต์เงา
- เอฟเฟกต์การสะท้อน
- เอฟเฟกต์เรืองแสง
- เอฟเฟกต์ขอบอ่อน
- รูปแบบเอฟเฟกต์
- PowerPoint
- OpenDocument
- งานนำเสนอ
- Python
- Aspose.Slides
description: "แปลงไฟล์ PPT, PPTX และ ODP ของคุณด้วยเอฟเฟกต์รูปทรงขั้นสูงโดยใช้ Aspose.Slides for Python — สร้างสไลด์ที่น่าตื่นตาตื่นใจและเป็นมืออาชีพในไม่กี่วินาที."
---
## **การแนะนำ**

แม้ว่าผลกระทบใน PowerPoint จะสามารถทำให้รูปร่างโดดเด่นได้ แต่พวกมันจะแตกต่างจาก [การเติม](/slides/th/python-net/shape-formatting/#gradient-fill) หรือเส้นขอบ การใช้ผลกระทบใน PowerPoint คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปร่าง แพร่กระจายแสงเรืองแสงของรูปร่าง ฯลฯ

![เอฟเฟกต์รูปร่าง](shape-effect.png)

PowerPoint มีผลกระทบทั้งหมดหกประเภทที่สามารถนำไปใช้กับรูปร่างได้ คุณสามารถใช้ผลกระทบหนึ่งหรือหลายผลกระทบกับรูปร่างได้

การผสมผลกระทบบางแบบดูดีกว่าแบบอื่น ๆ ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกภายใต้ **Preset** ตัวเลือกพรีเซ็ตเป็นการผสมผลกระทบสองหรือหลายผลกระทบที่ดูดีอยู่แล้ว วิธีนี้เมื่อเลือกพรีเซ็ตคุณจะไม่ต้องเสียเวลาทดสอบหรือผสมผลกระทบต่าง ๆ เพื่อหารูปแบบที่ดี

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) เพื่อให้คุณสามารถใช้ผลกระทบเดียวกันกับรูปร่างในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟกต์เงา**

Aspose.Slides for Python via .NET รองรับเงานอกและเงาภายในสำหรับรูปร่าง คุณสามารถปรับแต่งสี, ทิศทาง, ระยะทางและรัศมีเบลอของเงาให้ตรงกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด่นจากพื้นหลังสไลด์ เงาจะขยายออกนอกขอบของรูปร่าง ทำให้รูปร่างดูเหมือนลอยเหนือสไลด์ ปรับสี, ทิศทาง, ระยะทางและรัศมีเบลอของเงาให้สอดคล้องกับแสงและสไตล์ของเทมเพลตของคุณ

โค้ด Python นี้แสดงวิธีการใช้ [outer shadow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) กับสี่เหลี่ยม:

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

โดยค่าเริ่มต้น [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) มีค่าเป็น `True` ทำให้เงาหมุนตามรูปร่าง หากต้องการให้รูปร่างที่มีการหมุนต่างกันดูเหมือนถูกส่องจากทิศทางเดียวกัน ให้ตั้งค่าคุณสมบัตินี้เป็น `False` และกำหนด [ทิศทาง](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) ของเงาให้เหมือนกัน

ตัวอย่างสร้างลูกศรสองลูกพร้อมเงาสีเทาซึ่งชดเชย 42 จุดไปทางขวา (`direction = 0`) จากนั้นทำสำเนาสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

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

ในสไลด์ที่สอง ลูกศรซ้ายจะทิ้งเงาไปด้านล่าง ส่วนลูกศรขวายังคงทิ้งเงาไปทางขวา ทิศทางที่กำหนดยังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90° ทั้งสองเงาเริ่มจากขวา หลังการหมุน เงาจะย้ายลงด้านล่างของลูกศรซ้ายและคงที่ขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อทำสำเนาแบบสไตล์ของเทมเพลต ให้ใช้เงาภายในเพื่อให้การ์ดหรือแผงดูเหมือนถูกฝังเข้ามาในพื้นหลัง เงานอกจะขยายออกนอกรูปร่างทำให้ดูเป็นลอยขึ้น ในขณะที่เงาภายในจะทำให้ขอบของรูปร่างดูมืดลงจากด้านใน

เรียก [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) แล้วตั้งค่า [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) ค่าเบลอรัศมีที่ใหญ่ขึ้นให้ขอบดูนุ่มขึ้น

โค้ด Python ตัวอย่างนี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาภายในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX:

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

![สี่เหลี่ยมสีฟ้าอ่อนพร้อมเงาภายใน](inner_shadow_effect.png)

เพื่อเอาเงาภายในออก ให้เรียก [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) บนรูปแบบเอฟเฟกต์ของรูปร่าง

### **ใช้, เปลี่ยนและลบเงาแบบพรีเซ็ต**

เรียก [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) แล้วตั้งค่าคุณสมบัติ [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) ของเงาเป็นค่า [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) หากต้องการสลับสไตล์ ให้เปลี่ยนพรีเซ็ตบนรูปร่างเดียวกัน เรียก [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) เพื่อลบเงาโดยไม่กระทบต่อการเติมและเส้นขอบ

ตัวอย่างนี้แสดงสี่ขั้นตอนเคียงข้างบนสไลด์เดียว มันทำสำเนาสี่เหลี่ยมก่อนการเปลี่ยนแต่ละครั้งเพื่อให้คุณเปรียบเทียบผลลัพธ์ ทั้งสองเงาชดเชย 10 จุด ทิศทาง 225° จะวางเงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม และ 45° จะวางเงาที่สองอยู่ด้านล่างขวา

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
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

| ต้นฉบับ | พรีเซ็ตแรก | พรีเซ็ตที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![Top-left drop shadow](preset_shadow_top_left.png) | ![Bottom-right drop shadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **ใช้เอฟเฟกต์การสะท้อน**

เพื่อใช้เอฟเฟกต์การสะท้อนใน Aspose.Slides for Python via .NET คุณสามารถเพิ่มการสะท้อนลักษณะกระจกบนรูปร่างโดยปรับพารามิเตอร์เช่น ระยะ, ความโปร่งแสงและขนาด เอฟเฟกต์นี้ช่วยเพิ่มความสวยงามให้การนำเสนอของคุณด้วยการทำให้รูปร่างดูเงางามและเป็นมืออาชีพ สามารถนำไปใช้ได้อย่างง่ายดายด้วยโค้ดสั้น ๆ เพื่อให้การออกแบบสอดคล้องกันทั่วทั้งสไลด์

โค้ด Python นี้แสดงวิธีการใช้ [reflection effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) กับรูปร่าง:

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

![เอฟเฟกต์การสะท้อน](reflection_effect.png)

## **ใช้เอฟเฟกต์เรืองแสง**

เพื่อใช้เอฟเฟกต์เรืองแสงบนรูปร่างใน Aspose.Slides for Python via .NET คุณสามารถเพิ่มสีแสงอำพรางรอบรูปร่างโดยปรับคุณสมบัติเช่น สีและขนาด เอฟเฟกต์นี้ช่วยให้รูปร่างโดดเด่นและเพิ่มความสวยงามที่ดึงดูดสายตาให้กับงานนำเสนอของคุณ ใช้งานง่ายด้วยโค้ดเพียงไม่กี่บรรทัด ทำให้สไลด์ของคุณดูน่าสนใจยิ่งขึ้น

โค้ด Python นี้แสดงวิธีการใช้ [glow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) กับรูปร่าง:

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

![เอฟเฟ็กต์การเรืองแสง](glow_effect.png)

## **ใช้เอฟเฟกต์ขอบอ่อน**

เพื่อใช้เอฟเฟกต์ขอบอ่อนใน Aspose.Slides for Python via .NET คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลรอบขอบของรูปร่าง เอฟเฟกต์นี้ให้รูปร่างดูนุ่มนวลและมีความละเอียด เหมาะสำหรับการออกแบบที่ต้องการความอ่อนโยนและสัมผัสนุ่มนวล คุณสามารถปรับรัศมีได้ตามต้องการเพื่อได้ผลลัพธ์ที่ต้องการบนรูปร่างต่าง ๆ ในงานนำเสนอของคุณ

โค้ด Python นี้แสดงวิธีการใช้ [soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) กับรูปร่าง:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![เอฟเฟกต์ขอบอ่อน](soft_edges_effect.png)

## **ใช้เอฟเฟกต์เบลอ**

ใช้การเบลอรูปร่างเพื่อทำให้การเติมและเส้นขอบของรูปร่างนุ่มขึ้นในขณะยังคงให้รูปร่างสามารถแก้ไขได้ เรียก [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) บนรูปแบบเอฟเฟกต์ของรูปร่าง รัศมีวัดเป็นจุด (1/72 นิ้ว) ใช้ค่าที่ไม่เป็นลบ ค่าใหญ่กว่าจะให้ความเบลอที่แรงขึ้น รัศมีศูนย์จะไม่เปลี่ยนลักษณะของรูปร่าง

การตั้งค่า [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) ควบคุมขอบเขตที่มองเห็นของเอฟเฟกต์ เมื่อ `False` การเบลอจะถูกตัดให้อยู่ในขอบเขตที่ทาดสีเดิมรวมถึงเส้นขอบ เมื่อ `True` การเบลอสามารถขยายออกไปนอกขอบเขตนั้นได้ ทั้งสองการตั้งค่าไม่มีผลต่อตำแหน่งหรือขนาดของรูปร่าง

การเปรียบเทียบด้านล่างใช้การเติม, เส้นขอบและขนาดรูปร่างเดียวกันทั่วทั้งหมด แถวบนใช้ `grow = False` แถวล่างใช้ `grow = True`

![สี่เหลี่ยมต้นฉบับเปรียบเทียบกับรัศมีเบลอ 5 และ 15 จุด โดยที่ grow ปิดและเปิดใช้งาน](shape_blur_comparison.png)

โค้ด Python นี้สร้างสี่เหลี่ยมส้มพร้อมเส้นขอบสีฟ้าเข้ม ใช้เบลอ 5 จุด แล้วอัปเดตเป็นเบลอ 15 จุดโดยเรียก [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) อีกครั้ง บันทึกสถานะเบลอทั้งสอง จากนั้นเรียก [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) และบันทึกรูปร่างโดยไม่มีเบลอ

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

การเบลอรูปร่างส่งผลต่อการเติมและเส้นขอบพร้อมกัน เอฟเฟกต์ขอบอ่อนจะทำให้ขอบของรูปร่างจางหายไป ในขณะที่การเบลอเงาจะทำให้เงานุ่มขึ้นเท่านั้น เอฟเฟกต์การแปลงภาพทำงานกับเนื้อหาภาพ; ตัวอย่างนี้ใช้การเบลอโดยตรงกับรูปแบบเอฟเฟกต์ของรูปร่างโดยไม่ต้องแปลงรูปร่างเป็นภาพ

## **ใช้เอฟเฟกต์การทับเติม**

[fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) ของรูปร่างกำหนดการเติมพื้นฐาน เรียก [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) เพื่อเพิ่มการเติมที่สอง ใช้ [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) ของ [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) เพื่อกำหนดสีของการทับ เติมของมันมีคุณสมบัติ [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) ที่รับค่า [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) เพื่อควบคุมวิธีการรวมการเติมสองชั้น

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ แล้วใส่การทับสีปะการังแบบทึบบนสำเนา แล้วเปลี่ยนโหมดการผสมบนสำเนาถัดไป ในสำเนาสุดท้าย [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) ลบการทับเพื่อแสดงการเติมพื้นฐาน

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

ใน PowerPoint `MULTIPLY` ทำให้สี่เหลี่ยมสีน้ำเงินเข้มขึ้นและ `SCREEN` ทำให้สว่างขึ้น หลังจากลบการทับ สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีน้ำเงินต้นฉบับ, ดำโดย Multiply, สว่างโดย Screen, และสีน้ำเงินอีกครั้งหลังลบการทับ](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟกต์กับรูปร่างเดียวกันได้หรือไม่?**

ใช่ คุณสามารถผสมผลกระทบต่าง ๆ เช่น เงา, การสะท้อน และเรืองแสง บนรูปร่างเดียวเพื่อให้ดูมีความเคลื่อนไหวและโดดเด่นมากยิ่งขึ้น

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างใดได้บ้าง?**

คุณสามารถใช้เอฟเฟกต์กับรูปร่างหลายประเภท รวมถึงรูปแบบอัตโนมัติ (autoshapes), แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดกลุ่มได้หรือไม่?**

ได้ คุณสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดกลุ่มได้ เอฟเฟกต์จะถูกนำไปใช้กับกลุ่มทั้งหมดอย่างเดียวกัน