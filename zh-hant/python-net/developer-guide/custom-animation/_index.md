---
title: 在 Python 中建立與修改自訂動畫行為
linktitle: 自訂動畫
type: docs
weight: 151
url: /zh-hant/python-net/custom-animation/
keywords:
- 自訂動畫
- 動畫行為
- 移動路徑
- PowerPoint
- 簡報
- Python
- Aspose.Slides
description: "在 PowerPoint 簡報中使用 Aspose.Slides for Python via .NET，建立、檢查並修改自訂動畫行為及可編輯的移動路徑。"
---
## **概觀**

自訂動畫行為讓您在動畫效果中控制各別操作，例如變更顏色、旋轉圖形或遵循可編輯的移動路徑。本指南說明如何建立與組合行為、設定其時間、檢查與修改現有動畫，以及驗證其屬性在儲存與重新開啟簡報後仍能保留。

如需預先定義的效果與點擊觸發器，請參閱[圖形動畫](/slides/zh-hant/python-net/shape-animation/)。

## **了解動畫模型**

動畫的組織結構為 **Timeline → Sequence → Effect → Behaviors**：

- 投影片的[timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/)包含其主要序列與互動序列。
- [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/)包含效果，可能針對不同圖形。
- [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/)辨識目標圖形、預設、子類型與效果時間。
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)包含實作效果的操作：變更顏色、移動、旋轉、設定屬性等。

## **建立單一行為**

呼叫[Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/)以建立效果，並存取其[behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)集合。預設會自動填滿此集合。延伸預設時保留其操作，或在刻意取代時使用[clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/)。

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/)會建立下列八種行為類型。移動行為在[建立移動路徑](#build-a-motion-path)中說明。每個建立範例都是完整程式；後續編輯範例會說明使用哪個輸出檔案。

### **旋轉**

使用[create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/)建立旋轉。[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/)指定相對角度（度）；[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/)與[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/)指定端點。

此範例以 Spin 效果開始，將其預設操作取代為單一旋轉行為，並將該操作的持續時間設為兩秒。90 度的相對角度表示從圖形起始方向旋轉四分之一圈，無需明確指定起始角度。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` 包含一個圖形與一個旋轉行為。以下的集合、時間以及旋轉編輯範例皆以此檔案為基礎。

### **縮放**

使用[create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/)並以 X/Y 百分比指定：[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/)與[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/)描述起始與結束大小，而[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/)描述相對變化。此處的 100 代表原始大小。

範例在兩秒內將兩個維度從 100% 成長至 125%。使用相同的水平與垂直百分比可保持圖形比例；若使用不同百分比則會使某一維度較另一維度拉伸。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **顏色**

使用[ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/)選擇 PowerPoint 在[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/)與[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/)填色之間的插值方式。[ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/)插值紅、綠、藍通道。HSL 使用色相、飽和度與亮度。對於 HSL，[ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/)選擇在色相環上[順時針或逆時針](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/)的路徑。兩種方向皆從起始顏色過渡至結束顏色，圖形本身位置不變。

範例使用[create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/)為三個矩形的填色從紅色動畫到藍色。三個矩形同時開始，持續六秒。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

在 PowerPoint 開啟 `color-spaces.pptx` 並按 **F5** 開始投影片放映。觀察填色在過渡過程中的變化。RGB 矩形會通過深紫色，順時針 HSL 矩形會通過綠色，逆時針 HSL 矩形會通過亮品紅。

![三個矩形分別從紅色變為藍色，經過深紫色、綠色與品紅色。](color-spaces.gif)

### **濾鏡**

使用[create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/)選擇抹除方式。[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/)、[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/)與[reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/)分別指定濾鏡、方向以及是顯示還是隱藏圖形。

此範例設定兩秒的抹除，使用右方向子類型顯示圖形。濾鏡設定屬於效果內的行為，因而在移除預設的原始操作後再進行設定。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **屬性**

使用[create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/)為不透明度動畫。[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/)、[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/)與[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/)為字串，會依[value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/)與[calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/)解譯。請選擇端點或相對偏移，而不是同時設定三者。

此處選取的屬性為不透明度，數值字串表示從 25% 不透明度變為完全不透明。線性插值描述此兩值之間的漸變。若要改為其他屬性，請選擇適合該屬性的值類型與端點值。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **設定**

使用[create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/)透過[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/)指派可見性。設定行為不會在端點之間插值。

範例選取可見性屬性，並在行為執行時指派字串 `visible`。在此最小簡報中矩形已預設可見，因此僅此指派不會產生明顯的視覺變化。此類操作在同時控制圖形何時隱藏或顯示的較大效果中很有用。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **指令**

使用[create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/)並設定[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/)、[command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/)、[shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/)。將名為 `sample.wav` 的 WAV 錄音檔放到工作目錄中。此範例使用[add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/)將其嵌入，並將播放指令附加到音訊框架。

音訊框架同時是效果的目標與指令的目標。這樣即可將播放請求連結至嵌入的錄音；單純的指令字串無法指明要控制哪個媒體物件。效果設定為在投影片放映時點擊啟動。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

儲存後會在 `command.pptx` 中保留指令；不會自動播放錄音。播放需使用支援此指令與其媒體目標的投影片播放器。

## **管理行為集合**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/)支援[add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/)、[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/)、[remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/)、[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/)。此範例開啟 `rotation.pptx`，加入縮放，將其置於旋轉之前，然後移除旋轉。移除後再重新插入同一物件會改變其在集合中的位置而不會產生副本。

編輯順序會將集合從 rotation–scale 變為 scale–rotation，最後僅剩縮放。索引指向當前集合，因此在重新排序後移除時會使用旋轉的新索引。最終列舉驗證哪個行為會被儲存。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

輸出為 `ScaleEffect`：僅留下縮放。集合順序本身不會安排行為依序執行。僅在要全部取代其操作時才清空集合。

## **設定行為時間**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/)暴露[Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/)，獨立於[Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/)。Effect 時間排程外層效果；行為時間描述其內部的操作。

### **設定持續時間、延遲、重複與加速**

開啟 `rotation.pptx`，以秒為單位設定[duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/)與[trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/)，再設定[repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/)。[accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/)與[decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/)為持續時間的比例，兩者總和不得超過 1。

輸入檔為旋轉範例所建立的檔案，第一個行為已知為旋轉。本範例僅變更該行為的時間；其 90 度角度保持不變。將角度與時間分離，使得在不重新建構動畫的情況下即可調整節奏。

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

此行為使用兩秒持續時間、半秒延遲，且重複次數為 3。持續時間的前 20% 與後 20% 用於加速與減速。

其他重複政策包括[repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/)、[repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/)、[repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/)，請選擇其中一種而非同時啟用。[auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/)會在正向播放後反向播放。加速與減速僅適用於連續變化，不適用於離散指派或指令。

## **建立移動路徑**

使用[create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/)建立移動。其[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/)、[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/)、[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/)描述基於百分比的座標或偏移。若要建立可編輯的路徑，請建立[MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/)，並指派給[MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/)。[MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/)儲存路徑指令。

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/)選擇操作：

| Command | Points | Meaning |
| --- | --- | --- |
| MOVE_TO | One | 設定起始位置。 |
| LINE_TO | One | 沿直線段移動至端點。 |
| CURVE_TO | Three | 依兩個控制點與端點描繪三次樣條曲線。 |
| CLOSE_LOOP | None | 返回起始位置。 |
| END | None | 結束路徑。 |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/)描述點的編輯特性，例如角點或平滑點。它不會取代指令類型。曲線範例使用曲線點類型，直線段則使用角點類型。

路徑座標正規化為投影片尺寸：X 位移 0.25 代表投影片寬度的四分之一，而非 0.25 點。正向 Y 向下。絕對指令以路徑座標系統中的位置為基礎；相對指令則以目前位置的偏移為基礎。這與[origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/)（選擇路徑參考框架）以及[path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/)（控制圖形移動時路徑如何移動）是分開的概念。

### **建立直線路徑**

建立一個包含起始點、一段直線與結束指令的移動行為。[MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/)接受指令類型、其點、點類型與相對座標旗標。

起始指令設定 (0, 0)，直線結束於 (0.25, 0)，使路徑在水平方向移動投影片寬度的四分之一。結束指令無座標點。指派路徑後，將移動行為加入效果即可把此路徑連結至矩形。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

`motion.pptx` 包含一個具有三個路徑指令的移動行為。以下的檔案編輯範例皆以此已知結構為前提。

### **比較絕對與相對座標**

以下兩個路徑物件描述相同的路徑。絕對指令的終點為 (0.3, 0.1)；相對指令則將 (0.1, 0.1) 加到目前位置 (0.2, 0)。

兩條路徑的起點相同。對於相對直線，將其 X、Y 偏移加到目前位置即可得到終點；對於絕對直線，直接讀取終點。若未轉換座標而僅切換旗標，將會描述不同的路徑。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

將任一路徑指派給移動行為即可在簡報中使用。最後的布林參數用於為該指令選擇相對座標。


<!-- visual-explanation:custom-animation:start -->
[![等效路徑起點為 .2,0，終點為 .3,.1，可使用絕對終點或相對 .1,.1 偏移。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*兩個路徑指令皆以 (0.3, 0.1) 為終點。絕對指令直接指定該終點；相對指令則將 (0.1, 0.1) 加到目前位置 (0.2, 0)。圖示說明的是路徑座標的算術，而非投影片像素測量。*
<!-- visual-explanation:custom-animation:end -->

### **將直線取代為曲線**

開啟 `motion.pptx`，將其直線指令取代為三次樣條曲線。先提供兩個控制點，最後提供終點。

起始位置由前一指令提供。前兩個點塑造曲線形狀，第三個點為曲線的終點；它們不是三個連續的目的地。同步更新指令類型、點編輯類型與點陣列，可讓段落與新幾何保持一致。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

`curve.pptx` 中的路徑仍保有三個指令，只是其中的中間指令現在定義為曲線。

## **檢查與編輯已保存的路徑**

每個[MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/)會公開[points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/)、[command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/)、[points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/)、[is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/)。以下範例使用 `motion.pptx` 中已知的三指令路徑。對於任意輸入，請先定位目標效果，然後在依索引編輯前檢查指令類型與點數量。

### **讀取指令與座標**

讀取路徑且不修改。結束與閉合迴路指令不需要點，因此需允許 `None` 點陣列。

輸出會在列出點之前先顯示每個指令的相對座標旗標，以便在修改路徑前區分是端點還是偏移。曲線會列出三個點，而此檔案中的直線僅列出一個點。

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

列出內容包含起始點、絕對直線終點 (0.25, 0) 與結束指令。

### **變更端點**

開啟 `motion.pptx`，取代直線的點陣列以移動其端點。

在輸入檔中，索引 0 為起始指令，索引 1 為直線。取代直線的唯一點會改變其目的地，且不會改變指令類型、時間或在集合中的位置。因為指令使用絕對座標，新點組指定的是位置而非偏移。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

`motion-endpoint.pptx` 中的直線終點為 (0.4, 0.1)；原始檔案未變更。

### **取代段落**

使用[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/)與[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/)取代 `motion.pptx` 中的直線。插入會把舊的直線移至索引 2。

此示範替換指令物件而非編輯其現有座標。插入後，集合暫時包含起始指令、新直線、舊直線與結束指令。移除索引 2 會丟棄舊直線，留下新路徑。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

保存的路徑仍有三個指令，新的直線終點為 (0.2, 0.1)，結束指令仍在最後。

## **修改並驗證既有行為**

當行為的索引未知時，可依類型選取。本範例開啟 `rotation.pptx`，找到其[RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/)，變更角度，並在重新開啟後檢查保存的值。

類型檢查允許循環跳過非旋轉的行為。第二次載入會把已保存的檔案讀入另一個簡報物件，因而比較的是持久化資料而非仍保留在記憶體中的值。本範例仍假設已知的效果位於主序列的第一個位置；依類型選取行為並不保證能在任意簡報中定位正確的效果。

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

輸出為 `Rotation preserved: True`。請將相同的類型檢查模式套用於其他行為。若要完整驗證保存，請比較目標圖形、效果、行為類型與順序、時間以及路徑指令。對於浮點值，請使用數值容差。若簡報的動畫布局未知，請參考[讀取圖形動畫](/slides/zh-hant/python-net/shape-animation/#read-shape-animations)以遍歷主序列與互動序列。

## **行為順序、預設與播放**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/)中的順序是效果操作的儲存順序。它不是播放清單，並不會讓每個行為自動等候前一個完成。時間與封裝的效果決定排程。行為可以重疊，且同屬性的操作可能透過[additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/)與[accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/)互動。不要僅靠重新排列集合來排程「先移動再旋轉」；請使用明確的時間或分割效果，如在[圖形動畫](/slides/zh-hant/python-net/shape-animation/)中所述。

效果的[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/)與[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/)描述其預設。它們並非已編輯行為樹的完整描述。先選擇預設與子類型，再自訂行為：變更預設可能會重新建立集合並捨棄您的自訂操作。例如，將自訂的 Spin 效果改為 Fade 可能會把旋轉行為換成設定與濾鏡行為。變更預設或子類型後請再次檢查集合。清除預設行為也可能會移除預設所需的可見性或初始化操作。這些範例特意使用可見圖形並取代其行為，並未重新構建每個預設的實作。

## **格式相容性**

即使行為樹被保留，也不保證在所有檢視器或匯出渲染器中播放相同。請分別檢查保存的資料與渲染的輸出。

| Format or output | What to verify |
| --- | --- |
| PPTX | 作為本範例的主要格式。重新開啟以驗證可編輯的行為樹，然後在目標 PowerPoint 版本中檢查播放。 |
| PPT | 舊版二進位表示法可能與 PPTX 不同。請執行另一次保存-重新開啟循環與播放測試；不要以 PPTX 成功輸出推測所有自訂組合皆受支援。 |
| PDF、PNG、JPEG 與其他靜態投影片影像 | 只包含靜態投影片表示，未包含可播放的行為時間軸或保證的最終動畫畫面。 |
| [HTML5](/slides/zh-hant/python-net/export-to-html5/) | 在匯出選項中啟用圖形動畫時可播放支援的動畫。請於瀏覽器中測試自訂組合。 |
| [Animated GIF](/slides/zh-hant/python-net/convert-powerpoint-to-animated-gif/) | 儲存渲染的畫格，而非可編輯的行為或點擊觸發的互動。請檢查實際渲染的動作。 |
| [Video](/slides/zh-hant/python-net/convert-powerpoint-to-video/) | 渲染動畫畫格並編碼為影片。支援度限於渲染器的[支援動畫與效果](/slides/zh-hant/python-net/convert-powerpoint-to-video/#supported-animations-and-effects)；指令與互動事件不會成為可編輯的時間軸。 |

## **常見問答**

**為什麼我的效果在未加入任何行為前就已含有行為？**

建立預設效果時可能已建立其底層操作。請先檢查它們，再決定是要延伸預設還是取代其行為。

**將行為移至開頭會讓它先播放嗎？**

不一定。集合順序不能取代時間設定。請檢查延遲、持續時間以及同屬性操作之間的互動。

**為什麼結束指令沒有點？**

它標示路徑的結束，不需要座標。檢查從檔案讀取的路徑時，請留意點陣列可能為 `None`。

**只要成功往返一次就足以確認播放嗎？**

不行。重新開啟只確認您檢查的屬性是否保留。仍需分別測試投影片播放程式或動畫匯出，以確認其視覺行為。