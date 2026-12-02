---
title: 使用 Java 管理簡報中的投影片過渡
linktitle: 投影片過渡
type: docs
weight: 80
url: /zh-hant/java/slide-transition/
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
- Java
- Aspose.Slides
description: "套用投影片過渡、設定自動投影片前進，並使用 Aspose.Slides for Java 自訂 Morph 與其他過渡效果。"
---
## **概述**

投影片過渡效果控制投影片在投影片放映期間的顯示方式。使用 Aspose.Slides for Java，您可以為每張投影片選擇過渡效果、設定以滑鼠點擊或計時器前進，以及調整特定效果的選項。本文使用 Java 範例說明如何套用過渡、設定精確的過渡持續時間、管理投影片計時，並在兩張投影片之間建立 Morph 過渡。範例亦示範如何將設定儲存為 PPTX 檔案。

## **新增投影片過渡**

要套用過渡，先使用 [Presentation](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) 類別載入簡報，並透過 [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) 取得投影片的過渡設定。使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 並傳入來自 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 列舉的值，之後儲存簡報。

以下範例將 Circle 過渡套用至第一張投影片，將 Comb 過渡套用至第二張。請使用至少包含兩張投影片的 `input.pptx` 檔案。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb);

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **輪盤過渡**

[IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) 的 [setSpokes](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/#setSpokes-long-) 方法控制顯示目的投影片的徑向區段數量。先使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 將投影片的過渡類型設定為 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 中的 Wheel，然後透過 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 取得 [IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) 介面。

此範例會建立兩對相同的投影片：先是一張黑色投影片，接著是一張包含金色矩形的投影片。目的投影片的徑向區段數分別為 1 與 8，且皆使用相同的速度（透過 [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) 設定），並透過 [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) 設定明確的 8,000 毫秒持續時間，以便清楚觀察差異。

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    float slideWidth = (float) presentation.getSlideSize().getSize().getWidth();
    float slideHeight = (float) presentation.getSlideSize().getSize().getHeight();

    ISlide blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(BackgroundType.OwnBackground);
    blackSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.BLACK);

    ISlide destinationSlide = presentation.getSlides().addClone(blackSlide);
    IAutoShape rectangle = destinationSlide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(FillType.Solid);
    Color gold = new Color(255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    long[] spokeCounts = { 1, 8 };
    for (int i = 0; i < spokeCounts.length; i++) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(TransitionType.Wheel);
        IWheelTransition wheelTransition = (IWheelTransition) transition.getValue();
        wheelTransition.setSpokes(spokeCounts[i]);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中開啟輸出簡報並執行投影片放映。從投影片 1 前往投影片 2，接著從投影片 3 前往投影片 4。於 PowerPoint 播放時，徑向區段為 1 時會以單一順時針掃描揭示投影片；徑向區段為 8 時則同時以八個徑向區段揭示。目的內容與過渡計時相同，唯一差別在於揭示區段的數量。

## **設定 Flythrough 方向與彈跳**

在目的投影片上，先以 `TransitionType.Flythrough` 呼叫 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-)，再將 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 的結果轉型為 [IFlyThroughTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/)。所選的類型決定可用的設定。將 [TransitionInOutDirectionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitioninoutdirectiontype/) 中的 `In` 或 `Out` 傳入 [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setDirection-int-) 以選擇移動方向。將 `true` 傳入 [setBounce](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setBounce-boolean-) 為移動加入彈跳效果。

此範例建立一張包含矩形的投影片與一張包含圓形的投影片，然後複製該對。兩個過渡皆使用向內方向且持續兩秒，只有第二個加入彈跳效果。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    ISlide destinationWithBounce = presentation.getSlides().addClone(destination);

    for (ISlide slide : new ISlide[] { destination, destinationWithBounce }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Flythrough);
        transition.setDuration(2000);

        IFlyThroughTransition flythrough = (IFlyThroughTransition) transition.getValue();
        flythrough.setDirection(TransitionInOutDirectionType.In);
        flythrough.setBounce(slide == destinationWithBounce);
    }

    presentation.save("flythrough.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中開啟 `flythrough.pptx`，按 **F5** 開始投影片放映。從投影片 1 前往投影片 2 以觀察無彈跳的移動，接著從投影片 3 前往投影片 4 以觀察有彈跳的移動。靜態投影片影像僅顯示形狀靜止時的樣子。

![左側為無彈跳的向內 Flythrough 過渡，右側為有彈跳的向內 Flythrough 過渡。](flythrough-bounce.gif)

## **使用 Reveal 過渡的黑畫面淡入**

將目的投影片的過渡類型設定為 Reveal，然後對其 [IRevealTransition](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/) 設定呼叫 [setThroughBlack](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/#setThroughBlack-boolean-)。此範例建立一張青綠色來源投影片與一張珊瑚色目的投影片，然後將兩者皆複製。每對投影片均使用相同的兩秒 Reveal 過渡，只有第二對會透過黑畫面淡入。

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addClone(source);
    ISlide[] slides = { source, destination };
    Color[] backgrounds = { new Color(0, 128, 128), new Color(255, 127, 80) };
    String[] labels = { "Source", "Destination" };

    for (int i = 0; i < slides.length; i++) {
        ISlide slide = slides[i];
        slide.getBackground().setType(BackgroundType.OwnBackground);
        slide.getBackground().getFillFormat().setFillType(FillType.Solid);
        slide.getBackground().getFillFormat().getSolidFillColor().setColor(backgrounds[i]);

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
        shape.getTextFrame().setText(labels[i]);
        shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    ISlide clonedDestination = presentation.getSlides().addClone(destination);
    for (ISlide slide : new ISlide[] { destination, clonedDestination }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Reveal);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(2000);

        IRevealTransition reveal = (IRevealTransition) transition.getValue();
        reveal.setDirection(TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide == clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中開啟已儲存的簡報並開始投影片放映。從投影片 1 前往投影片 2 可看到青綠色直接淡入珊瑚色。接著從投影片 3 前往投影片 4，畫面會短暫暗至近乎黑色，然後出現珊瑚色投影片。兩張投影片仍保留原本的背景顏色。

以下列示每半秒的 PowerPoint 畫面截圖。比較每列的中間畫格即可看到效果差異。

![上方為未啟用黑畫面淡入的播放，底部為啟用黑畫面淡入的播放。僅底部列會經過近黑畫面。](reveal-through-black.png)

## **新增進階投影片過渡**

您可以設定投影片在螢幕上保留的時間以及是否以滑鼠點擊前進投影片放映。以下方法可控制此行為：

- [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) 允許觀眾點擊滑鼠前進。
- [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) 啟用自動前進。
- [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) 指定自動前進前的延遲時間（毫秒）。

同時啟用點擊與計時前進，讓觀眾可以點擊前進或等候計時器。若只想使用計時器，將 `false` 傳入 [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-)。延遲時間決定投影片放映何時前進；它不會設定視覺過渡效果的持續時間。

此範例為前面三張投影片指派不同的效果，並分別在 3、5、7 秒後自動前進。滑鼠點擊亦可前進這些投影片。請使用至少包含三張投影片的 `input.pptx` 檔案。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        ISlideShowTransition thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

若要檢查是否已啟用計時前進，請呼叫 [getAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getAdvanceAfter--)。僅有存放的延遲並不代表計時器處於啟用狀態。

下一個範例開啟上述儲存的檔案，報告每個已啟用的計時器，並針對延遲超過兩秒的投影片停用自動前進。對這些投影片啟用滑鼠點擊，最後儲存更新後的設定。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("advanced-transitions.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            System.out.println("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **精確控制過渡計時**

使用 [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) 可以毫秒為單位指定過渡效果的精確長度。投影片的 [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) 方法透過 [ISlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/) 介面公開這些設定：

| 方法 | 目的 |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) | 設定過渡效果本身的持續時間（毫秒）。 |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) | 設定投影片自動前進前的延遲時間（毫秒）。將 `true` 傳入 [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) 以啟動此計時器。 |
| [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) | 從 [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) 預設速度類別（Slow、Medium、Fast）中選擇。當未指定精確持續時間時會使用此設定。 |

[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) 僅控制過渡效果本身；它不決定投影片保持可見的時間。自動前進的延遲需另外設定。若未設定明確的持續時間，Aspose.Slides 會根據過渡類型與 [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) 的值來計算效果持續時間。

<!-- visual-explanation:slide-transition:start -->
[![分隔條顯示 750 毫秒的過渡持續時間與 5,000 毫秒的自動前進設定。](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*此共享範例為每張投影片設定 750 毫秒的淡入過渡，並另行啟用 5,000 毫秒的自動前進。過渡持續時間控制效果；前進控制離開投影片的時機。這些條棒為示意設定，非實際測量的合併時間線。*
<!-- visual-explanation:slide-transition:end -->

### **將相同持續時間套用至所有投影片**

為了保持節奏一致，將相同的效果與精確持續時間套用至每張投影片。此範例載入 `input.pptx`，從 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 中選取 Fade，並將每個過渡的持續時間設定為 750 毫秒。它同時在 5,000 毫秒後啟用自動前進，並停用滑鼠點擊前進，最後將結果儲存為 PPTX。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Fade);
        transition.setDuration(750);

        // 獨立於效果持續時間設定自動前進。
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **為個別投影片設定不同持續時間**

不同的投影片可以使用不同的效果持續時間。例如，標題投影片使用較短的過渡，章節介紹投影片使用較長的過渡。此範例將第一張投影片設定為 500 毫秒，第二張投影片設定為 1,200 毫秒。請使用至少包含兩張投影片的 `input.pptx` 檔案。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Fade);
        firstTransition.setDuration(500);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **與動畫輸出協同過渡**

在產生 [animated GIF](/slides/zh-hant/java/convert-powerpoint-to-animated-gif/)、[HTML5 簡報](/slides/zh-hant/java/export-to-html5/) 或 [影片](/slides/zh-hant/java/convert-powerpoint-to-video/) 時，請於匯出前設定精確的過渡持續時間，以匹配預期的節奏。例如，場景間使用 600 毫秒的淡入，並為每張投影片分別設定前進延遲，以留出旁白或內容的時間。

對於 GIF 與影片，請將輸出幀率與效果持續時間對應：600 毫秒相當於 30 fps 下的 18 幀。於 HTML5 中，請在匯出設定中啟用動畫過渡。檢查所選匯出格式支援的效果與計時選項，並預覽輸出以確認同步性。

### **讀取現有的過渡持續時間**

在修改過渡之前呼叫 [getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getDuration--) 以判斷是否已存儲明確的值。`-1` 表示未設定明確的持續時間；非負值表示以毫秒為單位的已存儲持續時間。未設定的值並非計算出的播放持續時間：Aspose.Slides 會根據過渡類型與 [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) 的值來決定此持續時間。設定過渡類型可能會初始化持續時間，請先檢查原始設定。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        int duration = transition.getDuration();

        if (duration >= 0) {
            System.out.println("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            System.out.println("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **Morph 過渡**

Morph 過渡會在連續投影片之間動畫化物件的變化。要建立簡易的 Morph 效果，可複製投影片，在複製本上移動或調整物件大小，然後將 Morph 過渡套用至第二張投影片。這會讓對應的物件在原始與修改狀態之間動畫化。

以下範例建立一張包含文字矩形的投影片，複製該投影片，並在複製本上變更矩形的位置與大小。接著在第二張投影片上從 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 列舉中選取 Morph。於支援 Morph 的簡報檢視器中開啟已儲存的檔案，即可在投影片放映時看到效果。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide firstSlide = presentation.getSlides().get_Item(0);
    IAutoShape rectangle = firstSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    ISlide secondSlide = presentation.getSlides().addClone(firstSlide);
    IShape movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(TransitionType.Morph);

    presentation.save("morph-transition.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Morph 過渡類型**

[TransitionMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/) 列舉控制 Morph 如何匹配與動畫化內容：

- [ByObject](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByObject) 將每個圖形視為整體物件。
- [ByWord](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByWord) 盡可能以單字匹配方式動畫化文字。
- [ByChar](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByChar) 盡可能以字元匹配方式動畫化文字。

使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 在存取 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 之前先選取 Morph。取得的值會提供 [IMorphTransition](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/) 介面，其 [setMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/#setMorphType-int-) 方法可選擇匹配模式。

此範例開啟前一節建立的簡報，並將第二張投影片設定為以單字為基礎的 Morph 動畫。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(TransitionType.Morph);
        ITransitionValueBase transitionValue = transition.getValue();

        if (transitionValue instanceof IMorphTransition) {
            IMorphTransition morphTransition = (IMorphTransition) transitionValue;
            morphTransition.setMorphType(TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx);
        } else {
            System.out.println("Morph transition options are unavailable.");
        }
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **設定過渡效果**

某些過渡會公開額外選項，例如方向或是否從黑畫面開始。可用的選項取決於使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 所選的過渡。先設定類型，然後從 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 取得相應的介面即可。

以下範例對 `input.pptx` 的第一張投影片套用 Cut 過渡。它透過 [IOptionalBlackTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/) 呼叫 [setFromBlack](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/#setFromBlack-boolean-)，使過渡自黑畫面開始。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlideShowTransition transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(TransitionType.Cut);
    ITransitionValueBase transitionValue = transition.getValue();

    if (transitionValue instanceof IOptionalBlackTransition) {
        IOptionalBlackTransition cutTransition = (IOptionalBlackTransition) transitionValue;
        cutTransition.setFromBlack(true);
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **常見問題集**

**我可以控制投影片過渡的播放速度嗎？**

可以。當您需要以毫秒為單位的精確效果持續時間時，請優先使用 [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-)。若使用預設的 [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) 類別（Slow、Medium 或 Fast）即可，且未設定明確持續時間時，請使用 [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-)。這些設定會獨立於自動前進延遲，僅控制過渡效果本身。

**我可以在過渡時附加音訊並讓它循環嗎？**

可以。使用 [setSound](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSound-com.aspose.slides.IAudio-) 指定嵌入式音訊，將 [TransitionSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/transitionsoundmode/) 中的 `StartSound` 傳入 [setSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundMode-int-)，並將 [setSoundLoop](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundLoop-boolean-) 設為 `true`。音訊會持續循環直至投影片放映中的下一個音效事件。

**將相同過渡套用至每張投影片的最快方法是什麼？**

遍歷簡報的 [getSlides](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/#getSlides--) 集合，對每張投影片呼叫 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 並傳入相同的值。可在同一迴圈中設定任何計時與效果選項，以確保所有投影片的行為一致。

**我如何檢查投影片上目前設定的過渡類型？**

對投影片的 [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) 結果呼叫 [getType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getType--) 即可。它會回傳來自 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 列舉的值；`None` 表示未套用任何過渡效果。