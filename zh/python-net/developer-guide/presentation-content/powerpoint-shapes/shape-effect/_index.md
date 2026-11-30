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
- 发光效果
- 柔化边缘效果
- 效果格式
- PowerPoint
- OpenDocument
- 演示文稿
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python 将高级形状效果应用于 PPT、PPTX 和 ODP 文件——在几秒钟内创建引人注目、专业的幻灯片。"
---
## **介绍**

虽然 PowerPoint 中的效果可用于使形状突出，但它们不同于 [填充](/slides/zh/python-net/shape-formatting/#gradient-fill) 或轮廓。使用 PowerPoint 效果，您可以在形状上创建逼真的反射、扩散形状的光晕等。

![形状效果](shape-effect.png)

PowerPoint 提供六种可应用于形状的效果。您可以对形状应用一种或多种效果。

某些效果组合看起来比其他组合更好。为此，PowerPoint 在 **Preset** 下提供选项。Preset 选项本质上是一组已知的好看的两种或更多效果的组合。这样，选择预设后，您无需浪费时间测试或组合不同的效果来找到合适的组合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) 类下提供属性和方法，使您能够在 PowerPoint 演示文稿中的形状上应用相同的效果。

## **应用阴影效果**

Aspose.Slides for Python via .NET 支持形状的外部阴影和内部阴影。您可以自定义它们的颜色、方向、距离和模糊半径，以匹配演示文稿的设计。

### **应用外阴影**

使用外部阴影可以使卡片或面板在幻灯片背景上脱颖而出。阴影延伸至形状边缘之外，产生形状被抬起的视觉效果。调整颜色、方向、距离和模糊半径，以匹配模板的光照和样式。

此 Python 代码展示了如何将 [外部阴影效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) 应用于矩形：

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

#### **当形状旋转时控制阴影方向**

默认情况下，[OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) 为 `True`，因此阴影随形状旋转。要使具有不同旋转的形状看起来来自同一方向的光照，将此属性设为 `False` 并为它们的阴影设置相同的 [方向](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/)。

示例创建了两个箭头，灰色阴影向右偏移 42 点（`direction = 0`）。随后复制幻灯片并将两个箭头顺时针旋转 90°。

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

在第二张幻灯片中，左侧箭头的阴影向下投射，而右侧箭头的阴影仍然向右。配置的方向对两个阴影保持 0°。

![PowerPoint 在 90° 旋转前后的渲染。两个阴影都从右侧开始。旋转后，左箭头的阴影向下，而右箭头的阴影仍在右侧。配置的方向对两个阴影保持 0°。](arrow-shadow-rotation.png)

### **应用内部阴影**

在复现模板的视觉样式时，使用内部阴影可以让卡片或面板呈现凹陷的外观。外部阴影延伸至形状外部，使其看起来被抬起，而内部阴影则在其边缘内部着色。

调用 [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/)，然后配置 [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/)。较大的模糊半径值会产生更柔和的边缘。

此 Python 示例创建一个淡蓝色卡片，带有深灰色内部阴影，并将其保存为 PPTX 文件：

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

![带内部阴影的淡蓝色矩形](inner_shadow_effect.png)

要移除内部阴影，请在形状的 EffectFormat 上调用 [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/)。

### **应用、更改和移除预设阴影**

调用 [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) 并将阴影的 [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) 属性设置为 [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) 值。要切换样式，只需在同一形状上更改预设。调用 [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) 可在保留填充和轮廓的情况下移除阴影。

此示例在同一张幻灯片上并排显示四个阶段。每次更改前都会克隆矩形，以便您比较结果。两个阴影的偏移均为 10 点。225° 的方向将第一个阴影放置在矩形的左上方，45° 的方向将第二个阴影放置在右下方。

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
| ![无阴影](preset_shadow_original.png) | ![左上角投影](preset_shadow_top_left.png) | ![右下角投影](preset_shadow_bottom_right.png) | ![移除后无阴影](preset_shadow_removed.png) |

## **应用反射效果**

在 Aspose.Slides for Python via .NET 中应用反射效果，您可以为形状添加镜面反射，并调整距离、透明度和大小等参数。此效果通过为形状增添更精致、专业的外观来提升演示文稿的审美感。实现简单，只需几行代码即可在多个元素之间快速统一设计。

此 Python 代码展示了如何将 [反射效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) 应用于形状：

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

## **应用发光效果**

在 Aspose.Slides for Python via .NET 中为形状应用发光效果，您可以在形状周围添加柔和的光晕，调整颜色和大小等属性。此效果帮助形状突出显示，并为演示文稿增添吸引人、醒目的视觉元素。实现简便，只需少量代码即可提升幻灯片整体外观。

此 Python 代码展示了如何将 [发光效果](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) 应用于形状：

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

![发光效果](glow_effect.png)

## **应用柔化边缘效果**

在 Aspose.Slides for Python via .NET 中应用柔化边缘效果，您可以在形状的边缘周围创建平滑、模糊的过渡。此效果为设计增添更细腻、精致的外观，适用于需要柔和外观的设计。您可以轻松调整半径等参数，以在演示文稿的各种形状上实现所需效果。

此 Python 代码展示了如何将 [柔化边缘](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) 应用于形状：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![柔化边缘效果](soft_edges_effect.png)

## **应用模糊效果**

使用形状模糊可以在保持形状可编辑的前提下柔化其填充和轮廓。对形状的 EffectFormat 调用 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/)。半径以点为单位（1/72 英寸），使用非负值，值越大模糊程度越强。半径为零则保持外观不变。

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 设置控制效果的可视边界。`False` 时，模糊被裁剪到原始绘制边界（包括轮廓）；`True` 时，模糊可以超出这些边界。两种设置均不改变形状的位置或尺寸。

下面的比较在整个过程中使用相同的填充、轮廓和形状尺寸。顶部行使用 `grow = False`；底部行使用 `grow = True`。

![原始矩形与模糊半径为 5 点和 15 点的比较，分别在禁用和启用 grow 情况下](shape_blur_comparison.png)

此 Python 示例创建一个橙色矩形，带深蓝色轮廓，应用 5 点模糊，然后再次调用 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 将模糊提升至 15 点，并保存两种模糊状态。随后调用 [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) 并保存未模糊的形状。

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

形状模糊同时影响填充和轮廓。柔化边缘效果只淡化形状的边缘，而阴影模糊仅软化阴影本身。图像变换效果作用于图像内容；本例直接在形状的 EffectFormat 上应用模糊，而不将形状转换为图像。

## **应用填充覆盖**

形状的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) 定义其基础填充。调用 [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) 可添加第二层填充。使用 [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) 的 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) 设置覆盖颜色。其 [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) 属性接受 [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) 值，以控制两层填充的合成方式。

示例保留原始蓝色矩形以作比较。对副本应用纯色珊瑚覆盖，然后在下一个副本上仅更改混合模式。最后的副本通过调用 [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) 移除覆盖，恢复基础填充。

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

在 PowerPoint 中，`MULTIPLY` 会使蓝色矩形变暗，`SCREEN` 会使其变亮。移除覆盖后，最后的矩形与原始相同。

![PowerPoint 中的四个矩形，从左到右：原始蓝色、使用 Multiply 加深、使用 Screen 变亮，以及移除覆盖后再次为蓝色](fill_overlay_comparison.png)

## **常见问题**

**我可以对同一形状应用多个效果吗？**

是的，您可以在单个形状上组合不同的效果，例如阴影、反射和发光，以创建更具动感的外观。

**我可以对哪些形状应用效果？**

您可以对各种形状应用效果，包括自动形状、图表、表格、图片、SmartArt 对象、OLE 对象等。

**我可以对组合形状应用效果吗？**

可以，您可以对组合形状应用效果，效果将应用于整个组合。