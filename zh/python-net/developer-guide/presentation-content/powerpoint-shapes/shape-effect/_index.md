---
title: 在演示文稿中使用 Python 应用形状效果
linktitle: 形状效果
type: docs
weight: 30
url: /zh/python-net/shape-effect
keywords:
- 形状效果
- 阴影效果
- 反射效果
- 辉光效果
- 柔和边缘效果
- 效果格式
- PowerPoint
- OpenDocument
- 演示文稿
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python 将您的 PPT、PPTX 和 ODP 文件转换为高级形状效果——仅需几秒即可创建引人注目、专业的幻灯片。"
---
## **介绍**

虽然 PowerPoint 中的效果可用于让形状突出，但它们不同于 [填充](/slides/zh/python-net/shape-formatting/#gradient-fill) 或轮廓。使用 PowerPoint 效果，您可以为形状创建逼真的反射、扩散形状的辉光等。

![形状效果](shape-effect.png)

PowerPoint 提供六种可应用于形状的效果。您可以对一个形状应用一种或多种效果。

某些效果组合看起来比其他组合更好。因此，PowerPoint 在 **预设** 下提供了选项。预设选项本质上是一组已知好看的两种或多种效果的组合。通过选择预设，您无需浪费时间测试或组合不同的效果来寻找合适的组合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) 类下提供属性和方法，允许您在 PowerPoint 演示文稿的形状上应用相同的效果。

## **应用阴影效果**

Aspose.Slides for Python via .NET 支持形状的外部阴影和内部阴影。您可以自定义它们的颜色、方向、距离和模糊半径，以匹配演示文稿的设计。

### **应用外部阴影**

使用外部阴影可让卡片或面板在幻灯片背景上脱颖而出。阴影延伸到形状边缘之外，营造出形状悬浮在幻灯片上的感觉。可调整其颜色、方向、距离和模糊半径，以匹配模板的光照和样式。

下面的 Python 代码演示如何将 [外部阴影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) 应用于矩形：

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

![阴影效果](shadow_effect.png)

#### **在形状旋转时控制阴影方向**

默认情况下，[OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) 为 `True`，因此阴影会随形状一起旋转。若希望不同旋转角度的形状看起来都受到同一方向的光照，请将此属性设为 `False` 并为它们的阴影设置相同的 [方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/)。

示例创建了两个带有灰色阴影、向右偏移 42 点（`direction = 0`）的箭头。随后复制幻灯片并将两个箭头顺时针旋转 90°。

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

在第二张幻灯片中，左侧箭头的阴影向下投射，而右侧箭头的阴影仍然向右。两者的配置方向均保持为 0°。

![PowerPoint 渲染前后 90° 旋转的效果。两条阴影起始均在右侧。旋转后，左侧箭头的阴影移动到下方，右侧箭头的阴影仍在右侧。](arrow-shadow-rotation.png)

### **应用内部阴影**

在复现模板的视觉样式时，使用内部阴影可使卡片或面板呈现凹陷效果。外部阴影向形状外部延伸，使其看起来凸起，而内部阴影则在其边缘内部进行遮蔽。

调用 [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/)，然后配置 [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/)。较大的模糊半径值会产生更柔和的边缘。

下面的 Python 示例创建了一个浅蓝色卡片并添加深灰色内部阴影，然后将其保存为 PPTX 文件：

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

![带有内部阴影的浅蓝色矩形](inner_shadow_effect.png)

若要移除内部阴影，请在形状的效果格式上调用 [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/)。

### **应用、修改和移除预设阴影**

调用 [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) 并将阴影的 [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) 属性设为 [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) 的值。要切换样式，可在同一形状上更改预设。调用 [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) 可在保留填充和轮廓的情况下移除阴影。

此示例在同一幻灯片上并排展示四个阶段。每次更改前都会克隆矩形，以便进行对比。两个阴影均偏移 10 点。225° 的方向将第一个阴影放置在矩形左上方，45° 的方向将第二个阴影放置在右下方。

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

| 原始 | 第一个预设 | 第二个预设 | 移除后 |
| :---: | :---: | :---: | :---: |
| ![无阴影](preset_shadow_original.png) | ![左上投影阴影](preset_shadow_top_left.png) | ![右下投影阴影](preset_shadow_bottom_right.png) | ![移除后无阴影](preset_shadow_removed.png) |

## **应用反射效果**

要在 Aspose.Slides for Python via .NET 中应用反射效果，您可以为形状添加镜面反射，并调整距离、透明度和大小等参数。此效果通过为形状增添更精致、专业的外观来提升演示文稿的美感。实现简单，代码短小，可快速在多个元素上统一应用以保持设计的一致性。

下面的 Python 代码演示如何将 [反射效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) 应用于形状：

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

### **控制反射淡入淡出**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) 与 [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) 指定淡入淡出**起始与结束位置**，以渐变距离的百分比表示。[start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) 与 [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) 指定这些位置的**不透明度**。例如，起始位置 0% 和 50%，不透明度分别为 80% 和 0%，则反射在 80% 不透明度开始，渐变至一半时完全透明。

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) 设置反射相对于形状的偏移角度。[fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) 设置不透明度变化的角度。示例将所有五个反射放在各自矩形下方，并保持比例、距离和模糊相同。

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

![一排五个标记矩形。前四个反射向下淡出，最后一个向右淡出。](reflection_fade.png)

插图从左到右展示了五种设置。

- **基线。** 不透明度从 80% 逐渐下降至 0%，覆盖整个反射高度。
- **稍后开始。** 上半部分保持 80% 不透明度，淡出在中部开始。
- **提前结束。** 反射在中部达到 0% 不透明度，下半部分保持透明。
- **不同不透明度。** 淡出跨越整个高度，起始 50% 不透明度，结束 25%，因此底部边缘仍可见。
- **水平淡出。** 将最右侧矩形与最左侧基线进行比较。两者的反射均向下偏移 90°。将淡出角度从 90° 改为 0°，梯度则向右转向。

## **应用辉光效果**

要在 Aspose.Slides for Python via .NET 中为形状应用辉光效果，您可以在形状周围添加柔和的发光光晕，调整颜色和大小等属性。此效果有助于突出形状，使演示文稿更具吸引力且视觉上更为抢眼。实现简便，代码量少，可提升幻灯片的整体外观。

下面的 Python 代码演示如何将 [辉光效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) 应用于形状：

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

![辉光效果](glow_effect.png)

## **应用柔和边缘效果**

要在 Aspose.Slides for Python via .NET 中应用柔和边缘效果，您可以在形状的边缘周围创建平滑、模糊的过渡。这一效果可为设计提供更细腻、精致的外观，适用于需要柔和外观的场景。您可以轻松调节半径等参数，以在演示文稿的各种形状上实现期望的效果。

下面的 Python 代码演示如何将 [柔和边缘](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) 应用于形状：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![柔和边缘效果](soft_edges_effect.png)

## **应用模糊效果**

使用形状模糊可在保持形状可编辑的前提下，使其填充和轮廓变得柔和。对形状的效果格式调用 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/)。半径以点为单位（1/72 英寸），使用非负值，值越大模糊越强。半径为零时外观保持不变。

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 设置控制效果的可见范围。`False` 时，模糊被裁剪至原始绘制范围（包括轮廓）；`True` 时，模糊可超出该范围。两种设置均不改变形状的位置或尺寸。

下面的对比使用相同的填充、轮廓和形状尺寸。上排使用 `grow = False`，下排使用 `grow = True`。

![原始矩形与模糊半径为 5 和 15 点的对比，分别在关闭和开启 grow 时的效果](shape_blur_comparison.png)

此 Python 示例创建一个橙色矩形并添加深蓝色轮廓，先应用 5 点模糊，然后再次调用 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 将模糊半径改为 15 点，并将两种模糊状态保存。随后调用 [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) 保存无模糊的形状。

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

形状模糊同时影响填充和轮廓。柔和边缘效果仅淡化形状的边缘，而阴影模糊仅软化阴影本身。图像转换效果作用于图像内容；本示例直接在形状的效果格式上应用模糊，而不将形状转换为图像。

## **应用填充叠加**

形状的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) 定义其基础填充。调用 [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) 可添加第二层填充。使用 [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) 的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) 设置叠加颜色。其 [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) 属性接受一个 [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) 值，用以控制两层填充的合成方式。

示例保留原始蓝色矩形以供比较。对副本应用纯色珊瑚叠加，然后在下一副本上仅更改混合模式。最后一副本调用 [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) 移除叠加，以显示基础填充。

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

在 PowerPoint 中，`MULTIPLY` 会使蓝色矩形加深，`SCREEN` 会使其变亮。叠加移除后，最后一个矩形恢复为原始颜色。

![PowerPoint 中的四个矩形，从左到右依次为：原始蓝色、使用 Multiply 加深、使用 Screen 变亮以及移除叠加后再次恢复蓝色](fill_overlay_comparison.png)

## **常见问题解答**

**我可以对同一个形状应用多个效果吗？**

可以，您可以在单个形状上组合不同的效果，如阴影、反射和辉光，以实现更具动感的外观。

**我可以对哪些形状应用效果？**

您可以对各种形状应用效果，包括自动形状、图表、表格、图片、SmartArt 对象、OLE 对象等。

**我可以对组合形状应用效果吗？**

可以，您可以对组合形状应用效果，效果将作用于整个组合体。