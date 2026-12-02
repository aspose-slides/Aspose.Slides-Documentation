---
title: 在 PHP 中向簡報新增線條形狀
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/php-java/line/
aliases:
  - /zh-hant/php-java/Line/
keywords:
  - 線條
  - 建立線條
  - 新增線條
  - 純線條
  - 設定線條
  - 自訂線條
  - 虛線樣式
  - 箭頭
  - PowerPoint
  - 簡報
  - PHP
  - Aspose.Slides
description: "在 PHP 中使用 Aspose.Slides for PHP via Java 為 PowerPoint 投影片新增水平線和箭頭。自訂線條寬度、虛線樣式、顏色與箭頭。"
---
## **概觀**

Aspose.Slides for PHP via Java 讓您能在 PowerPoint 投影片上繪製線條並以 PHP 進行格式設定。以下範例使用相同的水平線來說明如何設定其位置與長度，以及其筆劃和箭頭如何改變外觀。

## **建立純線條**

使用 [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) 搭配 [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) 在第一張投影片上繪製線條。該線條距左邊緣 50 點、距上緣 150 點開始。寬度為 300 點且高度為零，使其向右水平延伸。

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

## **建立箭頭形狀的線條**

使用 [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) 為線條設定樣式，並可分別設定其端點。在本範例中，左端以短橢圓標示，右端則以長三角形箭頭指向右側。暗紅色筆劃寬度為 10 點，呈現兩條細條之間夾一條粗條，且採用重複的點劃虛線模式。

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

## **比較箭頭寬度**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) 設定線條的粗細（以點為單位）。在每一端，箭頭樣式決定形狀，長度設定沿線的尺寸，寬度設定橫跨線條的尺寸。[setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) 與 [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) 皆從 [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/) 取得預先定義的相對大小：`Narrow`、`Medium` 或 `Wide`。在您想設定的每一端選取可見的箭頭樣式。若設定為 `None`，寬度設定在該端不會產生可見效果。

此範例繪製四條 6 點的線條，均使用中等長度的三角形箭頭。僅改變箭頭的寬度。最後一條線將窄的起始箭頭與寬的結束箭頭結合。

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

從上到下，PowerPoint 依次顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及一個左側窄箭頭搭配右側寬箭頭。

![四條等厚度的水平線，起始與結束箭頭寬度不同](arrowhead-widths.png)

## **常見問題**

**如何讓線條在形狀移動時保持附著？**

使用 [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) 並 [將端點附著於形狀](/slides/zh-hant/php-java/connector/)。純線條在形狀移動時會保持位置。

**如何讀取線條在繼承主題設定時 PowerPoint 所顯示的格式？**

閱讀 [有效屬性](/slides/zh-hant/php-java/shape-effective-properties/)。對線條格式呼叫 [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) 以讀取解析後的筆劃設定，然後讀取其填充格式以取得解析後的填充設定。

**我可以防止使用者移動或調整線條大小嗎？**

是。使用 [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) 以 [鎖定移動、調整大小或兩者皆是](/slides/zh-hant/php-java/applying-protection-to-presentation/)。