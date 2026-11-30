---
title: ใช้เอฟเฟ็กต์รูปทรงในงานนำเสนอด้วย PHP
linktitle: เอฟเฟ็กต์รูปทรง
type: docs
weight: 30
url: /th/php-java/shape-effect/
keywords:
- เอฟเฟ็กต์รูปทรง
- เอฟเฟ็กต์เงา
- เอฟเฟ็กต์การสะท้อน
- เอฟเฟ็กต์เรืองแสง
- เอฟเฟ็กต์ขอบนุ่ม
- รูปแบบเอฟเฟ็กต์
- PowerPoint
- การนำเสนอ
- PHP
- Aspose.Slides
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟ็กต์รูปทรงขั้นสูงด้วย Aspose.Slides สำหรับ PHP via Java—สร้างสไลด์ที่ดูโดดเด่นและเป็นมืออาชีพในเวลาไม่กี่วินาที."
---
## **บทนำ**

ในขณะที่เอฟเฟ็กต์ใน PowerPoint สามารถใช้เพื่อทำให้รูปทรงเด่นขึ้นได้ แต่พวกมันแตกต่างจาก [การเติม](/slides/th/php-java/shape-formatting/#gradient-fill) หรือโครงร่าง การใช้เอฟเฟ็กต์ของ PowerPoint คุณสามารถสร้างการสะท้อนที่น่าเชื่อถือบนรูปทรง กระจายแสงเรืองของรูปทรง ฯลฯ

![เอฟเฟ็กต์รูปทรง](shape-effect.png)

PowerPoint มีเอฟเฟ็กต์ทั้งหมดหกแบบที่สามารถใช้กับรูปทรงได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟ็กต์กับรูปทรงหนึ่งรูปได้

การผสมผสานบางอย่างของเอฟเฟ็กต์ดูดีขึ้นกว่าที่อื่น ด้วยเหตุนี้ PowerPoint จึงมีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset คือการผสมผสานของสองหรือมากกว่าเอฟเฟ็กต์ที่ทราบว่าดูดี ด้วยวิธีนี้ การเลือก Preset จะทำให้คุณไม่ต้องเสียเวลาทดสอบหรือผสมผสานเอฟเฟ็กต์ต่าง ๆ เพื่อค้นหาการผสมที่เหมาะสม

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) ที่อนุญาตให้คุณใช้เอฟเฟ็กต์เดียวกันกับรูปทรงในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟ็กต์เงา**

Aspose.Slides สำหรับ PHP via Java รองรับเงานอกและเงาภายในสำหรับรูปทรง คุณสามารถปรับแต่งสี ทิศทาง ระยะทาง และรัศมีเบลอร์ให้ตรงกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือแผงเด่นขึ้นจากพื้นหลังของสไลด์ เงาจะขยายออกนอกขอบของรูปทรง ทำให้ดูเหมือนรูปทรงยกขึ้นเหนือสไลด์ ปรับสี ทิศทาง ระยะทาง และรัศมีเบลอร์ให้ตรงกับแสงและสไตล์ของเทมเพลตของคุณ

This PHP code shows how to apply the [เอฟเฟ็กต์เงานอก](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) to a rectangle:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableOuterShadowEffect();
    $shadowColor = new Java("java.awt.Color", 169, 169, 169);
    $shape->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor($shadowColor);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDistance(10);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDirection(45);

    $presentation->save("shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![เอฟเฟ็กต์เงา](shadow_effect.png)

#### **ควบคุมทิศทางเงาขณะรูปทรงหมุน**

โดยค่าเริ่มต้น เงานอกจะหมุนตามรูปทรง เพื่อทำให้รูปทรงที่มีการหมุนต่างกันดูเหมือนได้รับแสงจากทิศทางเดียวกัน ให้เรียก [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) ด้วยค่า `false` และใช้ [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) เพื่อกำหนดทิศทางเงาให้เหมือนกัน

ตัวอย่างสร้างลูกศรสีน้ำเงินสองลูกที่มีเงาสีเทาเลื่อน 42 พอยต์ไปทางขวา (0°) จากนั้นทำสำเนาสไลด์และหมุนลูกศรทั้งสอง 90° ตามเข็มนาฬิกา

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $before = $presentation->getSlides()->get_Item(0);
    
    $left = $before->getShapes()->addAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
    $left->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $left->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $left->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $left->getEffectFormat()->enableOuterShadowEffect();
    $shadow = $left->getEffectFormat()->getOuterShadowEffect();
    $shadow->getShadowColor()->setColor(java("java.awt.Color")->GRAY);
    $shadow->setDirection(0);
    $shadow->setDistance(42);
    $shadow->setBlurRadius(0);
    $shadow->setRotateShadowWithShape(true);

    $right = $before->getShapes()->addClone($left);
    $right->setX(395);
    $right->getEffectFormat()->getOuterShadowEffect()->setRotateShadowWithShape(false);

    $after = $presentation->getSlides()->addClone($before);
    foreach ($after->getShapes()->toArray() as $arrow) {
        $arrow->setRotation(90);
    }

    $presentation->save("arrow_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

บนสไลด์ที่สอง ลูกศรด้านซ้ายทำเงาตกลงด้านล่าง ส่วนลูกศรด้านขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งค่ายังคงเป็น 0° สำหรับเงาทั้งสอง

![การเรนเดอร์ PowerPoint ก่อนและหลังการหมุน 90° เงาทั้งสองเริ่มอยู่ทางขวา หลังจากการหมุน เงาย้ายไปด้านล่างของลูกศรซ้ายและคงอยู่ทางขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อต้องทำซ้ำสไตล์ภาพของเทมเพลต ใช้เงาภายในเพื่อให้การ์ดหรือแผงดูมีลักษณะกดลงเข้าไป เงานอกขยายออกนอกรูปทรงทำให้ดูยกขึ้น ในขณะที่เงาภายในทำให้ด้านในของขอบมีการเงา

เรียก [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect), จากนั้นกำหนดค่าการเงาที่คืนโดย [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect). ค่ารัศมีเบลอร์ที่ใหญ่กว่าจะทำให้ขอบนุ่มขึ้น

ตัวอย่าง PHP นี้สร้างการ์ดสีฟ้าอ่อนที่มีเงาภายในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX ทิศทางของเงาอยู่ที่ 225 องศา ระยะห่าง 7 พอยต์ และรัศมีเบลอร์ 6 พอยต์:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 200, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 173, 216, 230);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $shape->getEffectFormat()->enableInnerShadowEffect();
    $shadow = $shape->getEffectFormat()->getInnerShadowEffect();
    $shadowColor = new Java("java.awt.Color", 105, 105, 105);
    $shadow->getShadowColor()->setColor($shadowColor);
    $shadow->setDirection(225);
    $shadow->setDistance(7);
    $shadow->setBlurRadius(6);

    $presentation->save("inner_shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![สี่เหลี่ยมสีฟ้าอ่อนพร้อมเงาภายใน](inner_shadow_effect.png)

เพื่อลบเงาภายใน ให้เรียก [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) บนฟอร์แมตเอฟเฟ็กต์ของรูปทรง

#### **ใช้ เปลี่ยน และลบเงา Preset**

เรียก [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) เพื่อเปิดใช้งานเงา Preset ใช้ [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) หรือสลับเป็นสไตล์อื่นบนรูปทรงเดียวกัน เรียก [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) เพื่อลบเงาโดยยังคงการเติมและโครงร่างไว้

ตัวอย่าง PHP นี้ทำสำเนาสี่เหลี่ยมหลังจากแต่ละขั้นตอนสามขั้นแรกเพื่อให้คุณเปรียบเทียบสี่ขั้นตอนทั้งหมดข้างกันบนสไลด์เดียว เงาทั้งสองเลื่อน 10 พอยต์ ทิศทาง 225° ทำให้เงาแรกอยู่ด้านบนและด้านซ้ายของสี่เหลี่ยม ส่วน 45° ทำให้เงาที่สองอยู่ด้านล่างและด้านขวา

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\PresetShadowType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(800, 120, SlideSizeScaleType::DoNotScale);
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $shape = $shapes->addAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $lineFill = $shape->getLineFormat()->getFillFormat();
    $lineFill->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $lineFill->getSolidFillColor()->setColor($lineColor);
    $shape->getTextFrame()->setText("No shadow");
    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
    $paragraph->getParagraphFormat()->getDefaultPortionFormat()->setFontHeight(14);
    $shapes->addClone($shape);

    $shape->setX(215);
    $effects = $shape->getEffectFormat();
    $effects->enablePresetShadowEffect();
    $shadow = $effects->getPresetShadowEffect();
    $shadow->setPreset(PresetShadowType::TopLeftDropShadow);
    $shadow->setDistance(10);
    $shadow->setDirection(225);
    $shape->getTextFrame()->setText("TopLeftDropShadow");
    $shapes->addClone($shape);

    $shape->setX(415);
    $shadow->setPreset(PresetShadowType::BottomRightDropShadow);
    $shadow->setDirection(45);
    $shape->getTextFrame()->setText("BottomRightDropShadow");
    $shapes->addClone($shape);

    $shape->setX(615);
    $effects->disablePresetShadowEffect();
    $shape->getTextFrame()->setText("No shadow");

    $presentation->save("preset_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| ต้นฉบับ | Preset แรก | Preset ที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาตกบนซ้าย](preset_shadow_top_left.png) | ![เงาตกล่างขวา](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟ็กต์การสะท้อน**

เพื่อใช้เอฟเฟ็กต์การสะท้อนใน Aspose.Slides สำหรับ PHP via Java คุณสามารถเพิ่มการสะท้อนคล้ายกระจกให้กับรูปทรงโดยปรับพารามิเตอร์เช่น ระยะ, ความโปร่งแสง, และขนาด เอฟเฟ็กต์นี้ช่วยเพิ่มความสวยงามของงานนำเสนอโดยทำให้รูปทรงดูขัดเกลาและซับซ้อนยิ่งขึ้น ใช้ง่ายด้วยโค้ดง่าย ๆ ทำให้สามารถนำไปใช้กับหลายองค์ประกอบอย่างรวดเร็วเพื่อให้การออกแบบสม่ำเสมอ

This PHP code shows how to apply the [เอฟเฟ็กต์การสะท้อน](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) to a shape:

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableReflectionEffect();
    $shape->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::Bottom);
    $shape->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $shape->getEffectFormat()->getReflectionEffect()->setDistance(40);
    $shape->getEffectFormat()->getReflectionEffect()->setBlurRadius(2);

    $presentation->save("reflection_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![เอฟเฟ็กต์การสะท้อน](reflection_effect.png)

## **ใช้เอฟเฟ็กต์เรืองแสง**

เพื่อใช้เอฟเฟ็กต์เรืองแสงกับรูปทรงใน Aspose.Slides สำหรับ PHP via Java คุณสามารถเพิ่มออร่าอ่อน ๆ ที่เปล่งแสงรอบรูปทรงโดยปรับคุณสมบัติเช่น สีและขนาด เอฟเฟ็กต์นี้ช่วยให้รูปทรงโดดเด่นและเพิ่มองค์ประกอบที่น่าดึงดูดต่อสายตาในงานนำเสนอของคุณ ใช้ง่ายด้วยโค้ดขั้นต่ำ ช่วยเพิ่มรูปลักษณ์โดยรวมของสไลด์

This PHP code shows how to apply the [เอฟเฟ็กต์เรืองแสง](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) to a shape:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableGlowEffect();
    $shape->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->MAGENTA);
    $shape->getEffectFormat()->getGlowEffect()->setRadius(15);

    $presentation->save("glow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![เอฟเฟ็กต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟ็กต์ขอบนุ่ม**

เพื่อใช้เอฟเฟ็กต์ขอบนุ่มใน Aspose.Slides สำหรับ PHP via Java คุณสามารถสร้างการเปลี่ยนแปลงราบรื่นและพร่าไล่รอบขอบของรูปทรง เอฟเฟ็กต์นี้เพิ่มรูปลักษณ์ที่ละเอียดอ่อนและปราณีต เหมาะสำหรับการออกแบบที่ต้องการลุคอ่อนโยนและนุ่มนวล คุณสามารถปรับพารามิเตอร์เช่น รัศมีเพื่อให้ได้เอฟเฟ็กต์ที่ต้องการบนรูปทรงต่าง ๆ ในงานนำเสนอของคุณ

This PHP code shows how to apply the [เอฟเฟ็กต์ขอบนุ่ม](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) to a shape:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 150);
    $shape->getEffectFormat()->enableSoftEdgeEffect();
    $shape->getEffectFormat()->getSoftEdgeEffect()->setRadius(8);

    $presentation->save("soft_edges_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![เอฟเฟ็กต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟ็กต์เบลอร์**

ใช้เบลอร์รูปทรงเพื่อทำให้การเติมและโครงร่างของรูปทรงนุ่มขึ้นขณะยังคงให้รูปทรงแก้ไขได้ เรียก [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) บนฟอร์แมตเอฟเฟ็กต์ของรูปทรง รัศมีวัดเป็นพอยต์ (1/72 นิ้ว): ใช้ค่าที่ไม่ติดลบ โดยค่าที่ใหญ่กว่าจะทำให้เบลอร์แรงขึ้น รัศมีศูนย์จะไม่มีการเปลี่ยนแปลงลักษณะเดิม

[getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) ควบคุมขอบเขตที่มองเห็นของเอฟเฟ็กต์ เมื่อเป็น `false` เบลอร์จะถูกตัดตามขอบเดิมของการวาดรวมถึงโครงร่าง เมื่อเป็น `true` เบลอร์สามารถขยายเกินขอบเหล่านั้นได้ ทั้งสองค่าไม่ทำให้ตำแหน่งหรือขนาดของรูปทรงเปลี่ยนแปลง

การเปรียบเทียบด้านล่างใช้การเติม โครงร่าง และขนาดรูปทรงเหมือนกันทั้งสองแถว แถวบนใช้ `grow = false`; แถวล่างใช้ `grow = true`.

![สี่เหลี่ยมต้นฉบับเปรียบเทียบกับรัศมีเบลอร์ 5 และ 15 พอยต์ พร้อมการปิดและเปิดการขยาย](shape_blur_comparison.png)

ตัวอย่าง PHP นี้สร้างสี่เหลี่ยมส้มที่มีโครงร่างสีน้ำเงินเข้ม ใช้เบลอร์ 5 พอยต์ และจากนั้นอัปเดตเป็นเบลอร์ 15 พอยต์โดยเรียก [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) อีกครั้ง บันทึกสภาวะเบลอร์ทั้งสอง แล้วเรียก [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) และบันทึกรูปทรงโดยไม่มีเบลอร์

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 80, 160, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 255, 165, 0);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $shape->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor($lineColor);
    $shape->getLineFormat()->setWidth(8);

    $shape->getEffectFormat()->setBlurEffect(5, false);
    $presentation->save("shape_blur_5.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->setBlurEffect(15, true);
    $presentation->save("shape_blur_15.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->disableBlurEffect();
    $presentation->save("shape_blur_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

เบลอร์รูปทรงส่งผลต่อการเติมและโครงร่างพร้อมกัน เอฟเฟ็กต์ขอบนุ่มทำให้ขอบรูปทรงจางลง ในขณะที่เบลอร์เงานุ่มเฉพาะเงาเท่านั้น เอฟเฟ็กต์การแปลงภาพทำงานกับเนื้อหาของภาพ; ตัวอย่างนี้ใช้เบลอร์โดยตรงกับฟอร์แมตเอฟเฟ็กต์ของรูปทรงโดยไม่แปลงรูปทรงเป็นภาพ

## **ใช้การวางซ้อนการเติม**

เมธอด [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) ของรูปทรงคืนค่าการตั้งค่าการเติมพื้นฐาน เรียก [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) เพื่อเพิ่มการเติมที่สอง ใช้ [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) บนการวางซ้อนที่คืนโดย [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) เพื่อกำหนดสีของการวางซ้อน วิธี [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) รับค่าของ [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) ที่ควบคุมวิธีการผสานการเติมทั้งสอง

ตัวอย่างนี้เก็บสี่เหลี่ยมสีน้ำเงินต้นฉบับไว้เพื่อเปรียบเทียบ ใส่การวางซ้อนโค랄ทึบบนสำเนา แล้วเปลี่ยนโหมดผสานบนสำเนาถัดไปเท่านั้น ในสำเนาสุดท้าย [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) จะลบการวางซ้อนเพื่อเปิดเผยการเติมพื้นฐาน

```php
use aspose\slides\FillBlendMode;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $original = $shapes->addAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
    $original->getFillFormat()->setFillType(FillType::Solid);
    $original->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 80, 140, 200));
    $original->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $multiply = $shapes->addClone($original);
    $multiply->setX(170);
    $multiply->getEffectFormat()->enableFillOverlayEffect();
    $overlay = $multiply->getEffectFormat()->getFillOverlayEffect();
    $overlay->getFillFormat()->setFillType(FillType::Solid);
    $overlay->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 200, 100, 80));
    $overlay->setBlend(FillBlendMode::Multiply);

    $screen = $shapes->addClone($multiply);
    $screen->setX(330);
    $screen->getEffectFormat()->getFillOverlayEffect()->setBlend(FillBlendMode::Screen);

    $removed = $shapes->addClone($multiply);
    $removed->setX(490);
    $removed->getEffectFormat()->disableFillOverlayEffect();

    $presentation->save("fill_overlay.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

ใน PowerPoint, `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินมืดลงและ `Screen` ทำให้สว่างขึ้น หลังจากลบการวางซ้อน สี่เหลี่ยมสุดท้ายจะตรงกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีฟ้าเดิม, มืดลงด้วย Multiply, สว่างขึ้นด้วย Screen, และสีฟ้ากลับมาอีกครั้งหลังลบการวางซ้อน](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟ็กต์กับรูปทรงเดียวกันได้หรือไม่?**

ได้, คุณสามารถผสมผสานเอฟเฟ็กต์ต่าง ๆ เช่น เงา, การสะท้อน, และการเรืองแสง บนรูปทรงเดียวเพื่อสร้างลักษณะที่ไดนามิกมากขึ้น.

**ฉันสามารถใช้เอฟเฟ็กต์กับรูปทรงประเภทใดได้บ้าง?**

คุณสามารถใช้เอฟเฟ็กต์กับรูปทรงต่าง ๆ รวมถึง autoshapes, แผนภูมิ, ตาราง, รูปภาพ, วัตถุ SmartArt, วัตถุ OLE และอื่น ๆ.

**ฉันสามารถใช้เอฟเฟ็กต์กับกลุ่มรูปทรงได้หรือไม่?**

ได้, คุณสามารถใช้เอฟเฟ็กต์กับกลุ่มรูปทรงได้ เอฟเฟ็กต์จะถูกนำไปใช้กับกลุ่มทั้งหมด.