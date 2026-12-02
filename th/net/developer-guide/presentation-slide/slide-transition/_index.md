---
title: จัดการการเปลี่ยนสไลด์ในการนำเสนอใน .NET
linktitle: การเปลี่ยนสไลด์
type: docs
weight: 90
url: /th/net/slide-transition/
keywords:
- การเปลี่ยนสไลด์
- เพิ่มการเปลี่ยนสไลด์
- ใช้การเปลี่ยนสไลด์
- การเปลี่ยนสไลด์ขั้นสูง
- การเปลี่ยนแบบ Morph
- ประเภทการเปลี่ยน
- เอฟเฟกต์การเปลี่ยน
- PowerPoint
- OpenDocument
- การนำเสนอ
- .NET
- C#
- Aspose.Slides
description: "ใช้การเปลี่ยนสไลด์, กำหนดการเลื่อนสไลด์อัตโนมัติ, และปรับแต่ง Morph และเอฟเฟกต์การเปลี่ยนอื่น ๆ ด้วย Aspose.Slides สำหรับ .NET."
---
## **ภาพรวม**

การเปลี่ยนสไลด์ควบคุมวิธีที่สไลด์ปรากฏระหว่างการแสดงสไลด์โชว์ ด้วย Aspose.Slides for .NET คุณสามารถเลือกเอฟเฟกต์การเปลี่ยนสไลด์สำหรับแต่ละสไลด์ กำหนดการเลื่อนหน้าด้วยการคลิกเมาส์หรือด้วยตัวจับเวลา และปรับตัวเลือกเฉพาะของเอฟเฟกต์ บทความนี้ใช้ตัวอย่าง C# เพื่อประยุกต์ใช้การเปลี่ยนสไลด์ ตั้งค่าระยะเวลาการเปลี่ยนสไลด์ที่แม่นยำ จัดการเวลาแสดงสไลด์ และสร้างการเปลี่ยน Morph ระหว่างสองสไลด์ ตัวอย่างยังแสดงวิธีบันทึกการตั้งค่าเป็นไฟล์ PPTX

## **เพิ่มการเปลี่ยนสไลด์**

เพื่อประยุกต์ใช้การเปลี่ยนสไลด์ ให้โหลดการนำเสนอด้วยคลาส [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) และเข้าถึงคุณสมบัติ [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) ของสไลด์ ตั้งค่า [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) ให้เป็นค่าหนึ่งจากการนับจำนวน [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) แล้วบันทึกการนำเสนอ

ตัวอย่างต่อไปนี้ใช้การเปลี่ยนแบบ Circle กับสไลด์แรกและการเปลี่ยนแบบ Comb กับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **การเปลี่ยนแบบ Wheel**

คุณสมบัติ [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) ของ [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) ควบคุมจำนวนส่วนรัศมีที่เปิดเผยสไลด์เป้าหมาย ตั้งค่า [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) ของการเปลี่ยนสไลด์เป็น Wheel จาก [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) ก่อนเข้าถึง [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) ในรูปแบบของ [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/)

ตัวอย่างนี้สร้างคู่สไลด์ที่เหมือนกันสองคู่: สไลด์สีดำตามด้วยสไลด์ที่มีสี่เหลี่ยมสีทอง สไลด์เป้าหมายใช้จำนวน spoke เป็น 1 และ 8 พร้อมด้วย [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) เดียวกันและ [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) ชัดเจนที่ 8,000 มิลลิวินาทีเพื่อให้สังเกตความแตกต่างได้ง่าย

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

เปิดไฟล์นำเสนอผลลัพธ์ใน PowerPoint และรันการแสดงสไลด์ เลื่อนจากสไลด์ 1 ไปยังสไลด์ 2 แล้วจากสไลด์ 3 ไปยังสไลด์ 4 ในการเล่นของ PowerPoint จำนวน spoke ที่ตรวจสอบแล้วเป็น 1 จะเปิดเผยสไลด์ด้วยการสวิงตามเข็มนาฬิกาเดียว; จำนวน 8 จะเปิดเผยโดยผ่านส่วนรัศมีแปดส่วนพร้อมกัน เนื้อหาเป้าหมายและระยะเวลาการเปลี่ยนเหมือนกัน ดังนั้นความแตกต่างอยู่ที่จำนวนส่วนที่เปิดเผย

## **ตั้งทิศทาง Flythrough และ Bounce**

บนสไลด์เป้าหมาย ตั้งค่า [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) เป็น `TransitionType.Flythrough` ก่อนเข้าถึง [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) ในรูปแบบของ [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/) ประเภทที่เลือกจะกำหนดว่ามีการตั้งค่าใดบ้างที่พร้อมใช้งาน ตั้งค่า [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) เป็น `In` หรือ `Out` จาก [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/) เพื่อเลือกทิศทางของการเคลื่อนที่ เปิดใช้ [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) เพื่อเพิ่มการกระเด้งให้กับการเคลื่อนที่

ตัวอย่างนี้สร้างสไลด์ที่มีสี่เหลี่ยมและสไลด์ที่มีวงกลม จากนั้นทำสำเนาคู่ ทั้งสองการเปลี่ยนใช้ทิศทางเข้าและใช้เวลาสองวินาที เพียงสไลด์ที่สองเท่านั้นมีการกระเด้ง

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

เปิด `flythrough.pptx` ใน PowerPoint และกด **F5** เพื่อเริ่มการแสดงสไลด์ เลื่อนจากสไลด์ 1 ไปสไลด์ 2 เพื่อดูการเคลื่อนที่โดยไม่มีการกระเด้ง แล้วจากสไลด์ 3 ไปสไลด์ 4 เพื่อดูการกระเด้ง ภาพสไลด์คงที่จะแสดงเฉพาะรูปร่างในสภาพนิ่ง

![การเปรียบเทียบการเล่น PowerPoint ของการเปลี่ยน Flythrough เข้าโดยไม่มีการกระเด้งทางซ้ายและมีการกระเด้งทางขวา.](flythrough-bounce.gif)

## **การจางผ่านสีดำด้วยการเปลี่ยน Reveal**

ตั้งประเภทการเปลี่ยนของสไลด์เป้าหมายเป็น Reveal แล้วใช้ [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) เพื่อกำหนด [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/). ตัวอย่างนี้สร้างสไลด์ต้นฉบับสีเทาลมและสไลด์เป้าหมายสีปะการัง จากนั้นทำสำเนาทั้งสองเพื่อให้คุณเปรียบเทียบการเปลี่ยนสองวินาทีเดียวกันโดยเปิดหรือปิดการจาง

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

ในการแสดงสไลด์ของ PowerPoint เลื่อนจากสไลด์ 1 ไปสไลด์ 2 สีเทาจะจางโดยตรงเข้าสีปะการัง แล้วเลื่อนจากสไลด์ 3 ไปสไลด์ 4 หน้าจอจะแปดสีเข้มใกล้สีดำชั่วคราวก่อนที่สไลด์สีปะการังจะแสดง ทั้งสองสไลด์ยังคงสีพื้นหลังเดิมของตน

แถวด้านล่างแสดงเฟรมจาก PowerPoint ทุกครึ่งวินาที เปรียบเทียบเฟรมกลางของแต่ละแถวเพื่อดูผลของการตั้งค่า

![การเล่น PowerPoint โดยมี ThroughBlack ปิด (บน) และเปิด (ล่าง). เฉพาะแถวล่างจะผ่านสีใกล้สีดำ.](reveal-through-black.png)

## **เพิ่มการเปลี่ยนสไลด์ขั้นสูง**

คุณสามารถกำหนดระยะเวลาที่สไลด์อยู่บนหน้าจอและว่าการคลิกเมาส์จะทำให้การแสดงสไลด์เลื่อนไปหรือไม่ คุณสมบัติดังต่อไปนี้ควบคุมพฤติกรรมดังกล่าว:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) อนุญาตให้ผู้ชมเลื่อนหน้าโดยคลิกเมาส์
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) เปิดใช้งานการเลื่อนอัตโนมัติ
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) กำหนดระยะเวลาหน่วงก่อนการเลื่อนอัตโนมัติเป็นมิลลิวินาที

เปิดใช้งานทั้งการคลิกและการเลื่อนตามเวลาเพื่อให้ผู้ชมสามารถคลิกเพื่อดำเนินการต่อหรือรอจนตัวจับเวลา ทำให้ [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) เป็น `false` หากต้องการใช้เพียงตัวจับเวลา ระยะหน่วงควบคุมเวลาที่การแสดงสไลด์เลื่อนไป; ไม่ได้กำหนดระยะเวลาของเอฟเฟกต์การเปลี่ยนภาพ

ตัวอย่างนี้กำหนดเอฟเฟกต์ต่างกันให้กับสามสไลด์แรกและเปิดการเลื่อนอัตโนมัติหลังจาก 3, 5 และ 7 วินาทีตามลำดับ สไลด์เหล่านี้ก็สามารถเลื่อนด้วยการคลิกเมาส์ได้เช่นกัน ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสามสไลด์

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

เพื่อตรวจสอบว่าการเลื่อนตามเวลาถูกเปิดใช้งานหรือไม่ ให้อ่านค่า [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/). ค่าหน่วงที่บันทึกไว้เพียงอย่างเดียวไม่บ่งบอกว่าตัวจับเวลาเปิดอยู่

ตัวอย่างต่อไปเปิดไฟล์ที่บันทึกไว้ข้างต้น รายงานตัวจับเวลาที่เปิดใช้งานแต่ละตัว และปิดการเลื่อนอัตโนมัติสำหรับสไลด์ที่มีระยะหน่วงมากกว่าสองวินาที เปิดการคลิกเมาส์สำหรับสไลด์เหล่านั้นและบันทึกการตั้งค่าอัปเดต

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **ควบคุมระยะเวลาการเปลี่ยนอย่างแม่นยำ**

ใช้ [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) เพื่อระบุความยาวที่แม่นยำของเอฟเฟกต์การเปลี่ยนเป็นมิลลิวินาที คุณสมบัติ [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) ของสไลด์เปิดเผยการตั้งค่าเหล่านี้ผ่าน [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/):

| Property | Purpose |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | ตั้งค่าระยะเวลาของเอฟเฟกต์การเปลี่ยนเองเป็นมิลลิวินาที |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | กำหนดระยะเวลาหน่วงก่อนสไลด์เลื่อนไปอัตโนมัติเป็นมิลลิวินาที เปิดใช้ [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) เพื่อเปิดใช้งานตัวจับเวลานี้ |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | เลือกประเภทความเร็วที่กำหนดไว้จาก [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Slow, Medium หรือ Fast ใช้เมื่อไม่ได้ระบุระยะเวลาที่แน่นอน |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) ควบคุมเพียงเอฟเฟกต์การเปลี่ยน; ไม่ได้กำหนดเวลาที่สไลด์คงอยู่บนหน้าจอ จัดการระยะหน่วงการเลื่อนอัตโนมัติแยกต่างหาก เมื่อไม่มีการกำหนดระยะเวลาที่ชัดเจน Aspose.Slides จะกำหนดระยะเวลาของเอฟเฟกต์จากประเภทการเปลี่ยนและค่า [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/)

### **ใช้ระยะเวลาเดียวกันกับทุกสไลด์**

เพื่อให้จังหวะสอดคล้อง ให้ใช้เอฟเฟกต์และระยะเวลาที่แม่นยำเดียวกันกับทุกสไลด์ ตัวอย่างนี้โหลด `input.pptx` เลือก Fade จาก [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) และกำหนดระยะเวลาการเปลี่ยนเป็น 750 มิลลิวินาทีสำหรับแต่ละสไลด์ นอกจากนี้ยังเปิดการเลื่อนอัตโนมัติหลัง 5,000 มิลลิวินาทีและปิดการเลื่อนด้วยการคลิกเมาส์ แล้วบันทึกผลลัพธ์เป็น PPTX

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // กำหนดการเลื่อนอัตโนมัติโดยอิสระจากระยะเวลาเอฟเฟกต์.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **ตั้งระยะเวลาต่างกันสำหรับสไลด์แต่ละอัน**

สไลด์ต่าง ๆ สามารถใช้ระยะเวลาเอฟเฟกต์ที่ต่างกันได้ ตัวอย่างเช่น ใช้การเปลี่ยนสั้นสำหรับสไลด์หัวเรื่องและการเปลี่ยนยาวสำหรับสไลด์แนะนำส่วน ตัวอย่างนี้ตั้งค่า 500 มิลลิวินาทีสำหรับสไลด์แรกและ 1,200 มิลลิวินาทีสำหรับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **ประสานการเปลี่ยนกับผลลัพธ์แอนิเมชัน**

เมื่อเตรียม [animated GIF](/slides/th/net/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/th/net/export-to-html5/), หรือ [video](/slides/th/net/convert-powerpoint-to-video/), ให้ตั้งระยะเวลาการเปลี่ยนที่แม่นยำก่อนการส่งออกเพื่อให้ตรงกับจังหวะที่ต้องการ ตัวอย่างเช่น ใช้การจาง 600 มิลลิวินาทีระหว่างฉาก และปรับระยะหน่วงการเลื่อนของแต่ละสไลด์แยกต่างหากเพื่อให้มีเวลาสำหรับการบรรยายหรือเนื้อหา

สำหรับ GIF และวิดีโอ ให้ประสานอัตราเฟรมของผลลัพธ์กับระยะเวลาเอฟเฟกต์: 600 มิลลิวินาทีเท่ากับ 18 เฟรมที่ 30 เฟรมต่อวินาที ใน HTML5 ให้เปิดการเปลี่ยนแอนิเมชันในการตั้งค่าการส่งออก ตรวจสอบเอฟเฟกต์และตัวเลือกเวลาที่สนับสนุนของรูปแบบการส่งออกที่เลือก และดูตัวอย่างผลลัพธ์เพื่อยืนยันการซิงค์

### **อ่านระยะเวลาการเปลี่ยนที่มีอยู่**

อ่านค่า [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) ก่อนแก้ไขการเปลี่ยนเพื่อพิจารณาว่ามีค่าที่กำหนดไว้หรือไม่ ค่า `-1` หมายความว่าไม่ได้กำหนดระยะเวลาชัดเจน; ค่าที่ไม่เป็นลบระบุระยะเวลาที่บันทึกเป็นมิลลิวินาที ค่าที่ไม่ได้ตั้งค่าไม่ใช่ระยะเวลาการเล่นที่คำนวณ: Aspose.Slides ใช้ประเภทการเปลี่ยนและค่า [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) เพื่อกำหนดระยะเวลานั้น การตั้งค่าประเภทการเปลี่ยนอาจทำให้มีการกำหนดค่าเริ่มต้นของระยะเวลา ดังนั้นตรวจสอบการตั้งค่าเดิมก่อน

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **การเปลี่ยน Morph**

Morph animate การเปลี่ยนแปลงระหว่างวัตถุบนสไลด์ต่อเนื่อง เพื่อสร้างเอฟเฟกต์ Morph อย่างง่าย ให้ทำสำเนาสไลด์ ย้ายหรือปรับขนาดวัตถุในสำเนา แล้วประยุกต์ใช้การเปลี่ยน Morph กับสไลด์ที่สอง วิธีนี้ทำให้วัตถุที่ตรงกันถูกแอนิเมตจากสถานะเดิมไปยังสถานะที่แก้ไข

ตัวอย่างต่อไปนี้สร้างสไลด์ที่มีสี่เหลี่ยมข้อความ ทำสำเนาสไลด์ และเปลี่ยนตำแหน่งและขนาดของสี่เหลี่ยมในสำเนา จากนั้นเลือก Morph จากการนับจำนวน [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) สำหรับสไลด์ที่สอง เปิดไฟล์ที่บันทึกไว้ในโปรแกรมดูการนำเสนอที่รองรับ Morph เพื่อดูเอฟเฟกต์ระหว่างการแสดงสไลด์

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **ประเภทการเปลี่ยน Morph**

การนับจำนวน [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) ควบคุมวิธีที่ Morph จับคู่และแอนิเมตเนื้อหา:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) ถือว่าทรงแต่ละรูปเป็นวัตถุหนึ่งทั้งหมด
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) ทำแอนิเมชันข้อความโดยจับคู่คำที่เป็นไปได้
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) ทำแอนิเมชันข้อความโดยจับคู่ตัวอักษรที่เป็นไปได้

ตั้งค่า [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) เป็น Morph ก่อนเข้าถึง [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/). ค่าเหล่านั้นจะให้ส่วนต่อประสาน [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/) ซึ่งคุณสมบัติ [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) เลือกโหมดการจับคู่

ตัวอย่างนี้เปิดการนำเสนอที่สร้างในส่วนก่อนหน้าและกำหนดให้สไลด์ที่สองใช้ Morph แบบจับคู่ตามคำ

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

<!-- visual-explanation:slide-transition:start -->
[![หน่วยการจับคู่ Morph แสดงเป็นรูปทรงทั้งหมด คำแบบแยกส่วน และอักขระแบบแยกส่วน.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph สามารถจับคู่รูปทรงทั้งหมด, คำ หรืออักขระตามที่เป็นไปได้ กล่องเหล่านี้บ่งบอกหน่วยการจับคู่ไม่ใช่การเคลื่อนที่ที่สังเกตได้ ตัวอย่างเลือก ByWord บนสไลด์ที่สอง.*
<!-- visual-explanation:slide-transition:end -->

## **ตั้งค่าเอฟเฟกต์การเปลี่ยน**

การเปลี่ยนบางอย่างเปิดเผยตัวเลือกเพิ่มเติม เช่น ทิศทาง หรือว่าเอฟเฟกต์เริ่มจากหน้าจอสีดำ ตัวเลือกที่มีอยู่ขึ้นอยู่กับ [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) ที่เลือก ตั้งค่าประเภทก่อน แล้วใช้ส่วนต่อประสานที่เหมาะสมจาก [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/)

ตัวอย่างต่อไปนี้ประยุกต์ใช้การเปลี่ยน Cut กับสไลด์แรกของ `input.pptx` ตั้งค่า [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) ผ่าน [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) เพื่อให้การเปลี่ยนเริ่มจากหน้าจอสีดำ

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **FAQ**

**ฉันสามารถควบคุมความเร็วการเล่นของการเปลี่ยนสไลด์ได้หรือไม่?**

ใช่. ให้ใช้ [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) เมื่อคุณต้องการระยะเวลาเอฟเฟกต์ที่แม่นยำในมิลลิวินาที ใช้ [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) เมื่อประเภท [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) เช่น Slow, Medium หรือ Fast เพียงพอและไม่มีการตั้งค่าระยะเวลาที่ชัดเจน การตั้งค่าเหล่านี้ควบคุมเอฟเฟกต์การเปลี่ยนแยกจากระยะหน่วงการเลื่อนอัตโนมัติ

**ฉันสามารถแนบเสียงกับการเปลี่ยนและทำให้วนซ้ำได้หรือไม่?**

ใช่. กำหนดเสียงฝังลงใน [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/), ตั้งค่า [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) เป็น StartSound จากการนับจำนวน [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) และเปิดใช้งาน [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/). เสียงจะวนซ้ำจนกว่าจะมีเหตุการณ์เสียงต่อไปในการแสดงสไลด์

**วิธีที่เร็วที่สุดในการประยุกต์ใช้การเปลี่ยนเดียวกันกับทุกสไลด์คืออะไร?**

ทำลูปผ่านคอลเลกชัน [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) ของการนำเสนอและตั้งค่า [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) ของการเปลี่ยนแต่ละสไลด์ให้เป็นค่าเดียวกัน ตั้งค่าตัวเลือกเวลาและเอฟเฟกต์ในลูปเดียวกันเพื่อให้พฤติกรรมสอดคล้องกันทั่วสไลด์ทั้งหมด

**ฉันจะตรวจสอบว่าการเปลี่ยนใดตั้งอยู่บนสไลด์ในขณะนี้ได้อย่างไร?**

อ่านคุณสมบัติ [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) จาก [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) ของสไลด์ มันจะคืนค่าจากการนับจำนวน [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/); ค่า None หมายถึงไม่มีการประยุกต์ใช้เอฟเฟกต์การเปลี่ยน

