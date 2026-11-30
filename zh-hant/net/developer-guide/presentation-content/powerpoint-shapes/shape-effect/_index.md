---
title: 在 .NET 簡報中套用形狀效果
linktitle: 形狀效果
type: docs
weight: 30
url: /zh-hant/net/shape-effect/
keywords:
- 形狀效果
- 陰影效果
- 反射效果
- 發光效果
- 柔和邊緣效果
- 效果格式
- PowerPoint
- 簡報
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 以進階形狀效果轉換您的 PPT 與 PPTX 檔案──在數秒內打造引人注目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 的效果可用於讓形狀突出，但它們不同於 [填色](/slides/zh-hant/net/shape-formatting/#gradient-fill) 或輪廓。使用 PowerPoint 效果，您可以在形狀上建立逼真的反射、擴散形狀的發光等效果。

![形狀效果](shape-effect.png)

PowerPoint 提供六種可套用於形狀的效果。您可以對形狀套用一個或多個效果。

某些效果組合看起來比其他組合更好。為此，PowerPoint 在 **Preset** 下提供選項。Preset 選項本質上是兩個或多個效果的已知好看組合。這樣，選取預設後，您無需浪費時間測試或組合不同效果以找出合適的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) 類別下提供屬性與方法，讓您在 PowerPoint 簡報中對形狀套用相同的效果。

## **套用陰影效果**

Aspose.Slides for .NET 支援形狀的外部與內部陰影。您可以自訂其顏色、方向、距離與模糊半徑，以符合簡報的設計。

### **套用外部陰影**

使用外部陰影使卡片或面板在投影片背景前脫穎而出。陰影延伸超出形狀邊緣，營造形狀高於投影片的感覺。調整其顏色、方向、距離與模糊半徑，以符合模板的光線與樣式。

此 C# 程式碼示範如何將 [外部陰影效果](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) 套用至矩形：

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![陰影效果](shadow_effect.png)

#### **控制形狀旋轉時的陰影方向**

預設情況下，[RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) 為 `true`，因此陰影會隨形狀一起旋轉。若要使不同旋轉角度的形狀看起來光源來自相同方向，將此屬性設為 `false`，並為它們的陰影設定相同的 [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/)。

此示例建立兩個向右偏移灰色陰影的箭頭 (`Direction = 0`)。接著複製投影片，並將兩個箭頭順時針旋轉 90°。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

在第二張投影片中，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右。兩個陰影的配置方向皆維持 0°。

![PowerPoint 在 90° 旋轉前後的渲染。兩個陰影最初都在右側。旋轉後，左側箭頭的陰影移至下方，右側箭頭的陰影仍在右側。](arrow-shadow-rotation.png)

### **套用內部陰影**

在還原模板的視覺樣式時，使用內部陰影為卡片或面板提供凹陷的外觀。外部陰影延伸於形狀外部，使其看起來凸起；內部陰影則在其邊緣內側投射陰影。

呼叫 [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/)，然後設定 [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/)。較大的值會產生較柔和的邊緣。

此 C# 範例建立一個淡藍色卡片，套用深灰色內部陰影，並將其儲存為 PPTX 檔案：

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![帶有內部陰影的淡藍色矩形](inner_shadow_effect.png)

若要移除內部陰影，請對形狀的效果格式呼叫 [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/)。

### **套用、變更與移除預設陰影**

呼叫 [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) 並設定 [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) 為具名的 [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/)。若要切換樣式，可在同一形狀上變更預設。呼叫 [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) 可在保留填色與輪廓的同時移除陰影。

此範例在每個階段保留矩形的副本。兩個陰影的偏移皆為 10 點。225° 的方向將第一個陰影放在矩形的上方左側，45° 的方向則將第二個陰影放在右下方。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| 原始 | 第一預設 | 第二預設 | 移除後 |
| :---: | :---: | :---: | :---: |
| ![無陰影](preset_shadow_original.png) | ![左上投影](preset_shadow_top_left.png) | ![右下投影](preset_shadow_bottom_right.png) | ![移除後無陰影](preset_shadow_removed.png) |

## **套用反射效果**

若要在 Aspose.Slides for .NET 中套用反射效果，您可以為形狀新增鏡像般的反射，並調整距離、透明度與大小等參數。此效果可提升簡報的美感，使形狀更具精緻與專業的外觀。透過簡單程式碼即可輕鬆實作，快速於多個元素上套用，確保設計一致。

此 C# 程式碼示範如何將 [反射效果](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) 套用至形狀：

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![反射效果](reflection_effect.png)

## **套用發光效果**

若要在 Aspose.Slides for .NET 中為形狀套用發光效果，您可以在形狀周圍加入柔和的光環，並調整顏色與大小等屬性。此效果可使形狀更為突出，為簡報增添吸睛的視覺元素。實作簡單，只需少量程式碼，即可提升投影片的整體外觀。

此 C# 程式碼示範如何將 [發光效果](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) 套用至形狀：

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![發光效果](glow_effect.png)

## **套用柔和邊緣效果**

若要在 Aspose.Slides for .NET 中套用柔和邊緣效果，您可以在形狀的邊緣周圍建立平滑、模糊的過渡。此效果為設計增添更細緻、柔和的外觀，特別適用於需要柔和外觀的版面。您可以輕鬆調整半徑等參數，以在簡報的各種形狀上獲得理想效果。

此 C# 程式碼示範如何將 [柔和邊緣](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) 套用至形狀：

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![柔和邊緣效果](soft_edges_effect.png)

## **套用模糊效果**

使用形狀模糊可在保持形狀可編輯的同時，軟化其填色與輪廓。對形狀的效果格式呼叫 [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/)。半徑以點為單位 (1/72 吋)：使用非負值，值越大模糊程度越強。半徑為零則不改變外觀。

[Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) 設定控制效果的可見範圍。`false` 時，模糊被限制在原始繪製範圍內，包括輪廓；`true` 時，模糊可延伸超出該範圍。兩者皆不會改變形狀的位置或尺寸。

以下比較使用相同的填色、輪廓與形狀尺寸。上排使用 `grow = false`；下排使用 `grow = true`。

![原始矩形與模糊半徑 5 與 15 點的比較，grow 為停用與啟用狀態](shape_blur_comparison.png)

此 C# 範例建立一個橙色矩形搭配深藍色輪廓，套用 5 點模糊，然後再次呼叫 [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) 將其更新為 15 點模糊，並分別儲存兩個模糊狀態，最後呼叫 [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) 並儲存沒有模糊的形狀。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

形狀模糊同時影響填色與輪廓。柔和邊緣效果只淡化形狀邊緣，而陰影模糊僅軟化陰影。影像轉換效果作用於影像內容；本例直接對形狀的效果格式套用模糊，未將形狀轉換為影像。

## **套用填充覆蓋**

形狀的 [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) 定義其基礎填色。呼叫 [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) 可新增第二層填色。使用 [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) 的 [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) 來設定覆蓋顏色。其 [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) 屬性接受一個 [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) 值，以控制兩種填色的混合方式。

此範例保留原始藍色矩形作為比較。對副本套用實心珊瑚色覆蓋，接著在下一個副本只變更混合模式。最後一個副本呼叫 [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) 移除覆蓋，呈現基礎填色。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

在 PowerPoint 中，`Multiply` 使藍色矩形變暗，`Screen` 使其變亮。移除覆蓋後，最後的矩形與原始相同。

![PowerPoint 中四個矩形，從左至右：原始藍色、使用 Multiply 加深、使用 Screen 變亮，以及移除覆蓋後再次呈現藍色](fill_overlay_comparison.png)

## **常見問題**

**我可以對同一個形狀套用多個效果嗎？**

是的，您可以將不同的效果（如陰影、反射和發光）組合在單一形狀上，以創造更具動態感的外觀。

**我可以對哪些形狀套用效果？**

您可以對各種形狀套用效果，包括自動圖案、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組形狀套用效果嗎？**

可以，您可以對群組形狀套用效果。效果將套用於整個群組。