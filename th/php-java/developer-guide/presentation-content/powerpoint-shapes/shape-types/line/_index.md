---
title: เพิ่มรูปทรงเส้นลงในงานนำเสนอด้วย PHP
linktitle: เส้น
type: docs
weight: 50
url: /th/php-java/line/
aliases:
  - /th/php-java/Line/
keywords:
- เส้น
- สร้างเส้น
- เพิ่มเส้น
- เส้นธรรมดา
- กำหนดค่าเส้น
- ปรับแต่งเส้น
- สไตล์เส้นประ
- หัวลูกศร
- PowerPoint
- งานนำเสนอ
- PHP
- Aspose.Slides
description: "เพิ่มเส้นแนวนอนและลูกศรลงในสไลด์ PowerPoint ด้วย PHP โดยใช้ Aspose.Slides สำหรับ PHP ผ่าน Java. ปรับความกว้างของเส้น, รูปแบบเส้นประ, สี, และหัวลูกศร."
---
## **ภาพรวม**

Aspose.Slides สำหรับ PHP ผ่าน Java ช่วยให้คุณวาดเส้นบนสไลด์ PowerPoint และกำหนดรูปแบบของมันใน PHP ตัวอย่างด้านล่างใช้เส้นแนวนอนเดียวกันเพื่อแสดงวิธีการตั้งตำแหน่งและความยาวของเส้น รวมถึงวิธีที่เส้นขอบและหัวลูกศรเปลี่ยนลักษณะของมัน

## **สร้างเส้นธรรมดา**

ใช้ [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) กับ [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) เพื่อวาดเส้นบนสไลด์แรก เส้นเริ่มจาก 50 จุดจากขอบซ้ายและ 150 จุดจากขอบบน ความกว้าง 300 จุดและความสูงเป็นศูนย์ทำให้มันขยายแนวนอนไปทางขวา

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **สร้างเส้นรูปหัวลูกศร**

ใช้ [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) เพื่อจัดรูปแบบเส้นและตั้งจุดสิ้นสุดของมันแยกจากกัน ในตัวอย่างนี้ รูปลูกศรวงรีสั้นทำเครื่องหมายที่ด้านซ้ายและหัวลูกศรสามเหลี่ยมยาวชี้ไปขวา เส้นขอบสีบานเย็นหนา 10 จุด มีแถบหนากลางระหว่างแถบบางสองแถบและรูปแบบ dash‑dot ที่ทำซ้ำ

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **เปรียบเทียบความกว้างของหัวลูกศร**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) ตั้งความหนาของเส้นเป็นหน่วยจุด ที่แต่ละด้าน รูปแบบหัวลูกศรกำหนดรูปร่าง ความยาวตั้งค่าขนาดของหัวบนเส้น และความกว้างตั้งค่าขนาดของหัวข้างเส้น [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) และ [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) แต่ละอันรับขนาดสัมพัทธ์ที่กำหนดล่วงหน้าจาก [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, หรือ `Wide` เลือกรูปแบบหัวลูกศรที่มองเห็นได้ที่แต่ละด้านที่ต้องการจัดรูปแบบ ด้วย `None` การตั้งค่าความกว้างจะไม่มีผลที่มองเห็นได้ที่ด้านนั้น

ตัวอย่างนี้วาดเส้น 4 เส้นที่มีความหนา 6 จุด พร้อมหัวลูกศรสามเหลี่ยมความยาวปานกลาง เพียงเปลี่ยนความกว้างของหัวลูกศรเท่านั้น เส้นสุดท้ายรวมหัวลูกศรเริ่มต้นแบบแคบกับหัวลูกศรสิ้นสุดแบบกว้าง

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

จากบนลงล่าง PowerPoint แสดงหัวลูกศรแคบสองหัว, หัวลูกศรปานกลางสองหัว, หัวลูกศรกว้างสองหัว, และหัวลูกศรด้านซ้ายแคบคู่กับหัวลูกศรด้านขวากว้างหนึ่งหัว

![เส้นแนวนอนสี่เส้นที่ความหนาเท่ากันแต่หัวลูกศรเริ่มต้นและสิ้นสุดมีความกว้างต่างกัน](arrowhead-widths.png)

## **คำถามที่พบบ่อย**

**ฉันจะทำอย่างไรให้เส้นยึดติดกับรูปร่างเมื่อพวกมันเคลื่อนที่?**

ใช้ [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) และ [แนบจุดสิ้นสุดของมันกับรูปร่าง](/slides/th/php-java/connector/) เส้นธรรมดาจะคงที่เมื่อนรูปร่างเคลื่อนที่

**ฉันจะอ่านการจัดรูปแบบของเส้นที่ PowerPoint แสดงเมื่อเส้นสืบทอดการตั้งค่าธีมได้อย่างไร?**

อ่าน [effective properties](/slides/th/php-java/shape-effective-properties/) เรียก [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) บนรูปแบบเส้นเพื่ออ่านการตั้งค่าเส้นขอบที่แก้ไขแล้ว จากนั้นอ่านรูปแบบการเติมของมันเพื่อรับการตั้งค่าการเติมที่แก้ไขแล้ว

**ฉันสามารถป้องกันไม่ให้ผู้ใช้ย้ายหรือปรับขนาดเส้นได้หรือไม่?**

ได้. ใช้ [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) เพื่อ [ล็อกการเคลื่อนย้าย การปรับขนาด หรือทั้งสองอย่าง](/slides/th/php-java/applying-protection-to-presentation/).