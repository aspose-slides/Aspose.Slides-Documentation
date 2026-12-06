---
title: 在 Python（透過 Java）中建立與修改自訂動畫行為
linktitle: 自訂動畫
type: docs
weight: 151
url: /zh-hant/python-java/custom-animation/
keywords:
- 自訂動畫
- 動畫行為
- 移動路徑
- PowerPoint
- 簡報
- Python
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Python（透過 Java）在 PowerPoint 簡報中建立、檢查與修改自訂動畫行為與可編輯的移動路徑。"
---
## **概觀**

自訂動畫行為讓您能控制動畫效果中的各別操作，例如變更顏色、旋轉圖形或遵循可編輯的移動路徑。本指南說明如何建立與組合行為、設定其計時、檢視與修改既有動畫，以及驗證其屬性在儲存與重新開啟簡報後仍能保留。

如需預設效果與點擊觸發，請參閱[形狀動畫](/slides/zh-hant/python-java/shape-animation/)。

## **了解動畫模型**

動畫的組織結構為 **Timeline → Sequence → Effect → Behaviors**：

- [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) 方法會傳回投影片時間軸，時間軸包含主要序列與互動序列。
- [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) 包含可能指向不同圖形的效果。
- [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) 定義目標圖形、預設、子類型與效果計時。
- 由 [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) 取得的集合包含實作效果的操作：變更顏色、移動、旋轉、設定屬性等。

## **建立單一行為**

呼叫 [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) 建立效果，並存取 [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) 集合。預設可自動填入此集合的操作。延伸預設時請保留其操作，或在有意取代時使用 [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear)。

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) 建立下列八種行為類型。移動路徑請參考[建立移動路徑](#build-a-motion-path)。每個程式碼段皆包含其匯入語句，必要時會啟動 JVM。Java 的點物件與陣列透過 JPype 建立（API 需要時）。稍後的編輯範例會說明使用哪個輸出檔案。

### **旋轉**

使用 [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) 建立旋轉。[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) 指定相對角度（度）；[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) 與 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) 指定端點。

範例從 Spin 效果開始，將其預設操作取代為一個旋轉行為，並將該操作的持續時間設定為兩秒。90 度的相對角度代表圖形起始方向的四分之一轉向，故無需明確設定起始角度。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` 含有一個圖形與一個旋轉行為。下列的集合、計時與旋轉編輯範例皆以此檔案為基礎。

### **縮放**

使用 [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) 並以 X/Y 百分比指定：[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) 與 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) 描述起始與結束大小，而 [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) 描述相對變化。此處 100 代表原始大小。

範例在兩秒內將兩個維度從 100% 成長至 125%。相同的水平與垂直百分比可保持圖形比例；若使用不同的百分比則會拉伸其中一個維度。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **顏色**

使用 [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace) 選擇 PowerPoint 在 [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) 與 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) 填充顏色之間的內插方式。[ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) 會內插紅、綠、藍三個通道。HSL 則使用色相、飽和度與亮度。對於 HSL，請使用 [ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) 於色相輪上選擇[順時針或逆時針](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/)路徑。兩種方向皆從起始顏色播放至結束顏色，且圖形保持在原位。

範例使用 [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) 為三個矩形的填色從紅色動畫至藍色。三個矩形同步開始，持續六秒。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

在 PowerPoint 開啟 `color-spaces.pptx` 並按 **F5** 開始投影片放映。觀察填色在過渡過程中的變化。RGB 矩形會穿過深紫色，順時針 HSL 矩形會穿過綠色，逆時針 HSL 矩形會穿過亮品紅。

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **濾鏡**

使用 [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) 選取擦除方式。[getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType)、[getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype) 與 [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) 分別指定濾鏡、方向以及是顯示或隱藏圖形。

此範例設定兩秒的擦除，使用右方向子類型顯示圖形。濾鏡設定屬於效果內的行為，故在移除預設原始操作後再配置。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **屬性**

使用 [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) 讓不透明度動畫化。[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom)、[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo) 與 [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) 為字串，會透過 [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) 與 [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode) 進行解譯。請選擇端點或相對位移，而非同時設定三者。

此處選取的不透明度屬性，數值字串表示從 25% 不透明度變為完全不透明。線性內插描述這兩個值之間的逐漸變化。若將範例套用至其他屬性，請為該屬性選擇適當的值類型與端點值。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **設定**

使用 [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) 透過 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo) 指派可見性。設定行為不會在端點之間內插。

範例選取可見性屬性，並於行為執行時指派字串 `visible`。此最小簡報中矩形已經可見，因此單獨指派可能不會產生明顯的視覺變化。此類操作在結合其他控制圖形顯隱的效果時會很有用。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **指令**

使用 [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) 並設定 [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType)、[getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString) 與 [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget)。將名為 `sample.wav` 的 WAV 錄音檔放置於工作目錄。此範例使用 [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) 嵌入該檔，並將播放指令附加至音訊框架。

音訊框架同時是效果的目標與指令的目標。這樣可將播放請求連結至嵌入的錄音；單純的指令字串本身並不指明要控制哪個媒體物件。此效果設定於投影片放映時點擊時啟動。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

儲存會將指令寫入 `command.pptx`；不會播放錄音。播放需要支援此指令與其媒體目標的投影片播放器。

## **管理行為集合**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) 支援 [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add)、[insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert)、[remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove) 與 [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt)。此範例開啟 `rotation.pptx`，加入縮放行為，將其移至旋轉之前，最後移除旋轉。移除後再重新插入相同物件會改變其儲存位置而不產生複本。

編輯順序會將集合從 rotation–scale 變為 scale–rotation，最後僅保留 scale。索引指向當前集合，因此在重新排序後移除使用的是旋轉的新索引。最終列舉驗證了將被儲存的行為。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

輸出為 `ScaleEffect`：僅剩縮放。集合順序本身不會排程行為依次執行。僅在全部取代其操作時才清除集合。

## **設定行為計時**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) 會暴露 [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/)，獨立於 [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming)。Effect 計時排程封閉的效果；行為計時則描述其中的操作。

### **設定持續時間、延遲、重複與加速**

開啟 `rotation.pptx`，以秒為單位設定持續時間（[getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)）與觸發延遲（[getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime)），再透過 [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount) 設定重複次數。[getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) 與 [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) 為持續時間的比例；其總和請勿超過 1。

輸入檔為旋轉範例所建立的檔案，第一個行為已知為旋轉。此範例僅變更該行為的計時；90 度角度仍保持不變。將角度與計時分開，使得在不重建動畫的情況下即可調整節奏。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

此行為使用兩秒持續時間、半秒延遲，且重複次數為 3。前後各 20% 的時間用於加速與減速。

其他重複政策包括 [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide) 與 [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick)；請選擇其中一項，而非同時啟用全部。[getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) 會在正向播放後逆向播放。加速與減速僅適用於連續變化，非離散指派或指令。

## **建立移動路徑**

使用 [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) 建立移動。其 [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom)、[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo) 與 [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) 描述基於百分比的座標或偏移量。若需可編輯的路徑，請建立 [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) 並以 [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath) 指派。[MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) 會儲存路徑指令。

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) 用於選取操作：

| 指令 | 點數 | 含義 |
| --- | --- | --- |
| MoveTo | One | 設定起始位置。 |
| LineTo | One | 沿直線段移動至端點。 |
| CurveTo | Three | 依兩個控制點與端點的三次曲線移動。 |
| CloseLoop | None | 返回起始位置。 |
| End | None | 結束路徑。 |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) 描述點的編輯特性，例如角點或平滑點。它不會取代指令類型。曲線範例使用曲線點類型，直線段則使用角點類型。

路徑座標以投影片尺寸正規化：X 位移 0.25 代表投影片寬度的四分之一，而非 0.25 點。正向 Y 向下。絕對指令以路徑座標系指定位置；相對指令則以目前位置的偏移量表示。這與 [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin)（選取路徑參考框）以及 [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode)（控制圖形移動時路徑的移動方式）是分開的概念。

### **建立直線路徑**

建立一個有起始點、單一直線段與結束指令的移動行為。[MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) 會接受指令類型、其點、點類型與相對座標旗標。

起始指令設定為 (0, 0)，直線結束於 (0.25, 0)，使路徑在水平方向上移動投影片寬度的四分之一。結束指令不含座標點。指派路徑後，將移動行為加入效果即可將此路徑連結至矩形。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` 含有一個移動行為與三個路徑指令。以下的檔案編輯範例皆以此已知結構為前提。

### **比較絕對與相對座標**

以下兩個路徑物件描述相同路徑。絕對指令的終點為 (0.3, 0.1)；相對指令則在目前位置上加上 (0.1, 0.1)，得到 (0.2, 0)。

兩條路徑皆從相同位置開始。對於相對直線，將其 X 與 Y 偏移量加至目前位置即為終點；對於絕對直線，直接讀取終點座標。未轉換座標而僅切換旗標會產生不同的路徑。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

將任一路徑指派給移動行為，即可在簡報中使用。最後的布林參數會為該指令選擇相對座標。

### **以曲線取代直線**

開啟 `motion.pptx`，將其直線指令取代為三次曲線。先提供兩個控制點，最後提供端點。

起始位置由前一個指令提供。前兩個點塑形曲線，第三個點為終點；它們不是三個連續的目的地。同時更新指令類型、點編輯類型與點陣列，可保持段落與新幾何形狀的一致性。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`curve.pptx` 中的路徑仍有三個指令；其中的中間指令現在定義為曲線。

<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*The original line ends at (0.25, 0). Its cubic replacement uses control points (0.1, 0) and (0.2, 0.1), then ends at (0.3, 0.1). The preceding command supplies the start; control points are not successive destinations.*
<!-- visual-explanation:custom-animation:end -->

## **檢視與編輯已儲存的路徑**

每個 [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) 會公開 [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints)、[getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType)、[getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType) 與 [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative)。以下範例使用 `motion.pptx` 中已知的三指令路徑。對於任意輸入，請先定位目標效果，並在依索引編輯前檢查指令類型與點數量。

### **讀取指令與座標**

不改變路徑即讀取。結束與關閉迴路指令不需要點，故需允許空的點陣列。

輸出會在列出點之前，先將每個數值指令類型與其相對座標旗標配對，讓您在修改路徑前能辨識端點與偏移量。曲線會列出三個點，而此檔案中的直線僅列出一個點。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

列舉內容包含起始點、絕對直線終點 (0.25, 0) 與結束指令。

### **變更端點**

開啟 `motion.pptx`，將直線的點陣列取代，以移動其端點。

在輸入檔中，索引 0 為起始指令，索引 1 為直線。取代直線的單一點會改變其目的地，卻不會改變指令類型、計時或在集合中的位置。因為指令使用絕對座標，新座標對表示一個位置而非額外的偏移量。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion-endpoint.pptx` 中的直線終點為 (0.4, 0.1)；原始檔未被修改。

### **取代段落**

使用 [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) 與 [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) 取代 `motion.pptx` 中的直線。插入會將舊的直線移至索引 2。

此示例說明取代指令物件而非編輯其現有座標。插入後，集合暫時包含起始指令、新直線、舊直線與結束指令。移除索引 2 後，舊直線被捨棄，新的路徑保留。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

儲存的路徑仍有三個指令，新直線終點為 (0.2, 0.1)，結束指令位於最後。

## **修改與驗證現有行為**

當行為索引未知時，可依類型選取。本範例開啟 `rotation.pptx`，尋找其 [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/)，變更角度，並在重新開啟後檢查儲存值。

類型檢查讓迴圈跳過非旋轉的行為。第二次載入會將已儲存的檔案讀入另一個簡報物件，因而比較的是持久化資料，而非仍在記憶體中的值。此範例仍假設已知的效果位於主序列的第一個位置；以類型選取行為並不一定能在任意簡報中定位正確的效果。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

輸出為 `Rotation preserved: True`。將相同的類型檢查模式套用至其他行為。若要完整驗證保存，請比較目標圖形、效果、行為類型與順序、計時與路徑指令。對於浮點值，使用數值容差。若簡報的動畫版面未知，請參閱[讀取圖形動畫](/slides/zh-hant/python-java/shape-animation/#read-shape-animations) 以遍歷主序列與互動序列。

## **行為順序、預設與播放**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) 中的順序是效果操作的儲存順序。它不是播放清單，並不會自動讓每個行為等待前一個完成。計時與封閉的效果決定排程。行為可以重疊，同一屬性的操作可能透過 [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) 與 [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate) 互動。切勿僅靠重新排序集合就排程「移動，然後旋轉」；請如[形狀動畫](/slides/zh-hant/python-java/shape-animation/) 所述使用明確的計時或分開的效果。

效果的 [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) 與 [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) 描述其預設。它們並非已編輯行為樹的完整說明。請先選擇預設與子類型後再客製化行為：變更預設可能會重建集合並拋棄自訂操作。例如，將自訂的 Spin 效果改為 Fade 可能會以設定與濾鏡行為取代旋轉行為。變更預設或子類型後請再次檢查集合。清除預設行為也可能移除預設所需的可見性或初始化操作。範例刻意使用可見的圖形並取代其行為，並未重建每個預設的實作。

## **格式相容性**

已保存的行為樹並不保證在每個檢視器或匯出渲染器中有相同的播放效果。請分別檢查已保存的資料與渲染輸出。

| 格式或輸出 | 需要驗證的項目 |
| --- | --- |
| PPTX | 作為本範例的主要格式。重新開啟以驗證可編輯的行為樹，然後在目標 PowerPoint 版本中檢查播放。 |
| PPT | 舊的二進位格式可能與 PPTX 不同。請另行執行儲存‑重新開啟循環與播放測試；不要僅憑 PPTX 成功輸出推斷所有自訂組合皆受支援。 |
| PDF、PNG、JPEG 與其他靜態投影片影像 | 包含靜態投影片表示，並非可播放的行為時間軸或保證的最終動畫畫格。 |
| [HTML5](/slides/zh-hant/python-java/export-to-html5/) | 在匯出選項中啟用圖形動畫時，可播放支援的動畫。請在瀏覽器中測試自訂組合。 |
| [Animated GIF](/slides/zh-hant/python-java/convert-powerpoint-to-animated-gif/) | 儲存已渲染的畫格，未包含可編輯的行為或點擊觸發的互動。請檢查實際渲染的動作。 |
| [Video](/slides/zh-hant/python-java/convert-powerpoint-to-video/) | 將動畫畫格渲染並編碼為影片。支援範圍限於渲染器的[支援動畫與效果](/slides/zh-hant/python-java/convert-powerpoint-to-video/#supported-animations-and-effects)；指令與互動事件不會變成可編輯的時間軸。 |

## **常見問題**

**為何我的效果在未加入任何行為前就已包含行為？**

建立預設效果時可能會同時建立其底層操作。請先檢查它們，再決定是要延伸預設還是取代其行為。

**將行為移至開頭會讓它先播放嗎？**

未必。集合順序並非計時的代替方案。請檢查延遲、持續時間以及同屬性操作之間的相互作用。

**為何結束指令沒有點？**

結束指令標示路徑結束，無需座標。檢查從檔案讀取的路徑時，請留意可能的空點陣列。

**僅完成往返測試是否足以確認播放？**

不夠。重新開啟只能確認您檢查的屬性是否被保存。仍需在投影片播放器或動畫匯出中分別測試，以驗證其視覺行為。