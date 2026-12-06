---
title: 在 .NET 中建立與修改自訂動畫行為
linktitle: 自訂動畫
type: docs
weight: 151
url: /zh-hant/net/custom-animation/
keywords:
- 自訂動畫
- 動畫行為
- 移動路徑
- PowerPoint
- 簡報
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 在 PowerPoint 簡報中建立、檢查與修改自訂動畫行為和可編輯的移動路徑。"
---
## **概觀**

自訂動畫行為讓您能控制動畫效果中的個別操作，例如變更顏色、旋轉形狀或沿可編輯的移動路徑移動。本指南說明如何建立與組合行為、設定它們的時間、檢查與修改現有動畫，並驗證其屬性在儲存與重新開啟簡報後仍能保留。

如需預先定義的效果與點擊觸發，請參閱[Shape Animation](/slides/zh-hant/net/shape-animation/)。

## **了解動畫模型**

動畫的組織結構為 **Timeline → Sequence → Effect → Behaviors**：

- 投影片的 [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) 包含其主要序列與互動序列。
- [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) 包含效果，可能針對不同的形狀。
- [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) 確定目標形狀、預設、子類型與效果時間。
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) 包含實作效果的操作：變更顏色、移動、旋轉、設定屬性等。

## **建立個別行為**

呼叫[ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) 以建立效果並存取其[Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) 集合。預設會自動填入此集合。擴充預設時保留其操作，或在有意取代時使用[Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/)。

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) 建立下列八種行為類型。移動相關說明請參閱[Build a Motion Path](#build-a-motion-path)。每個建立範例都是完整程式；後續編輯範例會指明使用的輸出檔案。

### **旋轉**

使用[CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) 建立旋轉。[By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) 指定相對角度（度）；[From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) 與[To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) 指定端點。

範例從 Spin 效果開始，將其預設操作取代為單一旋轉行為，並將該操作設定為兩秒持續時間。90 度的相對角度表示形狀起始方向的四分之一轉向，無需明確指定起始角度。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` 包含一個形狀與一個旋轉行為。以下的集合、時間與旋轉編輯範例皆使用此檔案。

### **縮放**

使用[CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) 搭配 X/Y 百分比： [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) 與[To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) 描述起始與結束大小，而[By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) 描述相對變化。此處 100 代表原始大小。

範例在兩秒內將兩個維度從 100% 成長至 125%。使用相同的水平與垂直百分比可保持形狀比例；不同的百分比會使某一維度伸展更多。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **顏色**

選擇 PowerPoint 在[From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/)與[To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/)填充顏色之間的插值方式，使用[IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/)。[ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) 會對紅、綠、藍通道插值。HSL 使用色相、飽和度與亮度。對於 HSL，[IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) 選擇在色相環上的[順時針或逆時針](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) 路徑。兩種方向皆從起始顏色播放至結束顏色，且形狀保持不變。

範例使用[CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) 讓三個矩形的填色從紅色過渡到藍色。三個矩形同時開始，持續六秒。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

開啟 `color-spaces.pptx` 並按 **F5** 開始投影片放映。觀察填色在過渡過程中的變化。RGB 矩形會經過深紫色，順時針 HSL 矩形會經過綠色，逆時針 HSL 矩形會經過亮品紅。

![三個矩形分別在 PowerPoint 中從紅色變為藍色，過程經過深紫、綠色與品紅。](color-spaces.gif)

### **篩選**

使用[CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) 選擇抹除方式。[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/)、[Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/) 與[Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) 分別指定篩選器、方向，以及是顯示或隱藏形狀。

此範例設定兩秒的抹除，使用右方向子類別顯示形狀。篩選器設定屬於效果內的行為，因此在移除預設原始操作後再進行設定。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **屬性**

使用[CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) 讓不透明度產生動畫。[From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/)、[To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/) 與[By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) 為字串，會依[ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) 與[CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/) 解析。請依需求選擇端點或相對偏移，避免同時設定全部三個。

此例選取的屬性為不透明度，數字字串表示從 25% 不透明度變為完全不透明。線性插值描述這兩個值之間的逐漸變化。將此範例套用至其他屬性時，請選擇適合的值類型與端點值。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **設定**

使用[CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) 透過[To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/) 指定可見性。設定行為不會在端點之間插值。

範例選取可見性屬性，並在行為執行時將字串 `visible` 指派給它。此最小簡報中矩形已經是可見的，因此指派本身可能不會產生明顯的視覺變化。此類操作在配合其他控制形狀隱藏或顯示的效果時很有用。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **指令**

使用[CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) 並設定[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/)、[CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/) 與[ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/)。將名稱為 `sample.wav` 的 WAV 錄音檔放置於工作目錄。此範例使用[AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) 將其嵌入，並將播放指令附加至音訊框架。

音訊框架同時是效果的目標與指令的目標。這樣可將播放請求連結至嵌入的錄音；僅有指令字串本身並不會指明要控制哪個媒體物件。效果設定為在投影片放映期間的點擊時啟動。

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

儲存會將指令保存在 `command.pptx` 中；它不會播放錄音。要播放必須使用支援該指令與其媒體目標的投影片播放程式。

## **管理行為集合**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) 支援[Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/)、[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/)、[Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/)、以及[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/)。此範例開啟 `rotation.pptx`，加入縮放，將其插入至旋轉之前，然後移除旋轉。移除並重新插入同一物件會變更其在集合中的位置，但不會產生副本。

編輯順序將集合從 rotation–scale 變為 scale–rotation，最後只剩下 scale。索引指向當前集合，因此在重新排序後，移除使用的是旋轉的新索引。最終列舉確認將被儲存的行為。

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

輸出為 `ScaleEffect`：僅保留縮放。僅靠集合順序不會自動排程行為依序執行。僅在全部取代其操作時才使用 Clear。

## **設定行為時間**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) 會公開[ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/)，獨立於[IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/)。效果時間排程封閉的效果；行為時間則描述其內部的操作。

### **設定持續時間、延遲、重複與加速**

開啟 `rotation.pptx` 並以秒為單位設定[Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) 與[TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/)，再設定[RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/)。[Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) 與[Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) 為持續時間的比例，兩者總和不得超過 1。

輸入檔案為旋轉範例所建立的檔案，第一個行為已知為旋轉。此範例僅變更該行為的時間設定，90 度角度保持不變。將角度與時間分離，可在不重新建立動畫的情況下調整速度。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

此行為使用兩秒持續時間、半秒延遲，且重複次數為 3。前後各 20% 的持續時間用於加速與減速。

其他重複政策包括[RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/)、[RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/)、以及[RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/)，請選擇其中一種，而非同時啟用多種。[AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) 會在正向播放後反向播放。加速與減速只適用於連續變化，不適用於離散指派或指令。

## **建立移動路徑**

使用[CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) 建立移動。其[From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/)、[To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/)、以及[By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) 描述以百分比為基礎的座標或偏移。若需可編輯的路徑，請建立[MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) 並指派給[IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/)。[IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) 儲存路徑指令。

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) 選擇操作類型：

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | 設定起始位置。 |
| LineTo | One | 沿直線段移動至端點。 |
| CurveTo | Three | 依兩個控制點與端點形成的三次曲線移動。 |
| CloseLoop | None | 返回起始位置。 |
| End | None | 結束路徑。 |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) 描述點的編輯特性，例如角點或平滑點。它不會取代指令類型。曲線範例使用曲線點類型，直線段則使用角點類型。

路徑座標以投影片尺寸正規化：X 位移 0.25 代表投影片寬度的四分之一，而非 0.25 點。Y 為正向向下。絕對指令以路徑座標系統指定位置；相對指令則以目前位置的偏移表示。這與[Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/)（選擇路徑的參考框架）以及[PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/)（控制形狀移動時路徑的行為）分開。

### **建立直線路徑**

建立包含起始點、一條直線段與結束指令的移動行為。[IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) 需要指令類型、其點、點類型，以及相對座標旗標。

起始指令設定 (0, 0)，線段於 (0.25, 0) 結束，產生投影片寬度四分之一的水平位移。結束指令沒有座標點。指派路徑後，將移動行為加入效果，即可將此路徑連結至矩形。

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` 包含一個移動行為與三條路徑指令。以下的檔案編輯範例皆基於此結構。

### **比較絕對與相對座標**

這兩個路徑物件描述相同的路徑。絕對指令於 (0.3, 0.1) 結束；相對指令則在目前位置 (0.2, 0) 上加上 (0.1, 0.1)。

兩條路徑起點相同。對於相對線段，將其 X、Y 偏移加至目前位置即得到端點；對於絕對線段，直接讀取端點。若未轉換座標就切換旗標，將會產生不同的路徑。

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

將任一路徑指派給移動行為，即可在簡報中使用。最後的布林參數選擇該指令是否使用相對座標。

<!-- visual-explanation:custom-animation:start -->
[![等效路徑起點為 .2,0，終點為 .3,.1，可使用絕對端點或相對 .1,.1 偏移。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*兩條路徑指令皆在 (0.3, 0.1) 結束。絕對指令直接指定該端點；相對指令則在目前位置 (0.2, 0) 上加上 (0.1, 0.1)。圖示顯示的是路徑座標的算術運算，而非投影片像素的實測。*
<!-- visual-explanation:custom-animation:end -->

### **將直線替換為曲線**

開啟 `motion.pptx`，將其線段指令替換為三次曲線。先提供兩個控制點，最後提供端點。

起始位置由前一指令提供。前兩個點塑造曲線形狀，第三個點為目的地；它們並非三個連續的目的地。同時更新指令類型、點編輯類型與點陣列，可確保段落與新幾何保持一致。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

`curve.pptx` 的路徑仍有三條指令，唯一變更的是中間指令改為曲線。

## **檢查與編輯已儲存的路徑**

每個[IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) 皆公開[Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/)、[CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/)、[PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/)、以及[IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/)。以下範例皆使用 `motion.pptx` 中已知的三指令路徑。對於任意輸入，請先定位目標效果，並在依索引編輯前檢查指令類型與點數。

### **讀取指令與座標**

僅讀取路徑而不做變更。結束與閉環指令不需要點，需允許空點陣列。

輸出會在列出點之前，先顯示每個指令的相對座標旗標，讓您在修改路徑前能區分端點與偏移。曲線會列出三個點，而此檔案中的直線僅列出一個點。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

列舉結果包含起始點、絕對線段於 (0.25, 0) 結束，以及結束指令。

### **變更端點**

開啟 `motion.pptx`，取代線段的點陣列以移動其端點。

在輸入檔案中，索引 0 為起始指令，索引 1 為線段。取代線段的單一點會改變其目的地，但不會改變指令類型、時間或在集合中的位置。因為指令使用絕對座標，新點對應的是位置而非偏移。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

`motion-endpoint.pptx` 中的線段結束於 (0.4, 0.1)；原始檔案保持不變。

### **替換段落**

使用[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) 與[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) 取代 `motion.pptx` 中的線段。插入會將舊的線段向後移至索引 2。

此示範說明替換指令物件，而非編輯其現有座標。插入後，集合暫時包含起始指令、新線段、舊線段與結束指令。移除索引 2 後，舊線段被刪除，新的路徑保留。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

儲存的路徑仍有三條指令，新的線段結束於 (0.2, 0.1)，結束指令仍為最後。

## **修改與驗證既有行為**

當行為的索引未知時，可依類型選取。此範例開啟 `rotation.pptx`，找到其 [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/)，變更角度，並在重新開啟後檢查儲存的值。

類型檢查允許迴圈跳過非旋轉的行為。第二次載入會將已儲存的檔案讀入另一個簡報物件，因而比較的是已持久化的資料，而非仍在記憶體中的值。此範例仍假設已知的效果是主序列中的第一個；依類型選取行為並不保證在任意簡報中找到正確的效果。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

輸出為 `Rotation preserved: True`。對其他行為可套用相同的類型檢查模式。若要完整驗證，請比較目標形狀、效果、行為類型與順序、時間與路徑指令。對於浮點值，使用數值容差。若簡報的動畫佈局不明，請參閱[Read Shape Animations](/slides/zh-hant/net/shape-animation/#read-shape-animations) 以遍歷主序列與互動序列。

## **行為順序、預設與播放**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) 中的順序即效果操作的儲存順序。它不是每個行為自動等候前一個的播放清單。時間與封閉的效果決定排程。行為可以重疊，且同屬性的操作可能透過[Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) 與[Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/) 互動。不要僅靠重新排序集合來排程「先移動再旋轉」；請使用明確的時間設定或如[Shape Animation](/slides/zh-hant/net/shape-animation/) 中所述的分離效果。

效果的[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) 與[Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) 描述其預設。它們並非已編輯行為樹的完整描述。在自訂行為前先選擇預設與子類型：變更預設可能會重建集合並捨棄您的自訂操作。例如，將自訂的 Spin 效果改為 Fade，可能會以 set 與 filter 行為取代其旋轉行為。變更預設或子類型後請再次檢查集合。清除預設行為也可能會移除預設所需的可見性或初始化操作。範例刻意使用可見的形狀並取代其行為，未重新構建每個預設的實作。

## **格式相容性**

已保留的行為樹並不保證在每個檢視器或匯出渲染器中都有相同的播放效果。請分別檢查儲存的資料與渲染的輸出。

| 格式或輸出 | 需驗證項目 |
| --- | --- |
| PPTX | 使用此格式作為本範例的主要格式。重新開啟以驗證可編輯的行為樹，然後在目標 PowerPoint 版本中檢查播放效果。 |
| PPT | 舊版二進位表示可能與 PPTX 不同。請執行另一次儲存‑重新開啟循環與播放測試；不要僅依 PPTX 成功輸出就推斷支援所有自訂組合。 |
| PDF、PNG、JPEG 以及其他靜態投影片影像 | 僅包含靜態投影片表示，未包含可播放的行為時間軸或保證的最終動畫畫面。 |
| [HTML5](/slides/zh-hant/net/export-to-html5/) | 在匯出選項啟用形狀動畫時可播放支援的動畫。請在瀏覽器中測試自訂組合。 |
| [Animated GIF](/slides/zh-hant/net/convert-powerpoint-to-animated-gif/) | 儲存渲染的影格，而非可編輯的行為或點擊觸發的互動。請檢查實際渲染的移動。 |
| [Video](/slides/zh-hant/net/convert-powerpoint-to-video/) | 渲染動畫影格並編碼為影片。支援度受渲染器的[支援動畫與效果](/slides/zh-hant/net/convert-powerpoint-to-video/#supported-animations-and-effects) 限制；指令與互動事件不會成為可編輯的時間軸。 |

## **常見問題**

**為什麼我的效果在未加入任何行為前就已含有行為？**

建立預先定義的效果時，可能會同時建立其底層操作。請先檢查它們，再決定是要擴充預設還是取代其行為。

**將行為移到開頭會讓它先播放嗎？**

不一定。集合順序並非時間的替代方案。請檢查延遲、持續時間以及同屬性操作之間的互動。

**為什麼結束指令沒有點？**

結束指令標示路徑的終點，不需要座標。從檔案讀取路徑時，請檢查是否為空點陣列。

**成功的往返儲存是否足以確認播放？**

不行。重新開啟只能確認您檢查的屬性是否保留。仍需在投影片播放程式或動畫匯出中分別測試，以確認其視覺行為。