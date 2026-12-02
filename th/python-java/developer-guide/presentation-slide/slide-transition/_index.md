---
title: จัดการการเปลี่ยนสไลด์ในงานนำเสนอโดยใช้ Python ผ่าน Java
linktitle: การเปลี่ยนสไลด์
type: docs
weight: 80
url: /th/python-java/slide-transition/
keywords:
- การเปลี่ยนสไลด์
- เพิ่มการเปลี่ยนสไลด์
- ใช้การเปลี่ยนสไลด์
- การเปลี่ยนสไลด์ขั้นสูง
- การเปลี่ยน Morph
- ประเภทการเปลี่ยน
- เอฟเฟกต์การเปลี่ยน
- PowerPoint
- OpenDocument
- การนำเสนอ
- Python
- Java
- Aspose.Slides
description: "ใช้การเปลี่ยนสไลด์, กำหนดการเลื่อนสไลด์อัตโนมัติ, และปรับแต่ง Morph และเอฟเฟกต์การเปลี่ยนอื่น ๆ ด้วย Aspose.Slides สำหรับ Python ผ่าน Java."
---
## **ภาพรวม**

การเปลี่ยนสไลด์ควบคุมวิธีที่สไลด์ปรากฏขึ้นระหว่างการแสดงสไลด์โชว์ ด้วย Aspose.Slides for Python via Java คุณสามารถเลือกเอฟเฟกต์การเปลี่ยนสำหรับแต่ละสไลด์ กำหนดการเลื่อนโดยการคลิกเมาส์หรือโดยตัวนับเวลา และปรับตัวเลือกที่เฉพาะเจาะจงสำหรับเอฟเฟกต์นั้น บทความนี้ใช้ตัวอย่าง Python เพื่อใช้การเปลี่ยนสไลด์ ตั้งค่าระยะเวลาเปลี่ยนที่แน่นอน จัดการเวลาแสดงสไลด์ และสร้างการเปลี่ยน Morph ระหว่างสองสไลด์ ตัวอย่างยังแสดงวิธีบันทึกการตั้งค่าเหล่านี้เป็นไฟล์ PPTX

## **เพิ่มการเปลี่ยนสไลด์**

เพื่อใช้การเปลี่ยน ให้โหลดงานนำเสนอด้วยคลาส [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) และเข้าถึงการตั้งค่าการเปลี่ยนของสไลด์ผ่านเมธอด [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) ใช้เมธอด [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) พร้อมค่าจากการนับประเภท [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) จากนั้นบันทึกงานนำเสนอ

ตัวอย่างต่อไปนี้ใช้การเปลี่ยน Circle สำหรับสไลด์แรกและการเปลี่ยน Comb สำหรับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle)
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb)

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **การเปลี่ยนแบบ Wheel**

ใช้เมธอด [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) เพื่อเลือก Wheel จาก [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) จากนั้นเรียกเมธอด [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) เพื่อเข้าถึงการตั้งค่า [WheelTransition](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/) เมธอด [setSpokes](https://reference.aspose.com/slides/python-java/aspose.slides/wheeltransition/#setSpokes) ควบคุมจำนวนเซกเตอร์รัศมีที่เปิดเผยสไลด์เป้าหมาย

ตัวอย่างนี้สร้างคู่สไลด์ที่เหมือนกันสองคู่ แต่ละคู่เริ่มด้วยสไลด์สีดำและจบด้วยสไลด์สี่เหลี่ยมสีทองเต็มหน้าจอ ทั้งสไลด์เป้าหมายใช้ความเร็วช้าที่ตั้งด้วยเมธอด [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) และระยะเวลาแน่นอน 8,000 มิลลิวินาทีที่ตั้งด้วยเมธอด [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) มีเพียงจำนวน spoke ที่แตกต่างกัน

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, Presentation, SaveFormat, ShapeType, TransitionSpeed, TransitionType

Color = jpype.JClass("java.awt.Color")
presentation = Presentation()
try:
    width = jpype.JFloat(presentation.getSlideSize().getSize().getWidth())
    height = jpype.JFloat(presentation.getSlideSize().getSize().getHeight())

    slides = presentation.getSlides()
    black_slide = slides.get_Item(0)
    black_slide.getShapes().clear()
    background = black_slide.getBackground()
    background.setType(BackgroundType.OwnBackground)
    background.getFillFormat().setFillType(FillType.Solid)
    background.getFillFormat().getSolidFillColor().setColor(Color.BLACK)

    destination_slide = slides.addClone(black_slide)
    rectangle = destination_slide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, width, height)
    rectangle.getFillFormat().setFillType(FillType.Solid)
    rectangle.getFillFormat().getSolidFillColor().setColor(Color(255, 215, 0))
    rectangle.getTextFrame().setText("Wheel transition")

    slides.addClone(black_slide)
    slides.addClone(destination_slide)
    for slide_index, spokes in ((1, 1), (3, 8)):
        transition = slides.get_Item(slide_index).getSlideShowTransition()
        transition.setType(TransitionType.Wheel)
        wheel_transition = transition.getValue()
        wheel_transition.setSpokes(spokes)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(8000)

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

เปิดไฟล์ `wheel-transitions.pptx` ใน PowerPoint แล้วเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปสไลด์ 2 เพื่อดูการสแกนตามเข็มนาฬิกาที่เผยสี่เหลี่ยมสีทอง จากนั้นไปจากสไลด์ 3 ไปสไลด์ 4 เพื่อดูแปดเซกเตอร์รัศมีเปิดเผยสี่เหลี่ยมเดียวกันพร้อมกัน

## **ตั้งค่าทิศทาง Flythrough และ Bounce**

บนสไลด์เป้าหมาย ให้เรียกเมธอด [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) พร้อมค่า [TransitionType.Flythrough](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/#Flythrough) ก่อนเรียกเมธอด [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) เพื่อเข้าถึงการตั้งค่า [FlyThroughTransition](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/) ประเภทที่เลือกจะกำหนดว่าตัวเลือกใดบ้างที่พร้อมใช้งาน ส่งค่า `In` หรือ `Out` จาก [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitioninoutdirectiontype/) ไปยังเมธอด [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setDirection) เพื่อเลือกทิศทางการเคลื่อนที่ ส่งค่า `True` ไปยังเมธอด [setBounce](https://reference.aspose.com/slides/python-java/aspose.slides/flythroughtransition/#setBounce) เพื่อเพิ่มการกระเด้งให้กับการเคลื่อนไหว

ตัวอย่างนี้สร้างสไลด์ที่มีสี่เหลี่ยมและสไลด์ที่มีวงกลม จากนั้นคัดลอกคู่สไลด์ ทั้งสองการเปลี่ยนใช้ทิศทางเข้าและใช้เวลาสองวินาที เพียงสไลด์ที่สองเท่านั้นมีการกระเด้ง

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType, TransitionInOutDirectionType, TransitionType

presentation = Presentation()
try:
    slides = presentation.getSlides()
    source = slides.get_Item(0)
    destination = slides.addEmptySlide(source.getLayoutSlide())
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150)
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200)

    slides.addClone(source)
    destination_with_bounce = slides.addClone(destination)

    for slide in (destination, destination_with_bounce):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Flythrough)
        transition.setDuration(2000)

        flythrough = transition.getValue()
        flythrough.setDirection(TransitionInOutDirectionType.In)
        flythrough.setBounce(slide is destination_with_bounce)

    presentation.save("flythrough.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

เปิดไฟล์ `flythrough.pptx` ใน PowerPoint แล้วกด **F5** เพื่อเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปสไลด์ 2 เพื่อดูการเคลื่อนที่โดยไม่มีการกระเด้ง แล้วไปจากสไลด์ 3 ไปสไลด์ 4 เพื่อดูการกระเด้ง ภาพสไลด์คงที่แสดงเฉพาะรูปทรงในสภาพนิ่ง

![การเล่น PowerPoint ข้างกันของการเปลี่ยน Flythrough เข้าภายในโดยไม่มีการกระเด้งทางซ้ายและมีการกระเด้งทางขวา](flythrough-bounce.gif)

## **ทำให้จางผ่านสีดำด้วยการเปลี่ยน Reveal**

ตั้งค่าประเภทการเปลี่ยนของสไลด์เป้าหมายเป็น Reveal จากนั้นเรียกเมธอด [setThroughBlack](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/#setThroughBlack) บนการตั้งค่า [RevealTransition](https://reference.aspose.com/slides/python-java/aspose.slides/revealtransition/) ตัวอย่างนี้สร้างสไลด์ต้นแบบสีเขียวเทาและสไลด์เป้าหมายสีโค랄 แล้วคัดลอกทั้งสองคู่ แต่ละคู่ใช้การเปลี่ยน Reveal สองวินาที เพียงคู่ที่สองทำให้จางผ่านสีดำ

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, PresetColor, Presentation, SaveFormat, ShapeType
from asposeslides.api import TransitionLeftRightDirectionType, TransitionSpeed, TransitionType


def style_slide(slide, background_color, label):
    slide.getBackground().setType(BackgroundType.OwnBackground)
    fill = slide.getBackground().getFillFormat()
    fill.setFillType(FillType.Solid)
    fill.getSolidFillColor().setPresetColor(background_color)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130)
    shape.getTextFrame().setText(label)
    portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    portion.getPortionFormat().setFontHeight(44)


presentation = Presentation()
try:
    source = presentation.getSlides().get_Item(0)
    destination = presentation.getSlides().addClone(source)
    style_slide(source, PresetColor.Teal, "Source")
    style_slide(destination, PresetColor.Coral, "Destination")

    presentation.getSlides().addClone(source)
    cloned_destination = presentation.getSlides().addClone(destination)
    for slide in (destination, cloned_destination):
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Reveal)
        transition.setSpeed(TransitionSpeed.Slow)
        transition.setDuration(2000)

        reveal = transition.getValue()
        reveal.setDirection(TransitionLeftRightDirectionType.Left)
        reveal.setThroughBlack(slide is cloned_destination)

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

เปิดไฟล์ `reveal-transitions.pptx` ใน PowerPoint แล้วเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปสไลด์ 2 เพื่อดูสีเขียวเทาจางโดยตรงไปยังสีโค랄 จากนั้นไปจากสไลด์ 3 ไปสไลด์ 4 หน้าจอจะมืดลงชั่วคราวจนเกือบสีดำก่อนที่สไลด์โค랄จะปรากฏ ทั้งสองสไลด์ยังคงสีพื้นหลังเดิมของตน

แถวด้านล่างแสดงเฟรมจาก PowerPoint ทุกครึ่งวินาที เปรียบเทียบเฟรมกลางในแต่ละแถวเพื่อเห็นเอฟเฟกต์

![การเล่น PowerPoint ที่มีการจางผ่านสีดำปิด (บน) และเปิด (ล่าง) เฉพาะแถวล่างผ่านสีดำเกือบดำ](reveal-through-black.png)

## **เพิ่มการเปลี่ยนสไลด์ขั้นสูง**

คุณสามารถกำหนดระยะเวลาที่สไลด์คงอยู่บนหน้าจอและว่าการคลิกเมาส์จะเลื่อนการแสดงสไลด์หรือไม่ วิธีต่อไปนี้ควบคุมพฤติกรรมดังกล่าว:

- [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) อนุญาตให้ผู้ชมเลื่อนโดยคลิกเมาส์
- [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) เปิดการเลื่อนอัตโนมัติ
- [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) ระบุความล่าช้าก่อนการเลื่อนอัตโนมัติ (มิลลิวินาที)

เปิดใช้งานทั้งการคลิกและการเลื่อนตามเวลาเพื่อให้ผู้ชมสามารถกดคลิกเพื่อดำเนินการต่อหรือรอจนตัวนับเวลาถึง หากต้องการใช้เฉพาะตัวนับเวลา ให้ส่งค่า `False` ไปยังเมธอด [setAdvanceOnClick](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) ความล่าช้าควบคุมเวลาที่การแสดงสไลด์จะเลื่อนไป; มันไม่ได้กำหนดระยะเวลาของเอฟเฟกต์การเปลี่ยนเอง

ตัวอย่างนี้กำหนดเอฟเฟกต์ที่แตกต่างให้กับสามสไลด์แรกและเปิดการเลื่อนอัตโนมัติหลังจาก 3, 5, และ 7 วินาที ตามลำดับ การคลิกเมาส์ก็สามารถเลื่อนสไลด์เหล่านี้ได้ ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสามสไลด์

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 3:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Circle)
        first_transition.setAdvanceOnClick(True)
        first_transition.setAdvanceAfter(True)
        first_transition.setAdvanceAfterTime(3000)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Comb)
        second_transition.setAdvanceOnClick(True)
        second_transition.setAdvanceAfter(True)
        second_transition.setAdvanceAfterTime(5000)

        third_transition = presentation.getSlides().get_Item(2).getSlideShowTransition()
        third_transition.setType(TransitionType.Zoom)
        third_transition.setAdvanceOnClick(True)
        third_transition.setAdvanceAfter(True)
        third_transition.setAdvanceAfterTime(7000)

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least three slides.")
finally:
    presentation.dispose()
```

เพื่อตรวจสอบว่าการเลื่อนตามเวลาถูกเปิดหรือไม่ ให้เรียกเมธอด [getAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getAdvanceAfter) ค่าที่เก็บไว้เพียงอย่างเดียวไม่ได้บ่งบอกว่าตัวจับเวลามีการทำงาน

ตัวอย่างต่อไปเปิดไฟล์ที่บันทึกไว้ข้างต้น รายงานตัวจับเวลาที่เปิดใช้งานแต่ละรายการ และปิดการเลื่อนอัตโนมัติสำหรับสไลด์ที่มีความล่าชุมากกว่าสองวินาที พร้อมเปิดการคลิกเมาส์สำหรับสไลด์เหล่านั้นและบันทึกการตั้งค่าอัปเดต

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("advanced-transitions.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()

        if transition.getAdvanceAfter():
            print(f"Slide {slide.getSlideNumber()}: advance after {transition.getAdvanceAfterTime()} ms.")

            if transition.getAdvanceAfterTime() > 2000:
                transition.setAdvanceAfter(False)
                transition.setAdvanceOnClick(True)

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **ควบคุมเวลาการเปลี่ยนอย่างแม่นยำ**

ใช้เมธอด [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) เพื่อระบุความยาวที่แน่นอนของเอฟเฟกต์การเปลี่ยน (มิลลิวินาที) เมธอด [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) ของสไลด์เผยให้เห็นการตั้งค่าเหล่านี้ผ่านคลาส [SlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/):

| เมธอด | จุดประสงค์ |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) | กำหนดระยะเวลาของเอฟเฟกต์การเปลี่ยนเอง (มิลลิวินาที) |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | กำหนดความล่าช้าก่อนสไลด์เลื่อนอัตโนมัติ (มิลลิวินาที) ส่งค่า `True` ไปยัง [setAdvanceAfter](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setAdvanceAfter) เพื่อเปิดใช้งานตัวจับเวลา |
| [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) | เลือกหมวดความเร็วที่กำหนดไว้ล่วงหน้าจากการนับประเภท [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) : Slow, Medium หรือ Fast ใช้เมื่อไม่ได้กำหนดระยะเวลาอย่างเจาะจง |

[setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) ควบคุมเฉพาะเอฟเฟกต์การเปลี่ยน; มันไม่ได้กำหนดว่าสไลด์จะคงอยู่บนหน้าจอนานเท่าใด ให้กำหนดความล่าช้าการเลื่อนอัตโนมัติแยกต่างหาก เมื่อไม่มีการตั้งค่าระยะเวลาอย่างชัดเจน Aspose.Slides จะกำหนดระยะเวลาเอฟเฟกต์จากประเภทการเปลี่ยนและค่าจากเมธอด [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed)

<!-- visual-explanation:slide-transition:start -->
[![แถบแยกแสดงระยะเวลาเปลี่ยน 750 ms และการเลื่อนอัตโนมัติ 5 000 ms](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*ตัวอย่างที่แชร์มอบการเปลี่ยน Fade เวลา 750 ms ให้กับแต่ละสไลด์และเปิดการเลื่อนอัตโนมัติแยกที่ 5 000 ms ระยะเวลาเปลี่ยนควบคุมเอฟเฟกต์; การเลื่อนควบคุมเวลาที่จะออกจากสไลด์ แถบเหล่านี้เป็นการตั้งค่าเชิงแนวคิด ไม่ใช่ไทม์ไลน์ที่วัดได้จริง*
<!-- visual-explanation:slide-transition:end -->

### **ใช้ระยะเวลาเดียวกันกับทุกสไลด์**

เพื่อให้จังหวะสม่ำเสมอ ให้ใช้เอฟเฟกต์และระยะเวลาเดียวกันกับทุกสไลด์ ตัวอย่างนี้โหลดไฟล์ `input.pptx` เลือก Fade จาก [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) และกำหนดระยะเวลาเปลี่ยนเป็น 750 มิลลิวินาที พร้อมเปิดการเลื่อนอัตโนมัติหลัง 5 000 มิลลิวินาทีและปิดการเลื่อนโดยคลิกเมาส์ จากนั้นบันทึกผลเป็น PPTX

```python
import jpage
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        transition.setType(TransitionType.Fade)
        transition.setDuration(750)

        # กำหนดการเลื่อนอัตโนมัติโดยแยกจากระยะเวลาเอฟเฟกต์.
        transition.setAdvanceAfter(True)
        transition.setAdvanceAfterTime(5000)
        transition.setAdvanceOnClick(False)

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **ตั้งค่าระยะเวลาต่างกันสำหรับสไลด์แต่ละอัน**

สไลด์ต่าง ๆ สามารถใช้ระยะเวลาเอฟเฟกต์ที่ต่างกันได้ ตัวอย่างเช่น ใช้การเปลี่ยนสั้นสำหรับสไลด์หัวเรื่องและการเปลี่ยนยาวสำหรับสไลด์แนะนำส่วน ตัวอย่างนี้ตั้งค่า 500 มิลลิวินาทีสำหรับสไลด์แรกและ 1 200 มิลลิวินาทีสำหรับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType

presentation = Presentation("input.pptx")
try:
    if presentation.getSlides().size() >= 2:
        first_transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
        first_transition.setType(TransitionType.Fade)
        first_transition.setDuration(500)

        second_transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        second_transition.setType(TransitionType.Push)
        second_transition.setDuration(1200)

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx)
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

### **ประสานการเปลี่ยนกับผลลัพธ์แบบเคลื่อนไหว**

เมื่อต้องเตรียม [GIF เคลื่อนไหว](/slides/th/python-java/convert-powerpoint-to-animated-gif/), [การนำเสนอ HTML5](/slides/th/python-java/export-to-html5/) หรือ [วิดีโอ](/slides/th/python-java/convert-powerpoint-to-video/), ให้ตั้งค่าระยะเวลาเปลี่ยนอย่างแม่นยำก่อนการส่งออกเพื่อให้ตรงกับจังหวะที่ต้องการ ตัวอย่างเช่น ใช้การจาง 600 มิลลิวินาทีระหว่างฉากและปรับความล่าช้าการเลื่อนของแต่ละสไลด์แยกกันเพื่อให้มีเวลาสำหรับคำบรรยายหรือเนื้อหา

สำหรับ GIF และวิดีโอ ให้ประสานอัตราเฟรมของผลลัพธ์กับระยะเวลาเอฟเฟกต์: 600 มิลลิวินาทีเทียบกับ 18 เฟรมที่ 30 fps ใน HTML5 ให้เปิดใช้งานการเปลี่ยนเคลื่อนไหวในการตั้งค่าการส่งออก ตรวจสอบเอฟเฟกต์และตัวเลือกเวลาในรูปแบบการส่งออกที่เลือกและตรวจสอบผลลัพธ์เพื่อยืนยันการซิงโครไนซ์

### **อ่านระยะเวลาเปลี่ยนที่มีอยู่**

เรียกเมธอด [getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getDuration) ก่อนแก้ไขการเปลี่ยนเพื่อกำหนดว่ามีการเก็บค่าระยะเวลาอย่างชัดเจนหรือไม่ ค่า `-1` หมายถึงไม่มีการตั้งค่าระยะเวลาแบบชัดเจน; ค่าที่เป็นศูนย์หรือบวกบ่งบอกระยะเวลาที่เก็บไว้ (มิลลิวินาที) ค่าที่ไม่ได้ตั้งค่าไม่ใช่ระยะเวลาการเล่นที่คำนวณ: Aspose.Slides ใช้ประเภทการเปลี่ยนและค่าจากเมธอด [getSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getSpeed) เพื่อคำนวณระยะเวลาดังกล่าว การตั้งค่าประเภทการเปลี่ยนอาจกำหนดค่าเริ่มต้นของระยะเวลา จึงควรตรวจสอบการตั้งค่าเดิมก่อน

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("input.pptx")
try:
    for slide in presentation.getSlides():
        transition = slide.getSlideShowTransition()
        duration = transition.getDuration()

        if duration >= 0:
            print(f"Slide {slide.getSlideNumber()}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.getSlideNumber()}: no explicit duration; timing depends on transition type {transition.getType()} and speed {transition.getSpeed()}.")
finally:
    presentation.dispose()
```

## **การเปลี่ยน Morph**

การเปลี่ยน Morph ทำให้วัตถุบนสไลด์ต่อเนื่องแอนิเมชันระหว่างสไลด์ที่ต่อกัน เพื่อสร้างเอฟเฟกต์ Morph อย่างง่าย ให้คัดลอกสไลด์ ย้ายหรือปรับขนาดวัตถุบนสำเนา แล้วใช้การเปลี่ยน Morph กับสไลด์ที่สอง การเปลี่ยนนี้จะทำให้วัตถุที่สอดคล้องกันแอนิเมชันจากสภาพเดิมไปยังสภาพที่แก้ไข

ตัวอย่างต่อไปนี้สร้างสไลด์ที่มีสี่เหลี่ยมข้อความ คัดลอกสไลด์และเปลี่ยนตำแหน่งและขนาดของสี่เหลี่ยมบนสำเนา จากนั้นเลือก Morph จากการนับประเภท [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) สำหรับสไลด์ที่สอง เปิดไฟล์ที่บันทึกในตัวชมงานนำเสนอที่รองรับ Morph เพื่อดูเอฟเฟกต์ระหว่างการแสดงสไลด์

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, ShapeType

presentation = Presentation()
try:
    first_slide = presentation.getSlides().get_Item(0)
    rectangle = first_slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100)
    rectangle.getTextFrame().setText("Morph transition")

    second_slide = presentation.getSlides().addClone(first_slide)
    moved_rectangle = second_slide.getShapes().get_Item(0)
    moved_rectangle.setX(moved_rectangle.getX() + 100)
    moved_rectangle.setY(moved_rectangle.getY() + 50)
    moved_rectangle.setWidth(moved_rectangle.getWidth() - 200)
    moved_rectangle.setHeight(moved_rectangle.getHeight() - 10)

    second_slide.getSlideShowTransition().setType(TransitionType.Morph)

    presentation.save("morph-transition.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **ประเภท Morph Transition**

การนับประเภท [TransitionMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/) ควบคุมวิธีที่ Morph จับคู่และแอนิเมชันเนื้อหา:

- [ByObject](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByObject) ปฏิบัติวัตถุแต่ละรูปเป็นวัตถุทั้งหมด
- [ByWord](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByWord) แอนิเมชันข้อความโดยจับคู่คำเมื่อเป็นไปได้
- [ByChar](https://reference.aspose.com/slides/python-java/aspose.slides/transitionmorphtype/#ByChar) แอนิเมชันข้อความโดยจับคู่อักขระเมื่อเป็นไปได้

ใช้เมธอด [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) เพื่อเลือก Morph ก่อนเข้าถึงเมธอด [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue) ค่าที่ได้จะเป็นอินสเตนซ์ของคลาส [MorphTransition](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/) ซึ่งเมธอด [setMorphType](https://reference.aspose.com/slides/python-java/aspose.slides/morphtransition/#setMorphType) เลือกโหมดการจับคู่

ตัวอย่างนี้เปิดงานนำเสนอที่สร้างในส่วนก่อนหน้าและกำหนดให้สไลด์ที่สองใช้แอนิเมชัน Morph ตามคำ

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, TransitionMorphType, MorphTransition

presentation = Presentation("morph-transition.pptx")
try:
    if presentation.getSlides().size() >= 2:
        transition = presentation.getSlides().get_Item(1).getSlideShowTransition()
        transition.setType(TransitionType.Morph)
        transition_value = transition.getValue()

        if isinstance(transition_value, MorphTransition):
            morph_transition = transition_value
            morph_transition.setMorphType(TransitionMorphType.ByWord)
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
finally:
    presentation.dispose()
```

## **ตั้งค่าการเปลี่ยนเอฟเฟกต์**

บางการเปลี่ยนเปิดเผยตัวเลือกเพิ่มเติม เช่น ทิศทางหรือว่าเอฟเฟกต์เริ่มจากหน้าจอดำ ตัวเลือกที่ใช้ได้ขึ้นอยู่กับการเปลี่ยนที่เลือกด้วยเมธอด [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) ตั้งค่าประเภทก่อน แล้วใช้คลาสที่เหมาะสมจากเมธอด [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getValue)

ตัวอย่างต่อไปนี้ใช้การเปลี่ยน Cut กับสไลด์แรกของ `input.pptx` เรียกเมธอด [setFromBlack](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/#setFromBlack) ผ่านคลาส [OptionalBlackTransition](https://reference.aspose.com/slides/python-java/aspose.slides/optionalblacktransition/) เพื่อให้การเปลี่ยนเริ่มจากหน้าจอสีดำ

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, TransitionType, OptionalBlackTransition

presentation = Presentation("input.pptx")
try:
    transition = presentation.getSlides().get_Item(0).getSlideShowTransition()
    transition.setType(TransitionType.Cut)
    transition_value = transition.getValue()

    if isinstance(transition_value, OptionalBlackTransition):
        cut_transition = transition_value
        cut_transition.setFromBlack(True)
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx)
    else:
        print("Cut transition options are unavailable.")
finally:
    presentation.dispose()
```

## **คำถามที่พบบ่อย**

**ฉันสามารถควบคุมความเร็วการเล่นของการเปลี่ยนสไลด์ได้หรือไม่?**

ได้ค่ะ แนะนำให้ใช้เมธอด [setDuration](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setDuration) เมื่อคุณต้องการระยะเวลาเอฟเฟกต์ที่แม่นยำเป็นมิลลิวินาที ใช้เมธอด [setSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSpeed) เมื่อหมวดความเร็วที่กำหนดไว้ล่วงหน้าใน [TransitionSpeed](https://reference.aspose.com/slides/python-java/aspose.slides/transitionspeed/) — Slow, Medium หรือ Fast — เพียงพอและไม่มีการกำหนดระยะเวลาอย่างชัดเจน การตั้งค่าเหล่านี้ควบคุมเอฟเฟกต์การเปลี่ยนแยกจากความล่าช้าการเลื่อนอัตโนมัติ

**ฉันสามารถแนบเสียงกับการเปลี่ยนและทำให้มันวนซ้ำได้หรือไม่?**

ได้ค่ะ กำหนดเสียงฝังด้วยเมธอด [setSound](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSound) ส่งค่า `StartSound` จากการนับประเภท [TransitionSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/transitionsoundmode/) ไปยังเมธอด [setSoundMode](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundMode) และเปิดใช้งานเมธอด [setSoundLoop](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setSoundLoop) ด้วยค่า `True` เสียงจะวนจนกว่าจะมีเหตุการณ์เสียงต่อไปในการแสดงสไลด์

**วิธีที่เร็วที่สุดในการใช้การเปลี่ยนเดียวกันกับทุกสไลด์คืออะไร?**

วนลูปผ่านคอลเลกชัน [getSlides](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getSlides) ของงานนำเสนอและเรียกเมธอด [setType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#setType) ด้วยค่าที่เหมือนกันสำหรับการเปลี่ยนของแต่ละสไลด์ ตั้งค่าการเวลาและตัวเลือกเอฟเฟกต์ในลูปเดียวกันเพื่อให้พฤติกรรมสอดคล้องกันทั่วทั้งสไลด์

**ฉันจะตรวจสอบว่าใส่การเปลี่ยนใดไว้บนสไลด์ในขณะนี้ได้อย่างไร?**

เรียกเมธอด [getType](https://reference.aspose.com/slides/python-java/aspose.slides/slideshowtransition/#getType) บนผลลัพธ์ของเมธอด [getSlideShowTransition](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getSlideShowTransition) ของสไลด์ จะคืนค่าจากการนับประเภท [TransitionType](https://reference.aspose.com/slides/python-java/aspose.slides/transitiontype/) ; ค่า `None_` หมายถึงไม่มีการตั้งค่าการเปลี่ยนใด ๆ บนสไลด์นั้น.