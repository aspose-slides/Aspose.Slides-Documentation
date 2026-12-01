---
title: ใช้เอฟเฟกต์รูปทรงในงานนำเสนอด้วย PHP
linktitle: เอฟเฟกต์รูปทรง
type: docs
weight: 30
url: /th/php-java/shape-effect/
keywords:
- เอฟเฟกต์รูปทรง
- เอฟเฟกต์เงา
- เอฟเฟกต์การสะท้อน
- เอฟเฟกต์เรืองแสง
- เอฟเฟกต์ขอบนุ่ม
- รูปแบบเอฟเฟกต์
- PowerPoint
- งานนำเสนอ
- PHP
- Aspose.Slides
description: "แปลงไฟล์ PPT และ PPTX ของคุณด้วยเอฟเฟกต์รูปทรงขั้นสูงโดยใช้ Aspose.Slides สำหรับ PHP via Java—สร้างสไลด์ที่โดดเด่นและเป็นมืออาชีพในไม่กี่วินาที."
---
## **บทนำ**

ในขณะที่เอฟเฟกต์ใน PowerPoint สามารถใช้ทำให้รูปทรงเด่นขึ้นได้ แต่ก็แตกต่างจาก [การเติม](/slides/th/php-java/shape-formatting/#gradient-fill) หรือเส้นขอบ การใช้เอฟเฟกต์ของ PowerPoint คุณสามารถสร้างการสะท้อนที่ชัดเจนบนรูปทรง กระจายแสงเรืองแสงของรูปทรง ฯลฯ

![เอฟเฟกต์รูปทรง](shape-effect.png)

PowerPoint มีเอฟเฟกต์ทั้งหมดหกแบบที่สามารถนำไปใช้กับรูปทรงได้ คุณสามารถใช้หนึ่งหรือหลายเอฟเฟกต์กับรูปทรงได้

บางการผสมผสานของเอฟเฟกต์ดูดีกว่าการผสมอื่น ๆ ด้วยเหตุนี้ PowerPoint มีตัวเลือกภายใต้ **Preset** ตัวเลือก Preset คือการผสมผสานของสองหรือมากกว่าหนึ่งเอฟเฟกต์ที่รู้ว่าดูดี วิธีนี้เมื่อเลือก Preset คุณจะไม่ต้องเสียเวลาทดสอบหรือผสมเอฟเฟกต์ต่าง ๆ เพื่อหาการผสมที่สวยงาม

Aspose.Slides มีคุณสมบัติและเมธอดภายใต้คลาส [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) ที่ช่วยให้คุณสามารถใช้เอฟเฟกต์เดียวกันกับรูปทรงในงานนำเสนอ PowerPoint

## **ใช้เอฟเฟกต์เงา**

Aspose.Slides for PHP via Java รองรับเงานอกและเงาภายในสำหรับรูปทรง คุณสามารถปรับสี ทิศทาง ระยะทาง และรัศมีเบลอร์ให้ตรงกับการออกแบบงานนำเสนอของคุณ

### **ใช้เงานอก**

ใช้เงานอกเพื่อทำให้การ์ดหรือพาเนลโดดเด่นกว่าพื้นหลังสไลด์ เงานอกจะขยายออกไกลกว่าขอบของรูปทรง ทำให้ดูเหมือนรูปทรงลอยอยู่เหนือสไลด์ ปรับสี ทิศทาง ระยะทาง และรัศมีเบลอร์ให้สอดคล้องกับแสงและสไตล์ของแม่แบบของคุณ

โค้ด PHP นี้แสดงวิธีการใช้ [outer shadow effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) กับสี่เหลี่ยมผืนผ้า:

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

#### **ควบคุมทิศทางเงาเมื่อรูปร่างหมุน**

โดยค่าเริ่มต้นเงานอกจะหมุนตามรูปทรง เพื่อให้รูปทรงที่มีการหมุนต่างกันดูเหมือนได้รับแสงจากทิศทางเดียวกัน ให้เรียกใช้ [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) ด้วยค่า `false` แล้วใช้ [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) เพื่อกำหนดทิศทางเงาให้เหมือนกัน

ตัวอย่างสร้างลูกศรสีฟ้าสองลูกพร้อมเงาสีเทาที่เลื่อนไปด้านขวา 42 จุด (0°) จากนั้นคัดลอกสไลด์และหมุนลูกศรทั้งสอง 90° ไปทางทวนเข็มนาฬิกา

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

บนสไลด์ที่สอง ลูกศรซ้ายทำเงาลงด้านล่าง ส่วนลูกศรขวายังคงทำเงาไปทางขวา ทิศทางที่ตั้งไว้ยังคงเป็น 0° สำหรับเงาทั้งสอง

![การแสดงผล PowerPoint ก่อนและหลังการหมุน 90° เงาทั้งสองเริ่มจากด้านขวา หลังการหมุน เงาจะย้ายไปอยู่ด้านล่างของลูกศรซ้ายและค้างไว้ด้านขวาของลูกศรขวา](arrow-shadow-rotation.png)

### **ใช้เงาภายใน**

เมื่อนำรูปแบบการออกแบบจากเทมเพลตมาใช้ ให้ใช้เงาภายในเพื่อให้การ์ดหรือพาเนลดูมีลักษณะฝังลงไป ภายในเงาจะทำให้ขอบด้านในมืดลง ในขณะที่เงานอกจะทำให้รูปทรงดูยกขึ้น

เรียกใช้ [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect) แล้วกำหนดค่าเงาที่ได้จาก [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect) รัศมีเบลอร์ที่ใหญ่กว่าจะทำให้ขอบนุ่มขึ้น

โค้ด PHP นี้สร้างการ์ดสีฟ้าอ่อนพร้อมเงาภายในสีเทาเข้มและบันทึกเป็นไฟล์ PPTX เงามีทิศทาง 225° ระยะทาง 7 จุด รัศมีเบลอร์ 6 จุด:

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

หากต้องการลบเงาภายใน ให้เรียกใช้ [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) บนฟอร์แมตเอฟเฟกต์ของรูปทรง

### **ใช้ เปลี่ยน และลบเงาแบบตั้งล่วงหน้า**

เรียกใช้ [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) เพื่อเปิดใช้งานเงาแบบตั้งล่วงหน้า ใช้ [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) เพื่อเลือก [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) หรือสลับเป็นสไตล์อื่นบนรูปทรงเดียวกัน เรียกใช้ [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) เพื่อลบเงาโดยยังคงรักษาการเติมและเส้นขอบไว้

โค้ด PHP นี้ทำการคัดลอกสี่เหลี่ยมหลังแต่ละขั้นตอนแรกสามขั้นตอนเพื่อให้คุณสามารถเปรียบเทียบทั้งสี่ขั้นตอนเคียงข้างกันบนสไลด์เดียว เงาทั้งสองเลื่อนไป 10 จุด ทิศทาง 225° จะทำให้เงาแรกอยู่ด้านบนซ้ายของสี่เหลี่ยม และ 45° จะทำให้เงาที่สองอยู่ด้านล่างขวา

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

| ดั้งเดิม | Preset แรก | Preset ที่สอง | หลังการลบ |
| :---: | :---: | :---: | :---: |
| ![ไม่มีเงา](preset_shadow_original.png) | ![เงาดรอปซ้ายบน](preset_shadow_top_left.png) | ![เงาดรอปขวาล่าง](preset_shadow_bottom_right.png) | ![ไม่มีเงาหลังลบ](preset_shadow_removed.png) |

## **ใช้เอฟเฟกต์การสะท้อน**

เพื่อใช้เอฟเฟกต์การสะท้อนใน Aspose.Slides for PHP via Java คุณสามารถเพิ่มการสะท้อนเหมือนกระจกให้กับรูปทรงโดยปรับพารามิเตอร์เช่น ระยะทาง ความโปร่งแสง และขนาด เอฟเฟกต์นี้ช่วยเพิ่มความสวยงามให้กับงานนำเสนอของคุณด้วยลุคที่ดูเป็นมืออาชีพและหรูหรา ติดตั้งง่ายด้วยโค้ดไม่ซับซ้อน ทำให้คุณสามารถนำไปใช้กับหลายองค์ประกอบได้อย่างรวดเร็วเพื่อความสม่ำเสมอของการออกแบบ

โค้ด PHP นี้แสดงวิธีการใช้ [reflection effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) กับรูปทรง:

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

![เอฟเฟกต์การสะท้อน](reflection_effect.png)

#### **ควบคุมการจางของการสะท้อน**

[setStartPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartPosAlpha) และ [setEndPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndPosAlpha) กำหนด **ตำแหน่ง** ที่การจางเริ่มและจบเป็นเปอร์เซ็นต์ของระยะทางตามกราเดียนท์ [setStartReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartReflectionOpacity) และ [setEndReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndReflectionOpacity) กำหนด **ความทึบ** ของการสะท้อนที่ตำแหน่งเหล่านั้น ตัวอย่างเช่น หากตำแหน่งเป็น 0% และ 50% พร้อมความทึบ 80% และ 0% การสะท้อนจะเริ่มที่ความทึบ 80% แล้วค่อยจางจนเต็มที่ที่กึ่งกลางของกราเดียนท์

[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setDirection) กำหนดมุมที่การสะท้อนเลื่อนออกจากรูปทรง [setFadeDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setFadeDirection) กำหนดมุมที่ความทึบเปลี่ยนแปลง ตัวอย่างวางการสะท้อนทั้งห้าตรงใต้สี่เหลี่ยมและคงสเกล ระยะทาง และเบลอร์เท่าเดิม

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(720, 200, SlideSizeScaleType::DoNotScale);
    $slide = $presentation->getSlides()->get_Item(0);

    // ตำแหน่งเริ่ม (%) , ตำแหน่งสุด (%) , ความทึบเริ่ม (%) , ความทึบสุด (%) , มุมการจาง (องศา).
    $settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    foreach ($settings as $i => $fade) {
        $x = 16 + 144 * $i;

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 48, 112, 62);
        $shape->getEffectFormat()->enableReflectionEffect();
        $reflection = $shape->getEffectFormat()->getReflectionEffect();
        $reflection->setRectangleAlign(RectangleAlignment::Bottom);
        $reflection->setDirection(90);
        $reflection->setDistance(6);
        $reflection->setScaleHorizontal(100);
        $reflection->setScaleVertical(-100);
        $reflection->setBlurRadius(0);
        $reflection->setStartPosAlpha($fade[0]);
        $reflection->setEndPosAlpha($fade[1]);
        $reflection->setStartReflectionOpacity($fade[2]);
        $reflection->setEndReflectionOpacity($fade[3]);
        $reflection->setFadeDirection($fade[4]);
    }

    $presentation->save("reflection_fade.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![ห้าสี่เหลี่ยมที่มีป้ายกำกับในแถวเดียว แรกสี่การสะท้อนจางลงด้านล่างและอันสุดท้ายจางไปทางขวา](reflection_fade.png)

การอธิบายแสดงการตั้งค่าห้าแบบจากซ้ายไปขวา

- **เส้นฐาน** ความทึบลดจาก 80% ไป 0% ตลอดความสูงของการสะท้อน
- **เริ่มช้ากว่า** ครึ่งบนคงที่ที่ 80% ความทึบ การจางเริ่มที่กึ่งกลางลงมา
- **จบเร็วกว่า** การสะท้อนถึง 0% ความทึบที่กึ่งกลางลงมา ทำให้ครึ่งล่างโปร่งใส
- **ความทึบต่างกัน** การจางครอบเต็มความสูง เริ่มที่ 50% ความทึบและจบที่ 25% ทำให้ขอบล่างยังมองเห็นได้
- **การจางแนวนอน** เปรียบเทียบสี่เหลี่ยมสุดท้ายกับเส้นฐานทางซ้ายสุด ทั้งสองการสะท้อนเลื่อนลงที่ 90° การเปลี่ยนอัตราการจางจาก 90° เป็น 0° จะทำให้กราเดียนท์หันไปทางขวา

## **ใช้เอฟเฟกต์เรืองแสง**

เพื่อใช้เอฟเฟกต์เรืองแสงกับรูปทรงใน Aspose.Slides for PHP via Java คุณสามารถเพิ่มออเร่่ะลูมิ่งอ่อน ๆ รอบรูปทรงโดยปรับคุณสมบัติเช่น สีและขนาด เอฟเฟกต์นี้ช่วยให้รูปทรงโดดเด่นและเพิ่มองค์ประกอบที่ดึงดูดสายตาให้กับงานนำเสนอของคุณ ทำได้ง่ายด้วยโค้ดสั้น ๆ ช่วยยกระดับความสวยงามของสไลด์ทั้งหมด

โค้ด PHP นี้แสดงวิธีการใช้ [glow effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) กับรูปทรง:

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

![เอฟเฟกต์เรืองแสง](glow_effect.png)

## **ใช้เอฟเฟกต์ขอบนุ่ม**

เพื่อใช้เอฟเฟกต์ขอบนุ่มใน Aspose.Slides for PHP via Java คุณสามารถสร้างการเปลี่ยนแปลงที่เรียบและเบลอร์รอบขอบของรูปทรง เอฟเฟกต์นี้เพิ่มลุคที่ละเอียดอ่อนและสุภาพ เหมาะกับการออกแบบที่ต้องการความอ่อนโยน คุณสามารถปรับพารามิเตอร์เช่น รัศมี เพื่อให้ได้ผลลัพธ์ที่ต้องการในรูปทรงต่าง ๆ ของงานนำเสนอ

โค้ด PHP นี้แสดงวิธีการใช้ [soft edges effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) กับรูปทรง:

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

![เอฟเฟกต์ขอบนุ่ม](soft_edges_effect.png)

## **ใช้เอฟเฟกต์เบลอ**

ใช้เบลอรูปทรงเพื่อทำให้สีเติมและเส้นขอบของรูปทรงนุ่มขึ้นโดยยังคงให้รูปทรงแก้ไขได้ เรียกใช้ [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) บนฟอร์แมตเอฟเฟกต์ของรูปทรง รัศมีวัดเป็นจุด (1/72 นิ้ว) ให้ใช้ค่าไม่เป็นลบ โดยค่าที่ใหญ่กว่าจะทำให้เบลอแรงขึ้น รัศมีศูนย์จะไม่เปลี่ยนรูปลักษณ์

การตั้งค่า [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) ควบคุมขอบมองเห็นของเอฟเฟกต์ เมื่อเป็น `false` เบลอจะถูกตัดให้อยู่ภายในขอบที่วาดเดิมรวมถึงเส้นขอบ เมื่อเป็น `true` เบลอสามารถขยายออกนอกขอบเหล่านั้นได้ การตั้งค่าใด ๆ จะไม่เปลี่ยนตำแหน่งหรือขนาดของรูปทรง

การเปรียบเทียบด้านล่างใช้สีเติม เส้นขอบ และขนาดรูปทรงเดียวกันทั้งหมด แถวบนใช้ `grow = false` แถวล่างใช้ `grow = true`

![สี่เหลี่ยมเดิมเทียบกับรัศมีเบลอ 5 และ 15 จุด พร้อม grow ปิดและเปิดใช้งาน](shape_blur_comparison.png)

โค้ด PHP นี้สร้างสี่เหลี่ยมส้มพร้อมเส้นขอบสีน้ำเงินเข้ม ใช้เบลอ 5 จุด แล้วอัปเดตเป็นเบลอ 15 จุดโดยเรียกใช้ [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) อีกครั้ง บันทึกสถานะเบลอทั้งสอง จากนั้นเรียกใช้ [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) และบันทึกรูปทรงโดยไม่มีเบลอ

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

เบลอรูปทรงส่งผลต่อการเติมและเส้นขอบพร้อมกัน เอฟเฟกต์ขอบนุ่มจะทำให้ขอบรูปทรงจางลง ขณะที่เบลอเงาจะทำให้เงานุ่มขึ้น การเปลี่ยนแปลงภาพทำงานบนเนื้อหาภาพ; ตัวอย่างนี้ใช้เบลอโดยตรงบนฟอร์แมตเอฟเฟกต์ของรูปทรงโดยไม่แปลงรูปทรงเป็นภาพ

## **ใช้เอฟเฟกต์การทับเติม**

เมธอด [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) ของรูปทรงจะคืนค่าการตั้งค่าสีพื้นฐาน เรียกใช้ [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) เพื่อเพิ่มการเติมที่สอง ใช้ [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) บนโอเวอร์เลย์ที่คืนจาก [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) เพื่อกำหนดสีของโอเวอร์เลย์ วิธี [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) รับค่า [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) ที่ควบคุมการผสมระหว่างการเติมสองชั้น

ตัวอย่างเก็บสี่เหลี่ยมสีน้ำเงินเดิมไว้เพื่อเปรียบเทียบ จากนั้นใส่โอเวอร์เลย์สีปะการังทึบบนสำเนา แล้วเปลี่ยนโหมดการผสมบนสำเนาถัดไป สุดท้ายบนสำเนาสุดท้ายเรียกใช้ [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) เพื่อลบโอเวอร์เลย์และเผยสีพื้นฐาน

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

ใน PowerPoint `Multiply` ทำให้สี่เหลี่ยมสีน้ำเงินมิดชิดและ `Screen` ทำให้สว่างขึ้น หลังจากลบโอเวอร์เลย์ สี่เหลี่ยมสุดท้ายจะเหมือนกับต้นฉบับ

![สี่สี่เหลี่ยมใน PowerPoint จากซ้ายไปขวา: สีฟ้าเดิม, สีมิดด้วย Multiply, สีสว่างด้วย Screen, และสีฟ้าอีกครั้งหลังลบโอเวอร์เลย์](fill_overlay_comparison.png)

## **คำถามที่พบบ่อย**

**ฉันสามารถใช้หลายเอฟเฟกต์กับรูปทรงเดียวกันได้หรือไม่?**

ได้ คุณสามารถรวมเอฟเฟกต์ต่าง ๆ เช่น เงา การสะท้อน และเรืองแสงบนรูปทรงเดียวเพื่อสร้างลุคที่มีไดนามิกมากขึ้น

**ฉันสามารถใช้เอฟเฟกต์กับรูปทรงประเภทใดได้บ้าง?**

คุณสามารถใช้เอฟเฟกต์กับรูปทรงหลายประเภท รวมถึงอัตตรภาพ (autoshapes) แผนภูมิ ตาราง รูปภาพ วัตถุ SmartArt วัตถุ OLE และอื่น ๆ

**ฉันสามารถใช้เอฟเฟกต์กับรูปทรงที่จัดกลุ่มไว้ได้หรือไม่?**

ได้ คุณสามารถใช้เอฟเฟกต์กับรูปทรงที่จัดกลุ่มไว้ เอฟเฟกต์จะถูกนำไปใช้กับกลุ่มทั้งหมด