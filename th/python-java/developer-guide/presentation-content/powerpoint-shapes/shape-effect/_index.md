---
title: ใช้เอฟเฟกต์รูปร่างในงานนำเสนอด้วย Python ผ่าน Java
linktitle: เอฟเฟกต์รูปร่าง
type: docs
weight: 30
url: /th/python-java/shape-effect/
keywords:
- เอฟเฟกต์รูปร่าง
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
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟกต์รูปร่างขั้นสูงโดยใช้ Aspose.Slides สำหรับ Python ผ่าน Java—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในไม่กี่วินาที"
---
## **คำนำ**

แม้ว่าเอฟเฟกต์ใน PowerPoint จะใช้เพื่อทำให้รูปร่างเด่นขึ้น แต่พวกมันจะแตกต่างจาก [การเติม](/slides/th/python-java/shape-formatting/#gradient-fill) หรือเส้นขอบ การใช้เอฟเฟกต์ของ PowerPoint คุณสามารถสร้างการสะท้อนที่เชื่อถือได้บนรูปร่าง กระจายแสงเรืองของรูปร่าง ฯลฯ

![เอฟเฟ็กต์รูปร่าง](shape-effect.png)

PowerPoint มีเอฟเฟกต์ทั้งหมดหกประเภทที่สามารถใช้กับรูปร่างได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟกต์กับรูปร่างหนึ่งรูปได้

การจัดแบบผสมของเอฟเฟกต์บางแบบดูดีกว่าการจัดแบบอื่น ๆ ด้วยเหตุนี้ PowerPoint จึงให้ตัวเลือกภายใต้ **Preset** ตัวเลือก Preset คือการผสมของสองหรือมากกว่าหนึ่งเอฟเฟกต์ที่ทราบว่าดูดี ด้วยวิธีนี้ การเลือก Preset จะช่วยคุณประหยัดเวลาในการทดสอบหรือผสมเอฟเฟกต์ต่าง ๆ เพื่อหาการจัดที่ดี

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) ที่ทำให้คุณสามารถใช้เอฟเฟกต์เดียวกันกับรูปร่างในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟกต์เงา**

Aspose.Slides สำหรับ Python ผ่าน Java รองรับเงานอกและเงาในสำหรับรูปร่าง คุณสามารถปรับแต่งสี ทิศทาง ระยะทาง และรัศมีการเบลนด์เพื่อให้ตรงกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด่นออกมาจากพื้นหลังของสไลด์ เงาจะขยายออกจากขอบของรูปร่าง ทำให้ดูเหมือนรูปร่างยกขึ้นเหนือสไลด์ ปรับสี ทิศทาง ระยะทาง และรัศมีการเบลนด์ให้ตรงกับแสงและสไตล์ของแม่แบบของคุณ

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟกต์เงานอก](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) กับสี่เหลี่ยมผืนผ้า:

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

#### **ควบคุมทิศทางเงาเมื่อรูปร่างหมุน**

ตามค่าเริ่มต้น เงานอกจะหมุนตามรูปร่าง เพื่อทำให้รูปร่างที่มีการหมุนต่างกันดูเหมือนถูกส่องแสงจากทิศทางเดียวกัน ให้เรียก [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) ด้วยค่า `False` และใช้ [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) เพื่อกำหนดให้เงามีทิศทางเดียวกัน

ตัวอย่างสร้างลูกศรสีน้ำเงินสองลูกพร้อมเงสีเทาซึ่งเลื่อนออก 42 จุดไปทางขวา (0°) จากนั้นทำสำเนาสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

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

บนสไลด์ที่สอง ลูกศรซ้ายทำเงาตกลงด้านล่างในขณะที่ลูกศรขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งค่ายังคงเป็น 0° สำหรับเงาทั้งสอง

![การแสดงผล PowerPoint ก่อนและหลังการหมุน 90° เงาทั้งสองเริ่มอยู่ทางขวา หลังการหมุน เงาจะย้ายไปด้านล่างของลูกศรซ้ายและคงอยู่ขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาใน**

เมื่อทำซ้ำสไตล์ภาพของแม่แบบ ให้ใช้เงาในเพื่อให้การ์ดหรือแผงดูเหมือนฝังอยู่ในพื้นผิว เงานอกขยายออกจากรูปร่างและทำให้ดูยกขึ้น ในขณะที่เงาในทำให้ขอบภายในเงา

เรียก [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) จากนั้นกำหนดค่าเงาที่คืนโดย [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) ค่ารัศมีเบลนด์ที่ใหญ่กว่าจะทำให้ขอบนุ่มขึ้น

โค้ด Python นี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX ทิศทางเงาเป็น 225 องศา ระยะทาง 7 จุด และรัศมีเบลนด์ 6 จุด:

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

![สี่เหลี่ยมสีฟ้าอ่อนพร้อมเงาใน](inner_shadow_effect.png)

เพื่อเอาเงาในออก ให้เรียก [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) บนฟอร์แมตเอฟเฟกต์ของรูปร่าง

### **ใช้, เปลี่ยน, และลบ Preset Shadow**

เรียก [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) จากนั้นใช้ [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/) เพื่อสลับสไตล์ ให้เปลี่ยน Preset บนรูปร่างเดียวกัน เรียก [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) เพื่อลบเงาโดยคงการเติมและเส้นขอบไว้

ตัวอย่างทำการคัดลอกสี่เหลี่ยมในแต่ละขั้นตอนเพื่อให้คุณเปรียบเทียบสี่สถานะข้างกันในสไลด์เดียว ทั้งสองเงาเลื่อนออก 10 จุด ทิศทาง 225° ทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม ทิศทาง 45° ทำให้เงาที่สองอยู่ด้านล่างขวา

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

| ต้นฉบับ | Preset แรก | Preset ที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาตกซ้ายบน](preset_shadow_top_left.png) | ![เงาตกขวาล่าง](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังการลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟ็กต์การสะท้อน**

เพื่อใช้เอฟเฟกต์การสะท้อนใน Aspose.Slides สำหรับ Python ผ่าน Java คุณสามารถเพิ่มการสะท้อนคล้ายกระจกให้กับรูปร่างโดยปรับพารามิเตอร์เช่น ระยะทาง ความโปร่งแสง และขนาด เอฟเฟกต์นี้ช่วยยกระดับความสวยงามของงานนำเสนอด้วยการให้รูปร่างดูเป็นมืออาชีพและหรูหรามากขึ้น การใช้งานง่ายด้วยโค้ดไม่กี่บรรทัด ทำให้สามารถนำไปใช้กับหลายองค์ประกอบได้อย่างรวดเร็วและสอดคล้องกัน

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟกต์การสะท้อน](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) กับรูปร่าง:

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

![เอฟเฟกต์การสะท้อน](reflection_effect.png)

### **ควบคุมการเฟดของการสะท้อน**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) และ [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) กำหนด **ตำแหน่ง** เริ่มและจบของการเฟดเป็นเปอร์เซ็นต์ของระยะทางตามไล่สี [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) และ [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) กำหนด **ความทึบ** ของการสะท้อนในตำแหน่งเหล่านั้น ตัวอย่างเช่น เมื่อกำหนดตำแหน่ง 0% และ 50% กับความทึบ 80% และ 0% การสะท้อนจะเริ่มที่ความทึบ 80% แล้วค่อยเป็นโปร่งแสงเต็มที่เมื่อถึงครึ่งไล่สี

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) ตั้งค่ามุมที่การสะท้อนเลื่อนจากรูปร่าง [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) ตั้งค่ามุมที่ความทึบเปลี่ยน ตัวอย่างวางการสะท้อนทั้งห้าอันใต้สี่เหลี่ยมของตนและคงขนาด ระยะทาง และเบลนด์ให้เท่าเดิม

```python
import jpage
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # ตำแหน่งเริ่มต้น (%) , ตำแหน่งสุดท้าย (%) , ความทึบเริ่มต้น (%) , ความทึบสุดท้าย (%) , มุมเฟด (องศา).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![ห้าแถบสี่เหลี่ยมที่มีป้ายกำกับในหนึ่งแถว การสะท้อนสี่อันแรกเฟดลงด้านล่างและอันสุดท้ายเฟดไปทางขวา](reflection_fade.png)

- **เส้นฐาน.** ความทึบเริ่มจาก 80% ลดลงเป็น 0% ตลอดความสูงเต็มของการสะท้อน
- **เริ่มช้า.** ครึ่งบนคงที่ที่ความทึบ 80% การเฟดเริ่มขึ้นครึ่งหนึ่งของความสูง
- **จบเร็ว.** การสะท้อนถึงความทึบ 0% ครึ่งล่างของความสูง ทำให้ส่วนล่างโปร่งใส
- **ความทึบต่างกัน.** การเฟดครอบคลุมความสูงเต็ม เริ่มที่ความทึบ 50% และจบที่ 25% ทำให้ขอบล่างยังคงมองเห็นได้
- **เฟดแนวนอน.** เปรียบเทียบสี่เหลี่ยมสุดท้ายกับเส้นฐานที่ด้านซ้ายสุด ทั้งสองการสะท้อนถูกเลื่อนลงที่ 90° การเปลี่ยนมุมเฟดจาก 90° เป็น 0° ทำให้ไล่สีหันไปทางขวา

## **ใช้เอฟเฟกต์เรืองแสง**

เพื่อใช้เอฟเฟกต์เรืองแสงกับรูปร่างใน Aspose.Slides สำหรับ Python ผ่าน Java คุณสามารถเพิ่มออร่านุ่มนวลที่เปล่งประกายรอบรูปร่าง ปรับคุณสมบัติเช่น สีและขนาด เอฟเฟกต์นี้ช่วยให้รูปร่างเด่นขึ้นและเพิ่มองค์ประกอบภาพที่ดึงดูดสายตาให้กับงานนำเสนอของคุณ ใช้ง่ายด้วยโค้ดจำนวนน้อย ทำให้สไลด์ของคุณดูสวยงามขึ้น

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟกต์เรืองแสง](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) กับรูปร่าง:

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

![เอฟเฟกต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟกต์ขอบนุ่ม**

ในการใช้เอฟเฟกต์ขอบนุ่มใน Aspose.Slides สำหรับ Python ผ่าน Java คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลนด์รอบขอบของรูปร่าง เอฟเฟกต์นี้เพิ่มลุคที่ละเอียดอ่อนและประณีต เหมาะกับการออกแบบที่ต้องการลุคอ่อนโยนและนิ่มนวล สามารถปรับพารามิเตอร์เช่น รัศมีได้อย่างง่ายดายเพื่อให้ได้ผลลัพธ์ตามต้องการในรูปร่างต่าง ๆ ของงานนำเสนอ

โค้ด Python นี้แสดงวิธีการใช้ [เอฟเฟกต์ขอบนุ่ม](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) กับรูปร่าง:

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

![เอฟเฟกต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟกต์เบลอร์**

ใช้การเบลอร์รูปร่างเพื่อทำให้การเติมและเส้นขอบของรูปร่างนุ่มลงขณะยังคงให้รูปร่างแก้ไขได้ เรียก [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) บนฟอร์แมตเอฟเฟกต์ของรูปร่าง รัศมีวัดเป็นจุด (1/72 นิ้ว): ใช้ค่าที่ไม่เป็นลบ ค่าที่ใหญ่กว่าจะทำให้เบลอร์แรงขึ้น รัศมีศูนย์จะคงลักษณะเดิมไม่เปลี่ยน

การตั้งค่า [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) ควบคุมขอบเขตที่มองเห็นของเอฟเฟกต์ เมื่อ `False` การเบลอร์จะถูกตัดให้ตรงกับขอบที่วาดเดิมรวมถึงเส้นขอบ เมื่อ `True` การเบลอร์อาจขยายออกนอกขอบเหล่านั้น การตั้งค่าใด ๆ จะไม่เปลี่ยนตำแหน่งหรือขนาดของรูปร่าง

การเปรียบเทียบด้านล่างใช้การเติม เส้นขอบ และขนาดรูปร่างเดียวกันตลอด ทั้งแถวบนใช้ `grow = False` และแถวล่างใช้ `grow = True`

![สี่เหลี่ยมต้นฉบับเปรียบเทียบกับรัศมีเบลอร์ 5 และ 15 จุด โดยเปิดหรือปิดการขยาย](shape_blur_comparison.png)

โค้ด Python นี้สร้างสี่เหลี่ยมสีส้มพร้อมเส้นขอบสีน้ำเงินเข้ม ใช้เบลอร์ 5 จุด แล้วอัปเดตเป็นเบลอร์ 15 จุดโดยเรียก [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) อีกครั้ง บันทึกสถานะเบลอร์ทั้งสอง แล้วเรียก [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) และบันทึกรูปร่างโดยไม่มีเบลอร์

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

การเบลอร์รูปร่างส่งผลต่อการเติมและเส้นขอบพร้อมกัน เอฟเฟกต์ขอบนุ่มทำให้ขอบของรูปร่างเฟดออก ในขณะที่เบลอร์เงาให้ความนุ่มเฉพาะเงาเท่านั้น เอฟเฟกต์การแปลงภาพทำงานกับเนื้อหาภาพ; ตัวอย่างนี้ใช้เบลอร์โดยตรงกับฟอร์แมตเอฟเฟกต์ของรูปร่างโดยไม่แปลงรูปร่างเป็นภาพ

## **ใช้การทับเติม**

เมธอด [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) ของรูปร่างคืนค่าการตั้งค่าการเติมพื้นฐาน เรียก [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) เพื่อเพิ่มการเติมที่สอง ใช้ [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) บนการทับที่คืนจาก [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) เพื่อตั้งค่าสีของการทับ วิธี [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) รับค่า [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) ที่ควบคุมว่าการเติมสองแบบจะผสมกันอย่างไร

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ ใช้การทับสีครัลแบบเรียบบนสำเนาหนึ่ง แล้วเปลี่ยนโหมดผสมบนสำเนาถัดไป ส่วนสำเนาสุดท้ายเรียก [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) เพื่อลบการทับและเผยการเติมพื้นฐาน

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

ใน PowerPoint `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินมืดลง และ `Screen` ทำให้สว่างขึ้น หลังจากลบการทับ สี่เหลี่ยมสุดท้ายจะแสดงเหมือนต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีน้ำเงินต้นฉบับ, มืดลงด้วย Multiply, สว่างขึ้นด้วย Screen, และสีน้ำเงินอีกครั้งหลังลบการทับเติม](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟกต์กับรูปร่างเดียวกันได้หรือไม่?**

ใช่ คุณสามารถผสมเอฟเฟกต์ต่าง ๆ เช่น เงา การสะท้อน และเรืองแสงบนรูปร่างเดียวเพื่อสร้างลุคที่ไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างชนิดใดได้บ้าง?**

คุณสามารถใช้เอฟเฟกต์กับรูปร่างหลายประเภท รวมถึงอัตโนมัติรูปร่าง, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดกลุ่มได้หรือไม่?**

ใช่ คุณสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดกลุ่มได้ เอฟเฟกต์จะถูกนำไปใช้กับกลุ่มทั้งหมด