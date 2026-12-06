---
title: จัดการธีมการนำเสนอใน PHP
linktitle: ธีมการนำเสนอ
type: docs
weight: 10
url: /th/php-java/presentation-theme/
keywords:
- ธีม PowerPoint
- ธีมการนำเสนอ
- ธีมสไลด์
- ตั้งค่าธีม
- เปลี่ยนธีม
- จัดการธีม
- ธีมภายนอก
- THMX
- สีธีม
- พาเลตเพิ่มเติม
- ฟอนต์ธีม
- สไตล์ธีม
- เอฟเฟกต์ธีม
- PowerPoint
- OpenDocument
- การนำเสนอ
- PHP
- Aspose.Slides
description: "จัดการธีมการนำเสนอหลักใน Aspose.Slides สำหรับ PHP ผ่าน Java เพื่อสร้าง ปรับแต่ง และแปลงไฟล์ PowerPoint ด้วยการแบรนด์ที่สอดคล้องกัน."
---
## **บทนำ**

ธีมการนำเสนอกำหนดชุดสี ฟอนต์ รูปแบบพื้นหลัง การเติม สีเส้น และเอฟเฟกต์ที่ประสานกัน วัตถุที่รับรู้ธีมจะอ้างอิงถึงคำนิยามที่ใช้ร่วมกันเหล่านี้แทนการจัดเก็บคุณสมบัติภาพแบบคงที่ ดังนั้นการเปลี่ยนธีมจึงสามารถอัปเดตวัตถุหลายๆ ตัวพร้อมกันได้

ใน Aspose.Slides ธีมระดับการนำเสนอสามารถเข้าถึงได้ผ่าน [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/)。การนำเสนออาจมีการแทนที่ธีมในระดับที่ต่ำลงได้ มาสเตอร์สามารถแทนที่ธีมการนำเสนอผ่าน [MasterThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/masterthememanager/)，ขณะที่เลเอาต์หรือสไลด์แต่ละสไลด์สามารถแทนที่ธีมที่สืบทอดมาผ่าน [BaseOverrideThemeManager::getOverrideTheme](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/)。โดยทั่วไป ธีมที่มีผลสำหรับสไลด์จะถูกแกะรอยผ่านลำดับการสืบทอดนี้: ธีมการนำเสนอ → การแทนที่ของมาสเตอร์ → การแทนที่ของเลเอาต์ → การแทนที่ของสไลด์

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

ส่วนต่อไปนี้จะแสดงเวิร์กโฟลว์ธีมที่พบบ่อยที่สุด: การตรวจสอบธีม, การเปลี่ยนสีและฟอนต์, การคัดลอกหรือใช้ธีม, การอัปเดตสไตล์พื้นหลังและเอฟเฟกต์, และการอ่านค่าที่มีผลหลังจากการสืบทอดและการแทนที่ได้ถูกแก้ไขแล้ว

## **ตรวจสอบธีม**

อ็อบเจกต์ [MasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/) เปิดเผยโครงการสีของธีม, โครงการฟอนต์ และโครงการฟอร์แมตผ่าน [MasterTheme::getColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/), [MasterTheme::getFontScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/), และ [MasterTheme::getFormatScheme](https://reference.aspose.com/slides/php-java/aspose.slides/mastertheme/)。การตรวจสอบคอลเลกชันเหล่านี้ก่อนทำการเปลี่ยนแปลงเป็นประโยชน์อย่างยิ่งเมื่อการนำเสนอมาจากแหล่งภายนอกเพราะจำนวนและเนื้อหาของรายการสไตล์อาจแตกต่างกัน

ตัวอย่างต่อไปนี้อ่านคุณสมบัติธีมหลักและรายงานจำนวนสไตล์พื้นหลัง, การเติม, เส้น, และเอฟเฟกต์ที่จัดเก็บอยู่ในธีม:

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $theme = $presentation->getMasterTheme();

    echo "Theme name: " . $theme->getName() . PHP_EOL;
    echo "Accent 1: " . $theme->getColorScheme()->getAccent1()->getColor() . PHP_EOL;
    echo "Major Latin font: " . $theme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Minor Latin font: " . $theme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Background fill styles: " . java_values($theme->getFormatScheme()->getBackgroundFillStyles()->size()) . PHP_EOL;
    echo "Fill styles: " . java_values($theme->getFormatScheme()->getFillStyles()->size()) . PHP_EOL;
    echo "Line styles: " . java_values($theme->getFormatScheme()->getLineStyles()->size()) . PHP_EOL;
    echo "Effect styles: " . java_values($theme->getFormatScheme()->getEffectStyles()->size()) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

หากไฟล์ใช้หลายมาสเตอร์ อย่าสรุปว่าทุกสไลด์มีธีมที่มีผลเดียวกัน ตรวจสอบมาสเตอร์ที่เชื่อมโยงกับสไลด์ และใช้เวิร์กโฟลว์ธีมที่มีผลที่แสดงต่อไปนี้เมื่อต้องมีการแทนที่ในเลเอาต์หรือสไลด์

### **รับสไตล์การเติมและเส้นที่มีผลสำหรับสีเฉพาะ**

เพื่อเปรียบเทียบสไตล์ธีมโดยไม่ต้องนำไปใช้กับรูปร่าง ให้เรียก [createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/#createThemeEffective) บน Theme Manager ของสไลด์ ใช้ `getFormatScheme` ของธีมที่ได้มาเพื่อเรียก `getFillStyles` และ `getLineStyles`

ทั้งสองเมธอดใช้ `styleColor` เพื่อแก้ไขสีที่ขึ้นอยู่กับค่าที่ส่งเข้าไป ธีมสามารถประยุกต์การแปลงเพื่อสร้างเฉดสีอ่อนหรือเข้มขึ้น สีคงที่จะคงเดิมไม่เปลี่ยน

ตัวอย่างต่อไปนี้เปรียบเทียบการเติมและเส้นของธีมเริ่มต้นของการนำเสนอใหม่โดยใช้สีแดงและสีน้ำเงิน:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->createThemeEffective();
    $scheme = $theme->getFormatScheme();

    foreach ([java("java.awt.Color")->RED, java("java.awt.Color")->BLUE] as $styleColor) {
        echo "Style color: " . $styleColor . PHP_EOL;

        $fillIterator = $scheme->getFillStyles($styleColor)->iterator();
        while (java_values($fillIterator->hasNext())) {
            $fill = $fillIterator->next();
            $fillType = java_values($fill->getFillType());
            echo "Fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }

        $lineIterator = $scheme->getLineStyles($styleColor)->iterator();
        while (java_values($lineIterator->hasNext())) {
            $line = $lineIterator->next();
            $fill = $line->getFillFormat();
            $fillType = java_values($fill->getFillType());
            echo "Line width: " . java_values($line->getWidth()) . " pt, fill type: " . $fillType . PHP_EOL;

            if ($fillType == FillType::Solid) {
                echo "  Color: " . $fill->getSolidFillColor() . PHP_EOL;
            } elseif ($fillType == FillType::Gradient) {
                $stopIterator = $fill->getGradientFormat()->getGradientStops()->iterator();
                while (java_values($stopIterator->hasNext())) {
                    $stop = $stopIterator->next();
                    echo "  Gradient stop color: " . $stop->getColor() . PHP_EOL;
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

ในธีมเริ่มต้น การสลับจากสีแดงเป็นสีน้ำเงินจะเปลี่ยนสีการเติมแบบทึบ, สีจุดหยุดของไล่ระดับ, และสีเส้น ส่วนความหนาของเส้นจะคงที่ที่ 0.75, 2, และ 3 จุด ธีมอื่นอาจให้ผลลัพธ์ที่ต่างออกไป

เมธอดเหล่านี้ตรวจสอบสไตล์ธีมที่มีผลโดยไม่ต้องเปลี่ยนธีมหรือกำหนดสไตล์ให้กับรูปร่าง การจัดรูปแบบในระดับโลคัลสามารถแทนที่สไตล์เหล่านั้นได้ หากต้องการตรวจสอบลักษณะสุดท้ายของรูปร่าง ดูที่ [Shape Effective Properties](/slides/th/php-java/shape-effective-properties/)

## **เปลี่ยนสีธีม**

การเติม, เส้น, และข้อความที่รับรู้ธีมสามารถอ้างอิงสีเชิงตรรกะจาก enum [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) เมื่อตำแหน่งที่สอดคล้องใน [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/) ถูกเปลี่ยน ค่าที่ยังอ้างอิงสีธีมนั้นจะได้รับการอัปเดตตามค่าใหม่ วัตถุที่ใช้สี RGB โดยตรงจะไม่เปลี่ยนแปลงจากการอัปเดตสีธีม

ตัวอย่างต่อไปนี้สร้างรูปร่างที่ใช้ `Accent4`, เปลี่ยนสี `Accent4` ของธีมเป็นสีแดง, บันทึกการนำเสนอ, เปิดใหม่อีกครั้ง, แล้วพิมพ์สีการเติมที่มีผล:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 100, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $shape->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $presentation->getMasterTheme()->getColorScheme()->getAccent4()->setColor(java("java.awt.Color")->RED);

    $presentation->save("theme-color.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$savedPresentation = new Presentation("theme-color.pptx");
try {
    $savedSlide = $savedPresentation->getSlides()->get_Item(0);

    $savedShape = $savedSlide->getShapes()->get_Item(0);
    $effectiveColor = $savedShape->getFillFormat()->getEffective()->getSolidFillColor();
    echo sprintf("Effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
} finally {
    $savedPresentation->dispose();
}
```

เพราะสี่เหลี่ยมยังคงเชื่อมต่อกับ `Accent4` สีที่มองเห็นจะกลายเป็นสีแดงหลังจากธีมเปลี่ยน หากคุณเปลี่ยนสีสคีมเป็นสีตรงบนรูปร่าง การเปลี่ยนแปลงต่อ `Accent4` ในภายหลังจะไม่มีผลต่อการเติมนั้น

### **ใช้สีจากพาเลตเพิ่มเติม**

PowerPoint สร้างสีอ่อนและเข้มจากสีธีมโดยทำการแปลงสี Aspose.Slides เปิดเผยการแปลงเหล่านี้ผ่าน enum [ColorTransformOperation](https://reference.aspose.com/slides/php-java/aspose.slides/colortransformoperation/)

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** – สีธีมหลัก

**2** – สีอ่อนและสีเข้มที่ได้จากสีธีมหลัก

ตัวอย่างต่อไปนี้สร้างสี่เหลี่ยมหกรูปโดยอิงจาก `Accent4`, ปรับการแปลงความสว่างให้กับห้ารูป, แล้วบันทึกผลลัพธ์:

```php
use aspose\slides\ColorTransformOperation;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\SchemeColor;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape1 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 10, 50, 50);
    $shape1->getFillFormat()->setFillType(FillType::Solid);
    $shape1->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);

    $shape2 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 70, 50, 50);
    $shape2->getFillFormat()->setFillType(FillType::Solid);
    $shape2->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.2);
    $shape2->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.8);

    $shape3 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 130, 50, 50);
    $shape3->getFillFormat()->setFillType(FillType::Solid);
    $shape3->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.4);
    $shape3->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.6);

    $shape4 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 190, 50, 50);
    $shape4->getFillFormat()->setFillType(FillType::Solid);
    $shape4->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.6);
    $shape4->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::AddLuminance, 0.4);

    $shape5 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 250, 50, 50);
    $shape5->getFillFormat()->setFillType(FillType::Solid);
    $shape5->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape5->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.75);

    $shape6 = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 10, 310, 50, 50);
    $shape6->getFillFormat()->setFillType(FillType::Solid);
    $shape6->getFillFormat()->getSolidFillColor()->setSchemeColor(SchemeColor::Accent4);
    $shape6->getFillFormat()->getSolidFillColor()->getColorTransform()->add(ColorTransformOperation::MultiplyLuminance, 0.5);

    $presentation->save("theme-color-palette.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

ตัวแปรเหล่านี้ยังคงอิงจากสีธีม หาก `Accent4` เปลี่ยนในภายหลัง สีที่แปลงแล้วจะถูกคำนวณใหม่จากค่า `Accent4` ใหม่

### **แมพค่า `SchemeColor` ไปยังช่อง `ColorScheme`**

enum [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) ใช้ `Text1`, `Background1`, `Text2`, `Background2` ในขณะที่ [ColorScheme](https://reference.aspose.com/slides/php-java/aspose.slides/colorscheme/) เปิดเผยช่องธีมเดียวกันเป็น `Dark1`, `Light1`, `Dark2`, `Light2` การแมพเป็นแบบคงที่:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

เหล่านี้เป็นชื่ออื่นของช่องธีมเดียวกัน ไม่ได้เป็นค่าที่แปลงแบบไดนามิกจากรูปแบบหนึ่งเป็นอีกรูปแบบหนึ่ง

## **เปลี่ยนฟอนต์ธีม**

โครงการฟอนต์ธีมประกอบด้วยชุดฟอนต์หลักสำหรับหัวเรื่องและชุดฟอนต์รองสำหรับข้อความหลัก เมธอด [FontScheme::getMajor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) และ [FontScheme::getMinor](https://reference.aspose.com/slides/php-java/aspose.slides/fontscheme/) เปิดเผยชุดเหล่านั้น

ตัวระบุฟอนต์ธีมที่เข้ากันได้กับ PowerPoint สามารถใช้ในการจัดรูปแบบข้อความได้:

* `+mn-lt` – ฟอนต์เนื้อหา Latin (Minor Latin Font)
* `+mj-lt` – ฟอนต์หัวเรื่อง Latin (Major Latin Font)
* `+mn-ea` – ฟอนต์เนื้อหา East Asian (Minor East Asian Font)
* `+mj-ea` – ฟอนต์หัวเรื่อง East Asian (Major East Asian Font)
* `+mn-cs` – ฟอนต์เนื้อหา Complex Script (Minor Complex Script Font)
* `+mj-cs` – ฟอนต์หัวเรื่อง Complex Script (Major Complex Script Font)

ตัวอย่างต่อไปนี้สร้างหัวเรื่องหนึ่งที่ใช้ฟอนต์ Latin หลักและบรรทัดเนื้อหาหนึ่งที่ใช้ฟอนต์ Latin รอง จากนั้นเปลี่ยนฟอนต์ธีมและบันทึกผลลัพธ์:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $heading = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 40, 500, 60);
    $heading->getTextFrame()->setText("Theme heading");
    $heading->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mj-lt"));

    $body = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 120, 500, 60);
    $body->getTextFrame()->setText("Theme body text");
    $body->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $presentation->getMasterTheme()->getFontScheme()->getMajor()->setLatinFont(new FontData("Aptos Display"));
    $presentation->getMasterTheme()->getFontScheme()->getMinor()->setLatinFont(new FontData("Arial"));

    $presentation->save("theme-fonts.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

หัวเรื่องจะใช้ฟอนต์หลักและข้อความหลักจะใช้ฟอนต์รอง ข้อความที่ระบุชื่อฟอนต์โดยตรงแทนตัวระบุธีมจะไม่สลับอัตโนมัติเมื่อโครงการฟอนต์ธีมเปลี่ยน

คอลเลกชันฟอนต์หลักและรองยังสามารถมีการแมพฟอนต์สำหรับระบบการเขียนแยกต่างหาก เช่น Cyrillic, Arabic, Japanese, Georgian, และ Thaana เพื่อทำการตรวจสอบ, เพิ่ม, แทนที่, หรือเอาออก ให้ดูที่ [Script-Specific Theme Fonts](/slides/th/php-java/script-specific-font-mappings/)

{{% alert color="info" title="เคล็ดลับ" %}}

สำหรับข้อมูลเพิ่มเติมเกี่ยวกับฟอนต์การนำเสนอ ดูที่ [PowerPoint Fonts](/slides/th/php-java/powerpoint-fonts/)

{{% /alert %}}

### **การแก้ไขอ้างอิงฟอนต์ธีม**

เมื่อทำการตรวจสอบข้อความ, [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) อาจคืนค่าการอ้างอิงธีมเช่น `+mn-lt` แทนชื่อฟอนต์จริง ให้เรียก [FontData::getFontName](https://reference.aspose.com/slides/php-java/aspose.slides/fontdata/) พร้อมข้อมูลธีมที่มีผลเพื่อแก้ไขการอ้างอิงนั้น คำนำหน้า `+mj` และ `+mn` เลือกชุดฟอนต์หลักหรือรอง; ส่วนต่อท้าย `-lt`, `-ea`, `-cs` เลือกฟอนต์ Latin, East Asian, หรือ Complex Script ตามลำดับ

รับธีมที่มีผลผ่าน [Slide::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) บนอ็อบเจกต์ที่ธีมของมันใช้กับข้อความที่ตรวจสอบ สำหรับข้อความทั่วไปบนสไลด์ ให้เรียกเมธอดนี้บนสไลด์เพื่อให้บริบทรวมถึงธีมที่สืบทอดและการแทนที่โลคัล เมื่อทำการตรวจสอบเลเอาต์หรือมาสเตอร์เอง ให้ใช้ธีมที่มีผลของมันเอง อย่าสรุปว่าธีมของมาสเตอร์แรกใช้กับทุกสไลด์

ตัวอย่างต่อไปนี้สร้างส่วนข้อความที่อ้างอิงฟอนต์ Latin รองอย่างชัดเจน เริ่มต้นโครงการฟอนต์สไลด์ผ่าน [OverrideTheme::initFontSchemeFromInherited](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) และตั้งค่าฟีมิลี Latin หลักและรองเป็น `Arial` และ `Calibri` ทำให้ผลลัพธ์ทำซ้ำได้โดยไม่ต้องใช้ไฟล์อินพุต:

```php
use aspose\slides\FontData;
use aspose\slides\Presentation;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $theme = $slide->getThemeManager()->getOverrideTheme();
    $theme->initFontSchemeFromInherited();
    $theme->getFontScheme()->getMajor()->setLatinFont(new FontData("Arial"));
    $theme->getFontScheme()->getMinor()->setLatinFont(new FontData("Calibri"));

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 400, 60);
    $shape->getTextFrame()->setText("Text using the minor theme font");

    $portion = $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0);
    $portion->getPortionFormat()->setLatinFont(new FontData("+mn-lt"));

    $font = $portion->getPortionFormat()->getLatinFont();
    $effectiveTheme = $slide->createThemeEffective();
    echo $font->getFontName() . " -> " . $font->getFontName($effectiveTheme) . PHP_EOL;

    $explicitFont = new FontData("Verdana");
    echo $explicitFont->getFontName() . " -> " . $explicitFont->getFontName($effectiveTheme) . PHP_EOL;
} finally {
    $presentation->dispose();
}
```

ผลลัพธ์คือ `+mn-lt -> Calibri` ตามด้วย `Verdana -> Verdana` การอ้างอิงที่เก็บไว้คงที่ ส่วนชื่อฟอนต์ที่ระบุโดยตรงจะถูกส่งกลับดังเดิม หากส่วนข้อความใช้ `+mj-lt` จะถูกแก้เป็น `Arial` ในธีมนี้

การแก้ไขอ้างอิงธีมบ่งบอกฟีมิลีฟอนต์ที่ธีรกำหนด ไม่ได้ตรวจสอบความพร้อมของฟอนต์หรือกำหนดไฟล์ฟอนต์ที่ใช้จริงหลังจากการทดแทนหรือ fallback ของ glyph ในขั้นตอนการเรนเดอร์ ดูที่ [Font Selection Sequence](/slides/th/php-java/font-selection-sequence/) และ [Font Substitution](/slides/th/php-java/font-substitution/) สำหรับขั้นตอนเหล่านั้น

## **คัดลอกหรือใช้ธีม**

เวิร์กโฟลว์ต่อไปนี้แก้ปัญหาเรื่องธีมที่ต่างกัน

### **ใช้ธีมภายนอกกับสไลด์ที่ขึ้นกับมาสเตอร์**

ใช้ [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) เมื่อคุณมีไฟล์ธีม PowerPoint (`.thmx`) และต้องการจัดสไตล์ใหม่ให้ทุกสไลด์ที่ขึ้นกับมาสเตอร์เฉพาะ เลือกมาสเตอร์จากคอลเลกชัน [Presentation::getMasters](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) ซึ่งเป็น [MasterSlideCollection](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) แล้วส่งพาธไฟล์ธีมให้เมธอด

เมธอดทำงานดังนี้:

1. สร้างมาสเตอร์สไลด์ใหม่จากมาสเตอร์ที่เลือก
1. ใช้ธีมภายนอกกับมาสเตอร์ใหม่
1. กำหนดมาสเตอร์ใหม่ให้กับสไลด์ทั้งหมดที่เคยขึ้นกับมาสเตอร์ที่เลือก
1. คืนค่า [MasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) ที่สร้างใหม่

ตัวอย่างต่อไปนี้ใช้ธีมภายนอกกับสไลด์ที่ขึ้นกับมาสเตอร์แรกและบันทึกการนำเสนอ:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $selectedMaster = $presentation->getMasters()->get_Item(0);
    $themedMaster = $selectedMaster->applyExternalThemeToDependingSlides("corporate-theme.thmx");

    echo "Created master: " . java_values($themedMaster->getName()) . PHP_EOL;

    $presentation->save("presentation-with-external-theme.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

ธีมที่ไม่ถูกต้อง, เสียหรือไม่รองรับอาจทำให้เกิด [PptxReadException](https://reference.aspose.com/slides/php-java/aspose.slides/pptxreadexception/)。ตรวจสอบพาธที่ผู้ใช้ใส่, จัดการความล้มเหลวของการเข้าถึงไฟล์ระบบ, และบันทึกการนำเสนอหลังจากธีมถูกใช้สำเร็จเท่านั้น

เฉพาะสไลด์ที่ขึ้นกับมาสเตอร์ที่เลือกเท่านั้นที่ถูกกำหนดใหม่ สไลด์ที่เชื่อมกับมาสเตอร์อื่นจะคงมาสเตอร์และธีมเดิมไว้ การเติมสี, ฟอนต์, การเติม, เส้น, พื้นหลังและเอฟเฟกต์ที่รับรู้ธีมจะถูกแก้ไขตามธีมภายนอก สี, ฟอนต์, การเติมและการจัดรูปแบบโดยตรงอาจคงเดิม การแทนที่ในระดับเลเอาต์หรือสไลด์ก็อาจมีอิทธิพลเหนือค่าที่สืบทอดจากมาสเตอร์ใหม่ได้

ธีมอาจอ้างอิงฟอนต์ที่ไม่มีในสภาพแวดล้อมรันไทม์ เพื่อให้การเรนเดอร์และการส่งออกสอดคล้อง ให้ติดตั้งฟอนต์ที่ต้องการ, ให้บริการผ่าน [custom font sources](/slides/th/php-java/custom-font/), หรือกำหนด [font substitution](/slides/th/php-java/font-substitution/)

นี่คือเวิร์กโฟลว์ระดับมาสเตอร์โดยตรง: เมธอดรับพาธไฟล์ `.thmx` และไม่ต้องสร้างการแทนที่ธีมระดับสไลด์หรือเลเอาต์ด้วยตนเอง

### **ใช้ธีมภายนอกที่แตกต่างกันในการนำเสนอหลายมาสเตอร์**

เมื่อไม่รู้มาสเตอร์ที่ต้องการล่วงหน้า ให้ดึงมาสเตอร์จากสไลด์ตัวแทนผ่าน [Slide::getLayoutSlide](https://reference.aspose.com/slides/php-java/aspose.slides/slide/) และ [LayoutSlide::getMasterSlide](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslide/)。เก็บอ้างอิงมาสเตอร์ดั้งเดิมก่อนใช้ธีมใด ๆ เพราะแต่ละครั้งที่เรียกจะสร้างมาสเตอร์ใหม่ในงานนำเสนอ

ตัวอย่างต่อไปนี้ใช้สไลด์จากสองส่วนเพื่อหามาสเตอร์ของพวกมันและใช้ธีมภายนอกที่แตกต่างกันกับแต่ละกลุ่ม:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (java_values($presentation->getSlides()->size()) < 5) {
        echo "The presentation does not contain the expected representative slides." . PHP_EOL;
    } else {
        $firstGroupMaster = $presentation->getSlides()->get_Item(0)->getLayoutSlide()->getMasterSlide();
        $secondGroupMaster = $presentation->getSlides()->get_Item(4)->getLayoutSlide()->getMasterSlide();

        if (java_values($firstGroupMaster->getSlideId()) === java_values($secondGroupMaster->getSlideId())) {
            echo "The representative slides use the same master." . PHP_EOL;
        } else {
            $firstThemedMaster = $firstGroupMaster->applyExternalThemeToDependingSlides("blue-theme.thmx");
            $secondThemedMaster = $secondGroupMaster->applyExternalThemeToDependingSlides("green-theme.thmx");

            echo "First themed master: " . java_values($firstThemedMaster->getName()) . PHP_EOL;
            echo "Second themed master: " . java_values($secondThemedMaster->getName()) . PHP_EOL;

            $presentation->save("multi-master-with-external-themes.pptx", SaveFormat::Pptx);
        }
    }
} finally {
    $presentation->dispose();
}
```

การเรียกครั้งแรกมีผลต่อสไลด์ที่ขึ้นกับ `$firstGroupMaster` เท่านั้น, การเรียกครั้งที่สองมีผลต่อสไลด์ที่ขึ้นกับ `$secondGroupMaster` เท่านั้น สไลด์ที่อยู่ภายใต้มาสเตอร์อื่นจะไม่ถูกจัดสไตล์ใหม่

### **รักษาธีมต้นทางเมื่อนำสไลด์ไปยังงานนำเข้าอื่น**

หากต้องการย้ายสไลด์ไปยังการนำเสนออื่นและรักษาการออกแบบเดิม ให้คัดลอกมาสเตอร์ต้นทางไปยังการนำเสนอเป้าหมายด้วย [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) แล้วคัดลอกสไลด์ด้วย [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/) พร้อมมาสเตอร์ที่คัดลอก นั่นจะพิมพ์มาสเตอร์, เลเอาต์, และธีมที่เชื่อมโยงมาด้วยกัน

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $sourceSlide = $source->getSlides()->get_Item(0);

        $sourceMaster = $sourceSlide->getLayoutSlide()->getMasterSlide();
        $clonedMaster = $target->getMasters()->addClone($sourceMaster);

        $target->getSlides()->addClone($sourceSlide, $clonedMaster, true);

        $target->save("theme-preserved.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

นี่เป็นเวิร์กโฟลว์ที่แนะนำเมื่อสไลด์ต้นทางต้องแสดงผลแบบเดียวกันในปลายทาง การคัดลอกเนื้อหาไปยังมาสเตอร์ปลายทางที่ไม่เกี่ยวข้องอาจทำให้สี, ฟอนต์, พื้นหลังและเอฟเฟกต์ที่ขับเคลื่อนด้วยธีมเปลี่ยนไป

### **ใช้ค่าธีมกับสไลด์ที่มีอยู่แล้ว**

หากสไลด์เป้าหมายต้องคงอยู่บนมาสเตอร์และเลเอาต์ปัจจุบัน ให้เริ่มการแทนที่ระดับสไลด์จากธีมต้นทาง เมธอด [OverrideTheme::initColorSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/), [OverrideTheme::initFontSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/), และ [OverrideTheme::initFormatSchemeFrom](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/) คัดลอกสามส่วนประกอบหลักของธีมไปยังการแทนที่

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);

        $overrideTheme = $targetSlide->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-slide.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

การทำเช่นนี้จะเปลี่ยนธีมที่สไลด์นั้นใช้โดยไม่กระทบต่อธีมที่สืบทอดจากสไลด์อื่น ๆ เพื่อเอาการแทนที่โลคัลออกและกลับไปใช้ค่าที่สืบทอด ให้เรียก [OverrideTheme::clear](https://reference.aspose.com/slides/php-java/aspose.slides/overridetheme/)

### **ใช้การแทนที่ธีมกับเลเอาต์**

การแทนที่ระดับเลเอาต์จะมีผลกับสไลด์ที่ใช้เลเอาต์นั้น เว้นแต่สไลด์ใดสไลด์หนึ่งจะมีการแทนที่ของตนเอง วิธีการเริ่มต้นเดียวกันสามารถใช้ได้ผ่าน [LayoutSlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/layoutslidethememanager/):

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$source = new Presentation("source-theme.pptx");
try {
    $target = new Presentation("target.pptx");
    try {
        $targetSlide = $target->getSlides()->get_Item(0);
        
        $overrideTheme = $targetSlide->getLayoutSlide()->getThemeManager()->getOverrideTheme();
        $overrideTheme->initColorSchemeFrom($source->getMasterTheme()->getColorScheme());
        $overrideTheme->initFontSchemeFrom($source->getMasterTheme()->getFontScheme());
        $overrideTheme->initFormatSchemeFrom($source->getMasterTheme()->getFormatScheme());

        $target->save("theme-applied-to-layout.pptx", SaveFormat::Pptx);
    } finally {
        $target->dispose();
    }
} finally {
    $source->dispose();
}
```

ใช้ธีมระดับมาสเตอร์หรือการนำเสนอเมื่อหลายเลเอาต์และสไลด์ควรแชร์การออกแบบฐานเดียวกัน ใช้การแทนที่ระดับเลเอาต์เมื่อครอบครัวเลเอาต์หนึ่งต้องการสไตล์ที่ต่างออกไป และใช้การแทนที่ระดับสไลด์เฉพาะกรณีพิเศษ การแทนที่ระดับสไลด์มากเกินไปทำให้การเปลี่ยนธีมทั่วโลกในภายหลังทำนายได้ยาก

## **อัปเดตสไตล์พื้นหลังของธีม**

การเติมพื้นหลังของธีมจะจัดเก็บใน [FormatScheme::getBackgroundFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/)。PowerPoint สามารถแสดงตัวเลือกพื้นหลังได้มากกว่าจำนวนการกำหนดการเติมที่จัดเก็บจริงในคอลเลกชันนี้ เพราะ UI สามารถผสานการเติมธีมกับสีธีมและอ้างอิงสไตล์อื่น ๆ

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

ก่อนใช้สไตล์พื้นหลัง ให้ตรวจสอบคอลเลกชันที่จัดเก็บและค่า [Background::getStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/background/) ปัจจุบัน ดัชนีสไตล์ `0` หมายถึงไม่มีการเติมธีม; ค่าบวกเป็นอ้างอิงสไตล์พื้นหลังธีม นี่แตกต่างจากการอ้างอิงดัชนีของคอลเลกชัน PHP โดยตรงที่ `get_Item(0)` หมายถึงรายการแรกที่จัดเก็บ อย่าสรุปว่าการนำเสนอทุกไฟล์มีจำนวนสไตล์การเติมพื้นหลังเท่ากัน

ตัวอย่างต่อไปนี้รายงานจำนวนการเติมพื้นหลังที่มีอยู่, กำหนดอ้างอิงพื้นหลังธีมให้กับมาสเตอร์แรก, แล้วบันทึกการนำเสนอ:

```php
use aspose\slides\BackgroundType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("input.pptx");
try {
    $backgroundStyleCount = java_values($presentation->getMasterTheme()->getFormatScheme()->getBackgroundFillStyles()->size());
    echo "Background fill styles: " . $backgroundStyleCount . PHP_EOL;
    if ($backgroundStyleCount === 0) {
        throw new RuntimeException("The presentation theme does not contain background fill styles.");
    }

    $masterSlide = $presentation->getMasters()->get_Item(0);
    $masterSlide->getBackground()->setType(BackgroundType::Themed);
    $masterSlide->getBackground()->setStyleIndex(1);

    $presentation->save("theme-background.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

ผลลัพธ์ที่มองเห็นขึ้นอยู่กับรายการธีมที่มาสเตอร์อ้างอิงและการแทนที่พื้นหลังระดับเลเอาต์หรือสไลด์ หากสไลด์ใช้พื้นหลังของตนเอง การเปลี่ยนพื้นหลังมาสเตอร์อย่างเดียวอาจไม่ทำให้สไลด์นั้นเปลี่ยน ใช้ [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) เมื่อคุณต้องการทราบพื้นหลังสุดท้ายหลังจากการสืบทอด

{{% alert color="warning" title="คำเตือน" %}}

อย่าใช้ดัชนีสไตล์เป็นดัชนีคอลเลกชันที่เริ่มจากศูนย์ รวมทั้งหลีกเลี่ยงการกำหนดค่าตัวเลขสไตล์จากไฟล์หนึ่งและสันนิษฐานว่ามีลักษณะเดียวกันในไฟล์อื่น; คำจำกัดความสไตล์ของธีมเป็นแบบเฉพาะการนำเสนอ

{{% /alert %}}

{{% alert color="info" title="เคล็ดลับ" %}}

สำหรับการจัดรูปแบบพื้นหลังโดยตรงและการสืบทอดพื้นหลัง ดูที่ [Presentation Background](/slides/th/php-java/presentation-background/)

{{% /alert %}}

## **อัปเดตเอฟเฟกต์ของธีม**

โครงการฟอร์แมตของธีมมีคอลเลกชันการเติม, เส้น, และเอฟเฟกต์แยกกันที่เปิดเผยผ่าน [FormatScheme::getFillStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/), [FormatScheme::getLineStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/), และ [FormatScheme::getEffectStyles](https://reference.aspose.com/slides/php-java/aspose.slides/formatscheme/)。ธีม Office ปกติมักมีสามรายการสไตล์หลักที่สื่อภาพเป็นแบบ Subtle, Moderate, และ Intense, แต่ควรตรวจสอบแต่ละคอลเลกชันแทนการสันนิษฐานว่าจำนวนคงที่

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

เมื่อเข้าถึงคอลเลกชันเหล่านี้ใน PHP ดัชนีคอลเลกชันเริ่มจาก 0: `get_Item(0)` คือสไตล์แรกที่จัดเก็บ, `get_Item(2)` คือสไตล์ที่สาม การอ้างอิงสไตล์ของรูปร่างเป็นแนวคิดแยกต่างหากที่เปิดเผยผ่าน [ShapeStyle](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/)。การแก้ไขสไตล์ธีมจะมีผลต่อรูปร่างที่อ้างอิงสไตล์นั้น; รูปร่างที่มีการจัดรูปแบบโดยตรงอาจคงเดิม

ตัวอย่างต่อไปนี้ตรวจสอบว่ามีรายการสไตล์ที่ต้องการหรือไม่, เปลี่ยนสไตล์เส้นแรก, เปลี่ยนสไตล์เติมที่สาม, เปิดใช้งานเงานอกในสไตล์เอฟเฟกต์ที่สาม, แล้วบันทึกผลลัพธ์:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    $formatScheme = $presentation->getMasterTheme()->getFormatScheme();
    if (java_values($formatScheme->getLineStyles()->size()) < 1 || java_values($formatScheme->getFillStyles()->size()) < 3 || java_values($formatScheme->getEffectStyles()->size()) < 3) {
        throw new RuntimeException("The theme does not contain the style entries required by this example.");
    }

    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->setFillType(FillType::Solid);
    $formatScheme->getLineStyles()->get_Item(0)->getFillFormat()->getSolidFillColor()->setColor(java("java.awt.Color")->RED);
    $formatScheme->getFillStyles()->get_Item(2)->setFillType(FillType::Solid);
    $formatScheme->getFillStyles()->get_Item(2)->getSolidFillColor()->setColor(new Java("java.awt.Color", 34, 139, 34));
    $effectFormat = $formatScheme->getEffectStyles()->get_Item(2)->getEffectFormat();
    $effectFormat->enableOuterShadowEffect();
    $effectFormat->getOuterShadowEffect()->setDistance(10.0);

    $presentation->save("theme-effects.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

สำหรับรูปร่างที่อ้างอิงช่องเหล่านี้ สไตล์เส้นธีมแรกจะเป็นสีแดง, สไตล์เติมธีมที่สามจะเป็นสีเขียวฝิ่นทึบ, และสไตล์เอฟเฟกต์ที่สามจะได้รับเงานอกระยะ 10 จุด ผลลัพธ์ภาพจริงยังคงขึ้นอยู่กับว่ารูปร่างอ้างอิงช่องสไตล์ใดและการจัดรูปแบบโดยตรงอาจแทนที่ธีมหรือไม่

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **เลือกสไตล์การเติมและเส้นของธีมสำหรับรูปร่าง**

รูปร่างสามารถเลือกการเติมและเส้นขอบแยกกันผ่าน [ShapeStyle::setFillStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setFillStyleIndex) และ [ShapeStyle::setLineStyleIndex](https://reference.aspose.com/slides/php-java/aspose.slides/shapestyle/#setLineStyleIndex)。สำหรับเมธอดใดเมธอดหนึ่ง ดัชนี `1` เลือกรายการแรกในคอลเลกชันธีมที่สอดคล้อง (`get_Item(0)`), ดัชนี `2` เลือกรายการที่สอง (`get_Item(1)`)

ตัวอย่างต่อไปนี้ตั้งค่าสองสไตล์เติม (ทองและฟ้าอากาศ) และสองสไตล์เส้น (สีน้ำเงินเข้ม 6 pt และสีแดงเข้ม 12 pt) ในธีมเริ่มต้นของการนำเสนอใหม่ แล้วบันทึกสไลด์ในสามขั้นตอนเพื่อให้คุณเปรียบเทียบผลลัพธ์ใน PowerPoint

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $styles = $presentation->getMasterTheme()->getFormatScheme();

    $goldFill = $styles->getFillStyles()->get_Item(0);
    $goldFill->setFillType(FillType::Solid);
    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 255, 215, 0));
    $blueFill = $styles->getFillStyles()->get_Item(1);
    $blueFill->setFillType(FillType::Solid);
    $blueFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 135, 206, 235));

    $thinLine = $styles->getLineStyles()->get_Item(0);
    $thinLine->getFillFormat()->setFillType(FillType::Solid);
    $thinLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 0, 0, 139));
    $thinLine->setWidth(6);
    $thickLine = $styles->getLineStyles()->get_Item(1);
    $thickLine->getFillFormat()->setFillType(FillType::Solid);
    $thickLine->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 139, 0, 0));
    $thickLine->setWidth(12);

    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();
    $left = $shapes->addAutoShape(ShapeType::Rectangle, 100, 205, 200, 130);
    $right = $shapes->addAutoShape(ShapeType::Rectangle, 420, 205, 200, 130);
    $left->getShapeStyle()->setFillStyleIndex(1);
    $right->getShapeStyle()->setFillStyleIndex(2);
    $left->getShapeStyle()->setLineStyleIndex(1);
    $right->getShapeStyle()->setLineStyleIndex(1);
    $presentation->save("01-initial.pptx", SaveFormat::Pptx);

    $right->getShapeStyle()->setLineStyleIndex(2);
    $presentation->save("02-line-changed.pptx", SaveFormat::Pptx);

    $goldFill->getSolidFillColor()->setColor(new Java("java.awt.Color", 46, 139, 87));
    $presentation->save("03-theme-changed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| สไตล์เริ่มต้น | เปลี่ยนเส้นขอบขวา | แก้ไขสไตล์เติมธีมแรก |
|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) |

การเลือกสไตล์เส้นที่ต่างกันจะเปลี่ยนเฉพาะเส้นขอบของสี่เหลี่ยมขวา การแก้ไขสไตล์เติมแรกจะอัปเดตทุกรูปร่างที่ใช้สไตล์นั้น ที่นี่สี่เหลี่ยมซ้ายจะเปลี่ยนเป็นสีเขียว

บนรูปร่างที่มีอยู่แล้ว สีเติมโลคัล, สีเส้น, หรือความหนาของเส้นอาจแทนที่ส่วนของสไตล์ธีม หากการเปลี่ยนดัชนีสไตล์ไม่มีผลให้มองเห็น ให้ตรวจสอบ [การจัดรูปแบบโดยตรง](/slides/th/php-java/shape-formatting/) ของรูปร่าง

## **ตรวจสอบว่าการเติมแบบทึบที่มีผลใช้สีธีมหรือไม่**

การเติมอาจถูกจัดเก็บโดยตรงบนวัตถุหรือสืบทอดจากย่อหน้า, เลเอาต์, มาสเตอร์, สไตล์ธีม, หรือระดับการจัดรูปแบบอื่น ๆ ให้เรียก [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) เพื่อแกะรอยลำดับนั้นเป็นข้อมูลการเติมที่ไม่เปลี่ยนแปลงได้แรก ตรวจสอบผลลัพธ์ของ `getFillType` ก่อน หากผลลัพธ์คือ `FillType::Solid` ให้อ่านคุณสมบัติการเติมแบบทึบ

สำหรับการเติมแบบทึบ, `getSolidFillColor` คืนค่า RGB ที่เรนเดอร์สุดท้ายหลังจากสืบทอด, การค้นหาธีม, และการแปลงสี `getSolidFillSchemeColor` คืนค่าช่อง [SchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/schemecolor/) เช่น `Text1` หรือ `Accent6` ค่า `SchemeColor::NotDefined` หมายความว่าการเติมแบบทึบที่มีผลไม่ได้อิงจากสีสคีม ในเวิร์กโฟลว์ที่การเติมเป็นสีธีมหรือสี RGB โดยตรง ค่าดังกล่าวบ่งบอกการเติมแบบ RGB โดยตรง

อย่าใช้ค่า [ColorFormat::getSchemeColor](https://reference.aspose.com/slides/php-java/aspose.slides/colorformat/) ในระดับโลคัลเพียงอย่างเดียวเพื่อจำแนกการเติม ตัวอย่างเช่น ส่วนข้อความอาจไม่มีการกำหนดสคีมสีในระดับโลคัล จึงค่า `NotDefined` แต่การเติมที่มีผลสืบทอดอาจอิงสีธีมและแก้เป็น `Text1` หรือ `Accent6` ในทางกลับกัน `getSolidFillSchemeColor` บอกว่าช่องสคีมใดสร้างสีที่มีผล แต่ไม่ได้บอกว่าช่องนั้นมาจากวัตถุ, ย่อหน้า, เลเอาต์, มาสเตอร์ หรือระดับอื่น

ตัวอย่างต่อไปนี้โหลดการนำเสนอ, ตรวจสอบการเติมของรูปร่างและส่วนข้อความ, พิมพ์ค่า RGB สุดท้ายและสคีมสีที่สัมพันธ์, แล้วระบุการเติมแบบทึบที่ไม่ติดตามการเปลี่ยนสีธีม:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SchemeColor;

$auditFill = function (string $objectName, $localFill): void {
    $effectiveFill = $localFill->getEffective();

    if (java_values($effectiveFill->getFillType()) != FillType::Solid) {
        echo $objectName . ": fill type = " . java_values($effectiveFill->getFillType()) . "; not a solid fill." . PHP_EOL;
        return;
    }

    $rgb = $effectiveFill->getSolidFillColor();
    $effectiveSchemeColor = java_values($effectiveFill->getSolidFillSchemeColor());
    $localSchemeColor = java_values($localFill->getSolidFillColor()->getSchemeColor());

    echo sprintf("%s: RGB = #%02X%02X%02X", $objectName, java_values($rgb->getRed()), java_values($rgb->getGreen()), java_values($rgb->getBlue())) . PHP_EOL;
    echo $objectName . ": local scheme = " . $localSchemeColor . ", effective scheme = " . $effectiveSchemeColor . PHP_EOL;

    if ($effectiveSchemeColor == SchemeColor::NotDefined) {
        echo $objectName . ": direct RGB or another non-scheme fill; audit as theme-independent." . PHP_EOL;
    } else {
        echo $objectName . ": theme-dependent through " . $effectiveSchemeColor . "." . PHP_EOL;
    }
};

$autoShapeClass = new JavaClass("com.aspose.slides.AutoShape");
$presentation = new Presentation("input.pptx");
try {
    $slideCount = java_values($presentation->getSlides()->size());
    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);

        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            $shapeName = "Slide " . ($slideIndex + 1) . ", shape " . ($shapeIndex + 1);
            $auditFill($shapeName, $shape->getFillFormat());

            if (java_instanceof($shape, $autoShapeClass)) {
                $paragraphCount = java_values($shape->getTextFrame()->getParagraphs()->getCount());
                for ($paragraphIndex = 0; $paragraphIndex < $paragraphCount; $paragraphIndex++) {
                    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item($paragraphIndex);

                    $portionCount = java_values($paragraph->getPortions()->getCount());
                    for ($portionIndex = 0; $portionIndex < $portionCount; $portionIndex++) {
                        $portion = $paragraph->getPortions()->get_Item($portionIndex);
                        $portionName = $shapeName . ", paragraph " . ($paragraphIndex + 1) . ", portion " . ($portionIndex + 1);
                        $auditFill($portionName, $portion->getPortionFormat()->getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

สาขา `NotDefined` ให้รายการตรวจสอบการเติมแบบทึบที่ไม่ตอบสนองต่อการเปลี่ยนสคีมสีของธีม ตรวจสอบวัตถุเหล่านั้นเมื่อการนำเสนอจำเป็นต้องสอดคล้องกับพาเลตแบรนด์ใหม่ ค่า RGB ที่รายงานยังคงแสดงลักษณะปัจจุบัน ในขณะที่ค่าสคีมอธิบายว่าการแสดงผลนั้นเชื่อมต่อกับธีมหรือไม่

อ็อบเจกต์ที่มีค่าแบบมีผลเป็นสแนปช็อต หลังจากเปลี่ยนธีมการนำเสนอ, การแทนที่ธีม, หรือการจัดรูปแบบที่สืบทอดใด ๆ ให้เรียก `getEffective` อีกครั้งและอ่านข้อมูลการเติมที่มีผลใหม่ก่อนทำการเปรียบเทียบหรือรายงานสี

## **อ่านค่าธีมที่มีผล**

อ็อบเจกต์ธีมดิบบอกว่ามีการกำหนดอะไรที่ระดับนั้น ค่าที่มีผลบอกว่าหน่วยสไลด์หรือรูปร่างใช้อะไรจริงหลังจากสืบทอดและการแทนที่แบบโลคัล สำหรับสไลด์ ให้เรียก [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) สำหรับพื้นหลัง ใช้ [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/), และสำหรับการเติมใช้ [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/)

ตัวอย่างต่อไปนี้อ่านธีมที่มีผล, พื้นหลัง, และการเติมของรูปร่างแรกจากสไลด์:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $effectiveTheme = $slide->getThemeManager()->createThemeEffective();
    $effectiveBackground = $slide->getBackground()->getEffective();

    echo "Effective major Latin font: " . $effectiveTheme->getFontScheme()->getMajor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective minor Latin font: " . $effectiveTheme->getFontScheme()->getMinor()->getLatinFont()->getFontName() . PHP_EOL;
    echo "Effective background fill type: " . java_values($effectiveBackground->getFillFormat()->getFillType()) . PHP_EOL;

    if (java_values($slide->getShapes()->size()) > 0) {
        $effectiveFill = $slide->getShapes()->get_Item(0)->getFillFormat()->getEffective();
        echo "First shape effective fill type: " . java_values($effectiveFill->getFillType()) . PHP_EOL;
        if (java_values($effectiveFill->getFillType()) == FillType::Solid) {
            $effectiveColor = $effectiveFill->getSolidFillColor();
            echo sprintf("First shape effective fill color: A=%d, R=%d, G=%d, B=%d", java_values($effectiveColor->getAlpha()), java_values($effectiveColor->getRed()), java_values($effectiveColor->getGreen()), java_values($effectiveColor->getBlue())) . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

ใช้ข้อมูลที่มีผลสำหรับการวินิจฉัยการเรนเดอร์, การตรวจสอบความถูกต้อง, และการเปรียบเทียบ หากคุณตรวจสอบเฉพาะ [Presentation::getMasterTheme](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) อาจพลาดการแทนที่ของมาสเตอร์, เลเอาต์, สไลด์, หรือรูปร่างที่เปลี่ยนลักษณะสุดท้าย

## **FAQ**

**การใช้ธีมภายนอกจะส่งผลต่อสไลด์ทุกสไลด์ในการนำเสนอหรือไม่?**

ไม่. [MasterSlide::applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/php-java/aspose.slides/masterslide/) จะกำหนดใหม่เฉพาะสไลด์ที่ขึ้นกับมาสเตอร์ที่เลือก สไลด์ที่ใช้มาสเตอร์อื่นจะคงธีมเดิม

**ฉันสามารถใช้ธีมกับสไลด์เดียวโดยไม่เปลี่ยนมาสเตอร์ได้หรือไม่?**

ได้. ใช้ [SlideThemeManager](https://reference.aspose.com/slides/php-java/aspose.slides/slidethememanager/) ของสไลด์และเริ่มต้นการแทนที่ธีมของมัน การเปลี่ยนแปลงจะอยู่เฉพาะสไลด์นั้น; สไลด์อื่นจะยังคงสืบทอดธีมเดิม

**วิธีที่ปลอดภัยที่สุดในการนำธีมจากการนำเสนอหนึ่งไปยังอีกการนำเสนอคืออะไร?**

เมื่อนำสไลด์และรักษาการออกแบบต้นทาง ให้คัดลอกมาสเตอร์ต้นทางไปยังปลายทางและคัดลอกสไลด์พร้อมมาสเตอร์นั้นโดยใช้ [MasterSlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/masterslidecollection/) และ [SlideCollection::addClone](https://reference.aspose.com/slides/php-java/aspose.slides/slidecollection/) วิธีนี้จะเก็บมาสเตอร์, เลเอาต์, และธีมไว้ด้วยกัน

**ฉันจะดูค่าสำเร็จหลังการสืบทอดและการแทนที่ได้อย่างไร?**

ใช้ [BaseOverrideThemeManager::createThemeEffective](https://reference.aspose.com/slides/php-java/aspose.slides/baseoverridethememanager/) สำหรับสไลด์หรือธีมเลเอาต์และเมธอดข้อมูลที่มีผลที่สอดคล้องสำหรับอ็อบเจกต์ฟอร์แมตเช่น [Background::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/background/) และ [FillFormat::getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/fillformat/) API เหล่านี้คืนค่าที่แก้ไขแล้วหลังจากการสืบทอดและการแทนที่ถูกนำไปใช้  