---
title: ใช้เอฟเฟ็กต์รูปร่างในงานนำเสนอบน .NET
linktitle: เอฟเฟ็กต์รูปร่าง
type: docs
weight: 30
url: /th/net/shape-effect/
keywords:
- เอฟเฟ็กต์รูปร่าง
- เอฟเฟ็กต์เงา
- เอฟเฟ็กต์การสะท้อน
- เอฟเฟ็กต์เรืองแสง
- เอฟเฟ็กต์ขอบนุ่ม
- รูปแบบเอฟเฟ็กต์
- PowerPoint
- งานนำเสนอ
- .NET
- C#
- Aspose.Slides
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟ็กต์รูปร่างขั้นสูงโดยใช้ Aspose.Slides สำหรับ .NET—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในไม่กี่วินาที"
---
## **บทนำ**

แม้ว่าเอฟเฟ็กต์ใน PowerPoint จะสามารถใช้ทำให้รูปร่างโดดเด่น, แต่พวกมันแตกต่างจาก [การเติม](/slides/th/net/shape-formatting/#gradient-fill) หรือเส้นขอบ. การใช้เอฟเฟ็กต์ของ PowerPoint, คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปร่าง, กระจายแสงเรืองแสงของรูปร่าง ฯลฯ

![เอฟเฟ็กต์รูปร่าง](shape-effect.png)

PowerPoint มีเอฟเฟ็กต์หกประเภทที่สามารถใช้กับรูปร่างได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟ็กต์กับรูปร่างได้

การรวมเอฟเฟ็กต์บางอย่างดูดีกว่าอื่น ๆ ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset โดยพื้นฐานคือการรวมเอฟเฟ็กต์สองแบบหรือมากกว่าที่ดูดีแล้ว การเลือก Preset จะช่วยให้คุณไม่ต้องเสียเวลาในการทดสอบหรือรวมเอฟเฟ็กต์ต่าง ๆ เพื่อหาการรวมที่เหมาะสม

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) ที่อนุญาตให้คุณใช้เอฟเฟ็กต์เดียวกันกับรูปร่างในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟ็กต์เงา**

Aspose.Slides for .NET รองรับเงานอกและเงาภายในสำหรับรูปร่าง คุณสามารถปรับสี, ทิศทาง, ระยะห่างและรัศมีเบลอให้สอดคล้องกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงโบ๊ทเด่นจากพื้นหลังสไลด์ เงานี้ขยายออกนอกขอบของรูปร่าง ทำให้รูปร่างดูเหมือนยกขึ้นเหนือสไลด์ ปรับสี, ทิศทาง, ระยะห่างและรัศมีเบลอให้ตรงกับแสงและสไตล์ของเทมเพลตของคุณ

โค้ด C# นี้แสดงวิธีใช้ [outer shadow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) กับสี่เหลี่ยมผืนผ้า:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![เอฟเฟ็กต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางเงาเมื่อรูปร่างหมุน**

โดยค่าเริ่มต้น, [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) จะเป็น `true` ทำให้เงาหมุนไปกับรูปร่าง เพื่อให้รูปร่างที่มีการหมุนต่างกันดูเหมือนถูกส่องแสงจากทิศทางเดียวกัน, ตั้งค่าคุณสมบัตินี้เป็น `false` และกำหนด [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) ของเงาให้เท่ากัน

ตัวอย่างสร้างลูกศรสองตัวพร้อมเงาสีเทาเลื่อนไปด้านขวา (`Direction = 0`). จากนั้นทำซ้ำสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

บนสไลด์ที่สอง, ลูกศรด้านซ้ายทำเงาตกลงด้านล่าง, ขณะที่ลูกศรด้านขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งค่าไว้ยังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90°. เงาทั้งสองเริ่มที่ด้านขวา. หลังการหมุน, เงาย้ายไปด้านล่างของลูกศรซ้ายและยังคงอยู่ด้านขวาของลูกศรขวา.](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อทำสำเนาลักษณะการออกแบบของเทมเพลต, ใช้เงาภายในเพื่อทำให้การ์ดหรือแผงดูเป็นช่องฝังเงา เงานอกขยายออกนอกรูปร่างทำให้ดูยกขึ้น, ในขณะที่เงาภายในทำให้ขอบด้านในเงา

เรียก [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/), แล้วกำหนดค่า [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/). ค่ามากกว่าจะทำให้ขอบนุ่มขึ้น

ตัวอย่าง C# นี้สร้างการ์ดสีน้ำเงินอ่อนพร้อมเงาภายในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![สี่เหลี่ยมผืนผ้าสีฟ้าอ่อนพร้อมเงาภายใน](inner_shadow_effect.png)

เพื่อเอาเงาภายในออก, เรียก [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) บนฟอร์แมตเอฟเฟ็กต์ของรูปร่าง

### **ใช้, เปลี่ยนและลบพรีเซ็ตเงา**

เรียก [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) และตั้งค่า [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) เป็น [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) ที่ต้องการ เพื่อสลับสไตล์, เปลี่ยนพรีเซ็ตบนรูปร่างเดียวกัน. เรียก [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) เพื่อลบเงาโดยคงเติมและเส้นขอบไว้

ตัวอย่างนี้เก็บสำเนาของสี่เหลี่ยมผืนผ้าในแต่ละขั้นตอน. เงาทั้งสองเลื่อนออก 10 จุด. ทิศทาง 225° จะทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม, และ 45° จะทำให้เงาที่สองอยู่ด้านล่างขวา

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| ต้นฉบับ | พรีเซ็ตแรก | พรีเซ็ตที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาตกซ้ายบน](preset_shadow_top_left.png) | ![เงาตกขวาล่าง](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังการลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟ็กต์การสะท้อน**

เพื่อใช้เอฟเฟ็กต์การสะท้อนใน Aspose.Slides for .NET, คุณสามารถเพิ่มการสะท้อนคล้ายกระจกให้กับรูปร่าง, ปรับพารามิเตอร์เช่น ระยะ, ความโปร่งใสและขนาด. เอฟเฟ็กต์นี้ทำให้การนำเสนอของคุณดูเป็นมืออาชีพและมีความหรูหรา ใช้ง่ายด้วยโค้ดไม่กี่บรรทัด, สามารถนำไปใช้กับหลายองค์ประกอบเพื่อการออกแบบที่สอดคล้องกัน

โค้ด C# นี้แสดงวิธีใช้ [reflection effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) กับรูปร่าง:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![เอฟเฟ็กต์การสะท้อน](reflection_effect.png)

### **ควบคุมการจางของการสะท้อน**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) และ [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) กำหนด **ตำแหน่ง** ที่การจางเริ่มและสิ้นสุด, เป็นเปอร์เซ็นต์ของระยะตามไล่ระดับ. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) และ [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) กำหนด **ความทึบ** ของการสะท้อนที่ตำแหน่งเหล่านั้น. ตัวอย่างเช่น, หากตำแหน่งเป็น 0% และ 50% และความทึบเป็น 80% และ 0%, การสะท้อนจะเริ่มที่ความทึบ 80% แล้วค่อยจางเต็มที่ 50% ของระยะไล่ระดับ

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) กำหนดมุมที่การสะท้อนออฟเซ็ตจากรูปร่าง. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) กำหนดมุมที่ความทึบเปลี่ยนแปลง. ตัวอย่างวางการสะท้อนทั้งห้าด้านล่างสี่เหลี่ยมและคงอัตราส่วน, ระยะและเบลอเท่าเดิม

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var settings = new (int StartPos, int EndPos, int StartOpacity, int EndOpacity, int FadeAngle)[]
{
    (0, 100, 80, 0, 90),
    (50, 100, 80, 0, 90),
    (0, 50, 80, 0, 90),
    (0, 100, 50, 25, 90),
    (0, 100, 80, 0, 0)
};

for (int i = 0; i < settings.Length; i++)
{
    var fade = settings[i];
    var x = 16 + 144 * i;
    
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
    shape.EffectFormat.EnableReflectionEffect();
    var reflection = shape.EffectFormat.ReflectionEffect;
    reflection.RectangleAlign = RectangleAlignment.Bottom;
    reflection.Direction = 90;
    reflection.Distance = 6;
    reflection.ScaleHorizontal = 100;
    reflection.ScaleVertical = -100;
    reflection.BlurRadius = 0;
    reflection.StartPosAlpha = fade.StartPos;
    reflection.EndPosAlpha = fade.EndPos;
    reflection.StartReflectionOpacity = fade.StartOpacity;
    reflection.EndReflectionOpacity = fade.EndOpacity;
    reflection.FadeDirection = fade.FadeAngle;
}

presentation.Save("reflection_fade.pptx", SaveFormat.Pptx);
```

![ห้าสี่เหลี่ยมที่มีป้ายกำกับในแถวเดียว. สี่การสะท้อนแรกจางลงด้านล่างและอันสุดท้ายจางไปทางขวา.](reflection_fade.png)

การอธิบายแสดงการตั้งค่าห้ารูปจากซ้ายไปขวา

- **Baseline.** ความทึบลดลงจาก 80% ไปเป็น 0% ตลอดความสูงของการสะท้อน
- **Later start.** ครึ่งบนคงความทึบ 80% การจางเริ่มที่กึ่งกลางด้านล่าง
- **Earlier end.** การสะท้อนถึง 0% ที่กึ่งกลางด้านล่าง ทำให้ครึ่งล่างโปร่งใส
- **Different opacities.** การจางครอบคลุมเต็มความสูง, เริ่มที่ความทึบ 50% จบที่ 25% ทำให้ขอบล่างยังมองเห็นได้
- **Horizontal fade.** เปรียบเทียบสี่เหลี่ยมสุดท้ายกับ Baseline ที่ซ้ายสุด. ทั้งสองการสะท้อนออฟเซ็ตลง 90°. การเปลี่ยนมุมจางจาก 90° เป็น 0° จะทำให้ไล่ระดับไปทางขวา

## **ใช้เอฟเฟ็กต์เรืองแสง**

เพื่อใช้เอฟเฟ็กต์เรืองแสงกับรูปร่างใน Aspose.Slides for .NET, คุณสามารถเพิ่มออร่าที่นุ่มนวลและเปล่งแสงรอบรูปร่าง, ปรับคุณสมบัติเช่น สีและขนาด. เอฟเฟ็กต์นี้ช่วยให้รูปร่างโดดเด่นและเพิ่มความสวยงามที่ดึงดูดสายตาให้กับงานนำเสนอของคุณ ใช้ง่ายด้วยโค้ดเพียงเล็กน้อย, ทำให้สไลด์ของคุณดูโดดเด่นขึ้น

โค้ด C# นี้แสดงวิธีใช้ [glow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) กับรูปร่าง:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![เอฟเฟ็กต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟ็กต์ขอบนุ่ม**

เพื่อใช้เอฟเฟ็กต์ขอบนุ่มใน Aspose.Slides for .NET, คุณสามารถสร้างการเปลี่ยนผ่านที่เรียบและเบลอรอบขอบของรูปร่าง เอฟเฟ็กต์นี้ให้รูปลักษณ์ที่ละเอียดอ่อนและประณีต เหมาะสำหรับการออกแบบที่ต้องการความอ่อนนุ่ม คุณสามารถปรับพารามิเตอร์เช่น รัศมี เพื่อให้ได้ผลลัพธ์ที่ต้องการบนรูปร่างต่าง ๆ ในงานนำเสนอของคุณ

โค้ด C# นี้แสดงวิธีใช้ [soft edges](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) กับรูปร่าง:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![เอฟเฟ็กต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟ็กต์เบลอ**

ใช้เบลอรูปร่างเพื่อทำให้สีเติมและเส้นขอบของรูปร่างนุ่มขึ้นขณะยังคงให้รูปทรงแก้ไขได้ เรียก [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) บนฟอร์แมตเอฟเฟ็กต์ของรูปร่าง รัศมีวัดเป็นจุด (1/72 นิ้ว): ใช้ค่าที่ไม่เป็นลบ, ค่ามากกว่าจะทำให้เบลอแรงขึ้น รัศมีศูนย์จะไม่เปลี่ยนรูปลักษณ์

การตั้งค่า [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) ควบคุมขอบมองเห็นของเอฟเฟ็กต์. ตั้งเป็น `false` จะทำให้เบลอถูกตัดให้เหลือในขอบที่วาดไว้รวมถึงเส้นขอบ. ตั้งเป็น `true` จะทำให้เบลอขยายออกนอกขอบเหล่านั้น ทั้งสองค่าจะไม่เปลี่ยนตำแหน่งหรือขนาดของรูปร่าง

การเปรียบเทียบด้านล่างใช้สีเติม, เส้นขอบและขนาดรูปร่างเดียวกันตลอด แถวบนใช้ `grow = false`; แถวล่างใช้ `grow = true`

![สี่เหลี่ยมผืนผ้าต้นฉบับเทียบกับรัศมีเบลอ 5 และ 15 จุด, พร้อม Grow ปิดและเปิด](shape_blur_comparison.png)

ตัวอย่าง C# นี้สร้างสี่เหลี่ยมสีส้มพร้อมเส้นขอบสีน้ำเงินเข้ม, ใช้เบลอ 5 จุด, แล้วอัปเดตเป็นเบลอ 15 จุดโดยเรียก [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) อีกครั้ง. บันทึกสถานะเบลอทั้งสอง, จากนั้นเรียก [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) และบันทึกรูปร่างที่ไม่มีเบลอ

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

เบลอรูปร่างกระทบทั้งสีเติมและเส้นขอบพร้อมกัน. เอฟเฟ็กต์ขอบนุ่มทำให้ขอบรูปร่างจาง, ในขณะที่เงาเบลอทำให้เพียงเงานั้นนุ่มขึ้น. เอฟเฟ็กต์การแปลงภาพทำงานกับเนื้อหาภาพ; ตัวอย่างนี้ทำเบลอโดยตรงบนฟอร์แมตเอฟเฟ็กต์ของรูปร่างโดยไม่แปลงรูปร่างเป็นภาพ

## **ใช้เอฟเฟ็กต์การซ้อนเติม**

[FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) ของรูปร่างกำหนดการเติมพื้นฐานของมัน. เรียก [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) เพื่อเพิ่มการเติมที่สอง. ใช้ [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) ของ [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) เพื่อกำหนดสีของการซ้อนทับ. คุณสมบัติ [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) รับค่า [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) ที่ควบคุมวิธีการผสมการเติมสองแบบ

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินดั้งเดิมไว้เพื่อเปรียบเทียบ. จากนั้นเพิ่มการซ้อนสีปะการังแบบทึบบนสำเนา, แล้วเปลี่ยนโหมดการผสมบนสำเนาถัดไป. ในสำเนาสุดท้าย, เรียก [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) เพื่อลบการซ้อนทับและเผยการเติมพื้นฐาน

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

ใน PowerPoint, `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินเข้มขึ้นและ `Screen` ทำให้สว่างขึ้น. หลังจากลบการซ้อนทับ, สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint, จากซ้ายไปขวา: สีฟ้าต้นฉบับ, สีเข้มด้วย Multiply, สีสว่างด้วย Screen, และสีฟ้าอีกครั้งหลังลบการซ้อนทับ](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟ็กต์บนรูปร่างเดียวกันได้หรือไม่?**

ได้, คุณสามารถรวมเอฟเฟ็กต์ต่าง ๆ เช่น เงา, การสะท้อนและเรืองแสงบนรูปร่างเดียวเพื่อสร้างลักษณะที่มีความไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟ็กต์กับรูปร่างประเภทใดได้บ้าง?**

คุณสามารถใช้เอฟเฟ็กต์กับรูปร่างหลายประเภท รวมถึงออโต้ชอบ, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟ็กต์กับกลุ่มรูปร่างได้หรือไม่?**

ได้, คุณสามารถใช้เอฟเฟ็กต์กับกลุ่มรูปร่างได้ เอฟเฟ็กต์จะถูกนำไปใช้กับกลุ่มทั้งหมดอย่างเดียวกัน