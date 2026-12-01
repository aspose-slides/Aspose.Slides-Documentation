---
title: ใช้เอฟเฟกต์รูปร่างในงานนำเสนอด้วย Java
linktitle: เอฟเฟกต์รูปร่าง
type: docs
weight: 30
url: /th/java/shape-effect/
keywords:
- เอฟเฟกต์รูปร่าง
- เอฟเฟกต์เงา
- เอฟเฟกต์การสะท้อน
- เอฟเฟกต์แสงเรือง
- เอฟเฟกต์ขอบนุ่ม
- รูปแบบเอฟเฟกต์
- PowerPoint
- งานนำเสนอ
- Java
- Aspose.Slides
description: "เปลี่ยนไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟกต์รูปร่างขั้นสูงโดยใช้ Aspose.Slides สำหรับ Java—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพภายในไม่กี่วินาที"
---
## **บทนำ**

แม้ว่าเอฟเฟกต์ใน PowerPoint สามารถใช้ทำให้รูปร่างโดดเด่นได้ แต่พวกมันจะแตกต่างจาก [การเติม](/slides/th/java/shape-formatting/#gradient-fill) หรือเส้นขอบ การใช้เอฟเฟกต์ของ PowerPoint คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปร่าง, แพร่กระจายแสงเรืองของรูปร่าง, ฯลฯ

![เอฟเฟกต์รูปร่าง](shape-effect.png)

PowerPoint มีเอฟเฟกต์ทั้งหมดหกแบบที่สามารถนำไปใช้กับรูปร่างได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟกต์กับรูปร่างหนึ่งได้

บางการผสมผสานของเอฟเฟกต์ดูดีมากกว่าการผสมอื่น ๆ ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset คือการผสมผสานของสองหรือมากกว่าหนึ่งเอฟเฟกต์ที่รู้ว่าดูดี ด้วยวิธีนี้โดยการเลือก Preset คุณจะไม่ต้องเสียเวลาในการทดสอบหรือผสมเอฟเฟกต์ต่าง ๆ เพื่อค้นหาการผสมที่ดี

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) ที่ทำให้คุณสามารถนำเอฟเฟกต์เดียวกันไปใช้กับรูปร่างในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟกต์เงา**

Aspose.Slides สำหรับ Java รองรับเงานอกและเงาภายในสำหรับรูปร่าง คุณสามารถปรับแต่งสี, ทิศทาง, ระยะทาง และรัศมีเบลอร์ให้สอดคล้องกับการออกแบบของงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด่นขึ้นจากพื้นหลังสไลด์ เงาจะขยายออกไปนอกขอบของรูปร่าง ทำให้ดูเหมือนรูปร่างลอยขึ้นเหนือสไลด์ ปรับสี, ทิศทาง, ระยะทาง และรัศมีเบลอร์ให้ตรงกับแสงและสไตล์ของเทมเพลตของคุณ

โค้ด Java นี้แสดงวิธีการใช้ [เอฟเฟกต์เงานอก](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) กับสี่เหลี่ยมผืนผ้า:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟกต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางเงาเมื่อรูปร่างหมุน**

โดยค่าเริ่มต้น เงานอกจะหมุนตามรูปร่าง เพื่อทำให้รูปร่างที่มีการหมุนต่างกันดูเหมือนได้รับแสงจากทิศเดียว ให้เรียก [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) ด้วยค่า `false` แล้วใช้ [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) เพื่อกำหนดทิศทางเดียวกันให้กับเงา

ตัวอย่างสร้างลูกศรสีน้ำเงินสองหัวพร้อมเงาสีเทาเลื่อนไปทางขวา 42 จุด (0°) จากนั้นทำซ้ำสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

บนสไลด์ที่สอง ลูกศรซ้ายทำเงาลงด้านล่าง ในขณะที่ลูกศรขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งค่าอยู่ที่ 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90° ทั้งสองเงาเริ่มที่ด้านขวา หลังการหมุนเงาย้ายไปด้านล่างของลูกศรซ้ายและคงอยู่ด้านขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อทำสำเนาการออกแบบของเทมเพลต ให้ใช้เงาภายในเพื่อให้การ์ดหรือแผงดูเหมือนถูกกดลงไปด้านใน เงานอกขยายออกนอกรูปร่างทำให้ดูเด่นขึ้น ขณะที่เงาภายในทำให้ขอบด้านในมืดลง

เรียก [เปิดใช้เอฟเฟกต์เงาภายใน](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) แล้วกำหนดค่าเงาที่ได้รับจาก [รับเอฟเฟกต์เงาภายใน](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) ค่ารัศมีเบลอร์ที่ใหญ่กว่าจะให้ขอบนุ่มขึ้น

โค้ด Java นี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาภายในสีเทาดำและบันทึกเป็นไฟล์ PPTX ทิศทางเงา 225 องศา ระยะทาง 7 จุด และรัศมีเบลอร์ 6 จุด:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![สี่เหลี่ยมสีฟ้าอ่อนพร้อมเงาภายใน](inner_shadow_effect.png)

เพื่อปิดใช้งานเงาภายใน ให้เรียก [ปิดใช้งานเอฟเฟกต์เงาภายใน](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) บนรูปแบบเอฟเฟกต์ของรูปร่าง

### **ใช้, เปลี่ยน, และลบเงา Preset**

เรียก [เปิดใช้เอฟเฟกต์เงา Preset](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) แล้วใช้ [ตั้งค่า Preset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) เพื่อสลับสไตล์ ให้เปลี่ยน Preset บนรูปร่างเดียวกันได้ การเรียก [ปิดใช้งานเอฟเฟ็กต์เงา Preset](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) จะลบเงาโดยคงการเติมและเส้นขอบไว้

ตัวอย่างนี้แสดงสี่ขั้นตอนเคียงกันบนสไลด์เดียว ทั้งสองเงาเลื่อนออก 10 จุด ทิศทาง 225° ทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม และ 45° ทำให้เงาที่สองอยู่ด้านล่างขวา

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| ดั้งเดิม | Preset แรก | Preset ที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาตกด้านบนซ้าย](preset_shadow_top_left.png) | ![เงาตกด้านล่างขวา](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟกต์การสะท้อน**

เพื่อใช้เอฟเฟกต์การสะท้อนใน Aspose.Slides สำหรับ Java คุณสามารถเพิ่มการสะท้อนแบบกระจกบนรูปร่างโดยปรับระยะทาง, ความโปร่งใส, และขนาด เอฟเฟกต์นี้ทำให้การนำเสนอของคุณดูมีความประณีตและเป็นมืออาชีพมากขึ้น ใช้งานง่ายด้วยโค้ดสั้น ๆ ทำให้สามารถนำไปใช้กับหลายองค์ประกอบได้อย่างรวดเร็วเพื่อให้การออกแบบสอดคล้องกัน

โค้ด Java นี้แสดงวิธีการใช้ [เอฟเฟกต์การสะท้อน](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) กับรูปร่าง:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟกต์การสะท้อน](reflection_effect.png)

### **ควบคุมการจางของการสะท้อน**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) และ [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) ระบุ **ตำแหน่ง** ที่การจางเริ่มและจบเป็นเปอร์เซ็นต์ของระยะตามการไล่สี [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) และ [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) ระบุ **ความทึบ** ของการสะท้อนที่ตำแหน่งเหล่านั้น ตัวอย่างเช่น ตั้งตำแหน่ง 0% และ 50% พร้อมความทึบ 80% และ 0% การสะท้อนจะเริ่มที่ความทึบ 80% แล้วค่อยจางจนโปร่งใสครึ่งหนึ่งของการไล่สี

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) กำหนดมุมที่การสะท้อนถูกเลื่อนออกจากรูปร่าง [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) กำหนดมุมที่ความทึบเปลี่ยน ตัวอย่างวางการสะท้อนทั้งห้าตำแหน่งด้านล่างสี่เหลี่ยมและคงสเกล, ระยะทาง, และเบลอร์เท่าเดิม

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // ตำแหน่งเริ่มต้น (%), ตำแหน่งสิ้นสุด (%), ความทึบเริ่มต้น (%), ความทึบสิ้นสุด (%), มุมจาง (องศา).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![ห้าสี่เหลี่ยมที่มีป้ายกำกับในแถวเดียว การสะท้อนแรกสี่อันจางลงด้านล่างและอันสุดท้ายจางไปทางขวา](reflection_fade.png)

ภาพแสดงการตั้งค่าห้ารูปจากซ้ายไปขวา

- **พื้นฐาน**. ความทึบลดจาก 80% ไป 0% ตลอดความสูงของการสะท้อน
- **เริ่มช้ากว่า**. ครึ่งบนคงที่ที่ความทึบ 80% การจางเริ่มที่กลางความสูง
- **จบเร็วกว่า**. การสะท้อนถึงความทึบ 0% ที่กลางความสูง ทำให้ครึ่งล่างโปร่งใส
- **ความทึบต่างกัน**. การจางครอบความสูงทั้งหมด เริ่มที่ความทึบ 50% แล้วจบที่ 25% ทำให้ขอบล่างยังมองเห็นได้
- **การจางแนวนอน**. เปรียบเทียบสี่เหลี่ยมสุดท้ายกับพื้นฐานที่ซ้ายสุด ทั้งสองการสะท้อนเลื่อนลงที่มุม 90° การเปลี่ยนมุมจางจาก 90° เป็น 0° ทำให้การไล่สีหันไปทางขวา

## **ใช้เอฟเฟกต์แสงเรืองรอบ**

เพื่อใช้เอฟเฟกต์แสงเรืองรอบบนรูปร่างใน Aspose.Slides สำหรับ Java คุณสามารถเพิ่มแสงเรืองรอบรูปร่างโดยปรับสีและขนาด เอฟเฟกต์นี้ช่วยให้รูปร่างเด่นชัดและเพิ่มความสวยงามให้กับงานนำเสนอ ใช้งานง่ายด้วยโค้ดสั้น ๆ ทำให้สไลด์ทั้งหมดดูสว่างและน่าสนใจยิ่งขึ้น

โค้ด Java นี้แสดงวิธีการใช้ [เอฟเฟกต์แสงเรือง](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) กับรูปร่าง:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟกต์แสงเรือง](glow_effect.png)

## **ใช้เอฟเฟกต์ขอบนุ่ม**

เพื่อใช้เอฟเฟกต์ขอบนุ่มใน Aspose.Slides สำหรับ Java คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลอร์รอบขอบของรูปร่าง เอฟเฟกต์นี้ให้ลุคที่ละเอียดอ่อนและมีระดับ เหมาะสำหรับการออกแบบที่ต้องการรูปลักษณ์นุ่มนวล คุณสามารถปรับค่ารัศมีได้ตามต้องการเพื่อให้ได้ผลลัพธ์ที่ต้องการบนหลายรูปแบบในงานนำเสนอ

โค้ด Java นี้แสดงวิธีการใช้ [เอฟเฟกต์ขอบนุ่ม](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) กับรูปร่าง:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟกต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟกต์เบลอร์**

ใช้เบลอร์บนรูปร่างเพื่อทำให้สีเติมและเส้นขอบนุ่มขึ้นโดยยังคงให้รูปร่างแก้ไขได้ เรียก [ตั้งค่าเอฟเฟกต์เบลอร์](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) บนรูปแบบเอฟเฟกต์ของรูปร่าง รัศมีวัดเป็นจุด (1/72 นิ้ว): ใช้ค่าไม่เป็นลบ ค่ายิ่งใหญ่ก็ทำให้เบลอร์ยิ่งแรง รัศมีศูนย์จะไม่เปลี่ยนลุคใด ๆ

การตั้งค่า [รับการขยาย](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) ควบคุมขอบที่มองเห็นของเอฟเฟกต์ หากเป็น `false` เบลอร์จะถูกตัดให้พอดีกับขอบที่วาดเดิมรวมถึงเส้นขอบ หากเป็น `true` เบลอร์จะขยายออกนอกขอบนั้น ทั้งสองค่าจะไม่เปลี่ยนตำแหน่งหรือขนาดของรูปร่าง

การเปรียบเทียบด้านล่างใช้สีเติม, เส้นขอบ, และขนาดรูปร่างเดียวกันทั้งหมด แถวบนใช้ `grow = false` แถวล่างใช้ `grow = true`

![สี่เหลี่ยมต้นฉบับเปรียบเทียบกับรัศมีเบลอร์ 5 และ 15 จุด พร้อมการขยายปิดและเปิด](shape_blur_comparison.png)

ตัวอย่าง Java นี้สร้างสี่เหลี่ยมสีส้มพร้อมเส้นขอบสีน้ำเงินเข้ม ใช้เบลอร์ 5 จุด แล้วอัปเดตเป็น 15 จุดโดยเรียก [ตั้งค่าเอฟเฟกต์เบลอร์](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) อีกครั้ง บันทึกสถานะเบลอร์ทั้งสอง แล้วเรียก [ปิดใช้งานเอฟเฟกต์เบลอร์](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) และบันทึกรูปร่างโดยไม่มีเบลอร์

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

เบลอร์บนรูปร่างกระทบทั้งสีเติมและเส้นขอบ ในขณะที่เอฟเฟกต์ขอบนุ่มทำให้ขอบของรูปร่างจางเบลอร์บนเงาจำกัดเฉพาะเงา การเปลี่ยนแปลงภาพทำงานบนเนื้อหาภาพ; ตัวอย่างนี้ใช้เบลอร์โดยตรงบนรูปแบบเอฟเฟกต์ของรูปร่างโดยไม่ต้องแปลงรูปร่างเป็นภาพ

## **ใช้เอฟเฟกต์การทับสี**

เมธอด [รับรูปแบบการเติม](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) ของรูปร่างจะคืนค่าการตั้งค่าการเติมพื้นฐาน เรียก [เปิดใช้เอฟเฟกต์การทับสี](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) เพื่อเพิ่มการเติมที่สอง ใช้ [รับรูปแบบการเติม](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) บนการทับสีที่ได้จาก [รับเอฟเฟกต์การทับสี](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) เพื่อตั้งค่าสีทับ สีของมันใช้เมธอด [ตั้งค่า Blend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) ที่รับค่า [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) เพื่อกำหนดวิธีการผสานการเติมสองชั้น

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินดั้งเดิมไว้เพื่อเปรียบเทียบ ใช้การทับสีคอรัลแบบทึบบนสำเนา แล้วเปลี่ยนโหมดการผสานบนสำเนาถัดไป ในสำเนาสุดท้ายเรียก [ปิดใช้เอฟเฟกต์การทับสี](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) เพื่อลบการทับสีและเผยการเติมพื้นฐาน

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

ใน PowerPoint, `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินดูมืดลงและ `Screen` ทำให้สีอุ่นขึ้น หลังจากลบการทับสี สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: ดั้งเดิมสีฟ้า, มืดโดย Multiply, สว่างโดย Screen, และสีฟ้าหลังลบการทับสี](fill_overlay_comparison.png)

## **FAQ**

**ฉันสามารถใช้หลายเอฟเฟกต์กับรูปร่างเดียวกันได้หรือไม่?**

ได้ คุณสามารถผสมเอฟเฟกต์ต่าง ๆ เช่น เงา, การสะท้อน, และแสงเรืองรอบบนรูปร่างหนึ่งเพื่อสร้างลุคที่ไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างใดได้บ้าง?**

คุณสามารถใช้เอฟเฟกต์กับรูปร่างหลายประเภท รวมถึงอัตสไปรต์, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างที่รวมเป็นกลุ่มได้หรือไม่?**

ได้ คุณสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดเป็นกลุ่มได้ เอฟเฟกต์จะถูกนำไปใช้กับกลุ่มทั้งหมดโดยรวม