---
title: 使用 Python 在簡報中套用形狀效果
linktitle: 形狀效果
type: docs
weight: 30
url: /zh-hant/python-net/shape-effect
keywords:
- 形狀效果
- 陰影效果
- 反射效果
- 發光效果
- 柔化邊緣效果
- 效果格式
- PowerPoint
- OpenDocument
- 簡報
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python 轉換您的 PPT、PPTX 與 ODP 檔案，套用進階形狀效果——在數秒內打造醒目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 中的效果可用於使形狀突出，但它們與 [填色](/slides/zh-hant/python-net/shape-formatting/#gradient-fill) 或輪廓不同。使用 PowerPoint 效果，您可以在形狀上創建逼真的反射、擴散形狀的發光等。

![形狀效果](shape-effect.png)

PowerPoint 提供六種可套用於形狀的效果。您可以對形狀套用一個或多個效果。

某些效果組合看起來比其他組合更好。基於此原因，PowerPoint 在 **Preset** 下提供選項。Preset 選項本質上是已知的好看組合，由兩個或多個效果組成。這樣，透過選取預設，您就不必浪費時間測試或組合不同效果以尋找合適的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) 類別提供屬性與方法，讓您能將相同的效果套用於 PowerPoint 簡報中的形狀。

## **套用陰影效果**

Aspose.Slides for Python via .NET 支援形狀的外部與內部陰影。您可以自訂其顏色、方向、距離與模糊半徑，以符合簡報的設計。

### **套用外部陰影**

使用外部陰影可讓卡片或面板在投影片背景中突出。陰影延伸至形狀邊緣之外，營造形狀從投影片上方升起的感覺。調整其顏色、方向、距離與模糊半徑，以符合範本的光線與樣式。

此 Python 程式碼示範如何將 [外部陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) 套用至矩形：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![陰影效果](shadow_effect.png)

#### **控制形狀旋轉時的陰影方向**

預設情況下，[OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) 為 `True`，因此陰影會隨形狀旋轉。若要讓不同旋轉角度的形狀看起來受到相同方向的光照，請將此屬性設為 `False`，並將它們的陰影設定為相同的 [方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/)。

此範例建立兩個箭頭，灰色陰影向右偏移 42 點 (`direction = 0`)。接著複製投影片，並將兩個箭頭順時針旋轉 90°。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

在第二張投影片上，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右投射。兩個陰影的設定方向皆保持 0°。

![PowerPoint 渲染前後 90° 旋轉。兩個陰影起始在右側。旋轉後，左箭頭的陰影移至下方，右箭頭的陰影仍在右側。](arrow-shadow-rotation.png)

### **套用內部陰影**

在還原範本的視覺樣式時，使用內部陰影可為卡片或面板帶來凹陷的外觀。外部陰影延伸至形狀之外，使其看起來凸起；而內部陰影則在其邊緣內側投射陰影。

呼叫 [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/)，然後設定 [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/)。較大的模糊半徑值會產生較柔和的邊緣。

此 Python 範例建立一個淡藍色卡片，帶有深灰色內部陰影，並將其儲存為 PPTX 檔案：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![帶有內部陰影的淡藍色矩形](inner_shadow_effect.png)

若要移除內部陰影，請在形狀的 effect format 上呼叫 [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/)。

### **套用、變更與移除預設陰影**

呼叫 [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) 並將陰影的 [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) 屬性設定為 [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) 的值。若要切換樣式，可在同一形狀上變更預設。呼叫 [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) 可在保留填色與輪廓的同時移除陰影。

此範例在同一投影片上並排顯示四個階段。它在每次變更前都會克隆矩形，以便您比較結果。兩個陰影均偏移 10 點。方向 225° 將第一個陰影放置在矩形的左上方，而 45° 則將第二個陰影放置在右下方。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| 原始 | 第一個預設 | 第二個預設 | 移除後 |
| :---: | :---: | :---: | :---: |
| ![無陰影](preset_shadow_original.png) | ![左上方投影](preset_shadow_top_left.png) | ![右下方投影](preset_shadow_bottom_right.png) | ![移除後無陰影](preset_shadow_removed.png) |

## **套用反射效果**

在 Aspose.Slides for Python via .NET 中套用反射效果時，您可以為形狀加入鏡面般的反射，並調整距離、透明度與大小等參數。此效果可提升簡報的美感，使形狀更具精緻與專業外觀。透過簡單的程式碼即可輕鬆實作，快速在多個元素上套用以維持一致的設計。

此 Python 程式碼示範如何將 [反射效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) 套用至形狀：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![反射效果](reflection_effect.png)

## **套用發光效果**

在 Aspose.Slides for Python via .NET 中套用發光效果時，您可以在形狀周圍加入柔和、發光的光環，調整顏色與大小等屬性。此效果可協助形狀突出，為簡報增添吸引且醒目的視覺元素。只需少量程式碼即可輕鬆實作，提升投影片的整體外觀。

此 Python 程式碼示範如何將 [發光效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) 套用至形狀：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![發光效果](glow_effect.png)

## **套用柔化邊緣效果**

在 Aspose.Slides for Python via .NET 中套用柔化邊緣效果時，您可以在形狀的邊緣創建平滑、模糊的過渡。此效果增添更細膩且精緻的外觀，非常適合需要柔和外觀的設計。您可以輕鬆調整半徑等參數，以在簡報中的各種形狀上實現所需效果。

此 Python 程式碼示範如何將 [柔化邊緣](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) 套用至形狀：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![柔化邊緣效果](soft_edges_effect.png)

## **套用模糊效果**

使用形狀模糊可柔化形狀的填色與輪廓，同時保持形狀可編輯。對形狀的 effect format 呼叫 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/)。半徑以點 (1/72 英吋) 為單位測量：使用非負值，較大的值會產生更強的模糊。半徑為 0 時外觀不變。

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 設定控制效果的可見範圍。設為 `False` 時，模糊會被裁切至原始繪製的範圍，包括輪廓。設為 `True` 時，模糊可延伸超出該範圍。兩種設定皆不會改變形狀的位置或尺寸。

下表比較在相同填色、輪廓與形狀尺寸下的差異。上排使用 `grow = False`；下排使用 `grow = True`。

![原始矩形與模糊半徑 5 與 15 點的比較，分別在關閉與啟用 grow 時的情況](shape_blur_comparison.png)

此 Python 範例建立一個橙色矩形，搭配深藍色輪廓，先套用 5 點模糊，然後再次呼叫 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 將模糊調整為 15 點。它會儲存兩個模糊狀態，之後呼叫 [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) 並儲存未模糊的形狀。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

形狀模糊同時影響填色與輪廓。柔化邊緣效果會淡化形狀的邊緣，而陰影模糊僅柔化陰影。影像變換效果作用於影像內容；本範例直接對形狀的 effect format 套用模糊，而不將形狀轉換為影像。

## **套用填色覆疊**

形狀的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) 定義其基礎填色。呼叫 [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) 可新增第二層填色。使用 [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) 的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) 來設定覆疊顏色。其 [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) 屬性接受一個 [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) 值，用以控制兩個填色的合成方式。

此範例保留原始的藍色矩形作為比較。它先對複本套用實心珊瑚色覆疊，然後在下一個複本僅變更混合模式。最後一個複本呼叫 [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) 移除覆疊，以顯示基礎填色。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

在 PowerPoint 中，`MULTIPLY` 會使藍色矩形變暗，而 `SCREEN` 會使其變亮。移除覆疊後，最後的矩形與原始相同。

![PowerPoint 中的四個矩形，從左至右：原始藍色、使用 Multiply 加深、使用 Screen 變亮，以及移除覆疊後再度藍色](fill_overlay_comparison.png)

## **FAQ**

**我可以在同一個形狀上套用多個效果嗎？**

是的，您可以在單一形狀上結合不同的效果，例如陰影、反射與發光，以產生更具動態的外觀。

**我可以對哪些形狀套用效果？**

您可以對各種形狀套用效果，包括自動圖案、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組形狀套用效果嗎？**

是的，您可以對群組形狀套用效果。該效果將套用於整個群組。