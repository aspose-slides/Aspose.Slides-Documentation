---
title: ใช้เอฟเฟ็กต์รูปทรงในงานนำเสนอด้วย JavaScript
linktitle: เอฟเฟ็กต์รูปทรง
type: docs
weight: 30
url: /th/nodejs-java/shape-effect/
keywords:
- เอฟเฟ็กต์รูปทรง
- เอฟเฟ็กต์เงา
- เอฟเฟ็กต์การสะท้อน
- เอฟเฟ็กต์เรืองแสง
- เอฟเฟ็กต์ขอบนุ่ม
- รูปแบบเอฟเฟ็กต์
- PowerPoint
- งานนำเสนอ
- Node.js
- JavaScript
- Aspose.Slides
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟ็กต์รูปทรงขั้นสูงโดยใช้ JavaScript และ Aspose.Slides สำหรับ Node.js—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในไม่กี่วินาที."
---
## **บทนำ**

แม้เอฟเฟกต์ใน PowerPoint จะสามารถใช้ทำให้รูปร่างเด่นขึ้นได้ แต่เอฟเฟกต์ต่างจาก [สีเติม](/slides/th/nodejs-java/shape-formatting/#gradient-fill) หรือเส้นขอบ การใช้เอฟเฟกต์ของ PowerPoint คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปร่าง กระจายแสงเรืองของรูปร่าง ฯลฯ

![เอฟเฟ็กต์รูปทรง](shape-effect.png)

PowerPoint มีเอฟเฟ็กต์ทั้งหมดหกประเภทที่สามารถนำไปใช้กับรูปร่างได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟ็กต์กับรูปร่างหนึ่งรูปได้

บางการผสมผสานของเอฟเฟ็กต์ดูดีขึ้นกว่าการผสมผสานอื่นๆ ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset คือการผสมผสานของเอฟเฟ็กต์สองอย่างหรือมากกว่าที่รู้ว่าดูดี วิธีนี้เมื่อเลือก Preset คุณจะไม่ต้องเสียเวลาทดสอบหรือผสมผสานเอฟเฟ็กต์ต่างๆ เพื่อหาการผสมที่เหมาะสม

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/) ให้คุณสามารถใช้เอฟเฟ็กต์เดียวกันกับรูปร่างในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟ็กต์เงา**

Aspose.Slides for Node.js via Java รองรับเงานอกและเงาภายในสำหรับรูปร่าง คุณสามารถปรับสี, ทิศทาง, ระยะห่าง และรัศมีเบลื่อตามการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด่นขึ้นจากพื้นหลังของสไลด์ เงาจะขยายออกนอกขอบของรูปร่าง ทำให้ดูเหมือนรูปร่างลอยขึ้นเหนือสไลด์ ปรับสี, ทิศทาง, ระยะห่าง และรัศมีเบลื่อตามแสงและสไตล์ของเทมเพลตของคุณ

โค้ด JavaScript นี้แสดงวิธีการใช้ [เอฟเฟ็กต์เงานอก](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getOuterShadowEffect) กับสี่เหลี่ยม:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 169, 169, 169);
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(color);
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟ็กต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางเงาเมื่อรูปร่างหมุน**

โดยค่าเริ่มต้น เงานอกจะหมุนตามรูปร่าง เพื่ทำให้รูปร่างที่มีการหมุนต่างกันดูเหมือนรับแสงจากทิศทางเดียวกัน ให้เรียก [setRotateShadowWithShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setRotateShadowWithShape) ด้วยค่า `false` และใช้ [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setDirection) เพื่อกำหนดทิศทางของเงาให้เท่าเดิม

ตัวอย่างสร้างลูกศรสีน้ำเงินสองลูกที่มีเงาสีเทาเลื่อน 42 จุดไปทางขวา (0°) จากนั้นทำสำเนาสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const before = presentation.getSlides().get_Item(0);
    
    const left = before.getShapes().addAutoShape(aspose.slides.ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    left.getFillFormat().getSolidFillColor().setColor(fillColor);
    left.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    left.getEffectFormat().enableOuterShadowEffect();
    const shadow = left.getEffectFormat().getOuterShadowEffect();
    const shadowColor = java.getStaticFieldValue("java.awt.Color", "GRAY");
    shadow.getShadowColor().setColor(shadowColor);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    const right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    const after = presentation.getSlides().addClone(before);
    const arrows = after.getShapes();
    for (let i = 0; i < arrows.size(); i++) {
        arrows.get_Item(i).setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

บนสไลด์ที่สอง ลูกศรซ้ายทำเงาตกลงด้านล่าง ในขณะที่ลูกศรขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งค่ายังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ของ PowerPoint ก่อนและหลังการหมุน 90° เงาทั้งสองเริ่มจากด้านขวา หลังการหมุน เงาจะย้ายไปด้านล่างของลูกศรซ้ายและคงอยู่ทางขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อต้องทำสำเนาการออกแบบภาพของเทมเพลต ใช้เงาภายในเพื่อให้การ์ดหรือแผงดูเหมือนถูกฝังลงไป เงานอกขยายออกนอกรูปร่างทำให้ดูยกขึ้น ในขณะที่เงาภายในทำให้ขอบภายในมืดลง

เรียก [enableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableInnerShadowEffect) จากนั้นกำหนดค่าเงาที่คืนมาจาก [getInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getInnerShadowEffect) ค่ารัศมีเบลื่อที่ใหญ่กว่าจะทำให้ขอบนุ่มขึ้น

ตัวอย่าง JavaScript นี้สร้างการ์ดสีน้ำเงินอ่อนที่มีเงาภายในสีเทาดำและบันทึกเป็นไฟล์ PPTX ทิศทางเงาเป็น 225 องศา ระยะห่าง 7 จุด และรัศมีเบลือ 6 จุด:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 173, 216, 230);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    shape.getEffectFormat().enableInnerShadowEffect();
    const shadow = shape.getEffectFormat().getInnerShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 105, 105, 105);
    shadow.getShadowColor().setColor(color);
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![สี่เหลี่ยมสีฟ้าอ่อนพร้อมเงาภายใน](inner_shadow_effect.png)

เพื่อเอาเงาภายในออก ให้เรียก [disableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableInnerShadowEffect) บน EffectFormat ของรูปร่าง

### **ใช้, เปลี่ยนและลบเงา Preset**

เรียก [enablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enablePresetShadowEffect) และใช้ [setPreset](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadow/#setPreset) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadowtype/) หากต้องการสลับสไตล์ ให้เปลี่ยน Preset บนรูปร่างเดียวกัน เรียก [disablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disablePresetShadowEffect) เพื่อลบเงาโดยคงการเติมสีและเส้นขอบ

ตัวอย่างนี้แสดงสี่ขั้นตอนเคียงข้างกันบนสไลด์เดียว เงาทั้งสองเลื่อน 10 จุด ทิศทาง 225° ทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม และ 45° ทำให้เงาที่สองอยู่ด้านล่างขวา

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, aspose.slides.SlideSizeScaleType.DoNotScale);
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const shape = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    const shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(aspose.slides.PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(aspose.slides.PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| ดั้งเดิม | Preset แรก | Preset ที่สอง | หลังลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาตกบนซ้าย](preset_shadow_top_left.png) | ![เงาตกล่างขวา](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังการลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟ็กต์การสะท้อน**

เพื่อใช้เอฟเฟ็กต์การสะท้อนใน Aspose.Slides for Node.js via Java คุณสามารถเพิ่มการสะท้อนแบบกระจกให้กับรูปร่างโดยปรับพารามิเตอร์เช่น ระยะ, ความโปร่งแสง, และขนาด เอฟเฟ็กต์นี้ช่วยยกระดับความสวยงามของงานนำเสนอโดยทำให้รูปร่างดูเรียบหรูและเป็นมืออาชีพ ง่ายต่อการทำด้วยโค้ดง่ายๆ ทำให้สามารถนำไปใช้กับหลายองค์ประกอบได้อย่างรวดเร็วเพื่อให้การออกแบบสอดคล้องกัน

โค้ด JavaScript นี้แสดงวิธีการใช้ [เอฟเฟ็กต์การสะท้อน](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getReflectionEffect) กับรูปร่าง:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟ็กต์การสะท้อน](reflection_effect.png)

## **ใช้เอฟเฟ็กต์เรืองแสง**

เพื่อใช้เอฟเฟ็กต์เรืองแสงกับรูปร่างใน Aspose.Slides for Node.js via Java คุณสามารถเพิ่มออร่าอ่อนๆ ส่องแสงไปรอบรูปร่างโดยปรับคุณสมบัติเช่น สีและขนาด เอฟเฟ็กต์นี้ช่วยให้รูปร่างเด่นขึ้นและเพิ่มองค์ประกอบที่น่าดึงดูดต่อสายตาให้กับการนำเสนอของคุณ ง่ายต่อการใช้งานด้วยโค้ดขั้นต่ำ ทำให้รูปลักษณ์โดยรวมของสไลด์ดีขึ้น

โค้ด JavaScript นี้แสดงวิธีการใช้ [เอฟเฟ็กต์เรืองแสง](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getGlowEffect) กับรูปร่าง:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    const color = java.getStaticFieldValue("java.awt.Color", "MAGENTA");
    shape.getEffectFormat().getGlowEffect().getColor().setColor(color);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟ็กต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟ็กต์ขอบนุ่ม**

เพื่อใช้เอฟเฟ็กต์ขอบนุ่มใน Aspose.Slides for Node.js via Java คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลอรอบขอบของรูปร่าง เอฟเฟ็กต์นี้ให้ลุคที่ละเอียดอ่อนและเรียบหรู เหมาะสำหรับการออกแบบที่ต้องการลุคอ่อนโยนและนุ่มนวล คุณสามารถปรับพารามิเตอร์เช่น รัศมีเพื่อให้ได้เอฟเฟ็กต์ที่ต้องการในรูปร่างต่างๆ ของงานนำเสนอ

โค้ด JavaScript นี้แสดงวิธีการใช้ [เอฟเฟ็กต์ขอบนุ่ม](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getSoftEdgeEffect) กับรูปร่าง:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![เอฟเฟ็กต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟ็กต์เบลอ**

ใช้การเบลอของรูปทรงเพื่อทำให้สีเติมและเส้นขอบของรูปร่างนุ่มลงโดยยังคงให้แก้ไขรูปทรงได้ เรียก [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) บน EffectFormat ของรูปร่าง รัศมีวัดเป็นจุด (1/72 นิ้ว): ใช้ค่าที่ไม่เป็นลบ ค่าใหญ่จะทำให้เบลอแรงขึ้น รัศมีศูนย์จะไม่เปลี่ยนรูปลักษณ์

การตั้งค่า [getGrow](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blur/#getGrow) ควบคุมขอบเขตที่มองเห็นของเอฟเฟ็กต์ เมื่อใช้ `false` การเบลอจะถูกคลิปไว้ที่ขอบเขตที่วาดเดิมรวมถึงเส้นขอบ เมื่อใช้ `true` การเบลอสามารถขยายออกนอกขอบเขตนั้นได้ การตั้งค่าใดๆ ไม่ทำให้ตำแหน่งหรือขนาดของรูปร่างเปลี่ยนแปลง

การเปรียบเทียบด้านล่างใช้สีเติม, เส้นขอบ, และมิติของรูปร่างเดียวกันตลอด แถวบนใช้ `grow = false`; แถวล่างใช้ `grow = true`.

![สี่เหลี่ยมดั้งเดิมเปรียบเทียบกับรัศมีเบลอ 5 และ 15 จุด ระหว่างการปิดและเปิดการ grow](shape_blur_comparison.png)

ตัวอย่าง JavaScript นี้สร้างสี่เหลี่ยมส้มที่มีเส้นขอบสีน้ำเงินเข้ม ใช้เบลอ 5 จุด แล้วอัปเดตเป็นเบลอ 15 จุดโดยเรียก [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) อีกครั้ง บันทึกสถานะเบลอทั้งสอง แล้วเรียก [disableBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableBlurEffect) และบันทึกรูปร่างโดยไม่มีเบลอ

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 255, 165, 0);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

การเบลอของรูปทรงจะกระทบต่อสีเติมและเส้นขอบพร้อมกัน เอฟเฟ็กต์ขอบนุ่มจะทำให้ขอบของรูปร่างจางลง ส่วนการเบลอของเงาจะทำให้เงานุ่มขึ้นเท่านั้น เอฟเฟ็กต์การแปลงรูปภาพทำงานบนเนื้อหาภาพ; ตัวอย่างนี้ใช้เบลอโดยตรงบน EffectFormat ของรูปร่างโดยไม่ต้องแปลงรูปร่างเป็นภาพ

## **ใช้การทับสีเติม**

เมธอด [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getFillFormat) ของรูปร่างจะคืนค่าการตั้งค่าสีเติมพื้นฐาน เรียก [enableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableFillOverlayEffect) เพื่อเพิ่มสีเติมที่สอง ใช้ [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#getFillFormat) บน overlay ที่คืนมาจาก [getFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getFillOverlayEffect) เพื่อตั้งค่าสี overlay วิธี [setBlend](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#setBlend) รับค่า [FillBlendMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillblendmode/) ที่กำหนดวิธีการผสานสีเติมสองสี

ตัวอย่างนี้เก็บสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ ใช้ overlay สีปะการังทึบบนสำเนาอันหนึ่ง แล้วเปลี่ยนโหมด blend บนสำเนาถัดไปเท่านั้น ในสำเนาสุดท้าย เรียก [disableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableFillOverlayEffect) เพื่อลบ overlay เปิดเผยสีเติมพื้นฐาน

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const original = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const baseColor = java.newInstanceSync("java.awt.Color", 80, 140, 200);
    original.getFillFormat().getSolidFillColor().setColor(baseColor);
    original.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    const multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    const overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const overlayColor = java.newInstanceSync("java.awt.Color", 200, 100, 80);
    overlay.getFillFormat().getSolidFillColor().setColor(overlayColor);
    overlay.setBlend(aspose.slides.FillBlendMode.Multiply);

    const screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(aspose.slides.FillBlendMode.Screen);

    const removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

ใน PowerPoint, `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินมืดลงและ `Screen` ทำให้สว่างขึ้น หลังลบ overlay สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีน้ำเงินต้นฉบับ, มืดลงด้วย Multiply, สว่างขึ้นด้วย Screen, และสีน้ำเงินอีกครั้งหลังลบ overlay](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟ็กต์กับรูปร่างเดียวกันได้หรือไม่?**

ใช่, คุณสามารถรวมเอฟเฟ็กต์ต่างๆ เช่น เงา, การสะท้อนและเรืองแสง บนรูปร่างเดียวกันเพื่อให้ดูมีพลวัตมากขึ้น

**รูปร่างใดบ้างที่ฉันสามารถใช้เอฟเฟ็กต์ได้?**

คุณสามารถใช้เอฟเฟ็กต์กับรูปร่างหลากหลาย รวมถึงออโตช์เปิล, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่นๆ

**ฉันสามารถใช้เอฟเฟ็กต์กับรูปร่างที่จัดกลุ่มได้หรือไม่?**

ใช่, คุณสามารถใช้เอฟเฟ็กต์กับรูปร่างที่จัดกลุ่มได้ เอฟเฟ็กต์จะถูกนำไปใช้กับกลุ่มทั้งหมด