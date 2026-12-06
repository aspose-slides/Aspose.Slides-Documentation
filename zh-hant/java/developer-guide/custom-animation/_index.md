---
title: 在 Java 中建立與修改自訂動畫行為
linktitle: 自訂動畫
type: docs
weight: 151
url: /zh-hant/java/custom-animation/
keywords:
- 自訂動畫
- 動畫行為
- 移動路徑
- PowerPoint
- 簡報
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Java 在 PowerPoint 簡報中建立、檢視與修改自訂動畫行為及可編輯的移動路徑。"
---
## **概觀**

自訂動畫行為讓您能控制動畫效果中的個別操作，例如變更顏色、旋轉圖形或沿可編輯的移動路徑。本指南說明如何建立與組合行為、配置其時序、檢視與修改現有動畫，以及驗證其屬性在儲存與重新開啟投影片後仍能保留。

有關預設效果與點擊觸發，請參閱[形狀動畫](/slides/zh-hant/java/shape-animation/)。

## **了解動畫模型**

動畫的組織結構為 **Timeline → Sequence → Effect → Behaviors**：

- [getTimeline](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getTimeline--) 方法返回投影片時間軸，其中包含主要序列與互動序列。
- [ISequence](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/) 包含效果，可能作用於不同圖形。
- [IEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/) 確定目標圖形、預設、子類型與效果時序。
- 由 [IEffect.getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) 返回的集合包含實作效果的操作：變更顏色、移動、旋轉、設定屬性等等。

## **建立單一行為**

呼叫 [ISequence.addEffect](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) 以建立效果並存取 [getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) 集合。預設可以自動填充此集合。擴充預設時保留其操作，或在有意取代時使用 [clear](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#clear--)。

[IBehaviorFactory](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/) 可建立下列八種行為類型。移動路徑請參閱[建立移動路徑](#build-a-motion-path)。每段程式碼均包含其匯入；將可執行語句放入方法內。後續編輯範例會說明使用的輸出檔案。

### **旋轉**

使用 [createRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) 建立旋轉。[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getBy--) 指定相對角度（度）；[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getFrom--) 和 [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getTo--) 指定端點。

此範例從 Spin 效果開始，將其預設操作以單一旋轉行為取代，並將該操作設定為兩秒持續。90 度的相對角度代表圖形起始方向的四分之一轉向，無需明確設定起始角度。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` 包含一個圖形與一個旋轉行為。下列集合、時序與旋轉編輯範例皆使用此檔案。

### **縮放**

使用 [createScaleEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) 搭配 X/Y 百分比：[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getFrom--) 與 [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getTo--) 描述起始與結束尺寸，而 [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getBy--) 描述相對變化。此處 100 代表原始大小。

範例在兩秒內將兩個維度從 100% 成長至 125%。使用相同的水平與垂直百分比可保持圖形比例；不同的百分比則會使一個維度較另一個更伸展。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new Point2D.Float(100, 100));
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **顏色**

使用 [IColorEffect.setColorSpace](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setColorSpace-int-) 選擇 PowerPoint 在 [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getFrom--) 與 [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getTo--) 填充顏色之間的插值方式。[ColorSpace.RGB](https://reference.aspose.com/slides/java/com.aspose.slides/colorspace/#RGB) 會插值紅、綠、藍三個通道。HSL 使用色相、飽和度與亮度。對於 HSL，[IColorEffect.setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setDirection-int-) 可在[順時鐘或逆時鐘](https://reference.aspose.com/slides/java/com.aspose.slides/colordirection/)方向上繞色相環。兩種方向皆從起始顏色過渡至結束顏色，同時圖形保持位置不變。

範例使用 [createColorEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createColorEffect--) 讓三個矩形的填色從紅色動畫至藍色。三者同時開始並持續六秒。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 開啟 `color-spaces.pptx` 並按 **F5** 開始投影片放映。觀察過渡過程中的填色變化。RGB 矩形會經過深紫色，順時鐘 HSL 矩形會經過綠色，逆時鐘 HSL 矩形會經過亮洋紅。

![三個矩形在 PowerPoint 中分別從紅色變為藍色，途中經過深紫、綠色與洋紅。](color-spaces.gif)

### **濾鏡**

使用 [createFilterEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) 選擇擦除方式。[getType](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getType--)、[getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getSubtype--) 與 [getReveal](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getReveal--) 分別指定濾鏡、方向與是否顯示或隱藏圖形。

此範例設定兩秒的擦除，使用右方向子類別顯示圖形。濾鏡設定屬於效果內的行為，因此在移除預設的原始操作後再進行設定。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **屬性**

使用 [createPropertyEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) 來動畫化不透明度。[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getFrom--)、[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getTo--) 與 [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getBy--) 為字串，會根據 [getValueType](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getValueType--) 與 [getCalcMode](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getCalcMode--) 進行解讀。請選擇端點或相對位移，而非同時設定所有三者。

此處選擇的屬性為不透明度，字串代表從 25% 不透明度變為完全不透明。線性插值描述這兩個值之間的漸變。若將此範例套用至其他屬性，請選擇該屬性適用的值型別與端點值。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **設定**

使用 [createSetEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createSetEffect--) 透過 [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iseteffect/#getTo--) 設定可見性。設定行為不會在端點之間插值。

範例選取可見性屬性，並在行為執行時將字串 `visible` 指派給它。此最小示範的矩形本已可見，因此指派本身可能不會產生明顯的視覺變化。此類操作在結合其他控制圖形隱藏或顯示的效果時才具意義。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **指令**

使用 [createCommandEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) 並設定 [getType](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getType--)、[getCommandString](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getCommandString--) 與 [getShapeTarget](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getShapeTarget--)。將名為 `sample.wav` 的 WAV 錄音檔放置於工作目錄。此範例使用 [addAudioFrameEmbedded](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) 嵌入錄音，並將播放指令附加至音訊框架。

音訊框架同時是效果的目標與指令的目標。這樣會將播放請求連結至嵌入的錄音；單獨的指令字串無法指明要控制哪個媒體物件。此效果設定為在投影片放映時點擊時開始。

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

儲存會將指令寫入 `command.pptx`；不會播放錄音。播放需要支援此指令與其媒體目標的投影片播放器。

## **管理行為集合**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) 支援 [add](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-)、[insert](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-)、[remove](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-)、[removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#removeAt-int-)。此範例開啟 `rotation.pptx`，新增縮放，將其插入至旋轉之前，並移除旋轉。移除後重新插入相同物件會變更其儲存位置而不會產生副本。

編輯順序會將集合從 rotation–scale 變為 scale–rotation，最後僅留下 scale。索引指的是目前的集合，因此移除時使用旋轉在重新排序後的新索引。最終列舉可確認將會被儲存的行為。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

輸出為 `ScaleEffect`：僅保留縮放。集合順序本身不會排程行為依序執行。僅在全部取代時才清除集合。

## **設定行為時序**

[IBehavior.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getTiming--) 會揭露 [ITiming](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/)，與 [IEffect.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getTiming--) 獨立。效果時序排程整個效果；行為時序則描述其內部的單一操作。

### **設定持續時間、延遲、重複與加速**

開啟 `rotation.pptx`，以秒為單位設定持續時間 ([getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDuration--)) 與觸發延遲 ([getTriggerDelayTime](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getTriggerDelayTime--))，然後透過 [setRepeatCount](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#setRepeatCount-float-) 設定重複次數。[getAccelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAccelerate--) 與 [getDecelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDecelerate--) 為持續時間的比例；其總和請保持不超過 1。

輸入檔案即為旋轉範例建立的檔案，第一個行為已知為旋轉。此範例僅變更該行為的時序，90 度角度保持不變。將角度與時序分離，可在不重新建構動畫的情況下調整速度。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

此行為使用兩秒持續時間、半秒延遲，且重複次數為 3。持續時間的前 20% 與後 20% 用於加速與減速。

其他重複政策包括 [getRepeatDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatDuration--)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilEndSlide--)、[getRepeatUntilNextClick](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilNextClick--)；請選擇單一政策，而非同時啟用所有。 [getAutoReverse](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAutoReverse--) 會在正向播放後倒轉播放。加速與減速僅適用於連續變化，不適用於離散的指派或指令。

## **建立移動路徑**

使用 [createMotionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) 建立移動。其 [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getFrom--)、[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getTo--) 與 [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getBy--) 描述以百分比為基礎的座標或位移。若要建立可編輯的路徑，請建立 [MotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/motionpath/) 並透過 [IMotionEffect.setPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-) 指派。 [IMotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/) 儲存路徑指令。

[MotionCommandPathType](https://reference.aspose.com/slides/java/com.aspose.slides/motioncommandpathtype/) 用於選擇操作：

| 命令 | 點數 | 意義 |
| --- | --- | --- |
| MoveTo | 一 | 設定起始位置。 |
| LineTo | 一 | 沿直線段移動至端點。 |
| CurveTo | 三 | 以兩個控制點和端點定義的三次曲線。 |
| CloseLoop | 無 | 返回起始位置。 |
| End | 無 | 完成路徑。 |

[MotionPathPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/motionpathpointstype/) 描述點的編輯特性，例如角點或平滑點。它不會取代命令類型。曲線示例使用曲線點類型，直線段則使用角點類型。

路徑座標以投影片尺寸正規化：X 位移 0.25 代表投影片寬度的四分之一，而非 0.25 點。正向 Y 向下。絕對命令以路徑座標系統指定位置；相對命令則以當前位置的位移為基礎。這與 [getOrigin](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getOrigin--) 選擇路徑參考框架，以及 [getPathEditMode](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getPathEditMode--) 控制圖形移動時路徑的變化方式，屬於不同概念。

### **建立直線路徑**

建立一個起始點、一段直線與結束指令的移動行為。 [IMotionPath.add](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#add-int-java.awt.geom.Point2D.Float---int-boolean-) 需要命令類型、點集合、點類型以及相對座標旗標。

起始指令設定 (0, 0)，直線結束於 (0.25, 0)，使路徑在水平方向上位移投影片寬度的四分之一。結束指令不帶座標點。指派路徑後，將移動行為加入效果，即可將此路徑套用至矩形。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new Point2D.Float[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` 包含一個移動行為與三個路徑指令。以下檔案編輯範例皆基於此已知結構。

### **比較絕對與相對座標**

這兩個路徑物件描述相同路徑。絕對指令的終點為 (0.3, 0.1)；相對指令則在目前位置 (0.2, 0) 上加上 (0.1, 0.1)。

兩條路徑的起始位置相同。對於相對直線，將其 X、Y 位移加至目前位置即得到端點；對於絕對直線，直接讀取端點。若未轉換座標而直接切換旗標，會產生不同的路徑。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

將任一路徑指派給移動行為，即可在簡報中使用。最後的布林參數決定該指令是否使用相對座標。

### **以曲線取代直線**

開啟 `motion.pptx`，將其直線指令換成三次曲線。先提供兩個控制點，最後提供端點。

起始位置由前一指令提供。前兩個點形塑曲線，第三個點是曲線的目的地；它們不是三個連續的目的地。同步更新指令類型、點編輯類型與點陣列，可讓段落在新幾何形狀下保持一致。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.1f, 0), new Point2D.Float(0.2f, 0.1f), new Point2D.Float(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`curve.pptx` 中的路徑仍有三個指令；其中間指令改為曲線。

<!-- visual-explanation:custom-animation:start -->
[![橘色直線段止於 .25,0; 藍色三次曲線取代使用兩個標記控制點，終止於 .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*原始直線止於 (0.25, 0)。其三次曲線取代使用控制點 (0.1, 0) 與 (0.2, 0.1)，最後止於 (0.3, 0.1)。前一指令提供起點；控制點不是連續的目的地。*
<!-- visual-explanation:custom-animation:end -->

## **檢視與編輯已儲存的路徑**

每個 [IMotionCmdPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/) 提供 [getPoints](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPoints--)、[getCommandType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getCommandType--)、[getPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPointsType--) 與 [isRelative](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#isRelative--)。以下範例使用 `motion.pptx` 中已知的三指令路徑。對於任意輸入，請先定位目標效果，並在依索引編輯前檢查指令類型與點數。

### **讀取指令與座標**

在不修改路徑的情況下讀取。結束與關閉迴路指令不需要點，因此需允許 null 點陣列。

輸出會先列出每個數值指令類型與其相對座標旗標，接著列出其點。這讓您在修改路徑前能區分端點與位移。曲線會列出三個點，而此檔案中的直線僅列出一個點。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (Point2D.Float point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

此列舉包含起始點、一個絕對直線終點為 (0.25, 0)，以及結束指令。

### **變更端點**

開啟 `motion.pptx`，將直線的點陣列取代，以移動其端點。

在輸入檔案中，索引 0 為起始指令，索引 1 為直線。取代直線的單一點會改變其目的地，同時不會改變指令類型、時序或在集合中的位置。因為指令使用絕對座標，新的座標對應位置而非位移。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion-endpoint.pptx` 中的直線終點為 (0.4, 0.1)；原始檔案未被變更。

### **取代段落**

使用 [insert](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#insert-int-int-java.awt.geom.Point2D.Float---int-boolean-) 與 [removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#removeAt-int-) 取代 `motion.pptx` 中的直線。插入會將舊的直線移至索引 2。

此示例展示取代指令物件而非編輯其座標的做法。插入後，集合暫時包含起始指令、新直線、舊直線與結束指令。移除索引 2 後，舊直線被捨棄，新的路徑保留下來。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

儲存的路徑仍有三個指令，新的直線終點為 (0.2, 0.1)，結束指令仍在最後。

## **修改與驗證既有行為**

當行為索引未知時，可依類型選取。此範例開啟 `rotation.pptx`，找到其 [IRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/)，變更角度，並在重新開啟後檢查儲存的值。

類型檢查可讓迴圈跳過非旋轉的行為。第二次載入會將已儲存的檔案讀入另一個簡報物件，因而比較的是持久化資料，而非仍在記憶體中的值。此範例仍假設已知的效果位於主要序列的首位；依類型選取行為不會在任意簡報中定位正確的效果。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

輸出為 `Rotation preserved: true`。對其他行為也可套用相同的類型檢查模式。若要完整驗證保存，請比較目標圖形、效果、行為類型與順序、時序以及路徑指令。對浮點值使用數值容差。若簡報的動畫布局未知，請參閱[讀取圖形動畫](/slides/zh-hant/java/shape-animation/#read-shape-animations)以遍歷主要與互動序列。

## **行為順序、預設與播放**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) 中的順序是效果操作的儲存順序。它不是播放列表，並不會自動讓每個行為等待前一個完成。時序與封裝的效果決定排程。行為可以重疊，同一屬性的操作可能透過 [getAdditive](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAdditive--) 與 [getAccumulate](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAccumulate--) 產生相互作用。不要僅透過重新排序集合來排程「先移動再旋轉」；請使用明確的時序或如[形狀動畫](/slides/zh-hant/java/shape-animation/)所述的分離效果。

效果的 [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getType--) 與 [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getSubtype--) 描述其預設。它們並非已編輯行為樹的完整說明。請先選擇預設與子類型，再自訂行為：變更預設可能會重建集合並捨棄您的自訂操作。例如，將自訂的 Spin 效果改為 Fade 會以設定與濾鏡行為取代旋轉行為。變更預設或子類型後請再次檢查集合。清除預設行為也可能移除預設所需的可見性或初始化操作。範例特意使用可見圖形並取代其行為，未重新構建每個預設的實作。

## **格式相容性**

已保存的行為樹並不保證在每個檢視器或匯出渲染器中都有相同的播放效果。請分別檢查已保存的資料與渲染結果。

| 格式或輸出 | 需要驗證的項目 |
| --- | --- |
| PPTX | 以此為本範例的主要格式。重新開啟以驗證可編輯的行為樹，然後在目標 PowerPoint 版本中檢查播放。 |
| PPT | 舊版二進位表示法可能與 PPTX 不同。請執行另一次儲存‑重新開啟循環並測試播放；不要僅憑 PPTX 成功即推斷支援所有自訂組合。 |
| PDF、PNG、JPEG 及其他靜態投影片影像 | 只包含靜態投影片表示，沒有可播放的行為時間軸或保證的最終動畫畫面。 |
| [HTML5](/slides/zh-hant/java/export-to-html5/) | 在匯出選項中啟用形狀動畫時可播放支援的動畫。請在瀏覽器中測試自訂組合。 |
| [Animated GIF](/slides/zh-hant/java/convert-powerpoint-to-animated-gif/) | 儲存的是渲染的影格，而非可編輯的行為或點擊觸發的互動。請檢查實際渲染的運動。 |
| [Video](/slides/zh-hant/java/convert-powerpoint-to-video/) | 將動畫影格渲染並編碼為影片。支援度受渲染器的[支援動畫與效果](/slides/zh-hant/java/convert-powerpoint-to-video/#supported-animations-and-effects)限制；指令與互動事件不會變成可編輯的時間軸。 |

## **常見問題**

**為什麼我的效果在未加入任何行為前就已包含行為？**

建立預設效果時可能會同時建立其底層操作。請先檢視它們，再決定是要擴充預設還是取代其行為。

**將行為移到最前面會讓它先播放嗎？**

未必。集合順序並不能取代時序。請檢查延遲、持續時間，以及同一屬性上操作之間的相互影響。

**為什麼結束指令沒有點？**

結束指令標示路徑的終點，無需座標。從檔案讀取路徑時，請檢查是否為 null 點陣列。

**成功的往返儲存足以確認播放嗎？**

不行。重新開啟可確認您檢查的屬性是否被保留，但仍需在投影片播放器或動畫匯出中分別測試其視覺行為。