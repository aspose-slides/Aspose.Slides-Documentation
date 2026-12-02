---
title: 使用 Python 管理簡報中的投影片轉場
linktitle: 投影片轉場
type: docs
weight: 90
url: /zh-hant/python-net/slide-transition/
keywords:
- 投影片轉場
- 新增投影片轉場
- 套用投影片轉場
- 進階投影片轉場
- Morph 轉場
- 轉場類型
- 轉場效果
- PowerPoint
- OpenDocument
- 簡報
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python via .NET 套用投影片轉場、設定自動投影片前進，並自訂 Morph 及其他轉場效果。"
---
## **概述**

投影片轉場控制投影片在投影片放映期間的呈現方式。使用 Aspose.Slides for Python via .NET，您可以為每張投影片選擇轉場效果、設定以滑鼠點擊或計時器方式前進，並調整特定於效果的選項。本文使用 Python 範例套用轉場、設定精確的轉場持續時間、管理投影片計時，並在兩張投影片之間建立 Morph 轉場。範例也示範如何將設定儲存為 PPTX 檔案。

## **新增投影片轉場**

要套用轉場，請使用 [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) 類別載入簡報，並存取投影片的 [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) 屬性。將其 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) 設為來自 [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) 列舉的值，然後儲存簡報。

以下範例將 Circle 轉場套用於第一張投影片，將 Comb 轉場套用於第二張。請使用至少包含兩張投影片的 `input.pptx` 檔案。

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        presentation.slides[0].slide_show_transition.type = slides.slideshow.TransitionType.CIRCLE
        presentation.slides[1].slide_show_transition.type = slides.slideshow.TransitionType.COMB

        presentation.save("slide-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

## **輪狀轉場**

[WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) 的 [spokes](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/spokes/) 屬性控制顯示目標投影片的徑向區段數量。請先將投影片的轉場 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) 設為來自 [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) 的 WHEEL，然後將 [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) 以 [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) 方式存取。

此範例建立兩組相同的投影片：一張黑色投影片，接著是一張帶有金色矩形的投影片。目標投影片的 spokes 數分別為 1 與 8，使用相同的 [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) 並明確設定 [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) 為 8,000 毫秒，以便容易觀察差異。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide_width = presentation.slide_size.size.width
    slide_height = presentation.slide_size.size.height

    black_slide = presentation.slides[0]
    black_slide.shapes.clear()
    black_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    black_slide.background.fill_format.fill_type = slides.FillType.SOLID
    black_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BLACK

    destination_slide = presentation.slides.add_clone(black_slide)
    rectangle = destination_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, slide_width, slide_height)
    rectangle.fill_format.fill_type = slides.FillType.SOLID
    rectangle.fill_format.solid_fill_color.preset_color = slides.PresetColor.GOLD
    rectangle.text_frame.text = "Wheel transition"

    presentation.slides.add_clone(black_slide)
    presentation.slides.add_clone(destination_slide)

    spoke_counts = [1, 8]
    for i, spoke_count in enumerate(spoke_counts):
        transition = presentation.slides[i * 2 + 1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.WHEEL
        wheel_transition = transition.value
        wheel_transition.spokes = spoke_count
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 8000

    presentation.save("wheel-transitions.pptx", slides.export.SaveFormat.PPTX)
```

在 PowerPoint 中開啟輸出簡報並執行投影片放映。從投影片 1 前往投影片 2，然後從投影片 3 前往投影片 4。在 PowerPoint 播放時，驗證為 1 的 spokes 會以一次順時針掃描顯示投影片；驗證為 8 的 spokes 會同時以八個徑向區段顯示。目的投影片的內容與轉場計時相同，唯一的差異在於揭露區段的數量。

## **設定 Flythrough 方向與彈跳**

在目的投影片上，先將轉場 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) 設為 [TransitionType.FLYTHROUGH](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/)，再將其 [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) 以 [FlyThroughTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/) 方式存取。選取的類型決定可用的設定。將 [direction](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/direction/) 設為 `IN` 或 `OUT`（來源自 [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitioninoutdirectiontype/)），以選擇移動方向。啟用 [has_bounce](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/has_bounce/) 可為移動加入彈跳效果。

此範例建立一張包含矩形的投影片與一張包含圓形的投影片，然後複製該組。兩個轉場皆使用向內方向且持續兩秒，僅第二個具有彈跳。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_empty_slide(source.layout_slide)
    source.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 100, 240, 150)
    destination.shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 380, 200, 200, 200)

    presentation.slides.add_clone(source)
    destination_with_bounce = presentation.slides.add_clone(destination)

    for slide, has_bounce in ((destination, False), (destination_with_bounce, True)):
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FLYTHROUGH
        transition.duration = 2000

        flythrough = transition.value
        flythrough.direction = slides.slideshow.TransitionInOutDirectionType.IN
        flythrough.has_bounce = has_bounce

    presentation.save("flythrough.pptx", slides.export.SaveFormat.PPTX)
```

在 PowerPoint 中開啟 `flythrough.pptx`，按 **F5** 開始投影片放映。從投影片 1 前往投影片 2 以觀看無彈跳的移動，然後從投影片 3 前往投影片 4 以觀看有彈跳的移動。靜態投影片圖像僅顯示形狀的靜止狀態。

![左側為無彈跳的向內 Flythrough 轉場，右側為有彈跳的向內 Flythrough 轉場。](flythrough-bounce.gif)

## **使用 Reveal 轉場的黑色淡入**

將目的投影片的轉場 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) 設為 Reveal，然後在產生的 [RevealTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/) 物件上設定 [through_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/through_black/)。此範例建立一張青色來源投影片與一張珊瑚色目的投影片，然後複製該組。兩組皆使用相同的兩秒 Reveal 轉場，僅第二組會透過黑色淡入。

```python
import aspose.slides as slides


def style_slide(slide, background_color, label):
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = background_color

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 160, 180, 400, 130)
    shape.text_frame.text = label
    shape.text_frame.paragraphs[0].portions[0].portion_format.font_height = 44


with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_clone(source)
    style_slide(source, slides.PresetColor.TEAL, "Source")
    style_slide(destination, slides.PresetColor.CORAL, "Destination")
    presentation.slides.add_clone(source)
    presentation.slides.add_clone(destination)

    for index in (1, 3):
        transition = presentation.slides[index].slide_show_transition
        transition.type = slides.slideshow.TransitionType.REVEAL
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 2000
        
        reveal = transition.value
        reveal.direction = slides.slideshow.TransitionLeftRightDirectionType.LEFT
        reveal.through_black = index == 3

    presentation.save("reveal-transitions.pptx", slides.export.SaveFormat.PPTX)
```

在 PowerPoint 中開啟 `reveal-transitions.pptx` 並開始投影片放映。從投影片 1 前往投影片 2 可看到青色直接淡入珊瑚色；再從投影片 3 前往投影片 4，畫面會短暫暗至近黑色後再顯示珊瑚色投影片。兩張投影片皆保留原始背景色。

下表顯示 PowerPoint 於每半秒的畫面。比較每列的中間畫面即可看出設定的差異。

![上方為關閉 through_black 的播放畫面，下方為啟用 through_black 的播放畫面。僅底列會通過近黑色。](reveal-through-black.png)

## **新增進階投影片轉場**

您可以設定投影片在螢幕上的停留時間，以及是否以滑鼠點擊前進投影片放映。以下屬性控制此行為：

- [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) 允許觀眾點擊滑鼠前進。
- [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) 允許自動前進。
- [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) 指定自動前進前的延遲（毫秒）。

同時啟用點擊與計時前進，可讓觀眾點擊或等待計時器。若僅使用計時器，請將 [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) 設為 `False`。延遲僅控制投影片放映何時前進，並不設定視覺轉場效果的持續時間。

此範例為前三張投影片指派不同的效果，並分別在 3、5、7 秒後啟用自動前進。滑鼠點擊亦可前進這些投影片。請使用至少包含三張投影片的 `input.pptx` 檔案。

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 3:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.CIRCLE
        first_transition.advance_on_click = True
        first_transition.advance_after = True
        first_transition.advance_after_time = 3000

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.COMB
        second_transition.advance_on_click = True
        second_transition.advance_after = True
        second_transition.advance_after_time = 5000

        third_transition = presentation.slides[2].slide_show_transition
        third_transition.type = slides.slideshow.TransitionType.ZOOM
        third_transition.advance_on_click = True
        third_transition.advance_after = True
        third_transition.advance_after_time = 7000

        presentation.save("advanced-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least three slides.")
```

若要檢查是否已啟用計時前進，請讀取 [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/)。僅有儲存的延遲並不代表計時器已啟動。

下一個範例開啟上述儲存的檔案，報告每個已啟用的計時器，並對延遲超過兩秒的投影片停用自動前進，改為啟用滑鼠點擊，最後儲存更新後的設定。

```python
import aspose.slides as slides

with slides.Presentation("advanced-transitions.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition

        if transition.advance_after:
            print(f"Slide {slide.slide_number}: advance after {transition.advance_after_time} ms.")

            if transition.advance_after_time > 2000:
                transition.advance_after = False
                transition.advance_on_click = True

    presentation.save("adjusted-transitions.pptx", slides.export.SaveFormat.PPTX)
```

## **精確控制轉場計時**

使用 [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) 可在毫秒為單位指定轉場效果的精確長度。投影片的 [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) 屬性透過 [SlideShowTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/) 透露這些設定：

| 屬性 | 用途 |
| --- | --- |
| [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) | 設定轉場效果本身的持續時間（毫秒）。 |
| [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) | 設定投影片自動前進前的延遲（毫秒）。需啟用 [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) 才會啟動計時器。 |
| [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) | 從 [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/)（SLOW、MEDIUM、FAST）中選擇預設速度類別。當未指定精確 duration 時使用此設定。 |

[duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) 僅控制轉場效果本身；它不決定投影片的可視停留時間。請另外設定自動前進的延遲。若未明確設定 duration，Aspose.Slides 會根據轉場類型與 [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) 計算效果持續時間。

<!-- visual-explanation:slide-transition:start -->
[![分別的條形圖顯示 750 毫秒的轉場持續時間與 5,000 毫秒的自動前進設定。](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*此範例為每張投影片設定 750 毫秒 Fade 轉場，並分別在 5,000 毫秒後啟用自動前進。轉場持續時間控制效果，前進時間控制何時離開投影片。這些條形圖為示意設定，非實測的合併時間軸。*
<!-- visual-explanation:slide-transition:end -->

### **將相同的持續時間套用至每張投影片**

為維持節奏一致，將相同的效果與精確持續時間套用至每張投影片。此範例載入 `input.pptx`，從 [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) 中選取 Fade，並將每個轉場的 duration 設為 750 毫秒。再分別在 5,000 毫秒後啟用自動前進，且停用滑鼠點擊前進，最後儲存為 PPTX。

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FADE
        transition.duration = 750

        # 獨立於效果持續時間配置自動前進。
        transition.advance_after = True
        transition.advance_after_time = 5000
        transition.advance_on_click = False

    presentation.save("precise-transitions.pptx", slides.export.SaveFormat.PPTX)
```

### **為個別投影片設定不同的持續時間**

不同投影片可以使用不同的效果持續時間。例如，為標題投影片使用較短的轉場，為章節導入使用較長的轉場。此範例將第一張投影片的持續時間設為 500 毫秒，第二張設為 1,200 毫秒。請使用至少兩張投影片的 `input.pptx` 檔案。

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.FADE
        first_transition.duration = 500

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.PUSH
        second_transition.duration = 1200

        presentation.save("individual-transition-durations.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

### **與動畫輸出協調轉場**

在製作 [animated GIF](/slides/zh-hant/python-net/convert-powerpoint-to-animated-gif/)、[HTML5 presentation](/slides/zh-hant/python-net/export-to-html5/) 或 [video](/slides/zh-hant/python-net/convert-powerpoint-to-video/) 時，請在匯出前設定精確的轉場持續時間，以配合預期的節奏。例如，場景之間使用 600 毫秒的淡入，並分別調整每張投影片的前進延遲，以留出旁白或內容的時間。

對於 GIF 與 video，請將輸出影格率與效果持續時間協調：600 毫秒對應於 30 fps 時的 18 幀。於 HTML5 中，請在匯出設定中啟用動畫轉場。檢查所選匯出格式支援的效果與計時選項，並預覽輸出以確認同步。

### **讀取現有的轉場持續時間**

在修改轉場之前讀取 [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/)，以判斷是否已存有明確值。`-1` 代表未設定明確的持續時間；非負值則為已儲存的毫秒數。未設定的值並非計算出的播放持續時間：Aspose.Slides 會根據轉場類型與 [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) 來決定。設定轉場類型可能會初始化 duration，因此請先檢查原始設定。

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        duration = transition.duration

        if duration >= 0:
            print(f"Slide {slide.slide_number}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.slide_number}: no explicit duration; timing depends on {transition.type} and {transition.speed}.")
```

## **Morph 轉場**

Morph 轉場在連續的投影片之間為物件變化製作動畫。建立簡單的 Morph 效果，只需複製投影片、在複製稿上移動或調整物件大小，並將 Morph 轉場套用至第二張投影片。這樣會讓對應的物件在原始與修改狀態之間動畫切換。

下列範例建立一張包含文字矩形的投影片，複製該投影片，並在複製稿上變更矩形的位置與大小。接著為第二張投影片從 [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) 列舉中選取 Morph。於支援 Morph 的簡報檢視器中開啟已儲存的檔案，即可在投影片放映時看到效果。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]
    rectangle = first_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 400, 100)
    rectangle.text_frame.text = "Morph transition"

    second_slide = presentation.slides.add_clone(first_slide)
    moved_rectangle = second_slide.shapes[0]
    moved_rectangle.x += 100
    moved_rectangle.y += 50
    moved_rectangle.width -= 200
    moved_rectangle.height -= 10

    second_slide.slide_show_transition.type = slides.slideshow.TransitionType.MORPH

    presentation.save("morph-transition.pptx", slides.export.SaveFormat.PPTX)
```

## **Morph 轉場類型**

[TransitionMorphType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) 列舉控制 Morph 如何匹配與動畫內容：

- [BY_OBJECT](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) 將每個形狀視為整體物件。
- [BY_WORD](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) 盡可能以詞彙匹配動畫文字。
- [BY_CHAR](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) 盡可能以字元匹配動畫文字。

先將轉場 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) 設為 Morph，然後存取其 [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/)。取得的值即為 [MorphTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/) 物件，其 [morph_type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/morph_type/) 屬性可選擇匹配模式。

此範例開啟前一節建立的簡報，並將第二張投影片設定為基於詞彙的 Morph 動畫。

```python
import aspose.slides as slides

with slides.Presentation("morph-transition.pptx") as presentation:
    if len(presentation.slides) >= 2:
        transition = presentation.slides[1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.MORPH
        morph_transition = transition.value

        if isinstance(morph_transition, slides.slideshow.MorphTransition):
            morph_transition.morph_type = slides.slideshow.TransitionMorphType.BY_WORD
            presentation.save("morph-by-word.pptx", slides.export.SaveFormat.PPTX)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
```

## **設定轉場效果**

某些轉場會公開額外選項，例如方向或是否從黑色畫面開始。可用的選項取決於所選的轉場 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/)。請先設定類型，然後從其 [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) 取得相應的轉場物件。

以下範例為 `input.pptx` 的第一張投影片套用 Cut 轉場。透過 [OptionalBlackTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/) 的 [from_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/from_black/) 設定，使轉場從黑色畫面開始。

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    transition = presentation.slides[0].slide_show_transition
    transition.type = slides.slideshow.TransitionType.CUT
    cut_transition = transition.value

    if isinstance(cut_transition, slides.slideshow.OptionalBlackTransition):
        cut_transition.from_black = True
        presentation.save("cut-from-black.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("Cut transition options are unavailable.")
```

## **FAQ**

**我可以控制投影片轉場的播放速度嗎？**

可以。若需要以毫秒為單位的精確效果持續時間，請使用 [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/)。若只需要 [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/)（SLOW、MEDIUM、FAST）中的預設速度分類，且未設定明確的 duration，請使用 [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/)。這些設定會獨立於自動前進的延遲來控制轉場效果。

**我可以將音訊附加到轉場並設定循環嗎？**

可以。將內嵌音訊指定給 [sound](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound/)，將 [sound_mode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_mode/) 設為來自 [TransitionSoundMode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionsoundmode/) 的 START_SOUND，並啟用 [sound_loop](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_loop/)。音訊會在投影片放映的下一個音效事件前持續循環。

**將相同的轉場套用至每張投影片的最快方法是什麼？**

遍歷簡報的 [slides](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/slides/) 集合，將每張投影片的轉場 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) 設為相同的值。於同一迴圈中設定任何計時與效果選項，以確保所有投影片的行為一致。

**我如何檢查投影片目前設定了哪種轉場？**

從投影片的 [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) 讀取 [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/)。它會返回來自 [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) 列舉的值；NONE 表示未套用任何轉場效果。