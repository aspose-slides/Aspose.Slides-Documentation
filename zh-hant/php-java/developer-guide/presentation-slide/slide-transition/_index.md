---
title: 使用 PHP 管理簡報中的投影片過渡
linktitle: 投影片過渡
type: docs
weight: 80
url: /zh-hant/php-java/slide-transition/
keywords:
- 投影片過渡
- 新增投影片過渡
- 套用投影片過渡
- 進階投影片過渡
- Morph 過渡
- 過渡類型
- 過渡效果
- PowerPoint
- OpenDocument
- 簡報
- PHP
- Aspose.Slides
description: "使用 Aspose.Slides for PHP via Java 套用投影片過渡、設定自動投影片前進，並自訂 Morph 及其他過渡效果。"
---
## **概觀**

投影片過渡控制在投影片放映過程中投影片的顯示方式。 使用 Aspose.Slides for PHP via Java，您可以為每張投影片選擇過渡效果、設定以滑鼠點擊或計時器方式前進，並調整特定效果的選項。 本文以 PHP 範例說明如何套用過渡、設定精確的過渡持續時間、管理投影片計時，並在兩張投影片之間建立 Morph 過渡。 範例還示範如何將設定保存為 PPTX 檔案。

## **新增投影片過渡**

若要套用過渡，使用 [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) 類別載入簡報，並透過 [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) 取得投影片的過渡設定。 使用 [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) 並傳入來自 [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) 列舉的值，然後儲存簡報。

以下範例將 Circle 過渡套用於第一張投影片，將 Comb 過渡套用於第二張。 請使用至少包含兩張投影片的 `input.pptx` 檔案。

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

## **輪轉過渡**

[setSpokes](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/#setSpokes) 方法控制有多少個徑向區段揭露目標投影片。 使用 [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) 從 [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) 中選取 Wheel，然後呼叫 [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) 取得 [WheelTransition](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/) 設定。

範例建立兩組相同的投影片。 每組以黑色投影片開始，最後以金色矩形覆蓋的投影片結束。 第 2 張投影片使用一根輻條，第 4 張使用八根。 兩者皆使用相同的慢速，透過 [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) 設定，並以 [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) 設定明確的 8,000 毫秒持續時間。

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

在 PowerPoint 中開啟已儲存的簡報並啟動投影片放映。 從第 1 張投影片前進至第 2 張，即可看到單一順時針掃過。 然後從第 3 張投影片前進至第 4 張，即可看到八個徑向區段同時揭露相同的矩形。

## **設定 Flythrough 方向與彈跳**

在目標投影片上，先以 `TransitionType::Flythrough` 呼叫 [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType)，再呼叫 [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) 取得 [FlyThroughTransition](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/) 設定。 所選類型決定可用的設定。 將 [TransitionInOutDirectionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitioninoutdirectiontype/) 中的 `In` 或 `Out` 傳給 [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setDirection) 以選擇移動方向。 將 `true` 傳給 [setBounce](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setBounce) 以在移動時加入彈跳。

範例建立一張含矩形的投影片與一張含圓形的投影片，然後複製該對。 兩個過渡皆使用內向方向且持續兩秒。 只有第二個加入彈跳。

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

在 PowerPoint 中開啟 `flythrough.pptx` 並按 **F5** 開始投影片放映。 從第 1 張投影片前進至第 2 張，可看到沒有彈跳的移動；再從第 3 張投影片前進至第 4 張，可看到有彈跳的移動。 靜態投影片影像僅顯示形狀的靜止狀態。

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **使用 Reveal 過渡的淡入黑色效果**

將目標投影片的過渡類型設定為 Reveal，然後在其 [RevealTransition](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/) 設定上呼叫 [setThroughBlack](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/#setThroughBlack)。 範例建立一張青綠色的來源投影片與一張珊瑚色的目標投影片，然後將兩者複製。 每組使用相同的兩秒 Reveal 過渡。 只有第二組會淡入黑色。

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

在 PowerPoint 中開啟已儲存的簡報並啟動投影片放映。 從第 1 張投影片前進至第 2 張，可看到青綠色直接淡入珊瑚色。 然後從第 3 張投影片前進至第 4 張，畫面會短暫暗至近乎黑色，再出現珊瑚色投影片。 兩張投影片仍保留原始的背景顏色。

下方的列顯示每半秒的 PowerPoint 畫面。 比較每列的中間畫格即可看出效果。

![PowerPoint playback with fade through black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **新增進階投影片過渡**

您可以設定投影片在畫面上停留多久，以及是否以滑鼠點擊方式前進投影片放映。 以下方法可控制此行為：

- [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) 允許觀眾點擊滑鼠前進。
- [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) 啟用自動前進。
- [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) 指定自動前進前的延遲時間（毫秒）。

同時啟用點擊與計時前進，讓觀眾可點擊前進或等候計時器。 若只使用計時器，請將 `false` 傳給 [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick)。 延遲時間決定投影片放映何時前進；它不會設定視覺過渡效果的持續時間。

此範例將不同的效果指派給前三張投影片，並分別在 3、5、7 秒後啟用自動前進。 這三張投影片也可透過滑鼠點擊前進。 請使用至少有三張投影片的 `input.pptx` 檔案。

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

若要檢查是否已啟用計時前進，請呼叫 [getAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getAdvanceAfter)。 只有延遲值並不代表計時器已啟動。

下一個範例開啟上述已儲存的檔案，報告每個已啟用的計時器，並對延遲超過兩秒的投影片停用自動前進。 同時為這些投影片啟用滑鼠點擊，並儲存更新後的設定。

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

## **精確控制過渡時間**

使用 [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) 以毫秒為單位指定過渡效果的精確長度。 投影片的 [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) 方法會透過 [SlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/) 透露這些設定：

| 方法 | 目的 |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) | 設定過渡效果本身的持續時間（毫秒）。 |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | 設定投影片自動前進前的延遲時間（毫秒）。 請將 `true` 傳給 [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) 以啟動此計時器。 |
| [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) | 從 [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) 中選取預先定義的速度類別：Slow、Medium 或 Fast。 當未指定精確持續時間時使用。 |

[setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) 只控制過渡效果；它不決定投影片停留的時間。 請分別設定自動前進的延遲。 若未設定明確的持續時間，Aspose.Slides 會根據過渡類型與 [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) 的值自行決定效果持續時間。

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750-ms transition duration and 5,000-ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*此共用範例為每張投影片設定 750 毫秒的 Fade 過渡，並分別在 5,000 毫秒時啟動自動前進。 過渡持續時間控制效果；前進時間控制何時離開投影片。 這些條形圖為示意設定，非測量後的合併時間軸。*
<!-- visual-explanation:slide-transition:end -->

### **將相同持續時間套用至每張投影片**

為了保持節奏一致，將相同的效果與精確持續時間套用至每張投影片。 此範例載入 `input.pptx`，從 [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) 中選取 Fade，並將每個過渡的持續時間設為 750 毫秒。 同時在 5,000 毫秒後啟用自動前進，且停用滑鼠點擊前進，最後將結果儲存為 PPTX。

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

        // 配置自動前進，與效果持續時間獨立。
        $transition->setAdvanceAfter(true);
        $transition->setAdvanceAfterTime(5000);
        $transition->setAdvanceOnClick(false);
    }

    $presentation->save("precise-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **為單一投影片設定不同持續時間**

不同的投影片可以使用不同的效果持續時間。例如，為標題投影片使用較短的過渡，為章節介紹使用較長的過渡。 此範例將第一張投影片設定為 500 毫秒，第二張設定為 1,200 毫秒。 請使用至少包含兩張投影片的 `input.pptx`。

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

### **將過渡與動畫輸出協同**

在製作 [animated GIF](/slides/zh-hant/php-java/convert-powerpoint-to-animated-gif/)、[HTML5 簡報](/slides/zh-hant/php-java/export-to-html5/) 或 [影片](/slides/zh-hant/php-java/convert-powerpoint-to-video/) 時，請先設定精確的過渡持續時間，以符合預期的節奏。例如，在場景之間使用 600 毫秒的淡入，並分別調整每張投影片的前進延遲，以留出旁白或內容的時間。

對於 GIF 與影片，請將輸出幀率與效果持續時間協調：600 毫秒相當於 30 幀每秒下的 18 幀。 在 HTML5 中，請在匯出設定中啟用動畫過渡。 檢查所選匯出格式支援的效果與時間選項，並預覽輸出以確認同步。

### **讀取既有的過渡持續時間**

在修改過渡之前呼叫 [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getDuration) 以判斷是否已儲存明確值。 `-1` 表示未設定明確持續時間；非負值則表示以毫秒為單位的已儲存持續時間。 未設定的值並非計算出的播放持續時間：Aspose.Slides 會根據過渡類型與 [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) 的值來決定該持續時間。 設定過渡類型可能會初始化持續時間，請先檢查原始設定。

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

## **Morph 過渡**

Morph 過渡會在連續投影片之間動畫化物件的變化。 若要建立簡單的 Morph 效果，請複製一張投影片，於副本上移動或調整物件大小，然後將 Morph 過渡套用至第二張投影片。 這會讓對應的物件在原始狀態與變更後狀態之間動畫化。

以下範例建立一張含文字矩形的投影片，複製該投影片，並在副本上變更矩形的位置與大小。 然後在第二張投影片的 [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) 列舉中選取 Morph。 在支援 Morph 的簡報檢視器中開啟已儲存的檔案，即可在投影片放映時看到效果。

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

## **Morph 過渡類型**

[TransitionMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/) 列舉控制 Morph 匹配與動畫內容的方式：

- [ByObject](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByObject) 將每個形狀視為完整的物件。
- [ByWord](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByWord) 盡可能以單字為單位動畫文字。
- [ByChar](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByChar) 盡可能以字元為單位動畫文字。

使用 [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) 選取 Morph，然後存取 [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue)。 取得的值會返回一個 [MorphTransition](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/) 物件，透過其 [setMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/#setMorphType) 方法選擇匹配模式。

此範例開啟前一節建立的簡報，並將第二張投影片設定為以單字為單位的 Morph 動畫。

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

## **設定過渡效果**

某些過渡會暴露額外選項，如方向或是否從黑色螢幕開始。 可用的選項取決於使用 [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) 所選的過渡。 請先設定類型，然後使用 [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) 取得對應的過渡物件。

以下範例將 Cut 過渡套用於 `input.pptx` 的第一張投影片。 它透過 [OptionalBlackTransition](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/) 呼叫 [setFromBlack](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/#setFromBlack)，使過渡從黑色螢幕開始。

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

## **常見問題**

**我能控制投影片過渡的播放速度嗎？**

可以。 若需要毫秒為單位的精確效果持續時間，請優先使用 [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration)。 若預先定義的 [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/)（Slow、Medium、Fast）類別足以滿足需求且未設定明確持續時間，請使用 [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed)。 這些設定會獨立控制過渡效果，而不影響自動前進的延遲。

**我可以將音訊附加到過渡並使其循環嗎？**

可以。 使用 [setSound](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSound) 指定內嵌音訊，將 [TransitionSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/transitionsoundmode/) 中的 StartSound 傳給 [setSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundMode)，並以 `true` 呼叫 [setSoundLoop](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundLoop) 啟用循環。 音訊會持續循環，直到投影片放映中的下一個音效事件發生。

**將相同過渡套用至每張投影片的最快方法是什麼？**

遍歷簡報的 [getSlides](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getSlides) 集合，對每張投影片呼叫 [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) 並傳入相同的值。 在同一迴圈中設定任何計時與效果選項，即可確保所有投影片的行為保持一致。

**我如何檢查投影片目前設定的過渡類型？**

對投影片的 [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) 結果呼叫 [getType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getType)。 它會返回 [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) 列舉中的值；若返回 None，表示未套用任何過渡效果。