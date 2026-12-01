---
title: 在簡報中使用 Python 套用形狀效果
linktitle: 形狀效果
type: docs
weight: 30
url: /zh-hant/python-net/shape-effect
keywords:
- 形狀效果
- 陰影效果
- 反射效果
- 發光效果
- 柔和邊緣效果
- 效果格式
- PowerPoint
- OpenDocument
- 簡報
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python 以進階形狀效果轉換您的 PPT、PPTX 與 ODP 檔案——在數秒內打造引人注目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 中的效果可用於使形狀突出，但它們不同於 [填色](/slides/zh-hant/python-net/shape-formatting/#gradient-fill) 或輪廓。使用 PowerPoint 效果，您可以在形狀上建立逼真的反射、擴散形狀的發光等。

![形狀效果](shape-effect.png)

PowerPoint 提供六種可套用於形狀的效果。您可以對形狀套用一個或多個效果。

某些效果組合比其他組合更好看。基於此原因，PowerPoint 在 **Preset** 下提供選項。Preset 選項本質上是一組已知好看的兩個或多個效果的組合。透過選取預設，您無需花時間測試或組合不同的效果以找出合適的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) 類別中提供屬性與方法，讓您能將相同的效果套用於 PowerPoint 簡報中的形狀。

## **套用陰影效果**

Aspose.Slides for Python via .NET 支援形狀的外部與內部陰影。您可以自訂其顏色、方向、距離及模糊半徑，以符合簡報的設計需求。

### **套用外部陰影**

使用外部陰影可讓卡片或面板在投影片背景中突顯。陰影延伸至形狀邊緣之外，營造形狀凌空於投影片之上的感覺。調整其顏色、方向、距離與模糊半徑，以符合範本的光線與樣式。

以下 Python 程式碼示範如何將 [外部陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) 套用至矩形：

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

#### **在形狀旋轉時控制陰影方向**

預設情況下，[OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) 為 `True`，因此陰影會隨形狀旋轉。若要讓不同旋轉的形狀看起來從相同方向受光，請將此屬性設為 `False`，並為其陰影設定相同的 [方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/)。

此範例建立兩支灰色陰影的箭頭，陰影向右偏移 42 點 (`direction = 0`)。接著複製投影片，並將兩支箭頭順時針旋轉 90°。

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

在第二張投影片中，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右。設定的方向仍為兩個陰影的 0°。

![PowerPoint 在 90° 旋轉前後的呈現。兩個陰影均起始於右側。旋轉後，左側箭頭的陰影移至下方，右側箭頭的陰影仍在右側。](arrow-shadow-rotation.png)

### **套用內部陰影**

在重現範本的視覺樣式時，使用內部陰影可為卡片或面板營造凹陷的外觀。外部陰影延伸至形狀外部，使其看起來凸起；而內部陰影則在其邊緣內側著色。

呼叫 [啟用內部陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/)，然後設定 [內部陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/)。較大的模糊半徑值會產生較柔和的邊緣。

以下 Python 範例建立一個淡藍色卡片，帶有深灰色內部陰影，並將其儲存為 PPTX 檔案：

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

![淡藍色矩形與內部陰影](inner_shadow_effect.png)

若要移除內部陰影，請在形狀的 effect format 上呼叫 [停用內部陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/)。

### **套用、變更與移除預設陰影**

呼叫 [啟用預設陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) 並將陰影的 [預設](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) 屬性設定為 [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) 值。若要切換樣式，可在同一形狀上變更預設。呼叫 [停用預設陰影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) 可在保留填色與輪廓的前提下移除陰影。

此範例在同一投影片上並排展示四個階段。每次變更前都複製矩形，以便比較結果。兩個陰影皆偏移 10 點。225° 的方向將第一個陰影放置於矩形的左上方，45° 的方向則將第二個陰影放置於右下方。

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

| 原始 | 第一預設 | 第二預設 | 移除後 |
| :---: | :---: | :---: | :---: |
| ![無陰影](preset_shadow_original.png) | ![左上陰影](preset_shadow_top_left.png) | ![右下陰影](preset_shadow_bottom_right.png) | ![移除後無陰影](preset_shadow_removed.png) |

## **套用反射效果**

若要在 Aspose.Slides for Python via .NET 中套用反射效果，您可以為形狀加入鏡射般的反射，並調整距離、透明度與大小等參數。此效果可提升簡報的美感，使形狀看起來更精緻且具專業感。只需簡單程式碼即可快速於多個元素上套用，確保設計的一致性。

以下 Python 程式碼示範如何將 [反射效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) 套用至形狀：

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

### **控制反射淡化**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) 與 [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) 指定淡化的**起始位置**與**結束位置**，以漸層距離的百分比表示。[start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) 與 [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) 指定在該位置的**不透明度**。例如，位置為 0% 與 50%，不透明度為 80% 與 0% 時，反射從 80% 不透明度開始，於漸層中途變為完全透明。

[方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) 設定反射相對於形狀的偏移角度。[淡化方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) 設定不透明度變化的角度。範例將五個反射全部放在矩形下方，且保持比例、距離與模糊度相同。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![同一排的五個標記矩形。前四個反射向下淡化，最後一個向右淡化。](reflection_fade.png)

- **基線。** 不透明度從 80% 下降至 0%，覆蓋整個反射高度。
- **較晚開始。** 上半部保持 80% 不透明度。淡化在中間開始。
- **較早結束。** 反射在中間達到 0% 不透明度，下半部變為透明。
- **不同不透明度。** 淡化覆蓋全高，從 50% 不透明度開始，結束於 25%，因此底部邊緣仍可見。
- **水平淡化。** 將最右側矩形與最左側的基線作比較。兩個反射皆向下偏移 90°。將淡化角度從 90° 改為 0°，則漸層向右。

## **套用發光效果**

若要在 Aspose.Slides for Python via .NET 中套用發光效果，您可以在形狀周圍加入柔和的光暈，並調整顏色與大小等屬性。此效果有助於讓形狀突出，並為簡報增添吸睛的視覺元素。只需少量程式碼即可輕鬆實作，提升投影片的整體觀感。

以下 Python 程式碼示範如何將 [發光效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) 套用至形狀：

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

## **套用柔和邊緣效果**

若要在 Aspose.Slides for Python via .NET 中套用柔和邊緣效果，您可以在形狀的邊緣周圍創建平滑、模糊的過渡。此效果可為設計增添更細膩、精緻的外觀，適合需要柔和外觀的版面。您可以輕鬆調整半徑等參數，以在簡報中的各種形狀上達成期望的效果。

以下 Python 程式碼示範如何將 [柔和邊緣](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) 套用至形狀：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![柔和邊緣效果](soft_edges_effect.png)

## **套用模糊效果**

使用形狀模糊可在保持形狀可編輯的前提下，柔化其填色與輪廓。呼叫 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 於形狀的 effect format。半徑以點為單位 (1/72 吋)：使用非負值，數值越大模糊程度越強。半徑為 0 時不會改變外觀。

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 設定控制效果的可見範圍。設定為 `False` 時，模糊會被裁切至原始繪製範圍（包含輪廓）。設定為 `True` 時，模糊可延伸至該範圍之外。兩種設定皆不會改變形狀的位置或尺寸。

下方比較使用相同的填色、輪廓與形狀尺寸。上排使用 `grow = False`；下排使用 `grow = True`。

![原始矩形與模糊半徑 5 與 15 點的比較，分別在未啟用與啟用 grow 時的效果](shape_blur_comparison.png)

以下 Python 範例建立一個橙色矩形，外框為深藍色，先套用 5 點模糊，然後再次呼叫 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 改為 15 點模糊，並分別儲存兩個模糊狀態；最後呼叫 [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) 並儲存不含模糊的形狀。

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

形狀模糊同時影響填色與輪廓。柔和邊緣效果會淡化形狀的邊緣，而陰影模糊僅柔化陰影。影像轉換效果作用於圖像內容；此範例直接在形狀的 effect format 上套用模糊，而不需將形狀轉換為圖像。

## **套用填色覆蓋**

形狀的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) 定義其基礎填色。呼叫 [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) 可新增第二層填色。使用 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) 設定 [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) 的覆蓋顏色。其 [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) 屬性接受 [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) 值，以控制兩層填色的混合方式。

以下範例保留原始藍色矩形作為比較。先對複本套用實心珊瑚色覆蓋，然後在下一個複本只變更混合模式。最後對最後一個複本呼叫 [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) 以移除覆蓋，顯示基礎填色。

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

PowerPoint 中的四個矩形，從左至右：原始藍色，使用 Multiply 變暗，使用 Screen 變亮，移除覆蓋後再次為藍色。

![PowerPoint 中的四個矩形，從左至右：原始藍色，使用 Multiply 變暗，使用 Screen 變亮，移除覆蓋後再次為藍色](fill_overlay_comparison.png)

## **常見問題**

**我可以對同一形狀套用多個效果嗎？**

是的，您可以在單一形狀上結合不同的效果，例如陰影、反射與發光，以打造更具動態的外觀。

**我可以對哪些形狀套用效果？**

您可以對各種形狀套用效果，包括自動圖形、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組形狀套用效果嗎？**

可以，您可以對群組形狀套用效果，該效果將套用於整個群組。