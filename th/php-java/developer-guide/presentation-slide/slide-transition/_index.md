---
title: จัดการการเปลี่ยนสไลด์ในการนำเสนอด้วย PHP
linktitle: การเปลี่ยนสไลด์
type: docs
weight: 80
url: /th/php-java/slide-transition/
keywords:
- การเปลี่ยนสไลด์
- เพิ่มการเปลี่ยนสไลด์
- ใช้การเปลี่ยนสไลด์
- การเปลี่ยนสไลด์ขั้นสูง
- การเปลี่ยน Morph
- ประเภทการเปลี่ยน
- เอฟเฟ็กต์การเปลี่ยน
- PowerPoint
- OpenDocument
- การนำเสนอ
- PHP
- Aspose.Slides
description: "ใช้การเปลี่ยนสไลด์ กำหนดการเลื่อนสไลด์อัตโนมัติ และปรับแต่งการเปลี่ยน Morph และเอฟเฟ็กต์การเปลี่ยนอื่น ๆ ด้วย Aspose.Slides สำหรับ PHP ผ่าน Java."
---
## **ภาพรวม**

Slide transitions ควบคุมวิธีที่สไลด์ปรากฏในระหว่างการแสดงสไลด์โชว์ ด้วย Aspose.Slides for PHP via Java คุณสามารถเลือกเอฟเฟ็กต์การเปลี่ยนสไลด์สำหรับแต่ละสไลด์ ตั้งค่าการเลื่อนต่อด้วยการคลิกเมาส์หรือเวลากำหนดเวลา และปรับตัวเลือกเฉพาะของเอฟเฟ็กต์ บทความนี้ใช้ตัวอย่าง PHP เพื่อใช้การเปลี่ยนสไลด์ ตั้งค่าระยะเวลาการเปลี่ยนที่แน่นอน จัดการเวลาของสไลด์ และสร้างการเปลี่ยน Morph ระหว่างสองสไลด์ ตัวอย่างยังแสดงวิธีบันทึกการตั้งค่าไปยังไฟล์ PPTX

## **เพิ่มการเปลี่ยนสไลด์**

เพื่อใช้การเปลี่ยนสไลด์ ให้โหลดงานนำเสนอด้วยคลาส [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) และเข้าถึงการตั้งค่าการเปลี่ยนสไลด์ของสไลด์ผ่าน [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) ใช้ [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) พร้อมค่าจากการนับจำนวน [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) จากนั้นบันทึกงานนำเสนอ

ตัวอย่างต่อไปนี้ใช้การเปลี่ยน Circle กับสไลด์แรกและการเปลี่ยน Comb กับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $presentation->getSlides()->get_Item(0)->getSlideShowTransition()->setType(TransitionType::Circle);
        $presentation->getSlides()->get_Item(1)->getSlideShowTransition()->setType(TransitionType::Comb);

        $presentation->save("slide-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **การเปลี่ยน Wheel**

เมธอด [setSpokes](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/#setSpokes) ควบคุมจำนวนส่วนรัศมีที่เผยสไลด์ปลายทาง ใช้ [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) เพื่อเลือก Wheel จาก [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) จากนั้นเรียก [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) เพื่อเข้าถึงการตั้งค่า [WheelTransition](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/)

ตัวอย่างสร้างคู่สไลด์ที่เหมือนกันสองคู่ แต่ละคู่เริ่มด้วยสไลด์สีดำและจบด้วยสไลด์ที่มีสี่เหลี่ยมสีทอง สไลด์ 2 ใช้ศูนย์ 1 เสาและสไลด์ 4 ใช้ศูนย์ 8 ทั้งสองการเปลี่ยนใช้ความเร็วช้าเดียวกัน ซึ่งตั้งค่าด้วย [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) และระยะเวลาที่กำหนดอย่างชัดเจน 8,000 มิลลิวินาที ด้วย [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration)

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $slides = $presentation->getSlides();
    $width = java_values($presentation->getSlideSize()->getSize()->getWidth());
    $height = java_values($presentation->getSlideSize()->getSize()->getHeight());

    $blackSlide = $slides->get_Item(0);
    $blackSlide->getShapes()->clear();
    $background = $blackSlide->getBackground();
    $background->setType(BackgroundType::OwnBackground);
    $background->getFillFormat()->setFillType(FillType::Solid);
    $black = new Color(0, 0, 0);
    $background->getFillFormat()->getSolidFillColor()->setColor($black);

    $destinationSlide = $slides->addClone($blackSlide);
    $rectangle = $destinationSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, $width, $height);
    $rectangle->getFillFormat()->setFillType(FillType::Solid);
    $gold = new Color(255, 215, 0);
    $rectangle->getFillFormat()->getSolidFillColor()->setColor($gold);
    $rectangle->getTextFrame()->setText("Wheel transition");

    $slides->addClone($blackSlide);
    $slides->addClone($destinationSlide);

    foreach ([1 => 1, 3 => 8] as $slideIndex => $spokes) {
        $transition = $slides->get_Item($slideIndex)->getSlideShowTransition();
        $transition->setType(TransitionType::Wheel);
        $transition->getValue()->setSpokes($spokes);
        $transition->setSpeed(TransitionSpeed::Slow);
        $transition->setDuration(8000);
    }

    $presentation->save("wheel-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

เปิดงานนำเสนอที่บันทึกไว้ใน PowerPoint แล้วเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปยังสไลด์ 2 เพื่อดูการกวาดหนึ่งรอบตามเข็มนาฬิกา จากนั้นไปจากสไลด์ 3 ไปยังสไลด์ 4 เพื่อดูศูนย์รัศมีแปดส่วนเผยสี่เหลี่ยมเดียวกันพร้อมกัน

## **ตั้งค่าทิศทาง Flythrough และ Bounce**

บนสไลด์ปลายทาง ให้เรียก [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) ด้วย `TransitionType::Flythrough` ก่อนเรียก [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) เพื่อเข้าถึงการตั้งค่า [FlyThroughTransition](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/) ประเภทที่เลือกจะกำหนดว่าตัวเลือกใดบ้างที่มีให้ใช้ ส่ง `In` หรือ `Out` จาก [TransitionInOutDirectionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitioninoutdirectiontype/) ไปยัง [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setDirection) เพื่อเลือกทิศทางการเคลื่อนที่ ส่งค่า `true` ไปยัง [setBounce](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setBounce) เพื่อเพิ่มการกระเด้งให้กับการเคลื่อนที่

ตัวอย่างสร้างสไลด์ที่มีสี่เหลี่ยมและสไลด์ที่มีวงกลม แล้วทำสำเนาคู่สไลด์ ทั้งสองการเปลี่ยนใช้ทิศทางเข้าภายในและมีระยะเวลา 2 วินาที เพียงสไลด์ที่สองมีการกระเด้ง

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionInOutDirectionType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addEmptySlide($source->getLayoutSlide());
    $source->getShapes()->addAutoShape(ShapeType::Rectangle, 50, 100, 240, 150);
    $destination->getShapes()->addAutoShape(ShapeType::Ellipse, 380, 200, 200, 200);

    $presentation->getSlides()->addClone($source);
    $destinationWithBounce = $presentation->getSlides()->addClone($destination);

    foreach ([$destination, $destinationWithBounce] as $slide) {
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Flythrough);
        $transition->setDuration(2000);

        $flythrough = $transition->getValue();
        $flythrough->setDirection(TransitionInOutDirectionType::In);
        $flythrough->setBounce($slide === $destinationWithBounce);
    }

    $presentation->save("flythrough.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

เปิด `flythrough.pptx` ใน PowerPoint แล้วกด **F5** เพื่อเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปยังสไลด์ 2 เพื่อดูการเคลื่อนที่โดยไม่มีการกระเด้ง แล้วจากสไลด์ 3 ไปยังสไลด์ 4 เพื่อดูการกระเด้ง รูปภาพสไลด์คงที่จะแสดงเฉพาะรูปร่างที่อยู่ในสภาพนิ่งเท่านั้น

![การแสดง PowerPoint แบบด้านข้างของการเปลี่ยน Flythrough เข้าภายในโดยไม่มีการกระเด้งที่ซ้ายและมีการกระเด้งที่ขวา.](flythrough-bounce.gif)

## **Fade Through Black กับการเปลี่ยน Reveal**

ตั้งค่าประเภทการเปลี่ยนของสไลด์ปลายทางเป็น Reveal แล้วเรียก [setThroughBlack](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/#setThroughBlack) บนการตั้งค่า [RevealTransition](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/) ตัวอย่างสร้างสไลด์ต้นฉบับสีฟ้าเทาและสไลด์ปลายทางสีปะทุ แล้วทำสำเนาทั้งสอง คู่แต่ละคู่ใช้การเปลี่ยน Reveal ระยะเวลา 2 วินาที เพียงคู่ที่สองจะทำการเฟดผ่านสีดำ

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionLeftRightDirectionType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addClone($source);

    foreach ([
        [$source, new Color(0, 128, 128), "Source"],
        [$destination, new Color(255, 127, 80), "Destination"],
    ] as [$slide, $color, $label]) {
        $slide->getBackground()->setType(BackgroundType::OwnBackground);
        $slide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
        $slide->getBackground()->getFillFormat()->getSolidFillColor()->setColor($color);

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 160, 180, 400, 130);
        $shape->getTextFrame()->setText($label);
        $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setFontHeight(44);
    }

    $presentation->getSlides()->addClone($source);
    $clonedDestination = $presentation->getSlides()->addClone($destination);
    foreach ([[$destination, false], [$clonedDestination, true]] as [$slide, $throughBlack]) {
        $slide->getSlideShowTransition()->setType(TransitionType::Reveal);
        $slide->getSlideShowTransition()->setSpeed(TransitionSpeed::Slow);
        $slide->getSlideShowTransition()->setDuration(2000);
        $slide->getSlideShowTransition()->getValue()->setDirection(TransitionLeftRightDirectionType::Left);
        $slide->getSlideShowTransition()->getValue()->setThroughBlack($throughBlack);
    }

    $presentation->save("reveal-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

เปิดงานนำเสนอที่บันทึกไว้ใน PowerPoint แล้วเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปยังสไลด์ 2 เพื่อดูสีฟ้าเทาเฟดตรงไปยังสีปะทุ จากนั้นไปจากสไลด์ 3 ไปยังสไลด์ 4 หน้าจอจะมืดลงสั้น ๆ ใกล้สีดำก่อนที่สไลด์สีปะทุจะปรากฏ สไลด์ทั้งสองจะคงสีพื้นหลังเดิมของตน

แถวด้านล่างแสดงเฟรมจาก PowerPoint ทุกครึ่งวินาที ให้เปรียบเทียบเฟรมกลางในแต่ละแถวเพื่อดูเอฟเฟ็กต์

![การแสดง PowerPoint ด้วยการ Fade ผ่านสีดำที่ถูกปิด (บน) และเปิด (ล่าง) เฉพาะแถวล่างที่ผ่านสีดำใกล้เคียง.](reveal-through-black.png)

## **เพิ่มการเปลี่ยนสไลด์ขั้นสูง**

คุณสามารถกำหนดระยะเวลาที่สไลด์อยู่บนหน้าจอและว่าการคลิกเมาส์จะเลื่อนการแสดงสไลด์หรือไม่ วิธีต่อไปนี้ควบคุมพฤติกรรมดังกล่าว:

- [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) ให้ผู้ใช้เลื่อนด้วยการคลิกเมาส์
- [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) เปิดการเลื่อนอัตโนมัติ
- [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) ระบุความล่าช้าก่อนการเลื่อนอัตโนมัติเป็นมิลลิวินาที

เปิดใช้งานการเลื่อนด้วยคลิกและด้วยเวลาที่กำหนดเพื่อให้ผู้ใช้สามารถเลื่อนได้ด้วยคลิกหรือรอคอยตามเวลาที่ตั้งไว้ หากต้องการใช้เฉพาะตัวจับเวลา ให้ส่งค่า `false` ไปยัง [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) ความล่าช้าควบคุมเวลาที่การแสดงสไลด์เดินหน้า; ไม่ได้กำหนดระยะเวลาของเอฟเฟ็กต์การเปลี่ยนที่มองเห็น

ตัวอย่างนี้กำหนดเอฟเฟ็กต์ที่แตกต่างให้กับสามสไลด์แรกและเปิดการเลื่อนอัตโนมัติหลัง 3, 5, และ 7 วินาที ตามลำดับ การคลิกเมาส์ก็สามารถเลื่อนสไลด์เหล่านี้ได้ ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสามสไลด์

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 3) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Circle);
        $firstTransition->setAdvanceOnClick(true);
        $firstTransition->setAdvanceAfter(true);
        $firstTransition->setAdvanceAfterTime(3000);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Comb);
        $secondTransition->setAdvanceOnClick(true);
        $secondTransition->setAdvanceAfter(true);
        $secondTransition->setAdvanceAfterTime(5000);

        $thirdTransition = $presentation->getSlides()->get_Item(2)->getSlideShowTransition();
        $thirdTransition->setType(TransitionType::Zoom);
        $thirdTransition->setAdvanceOnClick(true);
        $thirdTransition->setAdvanceAfter(true);
        $thirdTransition->setAdvanceAfterTime(7000);

        $presentation->save("advanced-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least three slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

เพื่อตรวจสอบว่าการเลื่อนตามเวลาเปิดอยู่หรือไม่ ให้เรียก [getAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getAdvanceAfter) ค่าความล่าช้าที่เก็บไว้เพียงอย่างเดียวไม่ได้บ่งชี้ว่าตัวจับเวลาเปิดอยู่

ตัวอย่างต่อไปเปิดไฟล์ที่บันทึกไว้ข้างต้น รายงานตัวจับเวลาที่เปิดใช้งานแต่ละรายการ แล้วปิดการเลื่อนอัตโนมัติสำหรับสไลด์ที่มีความล่าชุมากกว่าสองวินาที เปิดการคลิกเมาส์สำหรับสไลด์เหล่านั้นและบันทึกการตั้งค่าใหม่

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("advanced-transitions.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();

        if (java_values($transition->getAdvanceAfter())) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": advance after " . java_values($transition->getAdvanceAfterTime()) . " ms." . PHP_EOL;

            if (java_values($transition->getAdvanceAfterTime()) > 2000) {
                $transition->setAdvanceAfter(false);
                $transition->setAdvanceOnClick(true);
            }
        }
    }

    $presentation->save("adjusted-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **ควบคุมเวลาการเปลี่ยนอย่างแม่นยำ**

ใช้ [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) เพื่อกำหนดความยาวที่แน่นอนของเอฟเฟ็กต์การเปลี่ยนเป็นมิลลิวินาที เมธอด [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) ของสไลด์เปิดเผยการตั้งค่าเหล่านี้ผ่าน [SlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/):

| Method | Purpose |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) | กำหนดระยะเวลาของเอฟเฟ็กต์การเปลี่ยนเองในมิลลิวินาที |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | กำหนดความล่าช้าก่อนสไลด์เลื่อนอัตโนมัติในมิลลิวินาที ส่งค่า `true` ไปยัง [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) เพื่อเปิดใช้งานตัวจับเวลานี้ |
| [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) | เลือกหมวดความเร็วที่กำหนดไว้ล่วงหน้าจาก [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) : Slow, Medium, หรือ Fast ใช้เมื่อไม่ได้กำหนดระยะเวลาที่ชัดเจน |

[setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) ควบคุมเฉพาะเอฟเฟ็กต์การเปลี่ยน; ไม่ได้กำหนดระยะเวลาที่สไลด์คงอยู่บนหน้าจอ กำหนดความล่าช้าการเลื่อนอัตโนมัติแยกต่างหาก หากไม่ได้กำหนดระยะเวลาที่ชัดเจน Aspose.Slides จะคำนวณระยะเวลาเอฟเฟ็กต์จากประเภทการเปลี่ยนและค่าที่ได้จาก [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed)

<!-- visual-explanation:slide-transition:start -->
[![บาร์แยกแสดงระยะเวลา 750 ms ของการเปลี่ยนและการเลื่อนอัตโนมัติ 5,000 ms.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*ตัวอย่างร่วมให้สไลด์แต่ละอันมีการเปลี่ยน Fade 750 ms และเปิดการเลื่อนอัตโนมัติที่ 5,000 ms แยกกัน บาร์เหล่านี้เป็นการตั้งค่าเชิงสเกม ไม่ใช่ไทม์ไลน์ที่วัดจริง*
<!-- visual-explanation:slide-transition:end -->

### **ใช้ระยะเวลาเดียวกันกับทุกสไลด์**

เพื่อให้จังหวะสม่ำเสมอ ให้ใช้เอฟเฟ็กต์และระยะเวลาที่แน่นอนเดียวกันกับทุกสไลด์ ตัวอย่างนี้โหลด `input.pptx` เลือก Fade จาก [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) แล้วตั้งค่าระยะเวลา 750 มิลลิวินาทีให้กับการเปลี่ยนแต่ละอัน แยกเปิดการเลื่อนอัตโนมัติหลัง 5,000 มิลลิวินาทีและปิดการเลื่อนด้วยคลิกเมาส์ แล้วบันทึกเป็น PPTX

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Fade);
        $transition->setDuration(750);

        // กำหนดการเลื่อนอัตโนมัติโดยอิสระจากระยะเวลาเอฟเฟ็กต์.
        $transition->setAdvanceAfter(true);
        $transition->setAdvanceAfterTime(5000);
        $transition->setAdvanceOnClick(false);
    }

    $presentation->save("precise-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **ตั้งค่าระยะเวลาต่างกันสำหรับสไลด์แต่ละอัน**

สไลด์ต่าง ๆ สามารถใช้ระยะเวลาเอฟเฟ็กต์ที่แตกต่างกันได้ ตัวอย่างเช่น ใช้การเปลี่ยนสั้นสำหรับสไลด์หัวเรื่องและการเปลี่ยนยาวสำหรับการแนะนำส่วน ตัวอย่างนี้ตั้งค่า 500 ms ให้กับสไลด์แรกและ 1,200 ms ให้กับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Fade);
        $firstTransition->setDuration(500);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Push);
        $secondTransition->setDuration(1200);

        $presentation->save("individual-transition-durations.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

### **ประสานการเปลี่ยนกับผลลัพธ์แบบแอนิเมชัน**

เมื่อต้องเตรียม [animated GIF](/slides/th/php-java/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/th/php-java/export-to-html5/), หรือ [video](/slides/th/php-java/convert-powerpoint-to-video/), ตั้งค่าระยะเวลาการเปลี่ยนอย่างแม่นยำก่อนส่งออกเพื่อให้สอดคล้องกับจังหวะที่ต้องการ ตัวอย่างเช่น ใช้การเฟด 600 ms ระหว่างฉาก และปรับความล่าช้าการเลื่อนของแต่ละสไลด์แยกกันเพื่อให้มีเวลาสำหรับการบรรยายหรือเนื้อหา

สำหรับ GIF และวิดีโอ ควรประสานอัตราเฟรมของผลลัพธ์กับระยะเวลาเอฟเฟ็กต์: 600 ms ตรงกับ 18 เฟรมที่ 30 fps ใน HTML5 ให้เปิดการเปลี่ยนแบบแอนิเมชันในการตั้งค่าการส่งออก ตรวจสอบว่าประเภทไฟล์ส่งออกที่เลือกสนับสนุนเอฟเฟ็กต์และตัวเลือกเวลา และตรวจสอบผลลัพธ์เพื่อยืนยันความสอดคล้อง

### **อ่านระยะเวลาเปลี่ยนที่มีอยู่**

เรียก [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getDuration) ก่อนแก้ไขการเปลี่ยนเพื่อดูว่ามีค่าที่กำหนดไว้หรือไม่ ค่า `-1` หมายถึงไม่มีการกำหนดระยะเวลาเฉพาะ; ค่าที่ไม่เป็นลบแสดงระยะเวลาที่เก็บไว้ในมิลลิวินาที ค่าที่ไม่ได้ตั้งนี้ไม่ใช่ระยะเวลาการเล่นที่คำนวณ: Aspose.Slides ใช้ประเภทการเปลี่ยนและค่า [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) เพื่อคำนวณระยะเวลานั้น การตั้งค่าประเภทการเปลี่ยนอาจกำหนดค่าเริ่มต้นของระยะเวลา ดังนั้นตรวจสอบการตั้งค่าเดิมก่อน

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $duration = java_values($transition->getDuration());

        if ($duration >= 0) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": stored transition duration is " . $duration . " ms." . PHP_EOL;
        } else {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": no explicit duration; timing depends on transition type " . java_values($transition->getType()) . " and speed " . java_values($transition->getSpeed()) . "." . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

## **การเปลี่ยน Morph**

การเปลี่ยน Morph ทำแอนิเมชันการเปลี่ยนแปลงระหว่างวัตถุบนสไลด์ต่อเนื่อง เพื่อสร้างเอฟเฟ็กต์ Morph ง่าย ๆ ให้ทำสำเนาสไลด์ ย้ายหรือปรับขนาดวัตถุบนสำเนา แล้วใช้การเปลี่ยน Morph กับสไลด์ที่สอง จะทำให้วัตถุที่ตรงกันถูกแอนิเมชันจากสภาพเดิมไปสภาพใหม่

ตัวอย่างต่อไปนี้สร้างสไลด์ที่มีสี่เหลี่ยมข้อความ ทำสำเนาสไลด์และเปลี่ยนตำแหน่งและขนาดของสี่เหลี่ยมบนสำเนา จากนั้นเลือก Morph จากการนับจำนวน [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) สำหรับสไลด์ที่สอง เปิดไฟล์ที่บันทึกไว้ในโปรแกรมชมงานนำเสนอที่รองรับ Morph เพื่อดูเอฟเฟ็กต์ระหว่างการแสดงสไลด์

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $firstSlide = $presentation->getSlides()->get_Item(0);
    $rectangle = $firstSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 400, 100);
    $rectangle->getTextFrame()->setText("Morph transition");

    $secondSlide = $presentation->getSlides()->addClone($firstSlide);
    $movedRectangle = $secondSlide->getShapes()->get_Item(0);
    $movedRectangle->setX(java_values($movedRectangle->getX()) + 100);
    $movedRectangle->setY(java_values($movedRectangle->getY()) + 50);
    $movedRectangle->setWidth(java_values($movedRectangle->getWidth()) - 200);
    $movedRectangle->setHeight(java_values($movedRectangle->getHeight()) - 10);

    $secondSlide->getSlideShowTransition()->setType(TransitionType::Morph);

    $presentation->save("morph-transition.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **ประเภทการเปลี่ยน Morph**

การนับจำนวน [TransitionMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/) ควบคุมวิธีที่ Morph จับคู่และแอนิเมตเนื้อหา:

- [ByObject](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByObject) ปฏิบัติเช่นรูปทรงแต่ละอันเป็นวัตถุเดียว
- [ByWord](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByWord) แอนิเมตข้อความโดยจับคู่คำหากเป็นไปได้
- [ByChar](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByChar) แอนิเมตข้อความโดยจับคู่อักขระหากเป็นไปได้

ใช้ [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) เพื่อเลือก Morph ก่อนเข้าถึง [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) ค่าเหล่านั้นจะให้วัตถุ [MorphTransition](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/) ซึ่งเมธอด [setMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/#setMorphType) เลือกโหมดการจับคู่

ตัวอย่างนี้เปิดงานนำเสนอที่สร้างในส่วนก่อนหน้าและกำหนดสไลด์ที่สองให้ใช้แอนิเมชัน Morph ตามคำ

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionMorphType;
use aspose\slides\TransitionType;

$presentation = new Presentation("morph-transition.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $transition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $transition->setType(TransitionType::Morph);
        $morphTransition = $transition->getValue();

        if (!java_is_null($morphTransition)) {
            $morphTransition->setMorphType(TransitionMorphType::ByWord);
            $presentation->save("morph-by-word.pptx", SaveFormat::Pptx);
        } else {
            echo "Morph transition options are unavailable." . PHP_EOL;
        }
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **ตั้งค่าผลกระทบการเปลี่ยน**

บางการเปลี่ยนเปิดตัวเลือกเพิ่มเติม เช่น ทิศทางหรือว่าเอฟเฟ็กต์เริ่มจากหน้าจอสีดำ ตัวเลือกที่ใช้ได้ขึ้นอยู่กับการเปลี่ยนที่เลือกด้วย [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) ตั้งค่าประเภทก่อน แล้วใช้วัตถุกลุ่มการเปลี่ยนที่เหมาะสมจาก [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue)

ตัวอย่างต่อไปนี้ใช้การเปลี่ยน Cut กับสไลด์แรกของ `input.pptx` เรียก [setFromBlack](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/#setFromBlack) ผ่าน [OptionalBlackTransition](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/) เพื่อให้การเปลี่ยนเริ่มจากหน้าจอสีดำ

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    $transition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
    $transition->setType(TransitionType::Cut);
    $cutTransition = $transition->getValue();

    if (!java_is_null($cutTransition)) {
        $cutTransition->setFromBlack(true);
        $presentation->save("cut-from-black.pptx", SaveFormat::Pptx);
    } else {
        echo "Cut transition options are unavailable." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**ฉันสามารถควบคุมความเร็วการเล่นของการเปลี่ยนสไลด์ได้ไหม?**

ได้. แนะนำให้ใช้ [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) เมื่อคุณต้องการระยะเวลาเอฟเฟ็กต์ที่แน่นอนเป็นมิลลิวินาที ใช้ [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) เมื่อต้องการใช้หมวดความเร็วที่กำหนดไว้ล่วงหน้าใน [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) (Slow, Medium, หรือ Fast) และไม่ได้กำหนดระยะเวลาที่ชัดเจน การตั้งค่าเหล่านี้ควบคุมเอฟเฟ็กต์การเปลี่ยนโดยอิสระจากความล่าช้าการเลื่อนอัตโนมัติ

**ฉันสามารถแนบเสียงกับการเปลี่ยนและทำให้ลูปได้ไหม?**

ได้. ทำการกำหนดเสียงฝังด้วย [setSound](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSound) ส่งค่า `StartSound` จากการนับจำนวน [TransitionSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/transitionsoundmode/) ไปยัง [setSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundMode) และเปิด [setSoundLoop](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundLoop) ด้วย `true` เสียงจะลูปจนกว่าจะมีเหตุการณ์เสียงถัดไปในการแสดงสไลด์

**วิธีที่เร็วที่สุดในการใช้การเปลี่ยนเดียวกันกับทุกสไลด์คืออะไร?**

วนลูปผ่านคอลเลกชัน [getSlides](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getSlides) ของงานนำเสนอและเรียก [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) ด้วยค่าเดียวกันสำหรับการเปลี่ยนของแต่ละสไลด์ ตั้งค่าการเวลาและตัวเลือกเอฟเฟ็กต์ในลูปเดียวกันเพื่อให้พฤติกรรมสม่ำเสมอในทุกสไลด์

**ฉันจะตรวจสอบว่าการเปลี่ยนใดตั้งอยู่บนสไลด์ปัจจุบันได้อย่างไร?**

เรียก [getType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getType) บนผลลัพธ์ของ [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) ของสไลด์ จะคืนค่าจากการนับจำนวน [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) ; None หมายถึงไม่มีการใช้เอฟเฟ็กต์การเปลี่ยน.