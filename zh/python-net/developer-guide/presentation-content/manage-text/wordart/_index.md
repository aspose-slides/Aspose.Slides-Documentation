---
title: 在 Python 中创建和应用 WordArt 效果
linktitle: 文字艺术
type: docs
weight: 110
url: /zh/python-net/wordart/
keywords:
- 文字艺术
- 创建文字艺术
- 文字艺术模板
- 文字艺术效果
- 阴影效果
- 反射效果
- 发光效果
- 文字艺术变换
- 3D 效果
- 外部阴影效果
- 内部阴影效果
- Python
- Aspose.Slides
description: "在 Aspose.Slides for Python via .NET 中创建和自定义 WordArt 效果。此分步指南帮助开发者使用 Python 为演示文稿添加专业文本。"
---
## **概述**

WordArt 效果允许您使用填充、轮廓、阴影、反射、发光、变换和 3D 格式来样式化文本。本文说明如何在未安装 Microsoft Office 的情况下，使用 Aspose.Slides for Python via .NET 在 PowerPoint 演示文稿中创建和自定义这些效果。

## **创建简单的 WordArt 模板并应用于文本**

以下示例通过设置文本、字体、图案填充和轮廓来构建简单的 WordArt 样式。

每个示例都会创建一个新演示文稿并在其第一张幻灯片上添加一个矩形；不需要输入文件。第一个示例将文本设置为 "Aspose.Slides"。形状的位置和尺寸以点为单位测量：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame

    portion = text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
```

将字体设置为 36 点的 Arial Black，以使格式更明显：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36
```

应用具有深橙色前景和白色背景的 [SMALL_GRID](https://reference.aspose.com/slides/python-net/aspose.slides/patternstyle/) 图案，然后添加宽度为 1 点的黑色文本轮廓：

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.fill_format.fill_type = slides.FillType.PATTERN
    portion.portion_format.fill_format.pattern_format.fore_color.color = draw.Color.dark_orange
    portion.portion_format.fill_format.pattern_format.back_color.color = draw.Color.white
    portion.portion_format.fill_format.pattern_format.pattern_style = slides.PatternStyle.SMALL_GRID

    portion.portion_format.line_format.width = 1
    portion.portion_format.line_format.fill_format.fill_type = slides.FillType.SOLID
    portion.portion_format.line_format.fill_format.solid_fill_color.color = draw.Color.black
```

生成的文本：

![简单的 WordArt 模板](WordArt_template.png)

## **应用其他 WordArt 效果**

以下示例演示如何对文本应用阴影、反射、发光、变换和 3D 效果。

### **应用外部阴影效果**

外部阴影通过在文本后放置阴影来增加深度。您可以自定义其颜色、方向、距离、模糊半径、缩放和倾斜。

此示例调用 [enable_outer_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_outer_shadow_effect/) 并将阴影设置为黑色，模糊半径为 4 点，方向为 230 度，距离为 30 点。缩放值为 100 可保持阴影大小，而水平倾斜将其倾斜 20 度。Alpha 变换将其不透明度设置为 32%：

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_outer_shadow_effect()
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color = draw.Color.black
    portion.portion_format.effect_format.outer_shadow_effect.scale_horizontal = 100
    portion.portion_format.effect_format.outer_shadow_effect.scale_vertical = 100
    portion.portion_format.effect_format.outer_shadow_effect.blur_radius = 4
    portion.portion_format.effect_format.outer_shadow_effect.direction = 230
    portion.portion_format.effect_format.outer_shadow_effect.distance = 30
    portion.portion_format.effect_format.outer_shadow_effect.skew_horizontal = 20
    portion.portion_format.effect_format.outer_shadow_effect.skew_vertical = 0
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.32)
```

生成的文本：

![外部阴影效果](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- 当外部阴影和预设阴影同时使用时，仅应用外部阴影。
- 如果外部阴影和内部阴影同时使用，生成的效果取决于 PowerPoint 版本。例如，在 PowerPoint 2013 中，效果会加倍，而在 PowerPoint 2007 中，仅应用外部阴影。
{{% /alert %}}

### **应用反射效果**

反射会创建文本的镜像副本。调整其位置、缩放、模糊和不透明度以控制外观。

此示例调用 [enable_reflection_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_reflection_effect/) 并将反射垂直翻转，缩放为 -100%。它使用 0.5 点的模糊半径和 4.72 点的距离。沿反射的 0% 到 60% 位置，不透明度从 60% 降至 0.9%：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_reflection_effect()
    portion.portion_format.effect_format.reflection_effect.blur_radius = 0.5
    portion.portion_format.effect_format.reflection_effect.distance = 4.72
    portion.portion_format.effect_format.reflection_effect.start_pos_alpha = 0
    portion.portion_format.effect_format.reflection_effect.end_pos_alpha = 60
    portion.portion_format.effect_format.reflection_effect.direction = 90
    portion.portion_format.effect_format.reflection_effect.scale_horizontal = 100
    portion.portion_format.effect_format.reflection_effect.scale_vertical = -100
    portion.portion_format.effect_format.reflection_effect.start_reflection_opacity = 60
    portion.portion_format.effect_format.reflection_effect.end_reflection_opacity = 0.9
    portion.portion_format.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM_LEFT
```

生成的文本：

![反射效果](reflection_effect.png)

有关渐变位置、不透明度值和淡出角度的可视化比较，请参阅 [控制反射淡入](/slides/zh/python-net/shape-effect/#control-the-reflection-fade)。

### **应用发光效果**

发光在文本周围添加柔和的彩色轮廓。调整其颜色、不透明度和半径以控制效果。

此示例调用 [enable_glow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_glow_effect/) 并应用 54% 不透明度、半径为 7 点的红色发光：

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_glow_effect()
    portion.portion_format.effect_format.glow_effect.color.color = draw.Color.red
    portion.portion_format.effect_format.glow_effect.color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.54)
    portion.portion_format.effect_format.glow_effect.radius = 7
```

生成的文本：

![发光效果](glow_effect.png)

### **应用 WordArt 变换**

WordArt 变换会弯曲、拉伸或扭曲一段文本。

将 [transform](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/transform/) 设置为 [ARCH_UP_POUR](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) 以向上弯曲整个文本框：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"
    text_frame.text_frame_format.transform = slides.TextShapeType.ARCH_UP_POUR
```

生成的文本：

![WordArt 变换](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for Python via .NET 提供了一组预定义的 [变换类型](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/)。
{{% /alert %}}

### **对形状和文本应用 3D 效果**

您可以对形状或其文本应用 3D 效果。斜角、拉伸、灯光和相机设置控制最终外观。

以下示例使用 [ThreeDFormat](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/) 为矩形添加圆形斜角、橙色拉伸和深红色轮廓。斜角尺寸、拉伸高度、轮廓宽度和深度均以点为单位。塑料材质、围绕 Z 轴旋转 40 度的平衡灯光和透视相机定义了其外观：

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    auto_shape.text_frame.text = "Aspose.Slides"

    auto_shape.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_bottom.height = 10.5
    auto_shape.three_d_format.bevel_bottom.width = 10.5

    auto_shape.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_top.height = 12.5
    auto_shape.three_d_format.bevel_top.width = 11

    auto_shape.three_d_format.extrusion_color.color = draw.Color.orange
    auto_shape.three_d_format.extrusion_height = 6

    auto_shape.three_d_format.contour_color.color = draw.Color.dark_red
    auto_shape.three_d_format.contour_width = 1.5

    auto_shape.three_d_format.depth = 3

    auto_shape.three_d_format.material = slides.MaterialPresetType.PLASTIC

    auto_shape.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    auto_shape.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    auto_shape.three_d_format.light_rig.set_rotation(0, 0, 40)

    auto_shape.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

生成的形状：

![形状 3D 效果](shape_3D_effect.png)

此示例通过 [TextFrameFormat.three_d_format](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/three_d_format/) 将类似的 3D 格式应用于文本。较小的斜角塑造字母边缘，而拉伸和灯光为文本提供深度：

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"

    text_frame.text_frame_format.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_bottom.height = 3.5
    text_frame.text_frame_format.three_d_format.bevel_bottom.width = 3.5

    text_frame.text_frame_format.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_top.height = 4
    text_frame.text_frame_format.three_d_format.bevel_top.width = 4

    text_frame.text_frame_format.three_d_format.extrusion_color.color = draw.Color.orange
    text_frame.text_frame_format.three_d_format.extrusion_height = 6

    text_frame.text_frame_format.three_d_format.contour_color.color = draw.Color.dark_red
    text_frame.text_frame_format.three_d_format.contour_width = 1.5

    text_frame.text_frame_format.three_d_format.depth = 3

    text_frame.text_frame_format.three_d_format.material = slides.MaterialPresetType.PLASTIC

    text_frame.text_frame_format.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    text_frame.text_frame_format.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    text_frame.text_frame_format.three_d_format.light_rig.set_rotation(0, 0, 40)

    text_frame.text_frame_format.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

生成的文本：

![文本 3D 效果](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
将 3D 效果应用于文本或其形状——以及这些效果之间的交互——受特定规则约束。考虑一个包含文本及其所在形状的场景。3D 效果包括对象的 3D 表示以及其所在的场景。

- 如果形状和文本均设置了场景，则以形状的场景为优先，文本的场景将被忽略。
- 如果形状没有自己的场景但具有 3D 表示，则使用文本的场景。
- 如果形状完全没有 3D 效果，则视为平面，仅对文本应用 3D 效果。

这些行为与 [ThreeDFormat.light_rig](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/light_rig/) 和 [ThreeDFormat.camera](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/camera/) 属性相关。
{{% /alert %}}

要在保持文本平面可读的同时保留其形状的 3D 格式，请参阅 [保持文本平面在 3D 形状上](/slides/zh/python-net/3d-presentation/) 以比较两种设置并获取完整的 Python 示例。

## **常见问题**

**我可以在不同的字体或脚本（例如阿拉伯语、中文）中使用 WordArt 效果吗？**

是的，Aspose.Slides for Python via .NET 支持 Unicode，并可与所有主流字体和脚本一起使用。无论语言如何，都可以应用阴影、填充和轮廓等 WordArt 效果，尽管字体的可用性和渲染可能取决于系统字体。

**我可以将 WordArt 效果应用于母版幻灯片元素吗？**

是的，您可以将 WordArt 效果应用于母版幻灯片上的形状，包括标题占位符、页脚或背景文本。对母版布局所做的更改将反映在所有关联的幻灯片中。

**WordArt 效果会影响演示文稿文件大小吗？**

会略有影响。阴影、发光和渐变填充等 WordArt 效果可能会因添加的格式元数据而稍微增大文件大小，但差异通常可以忽略不计。

**我可以在不保存演示文稿的情况下预览 WordArt 效果的结果吗？**

可以，您可以使用 [Slide.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/slide/get_image/) 将包含 WordArt 的幻灯片渲染为图像（例如 PNG、JPEG），或使用 [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) 渲染单个形状。这让您能够在内存中或屏幕上预览结果，而无需保存或导出完整的演示文稿。