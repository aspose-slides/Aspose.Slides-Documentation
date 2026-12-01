---
title: "ใช้เอฟเฟกต์รูปร่างในงานนำเสนอบน Android"
linktitle: "เอฟเฟกต์รูปร่าง"
type: docs
weight: 30
url: /th/androidjava/shape-effect/
keywords:
- "เอฟเฟกต์รูปร่าง"
- "เอฟเฟกต์เงา"
- "เอฟเฟกต์การสะท้อน"
- "เอฟเฟกต์เรืองแสง"
- "เอฟเฟกต์ขอบนุ่ม"
- "รูปแบบเอฟเฟกต์"
- "PowerPoint"
- "การนำเสนอ"
- "Android"
- "Java"
- "Aspose.Slides"
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟกต์รูปร่างขั้นสูงโดยใช้ Aspose.Slides สำหรับ Android ผ่าน Java—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในเวลาไม่กี่วินาที."
---
## **บทนำ**

ในขณะที่เอฟเฟกต์ใน PowerPoint สามารถใช้ทำให้รูปร่างโดดเด่นได้ แต่พวกมันจะแตกต่างจาก [การเติม](/slides/th/androidjava/shape-formatting/#gradient-fill) หรือเส้นขอบ การใช้เอฟเฟกต์ใน PowerPoint คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปร่าง ทำให้รูปร่างมีแสงส่องเท่าไหร่ เป็นต้น

![เอฟเฟกต์รูปร่าง](shape-effect.png)

PowerPoint มีเอฟเฟกต์ทั้งหมดหกแบบที่สามารถนำไปใช้กับรูปร่างได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟกต์กับรูปร่างหนึ่งได้

บางการรวมกันของเอฟเฟกต์ดูดีกว่าการรวมอื่นๆ ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกในส่วน **ค่าตั้งล่วงหน้า** ตัวเลือกค่าตั้งล่วงหน้าคือการรวมกันของสองหรือมากกว่าเอฟเฟกต์ที่รู้ว่าดูดี วิธีนี้โดยการเลือกค่าตั้งล่วงหน้า คุณจะไม่ต้องเสียเวลาในการทดสอบหรือรวมเอฟเฟกต์ต่างๆ เพื่อหาการรวมที่ดี

Aspose.Slides มีคุณสมบัติและเมธอดภายในคลาส [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) ที่ช่วยให้คุณสามารถนำเอฟเฟกต์เดียวกันไปใช้กับรูปร่างในงานนำเสนอ PowerPoint ได้

## **ใช้เอฟเฟกต์เงา**

Aspose.Slides สำหรับ Android ผ่าน Java รองรับเงานอกและเงาภายในสำหรับรูปร่าง คุณสามารถปรับแต่งสี, ทิศทาง, ระยะห่าง และรัศมีเบลอร์ให้ตรงกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด้งเด่นออกจากพื้นหลังสไลด์ เงาจะขยายออกเหนือขอบของรูปร่าง สร้างความรู้สึกว่ารูปร่างถูกยกขึ้นเหนือสไลด์ ปรับสี, ทิศทาง, ระยะห่างและรัศมีเบลอร์ให้ตรงกับแสงและสไตล์ของเทมเพลตของคุณ

This Java code shows how to apply the [เอฟเฟกต์เงานอก](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) to a rectangle:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟกต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางเงาขณะรูปร่างหมุน**

โดยค่าเริ่มต้น เงานอกจะหมุนตามรูปร่าง เพื่อทำให้รูปร่างที่มีการหมุนต่างกันดูเหมือนถูกส่องจากทิศเดียวกัน ให้เรียก [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) ด้วยค่า `false` แล้วใช้ [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) เพื่อกำหนดทิศทางเงาให้เหมือนกัน

ตัวอย่างสร้างลูกศรสีน้ำเงินสองลูกพร้อมเงาสีเทาที่ย้าย 42 จุดไปทางขวา (0°) จากนั้นคัดลอกสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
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

บนสไลด์ที่สอง ลูกศรซ้ายสร้างเงาลงด้านล่าง ขณะที่ลูกศรขวายังคงสร้างเงาไปทางขวา ทิศทางที่ตั้งค่าไว้ยังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90° ทั้งสองเงาเริ่มจากด้านขวา หลังการหมุนเงาจะย้ายไปด้านล่างของลูกศรซ้ายและค้างอยู่ทางขวามือของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อทำสำเนาการออกแบบของเทมเพลต ให้ใช้เงาภายในเพื่อทำให้การ์ดหรือแผงดูเหมือนฝังลงในพื้นผิว เงานอกจะขยายออกนอกรูปร่างทำให้ดูยกขึ้น ในขณะที่เงาภายในจะทำให้ขอบภายในมืดลง

เรียก [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--) แล้วกำหนดค่าเงาที่คืนค่าจาก [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--) ค่ารัศมีเบลอร์ที่ใหญ่ขึ้นจะทำให้ขอบเงานุ่มขึ้น

ตัวอย่าง Java นี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาภายในสีเทาดำและบันทึกเป็นไฟล์ PPTX ทิศทางเงา 225° ระยะห่าง 7 จุด และรัศมีเบลอร์ 6 จุด:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![สี่เหลี่ยมสีน้ำเงินอ่อนพร้อมเงาภายใน](inner_shadow_effect.png)

เพื่อเอาเงาภายในออก ให้เรียก [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) บนฟอร์แมตเอฟเฟกต์ของรูปร่าง

### **ใช้, เปลี่ยนและลบเงาค่าตั้งล่วงหน้า**

เรียก [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) แล้วใช้ [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/) หากต้องการสลับสไตล์ ให้เปลี่ยนค่าตั้งล่วงหน้าในรูปร่างเดียวกัน เรียก [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) เพื่อลบเงาโดยคงการเติมและเส้นขอบไว้

ตัวอย่างแสดงสี่ขั้นตอนเคียงกันบนสไลด์เดียว ทั้งสองเงาย้าย 10 จุด ทิศทาง 225° ทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม และ 45° ทำให้เงาที่สองอยู่ด้านล่างขวา

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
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

| ต้นฉบับ | ค่าตั้งล่วงหน้าแรก | ค่าตั้งล่วงหน้าที่สอง | หลังลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาตกบนซ้าย](preset_shadow_top_left.png) | ![เงาตกล่างขวา](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟกต์การสะท้อน**

เพื่อใช้เอฟเฟกต์การสะท้อนใน Aspose.Slides สำหรับ Android ผ่าน Java คุณสามารถเพิ่มการสะท้อนคล้ายกระจกให้กับรูปร่างโดยปรับพารามิเตอร์เช่น ระยะ, ความโปร่งแสงและขนาด เอฟเฟกต์นี้ช่วยให้การนำเสนอของคุณดูสวยงามและเป็นมืออาชีพ รองรับการใช้งานง่ายด้วยโค้ดสั้นๆ ทำให้สามารถประยุกต์ใช้กับหลายองค์ประกอบได้อย่างรวดเร็วเพื่อดีไซน์สม่ำเสมอ

This Java code shows how to apply the [เอฟเฟกต์การสะท้อน](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) to a shape:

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

[setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-) และ [setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-) กำหนด **ตำแหน่ง** ที่การจางเริ่มและสิ้นสุดเป็นเปอร์เซ็นต์ของระยะตามกราเดียนต์ [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) และ [setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) กำหนด **ความทึบ** ของการสะท้อนที่ตำแหน่งเหล่านั้น ตัวอย่างเช่น ที่ตำแหน่ง 0% และ 50% กับความทึบ 80% และ 0% การสะท้อนจะเริ่มที่ความทึบ 80% แล้วจางจนเป็นโปร่งแสงเต็มที่ที่กึ่งกลางกราเดียนต์

[setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-) กำหนดมุมที่การสะท้อนจะย้ายออกจากรูปร่าง [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-) กำหนดมุมตามที่ความทึบเปลี่ยน ตัวอย่างวางการสะท้อนทั้งห้าตำแหน่งใต้สี่เหลี่ยมของตนและให้สเกล, ระยะ, และเบลอร์เท่าเดิม

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // ตำแหน่งเริ่มต้น (%), ตำแหน่งสิ้นสุด (%), ความทึบเริ่มต้น (%), ความทึบสิ้นสุด (%), มุมการจาง (องศา).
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

![ห้าแถบสี่เหลี่ยมที่มีป้ายกำกับในแถวเดียว การสะท้อนสี่แรกจางลงด้านล่างและการสะท้อนสุดท้ายจางไปด้านขวา](reflection_fade.png)

ภาพแสดงห้าการตั้งค่าจากซ้ายไปขวา

- **พื้นฐาน** – ความทึบลดจาก 80% ไป 0% ตลอดความสูงของการสะท้อน  
- **เริ่มช้ากว่า** – ครึ่งบนคงที่ที่ความทึบ 80% การจางเริ่มที่กึ่งกลาง  
- **จบเร็วกว่า** – การสะท้อนถึงความทึบ 0% กึ่งกลาง ทำให้ครึ่งล่างโปร่งใส  
- **ความทึบต่างกัน** – การจางครอบคลุมเต็มความสูง เริ่มที่ความทึบ 50% และจบที่ 25% ทำให้ขอบล่างยังมองเห็นได้  
- **การจางแบบแนวนอน** – เปรียบเทียบสี่เหลี่ยมสุดท้ายกับพื้นฐานที่ซ้ายสุด ทั้งสองการสะท้อนย้ายลงที่ 90° การเปลี่ยนอองศาจางจาก 90° ไปเป็น 0° จะทำให้กราเดียนต์หันไปทางขวา

## **ใช้เอฟเฟกต์เรืองแสง**

เพื่อใช้เอฟเฟกต์เรืองแสงบนรูปร่างใน Aspose.Slides สำหรับ Android ผ่าน Java คุณสามารถเพิ่มออร่าระยะอ่อนไหวรอบรูปร่างโดยปรับคุณสมบัติเช่น สีและขนาด เอฟเฟกต์นี้ช่วยให้รูปร่างโดดเด่นและเพิ่มความสวยงามให้กับการนำเสนอของคุณ ใช้งานง่ายด้วยโค้ดสั้น ๆ ที่ช่วยยกระดับลุคของสไลด์ทั้งหมด

This Java code shows how to apply the [เอฟเฟ็กต์เรืองแสง](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) to a shape:

```java
import com.aspose.slides.*;
import android.graphics.Color;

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

![เอฟเฟ็กต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟกต์ขอบนุ่ม**

เพื่อใช้เอฟเฟกต์ขอบนุ่มใน Aspose.Slides สำหรับ Android ผ่าน Java คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลอร์รอบขอบของรูปร่าง เอฟเฟกต์นี้เพิ่มลุคที่ละเอียดอ่อนและเรียบหรู เหมาะกับการออกแบบที่ต้องการความอ่อนโยน คุณสามารถปรับพารามิเตอร์เช่น รัศมีเพื่อให้ได้ผลลัพธ์ที่ต้องการบนรูปทรงต่าง ๆ ในการนำเสนอของคุณ

This Java code shows how to apply the [เอฟเฟกต์ขอบนุ่ม](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) to a shape:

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

## **ใช้เอฟเฟกต์เบลอ**

ใช้การเบลอรูปร่างเพื่อทำให้การเติมและเส้นขอบของรูปร่างดูนุ่มขึ้นโดยยังคงให้รูปร่างสามารถแก้ไขได้ เรียก [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) บนฟอร์แมตเอฟเฟกต์ของรูปร่าง รัศมีวัดเป็นจุด (1/72 นิ้ว) ใช้ค่าที่ไม่ลบ ค่าที่มากกว่าจะทำให้เบลอแรงขึ้น รัศมีศูนย์จะไม่เปลี่ยนลุค

การตั้งค่า [getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) ควบคุมขอบมองเห็นของเอฟเฟกต์ หากตั้งเป็น `false` เบลอจะถูกตัดตามขอบที่วาดเดิมรวมทั้งเส้นขอบ หากตั้งเป็น `true` เบลอสามารถขยายออกได้นอกขอบเหล่านั้น ทั้งสองค่าไม่เปลี่ยนตำแหน่งหรือขนาดของรูปร่าง

การเปรียบเทียบด้านล่างใช้การเติม, เส้นขอบ, และขนาดรูปร่างเดียวกัน ตรงบนใช้ `grow = false` ตรงล่างใช้ `grow = true`

![สี่เหลี่ยมต้นฉบับเปรียบเทียบกับรัศมีเบลอ 5 และ 15 จุด โดยที่การขยายถูกปิดและเปิด](shape_blur_comparison.png)

ตัวอย่าง Java นี้สร้างสี่เหลี่ยมส้มพร้อมเส้นขอบสีฟ้าเข้ม ใช้เบลอ 5 จุด แล้วอัปเดตเป็นเบลอ 15 จุดโดยเรียก [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) อีกครั้ง บันทึกสถานะที่เบลอทั้งสอง แล้วเรียก [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) เพื่อบันทึกรูปร่างโดยไม่มีเบลอ

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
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

การเบลอรูปร่างจะส่งผลต่อการเติมและเส้นขอบพร้อมกัน เอฟเฟกต์ขอบนุ่มจะทำให้ขอบรูปร่างจางลง ส่วนเบลอเงาจะทำให้เงาเท่านั้นอ่อนลง เอฟเฟกต์การแปลงรูปภาพทำงานกับเนื้อหารูปภาพ ตัวอย่างนี้จึงใช้เบลอโดยตรงบนฟอร์แมตเอฟเฟกต์ของรูปร่างโดยไม่ต้องแปลงรูปร่างเป็นรูปภาพ

## **ใช้เอฟเฟกต์การซ้อนเติม**

เมธอด [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) ของรูปร่างคืนค่าการตั้งค่าการเติมพื้นฐาน เรียก [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) เพื่อเพิ่มการเติมชั้นที่สอง ใช้ [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) บนการซ้อนเติมที่คืนค่าจาก [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) เพื่อกำหนดสีของการซ้อนเติม วิธี [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) รับค่า [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) ที่ควบคุมการผสานระหว่างการเติมสองชั้น

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ ใส่การซ้อนเติมสีปะการังแบบทึบลงบนสำเนาหนึ่ง แล้วเปลี่ยนโหมดการผสานบนสำเนาถัดไป ส่วนสำเนาสุดท้ายเรียก [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) เพื่อลบการซ้อนเติมให้เห็นการเติมพื้นฐาน

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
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

ใน PowerPoint `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินมืดลงและ `Screen` ทำให้สว่างขึ้น หลังจากลบการซ้อนเติม สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีน้ำเงินต้นฉบับ, มืดลงด้วย Multiply, สว่างขึ้นด้วย Screen, และสีน้ำเงินอีกครั้งหลังลบการซ้อนเติม](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟกต์กับรูปร่างเดียวกันได้หรือไม่?**

ได้ คุณสามารถรวมเอฟเฟกต์ต่าง ๆ เช่น เงา, การสะท้อน, และเรืองแสง บนรูปร่างเดียวเพื่อสร้างลุคที่ไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างใดได้บ้าง?**

คุณสามารถใช้เอฟเฟกต์กับรูปร่างหลากหลายรวมถึงรูปร่างอัตโนมัติ, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดกลุ่มได้หรือไม่?**

ได้ คุณสามารถใช้เอฟเฟกต์กับรูปร่างที่จัดกลุ่มได้ ซึ่งเอฟเฟกต์จะนำไปใช้กับกลุ่มทั้งหมดอย่างเดียวกัน