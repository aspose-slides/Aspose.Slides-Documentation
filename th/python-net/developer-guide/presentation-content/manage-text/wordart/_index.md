---
title: สร้างและใช้เอฟเฟกต์ WordArt ใน Python
linktitle: WordArt
type: docs
weight: 110
url: /th/python-net/wordart/
keywords:
- WordArt
- สร้าง WordArt
- แม่แบบ WordArt
- เอฟเฟกต์ WordArt
- เอฟเฟกต์เงา
- เอฟเฟกต์การสะท้อน
- เอฟเฟกต์แสงเรืองแสง
- การแปลง WordArt
- เอฟเฟกต์ 3 มิติ
- เอฟเฟกต์เงานอก
- เอฟเฟกต์เงาภายใน
- Python
- Aspose.Slides
description: "สร้างและปรับแต่งเอฟเฟกต์ WordArt ใน Aspose.Slides สำหรับ Python ผ่าน .NET คู่มือขั้นตอนต่อขั้นตอนนี้ช่วยนักพัฒนาเพิ่มประสิทธิภาพการนำเสนอด้วยข้อความระดับมืออาชีพใน Python."
---
## **ภาพรวม**

เอฟเฟ็กต์ WordArt ช่วยให้คุณสามารถจัดรูปแบบข้อความด้วยการเติมสี, ขอบ, เงา, การสะท้อน, แสงเรืองแสง, การแปลงรูปแบบ และการจัดรูปแบบ 3 มิติ บทความนี้อธิบายวิธีสร้างและปรับแต่งเอฟเฟ็กต์เหล่านี้ในงานนำเสนอ PowerPoint ด้วย Aspose.Slides for Python via .NET โดยไม่ต้องติดตั้ง Microsoft Office

## **สร้างเทมเพลต WordArt อย่างง่ายและนำไปใช้กับข้อความ**

ตัวอย่างต่อไปนี้สร้างสไตล์ WordArt อย่างง่ายโดยกำหนดข้อความ, แบบอักษร, การเติมลวดลาย, และขอบ

แต่ละตัวอย่างจะสร้างงานนำเสนอใหม่และเพิ่มสี่เหลี่ยมผืนผ้าลงบนสไลด์แรก; ไม่จำเป็นต้องมีไฟล์อินพุต ตัวอย่างแรกกำหนดข้อความเป็น "Aspose.Slides" ตำแหน่งและขนาดของรูปทรงวัดเป็นจุด:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame

    portion = text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
```

ตั้งแบบอักษรเป็น Arial Black ขนาด 36 จุดเพื่อให้การจัดรูปแบบเห็นได้ชัดขึ้น:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36
```

ใช้ลวดลาย [SMALL_GRID](https://reference.aspose.com/slides/python-net/aspose.slides/patternstyle/) พร้อมพื้นหน้าเป็นสีส้มเข้มและพื้นหลังเป็นสีขาว จากนั้นเพิ่มขอบข้อความสีดำด้วยความกว้าง 1 จุด:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.fill_format.fill_type = slides.FillType.PATTERN
    portion.portion_format.fill_format.pattern_format.fore_color.color = draw.Color.dark_orange
    portion.portion_format.fill_format.pattern_format.back_color.color = draw.Color.white
    portion.portion_format.fill_format.pattern_format.pattern_style = slides.PatternStyle.SMALL_GRID

    portion.portion_format.line_format.width = 1
    portion.portion_format.line_format.fill_format.fill_type = slides.FillType.SOLID
    portion.portion_format.line_format.fill_format.solid_fill_color.color = draw.Color.black
```

ข้อความที่ได้:

![เทมเพลต WordArt อย่างง่าย](WordArt_template.png)

## **ใช้เอฟเฟ็กต์ WordArt อื่น**

ตัวอย่างต่อไปนี้สาธิตวิธีใช้เงา, การสะท้อน, แสงเรืองแสง, การแปลงรูปแบบ, และเอฟเฟ็กต์ 3 มิติกับข้อความ

### **ใช้เอฟเฟ็กต์เงานอก**

เงานอกจะเพิ่มความลึกโดยวางเงาหลังข้อความ คุณสามารถปรับแต่งสี, ทิศทาง, ระยะทาง, รัศมีเบลอ, ขนาด, และการเอียงของมันได้

ตัวอย่างนี้เรียกใช้ [enable_outer_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_outer_shadow_effect/) และตั้งค่าเงาสีดำด้วยรัศมีเบลอ 4 จุด, ทิศทาง 230 องศา, และระยะทาง 30 จุด ค่า Scale ที่ 100 จะคงขนาดเงาไว้ ในขณะที่การเอียงแนวนอนทำให้เงาเอียง 20 องศา การแปลง alpha ตั้งความทึบเป็น 32%:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_outer_shadow_effect()
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color = draw.Color.black
    portion.portion_format.effect_format.outer_shadow_effect.scale_horizontal = 100
    portion.portion_format.effect_format.outer_shadow_effect.scale_vertical = 100
    portion.portion_format.effect_format.outer_shadow_effect.blur_radius = 4
    portion.portion_format.effect_format.outer_shadow_effect.direction = 230
    portion.portion_format.effect_format.outer_shadow_effect.distance = 30
    portion.portion_format.effect_format.outer_shadow_effect.skew_horizontal = 20
    portion.portion_format.effect_format.outer_shadow_effect.skew_vertical = 0
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.32)
```

ข้อความที่ได้:

![เอฟเฟ็กต์เงานอก](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- เมื่อใช้เงานอกและเงาที่ตั้งค่าล่วงหน้าร่วมกัน จะใช้แค่เงานอกเท่านั้น.
- หากใช้เงานอกและเงาภายในพร้อมกัน ผลลัพธ์จะแตกต่างตามเวอร์ชันของ PowerPoint ตัวอย่างเช่น ใน PowerPoint 2013 เอฟเฟ็กต์จะเพิ่มเป็นสองเท่า ในขณะที่ใน PowerPoint 2007 จะใช้เฉพาะเงานอกเท่านั้น.
{{% /alert %}}

### **ใช้เอฟเฟ็กต์การสะท้อน**

การสะท้อนจะสร้างสำเนาแบบกระจกของข้อความ ปรับตำแหน่ง, ขนาด, เบลอ, และความทึบเพื่อควบคุมลักษณะของมัน

ตัวอย่างนี้เรียกใช้ [enable_reflection_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_reflection_effect/) และพลิกการสะท้อนในแนวตั้งด้วยสเกล -100% ใช้รัศมีเบลอ 0.5 จุดและระยะ 4.72 จุด ความทึบลดลงจาก 60% ไปยัง 0.9% ระหว่างตำแหน่ง 0% ถึง 60% ของการสะท้อน:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_reflection_effect()
    portion.portion_format.effect_format.reflection_effect.blur_radius = 0.5
    portion.portion_format.effect_format.reflection_effect.distance = 4.72
    portion.portion_format.effect_format.reflection_effect.start_pos_alpha = 0
    portion.portion_format.effect_format.reflection_effect.end_pos_alpha = 60
    portion.portion_format.effect_format.reflection_effect.direction = 90
    portion.portion_format.effect_format.reflection_effect.scale_horizontal = 100
    portion.portion_format.effect_format.reflection_effect.scale_vertical = -100
    portion.portion_format.effect_format.reflection_effect.start_reflection_opacity = 60
    portion.portion_format.effect_format.reflection_effect.end_reflection_opacity = 0.9
    portion.portion_format.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM_LEFT
```

ข้อความที่ได้:

![เอฟเฟ็กต์การสะท้อน](reflection_effect.png)

สำหรับการเปรียบเทียบเชิงภาพของตำแหน่งไล่สี, ค่า opacity, และมุมการจาง, ดูที่ [Control the Reflection Fade](/slides/th/python-net/shape-effect/#control-the-reflection-fade).

### **ใช้เอฟเฟ็กต์แสงเรืองแสง**

แสงเรืองแสงเพิ่มขอบสีอ่อนรอบข้อความ ปรับสี, ความทึบ, และรัศมีเพื่อควบคุมเอฟเฟ็กต์

ตัวอย่างนี้เรียกใช้ [enable_glow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_glow_effect/) และใช้แสงเรืองแสงสีแดงที่ความทึบ 54% พร้อมรัศมี 7 จุด:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_glow_effect()
    portion.portion_format.effect_format.glow_effect.color.color = draw.Color.red
    portion.portion_format.effect_format.glow_effect.color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.54)
    portion.portion_format.effect_format.glow_effect.radius = 7
```

ข้อความที่ได้:

![เอฟเฟ็กต์แสงเรืองแสง](glow_effect.png)

### **ใช้การแปลง WordArt**

การแปลง WordArt จะดัด, ยืด, หรือบิดบล็อกของข้อความ

ตั้งค่า [transform](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/transform/) เป็น [ARCH_UP_POUR](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) เพื่อให้กรอบข้อความทั้งหมดโค้งขึ้นด้านบน:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"
    text_frame.text_frame_format.transform = slides.TextShapeType.ARCH_UP_POUR
```

ข้อความที่ได้:

![การแปลง WordArt](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for Python via .NET มีชุดของ [transformation types](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) ที่กำหนดล่วงหน้า.
{{% /alert %}}

### **ใช้เอฟเฟ็กต์ 3 มิติกับรูปร่างและข้อความ**

คุณสามารถใช้เอฟเฟ็กต์ 3 มิติกับรูปร่างหรือข้อความของมันได้ เบเวล, การดันออก, แสง, และการตั้งค่ากล้องจะควบคุมลักษณะที่ได้

ตัวอย่างต่อไปนี้ใช้ [ThreeDFormat](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/) เพื่อเพิ่มเบเวลวงกลม, การดันสีส้ม, และลายน้ำสีแดงเข้มให้กับสี่เหลี่ยม การกำหนดขนาดเบเวล, ความสูงการดัน, ความกว้างลายเส้น, และความลึกวัดเป็นจุด วัสดุพลาสติก, แสงที่สมดุลหมุน 40 องศารอบแกน Z, และกล้องมุมมองกำหนดลักษณะของมัน:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    auto_shape.text_frame.text = "Aspose.Slides"

    auto_shape.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_bottom.height = 10.5
    auto_shape.three_d_format.bevel_bottom.width = 10.5

    auto_shape.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_top.height = 12.5
    auto_shape.three_d_format.bevel_top.width = 11

    auto_shape.three_d_format.extrusion_color.color = draw.Color.orange
    auto_shape.three_d_format.extrusion_height = 6

    auto_shape.three_d_format.contour_color.color = draw.Color.dark_red
    auto_shape.three_d_format.contour_width = 1.5

    auto_shape.three_d_format.depth = 3

    auto_shape.three_d_format.material = slides.MaterialPresetType.PLASTIC

    auto_shape.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    auto_shape.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    auto_shape.three_d_format.light_rig.set_rotation(0, 0, 40)

    auto_shape.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

รูปร่างที่ได้:

![เอฟเฟ็กต์ 3D ของรูปทรง](shape_3D_effect.png)

ตัวอย่างนี้ใช้การจัดรูปแบบ 3D ที่คล้ายกันกับข้อความผ่าน [TextFrameFormat.three_d_format](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/three_d_format/). เบเวลขนาดเล็กทำให้ขอบตัวอักษรมีรูปร่าง, ในขณะที่การดันและแสงให้ความลึกกับข้อความ:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"

    text_frame.text_frame_format.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_bottom.height = 3.5
    text_frame.text_frame_format.three_d_format.bevel_bottom.width = 3.5

    text_frame.text_frame_format.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_top.height = 4
    text_frame.text_frame_format.three_d_format.bevel_top.width = 4

    text_frame.text_frame_format.three_d_format.extrusion_color.color = draw.Color.orange
    text_frame.text_frame_format.three_d_format.extrusion_height = 6

    text_frame.text_frame_format.three_d_format.contour_color.color = draw.Color.dark_red
    text_frame.text_frame_format.three_d_format.contour_width = 1.5

    text_frame.text_frame_format.three_d_format.depth = 3

    text_frame.text_frame_format.three_d_format.material = slides.MaterialPresetType.PLASTIC

    text_frame.text_frame_format.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    text_frame.text_frame_format.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    text_frame.text_frame_format.three_d_format.light_rig.set_rotation(0, 0, 40)

    text_frame.text_frame_format.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

ข้อความที่ได้:

![เอฟเฟ็กต์ 3D ของข้อความ](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
การใช้เอฟเฟ็กต์ 3 มิติกับข้อความหรือรูปทรงของมัน—และปฏิกิริยาระหว่างเอฟเฟ็กต์เหล่านี้—ถูกกำหนดโดยกฎเฉพาะ พิจารณาซีนที่เกี่ยวข้องกับข้อความและรูปร่างที่บรรจุข้อความนั้น เอฟเฟ็กต์ 3 มิติรวมถึงการแสดงผล 3 มิติของวัตถุและซีนที่วางไว้

- หากตั้งซีนให้กับทั้งรูปร่างและข้อความ ซีนของรูปร่างจะได้รับความสำคัญก่อนและซีนของข้อความจะถูกละเว้น
- หากรูปร่างไม่มีซีนของตนเองแต่มีการแสดงผล 3 มิติ ซีนของข้อความจะถูกใช้
- หากรูปร่างไม่มีเอฟเฟ็กต์ 3 มิติเลย จะถือว่าเป็นแบน และเอฟเฟ็กต์ 3 มิติจะถูกใช้เฉพาะกับข้อความ

พฤติกรรมเหล่านี้เกี่ยวข้องกับคุณสมบัติของ [ThreeDFormat.light_rig](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/light_rig/) และ [ThreeDFormat.camera](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/camera/).
{{% /alert %}}

เพื่อให้ข้อความแบนและอ่านง่ายขณะยังคงรูปแบบ 3 มิติของรูปทรงไว้ ดูที่ [Keep Text Flat on a 3D Shape](/slides/th/python-net/3d-presentation/) เพื่อเปรียบเทียบการตั้งค่าทั้งสองและตัวอย่าง Python ฉบับเต็ม

## **คำถามที่พบบ่อย**

**Can I use WordArt effects with different fonts or scripts (e.g., Arabic, Chinese)?**

ใช่, Aspose.Slides for Python via .NET รองรับ Unicode และทำงานกับฟอนต์และสคริปต์หลักทั้งหมด เอฟเฟ็กต์ WordArt เช่น เงา, การเติมสี, และขอบสามารถนำไปใช้ได้โดยไม่คำนึงถึงภาษา แม้ว่าการมีฟอนต์และการเรนเดอร์อาจขึ้นอยู่กับฟอนต์ของระบบ

**Can I apply WordArt effects to slide master elements?**

ได้, คุณสามารถใช้เอฟเฟ็กต์ WordArt กับรูปทรงบนสไลด์มาสเตอร์ได้ รวมถึงตัวตำแหน่งหัวเรื่อง, ส่วนท้าย, หรือข้อความพื้นหลัง การเปลี่ยนแปลงในเลเอาต์มาสเตอร์จะสะท้อนไปยังสไลด์ที่เชื่อมโยงทั้งหมด

**Do WordArt effects affect presentation file size?**

เล็กน้อย. เอฟเฟ็กต์ WordArt เช่น เงา, แสงเรืองแสง, และการเติมสีไล่ระดับอาจทำให้ขนาดไฟล์เพิ่มขึ้นเล็กน้อยเนื่องจากเมตาดาต้าเพิ่มเติมของการจัดรูปแบบ แต่ส่วนต่างมักจะไม่สำคัญ

**Can I preview the result of WordArt effects without saving the presentation?**

ได้, คุณสามารถเรนเดอร์สไลด์ที่มี WordArt เป็นรูปภาพ (เช่น PNG, JPEG) โดยใช้ [Slide.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/slide/get_image/), หรือเรนเดอร์รูปทรงแยกโดยใช้ [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/). วิธีนี้ช่วยให้คุณดูตัวอย่างผลลัพธ์ในหน่วยความจำหรือบนหน้าจอก่อนบันทึกหรือส่งออกงานนำเสนอเต็มรูปแบบ.