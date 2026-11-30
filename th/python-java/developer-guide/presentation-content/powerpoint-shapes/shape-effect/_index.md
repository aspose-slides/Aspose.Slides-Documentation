---
title: ใช้เอฟเฟกต์รูปทรงในงานนำเสนอด้วย Python ผ่าน Java
linktitle: เอฟเฟกต์รูปทรง
type: docs
weight: 30
url: /th/python-java/shape-effect/
keywords:
- เอฟเฟกต์รูปทรง
- เอฟเฟกต์เงา
- เอฟเฟกต์การสะท้อน
- เอฟเฟกต์เรืองแสง
- เอฟเฟกต์ขอบนุ่ม
- รูปแบบเอฟเฟกต์
- PowerPoint
- งานนำเสนอ
- Python
- Java
- Aspose.Slides
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟกต์รูปทรงขั้นสูงโดยใช้ Aspose.Slides สำหรับ Python ผ่าน Java—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในไม่กี่วินาที."
---
## **บทนำ**

แม้ว่าเอฟเฟกต์ใน PowerPoint จะสามารถทำให้รูปทรงเด่นขึ้นได้ แต่มันจะแตกต่างจาก [การเติม](/slides/th/python-java/shape-formatting/#gradient-fill) หรือโครงร่าง การใช้เอฟเฟกต์ใน PowerPoint คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปทรง กระจายแสงรัศมีของรูปทรง ฯลฯ

![เอฟเฟ็กต์รูปทรง](shape-effect.png)

PowerPoint มีเอฟเฟกต์หกแบบที่สามารถนำไปใช้กับรูปทรงได้ คุณสามารถใช้เอฟเฟกต์หนึ่งหรือหลายอย่างกับรูปทรงได้

บางการผสมผสานของเอฟเฟกต์ดูดีกว่าการผสมอื่น ๆ ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset เป็นการผสมของสองหรือหลายเอฟเฟกต์ที่รู้ว่าให้ผลลัพธ์ที่ดูดี วิธีนี้การเลือกพรีเซ็ตจะทำให้คุณไม่ต้องเสียเวลาทดสอบหรือผสมเอฟเฟกต์ต่าง ๆ เพื่อหาการผสมที่เหมาะสม

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) ที่ช่วยให้คุณใช้เอฟเฟกต์เดียวกันกับรูปทรงในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟ็กต์เงา**

Aspose.Slides for Python via Java รองรับเงานอกและเงาในสำหรับรูปทรง คุณสามารถปรับสี แนวทาง ระยะทางและรัศมีเบลอร์ให้ตรงกับการออกแบบของงานนำเสนอของคุณ

### **ใช้เงาแบบนอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงโดดเด่นจากพื้นหลังสไลด์ เงาจะขยายออกนอกขอบของรูปทรง ทำให้ดูเหมือนรูปทรงถูกยกขึ้นเหนือสไลด์ ปรับสี แนวทาง ระยะทางและรัศมีเบลอร์ให้ตรงกับแสงและสไตล์ของแม่แบบของคุณ

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟ็กต์เงานอก](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) กับสี่เหลี่ยมผืนผ้า:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![เอฟเฟกต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางของเงาเมื่อรูปทรงหมุน**

โดยค่าเริ่มต้น เงานอกจะหมุนตามรูปทรง เพื่อทำให้รูปทรงที่มีการหมุนต่างกันดูเหมือนถูกส่องแสงจากทิศทางเดียวกัน ให้เรียก [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) ด้วยค่า `False` แล้วใช้ [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) เพื่อกำหนดทิศทางเงาเดียวกัน

ตัวอย่างสร้างลูกศรสีน้ำเงินสองลูกพร้อมเงาสีเทาที่เลื่อน 42 จุดไปทางขวา (0°) จากนั้นทำสำเนาสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

บนสไลด์ที่สอง ลูกศรด้านซ้ายทำเงาตกลงด้านล่าง ขณะที่ลูกศรด้านขวายังทำเงาไปทางขวา ทิศทางที่ตั้งค่าไว้ยังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90°. เงาทั้งสองเริ่มจากด้านขวา หลังการหมุนเงาย้ายลงไปด้านล่างของลูกศรซ้ายและยังคงอยู่ทางขวาของลูกศรขวา.](arrow-shadow-rotation.png)

### **ใช้เงาแบบใน**

เมื่อต้องการคัดลอกสไตล์ภาพของแม่แบบ ให้ใช้เงาในเพื่อให้การ์ดหรือแผงดูเหมือนถูกฝังอยู่ภายใน เงานอกจะขยายออกนอกรูปทรงและทำให้ดูยกขึ้น ส่วนเงาในจะทำให้ขอบภายในของรูปทรงมืดลง

เรียก [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) แล้วกำหนดค่าเงาที่ได้จาก [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) รัศมีเบลอร์ที่มากขึ้นจะทำให้ขอบเงานุ่มขึ้น

ตัวอย่าง Python นี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX ทิศทางเงาเป็น 225° ระยะห่าง 7 จุด และรัศมีเบลอร์ 6 จุด:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![สี่เหลี่ยมผืนผ้าสีฟ้าอ่อนพร้อมเงาใน](inner_shadow_effect.png)

เพื่อเอาเงาในออก ให้เรียก [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) บนรูปทรงที่มีฟอร์แมตเอฟเฟกต์

### **ใช้, แก้ไขและลบพรีเซ็ตเงา**

เรียก [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) แล้วใช้ [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/) หากต้องการสลับสไตล์ ให้เปลี่ยนพรีเซ็ตบนรูปทรงเดียวกัน เรียก [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) เพื่อลบเงาโดยคงการเติมและโครงร่างไว้

ตัวอย่างทำสำเนาสี่เหลี่ยมในแต่ละขั้นตอนเพื่อให้คุณเปรียบเทียบสภาพทั้งสี่พร้อมกันบนสไลด์เดียว ทั้งสองเงาเลื่อน 10 จุด ทิศทาง 225° จะทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม ทิศทาง 45° จะทำให้เงาที่สองอยู่ด้านล่างขวา

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| ต้นฉบับ | พรีเซ็ตแรก | พรีเซ็ตที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาTopLeftDropShadow](preset_shadow_top_left.png) | ![เงาBottomRightDropShadow](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังการลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟ็กต์การสะท้อน**

เพื่อใช้เอฟเฟ็กต์การสะท้อนใน Aspose.Slides for Python via Java คุณสามารถเพิ่มการสะท้อนเหมือนกระจกให้กับรูปทรงโดยปรับพารามิเตอร์เช่น ระยะทาง โปร่งใส และขนาด เอฟเฟ็กต์นี้ช่วยเพิ่มความสวยงามให้กับงานนำเสนอของคุณโดยทำให้รูปทรงดูขัดเกลาและเป็นมืออาชีพ สามารถทำได้ง่ายด้วยโค้ดไม่กี่บรรทัด ทำให้สามารถนำไปใช้กับหลายองค์ประกอบได้อย่างรวดเร็วเพื่อให้การออกแบบสอดคล้องกัน

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟ็กต์การสะท้อน](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) กับรูปทรง:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![เอฟเฟ็กต์การสะท้อน](reflection_effect.png)

## **ใช้เอฟเฟ็กต์เรืองแสง**

เพื่อใช้เอฟเฟ็กต์เรืองแสงกับรูปทรงใน Aspose.Slides for Python via Java คุณสามารถเพิ่มออร่าอ่อน ๆ ที่สว่างไสวรอบ ๆ รูปทรงโดยปรับคุณสมบัติเช่น สีและขนาด เอฟเฟ็กต์นี้ช่วยให้รูปทรงโดดเด่นและเพิ่มองค์ประกอบที่ดึงดูดสายตาให้กับการนำเสนอของคุณ สามารถทำได้ง่ายด้วยโค้ดสั้น ๆ ทำให้รูปลักษณ์ของสไลด์โดยรวมดูดีขึ้น

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟ็กต์เรืองแสง](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) กับรูปทรง:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![เอฟเฟ็กต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟ็กต์ขอบนุ่ม**

เพื่อใช้เอฟเฟ็กต์ขอบนุ่มใน Aspose.Slides for Python via Java คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลอร์รอบขอบของรูปทรง เอฟเฟ็กต์นี้ให้ลุคที่ละเอียดอ่อนและหรูหรามากขึ้น เหมาะสำหรับการออกแบบที่ต้องการลุคอ่อนโยน คุณสามารถปรับพารามิเตอร์เช่น รัศมีเพื่อให้ได้เอฟเฟ็กต์ที่ต้องการบนรูปทรงต่าง ๆ ในงานนำเสนอของคุณ

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟ็กต์ขอบนุ่ม](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) กับรูปทรง:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![เอฟเฟ็กต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟ็กต์เบลอ**

ใช้การเบลอรูปทรงเพื่อทำให้การเติมและโครงร่างของรูปทรงนิ่มลงโดยยังคงรูปทรงแก้ไขได้ เรียก [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) บนฟอร์แมตเอฟเฟ็กต์ของรูปทรง รัศมีวัดเป็นจุด (1/72 นิ้ว): ใช้ค่าที่ไม่เป็นลบ โดยค่าที่มากขึ้นจะทำให้เบลอแรงขึ้น รัศมีศูนย์จะไม่มีการเปลี่ยนแปลงลักษณะ

การตั้งค่า [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) ควบคุมขอบที่มองเห็นได้ของเอฟเฟ็กต์ หากเป็น `False` การเบลอจะถูกคลิปให้อยู่ภายในขอบที่วาดไว้เดิมรวมถึงโครงร่าง หากเป็น `True` การเบลอสามารถขยายออกไปได้นอกขอบเหล่านั้น ทั้งสองการตั้งค่าไม่เปลี่ยนตำแหน่งหรือขนาดของรูปทรง

การเปรียบเทียบด้านล่างใช้การเติม โครงร่าง และขนาดรูปทรงเดียวกันตลอด แถวบนใช้ `grow = False`; แถวล่างใช้ `grow = True`

![สี่เหลี่ยมผืนผ้าต้นฉบับเปรียบเทียบกับรัศมีเบลอ 5 และ 15 จุด พร้อม grow ปิดและเปิด](shape_blur_comparison.png)

ตัวอย่าง Python นี้สร้างสี่เหลี่ยมสีส้มพร้อมโครงรอบสีน้ำเงินเข้ม ใช้เบลอ 5 จุด แล้วอัปเดตเป็น 15 จุดโดยเรียก [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) อีกครั้ง บันทึกทั้งสองสถานะที่เบลอ แล้วเรียก [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) และบันทึกรูปทรงที่ไม่มีเบลอ

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

การเบลอรูปทรงกระทบต่อการเติมและโครงร่างพร้อมกัน เอฟเฟ็กต์ขอบนุ่มทำให้ขอบรูปทรงจางลง ขณะที่เบลอเงาให้ความนุ่มเฉพาะเงา เอฟเฟ็กต์การแปลงรูปภาพทำงานกับเนื้อหาภาพ; ตัวอย่างนี้ใช้เบลอตรงบนฟอร์แมตเอฟเฟ็กต์ของรูปทรงโดยไม่ต้องแปลงรูปทรงเป็นภาพ

## **ใช้เอฟเฟ็กต์การวางซ้อนการเติม**

เมธอด [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) ของรูปทรงจะคืนค่าการตั้งค่าการเติมพื้นฐาน เรียก [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) เพื่อเพิ่มการเติมที่สอง ใช้ [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) บนการวางซ้อนที่ได้จาก [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) เพื่อกำหนดสีของการวางซ้อน วิธี [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) รับค่าชนิด [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) ที่ควบคุมการผสมของการเติมทั้งสอง

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ เพิ่มการวางซ้อนโคบอลต์แบบทึบบนสำเนา แล้วเปลี่ยนโหมดการผสมบนสำเนาถัดไป ในสำเนาสุดท้าย [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) จะลบการวางซ้อนเพื่อให้เห็นการเติมพื้นฐาน

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

ใน PowerPoint โหมด `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินมืดลงและ `Screen` ทำให้สว่างขึ้น หลังจากลบการวางซ้อน สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีน้ำเงินต้นฉบับ, มืดลงด้วย Multiply, สว่างขึ้นด้วย Screen, และสีน้ำเงินอีกครั้งหลังลบการวางซ้อน](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้เอฟเฟ็กต์หลายอย่างกับรูปทรงเดียวกันได้หรือไม่?**

ได้ คุณสามารถรวมเอฟเฟ็กต์ต่าง ๆ เช่น เงา การสะท้อน และเรืองแสงเข้าด้วยกันบนรูปทรงเดียวเพื่อสร้างลุคที่มีไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟ็กต์กับรูปทรงใดได้บ้าง?**

คุณสามารถใช้เอฟเฟ็กต์กับรูปทรงหลายประเภทรวมถึง autoshapes, charts, tables, pictures, SmartArt objects, OLE objects และอื่น ๆ

**ฉันสามารถใช้เอฟเฟ็กต์กับรูปทรงที่รวมกลุ่มได้หรือไม่?**

ได้ คุณสามารถใช้เอฟเฟ็กต์กับรูปทรงที่รวมกลุ่มได้ เอฟเฟ็กต์จะถูกนำไปใช้กับกลุ่มทั้งหมด