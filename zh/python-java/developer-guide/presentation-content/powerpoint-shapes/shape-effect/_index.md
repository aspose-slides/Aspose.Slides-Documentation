---
title: 使用 Python via Java 在演示文稿中应用形状效果
linktitle: 形状效果
type: docs
weight: 30
url: /zh/python-java/shape-effect/
keywords:
- 形状效果
- 阴影效果
- 反射效果
- 辉光效果
- 柔和边缘效果
- 效果格式
- PowerPoint
- 演示文稿
- Python
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Python via Java 为您的 PPT 和 PPTX 文件添加高级形状效果——在几秒钟内创建惊艳、专业的幻灯片。"
---
## **介绍**

虽然 PowerPoint 中的效果可用于使形状脱颖而出，但它们不同于 [填充](/slides/zh/python-java/shape-formatting/#gradient-fill) 或轮廓。使用 PowerPoint 效果，您可以在形状上创建逼真的反射、扩散形状的辉光等。

![形状效果](shape-effect.png)

PowerPoint 提供六种可应用于形状的效果。您可以对形状应用一种或多种效果。

某些效果组合比其他组合更好看。为此，PowerPoint 在 **Preset** 下提供了选项。这些预设选项是已知外观良好的两种或更多效果的组合。通过选择预设，您无需花时间测试或组合不同的效果来寻找合适的组合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) 类下提供属性和方法，允许您在 PowerPoint 演示文稿中对形状应用相同的效果。

## **应用阴影效果**

Aspose.Slides for Python via Java 支持形状的外部和内部阴影。您可以自定义它们的颜色、方向、距离和模糊半径，以匹配演示文稿的设计。

### **应用外部阴影**

使用外部阴影使卡片或面板在幻灯片背景上突出。阴影延伸到形状边缘之外，营造形状在幻灯片上方的感觉。调整其颜色、方向、距离和模糊半径，以匹配模板的光照和样式。

此 Python 代码演示如何将 [外部阴影效果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) 应用于矩形：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![阴影效果](shadow_effect.png)

#### **在形状旋转时控制阴影方向**

默认情况下，外部阴影会随形状旋转。要使不同旋转的形状看起来从同一方向受光，请以 `False` 调用 [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) 并使用 [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) 为它们的阴影设置相同的方向。

示例创建了两个蓝色箭头，带有向右偏移 42 点（0°）的灰色阴影。然后复制幻灯片并将两个箭头顺时针旋转 90°。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

在第二张幻灯片中，左侧箭头的阴影向下投射，而右侧箭头的阴影仍向右投射。两个阴影的配置方向均保持为 0°。

![PowerPoint 在 90° 旋转前后的渲染。两个阴影最初在右侧，旋转后左箭头的阴影移至下方，右箭头的阴影仍在右侧。](arrow-shadow-rotation.png)

### **应用内部阴影**

在复现场景模板的视觉样式时，使用内部阴影为卡片或面板提供凹陷外观。外部阴影延伸到形状之外，使其看起来凸起，而内部阴影则对其边缘内部进行阴影处理。

调用 [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect)，然后配置通过 [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) 返回的阴影。更大的模糊半径值会产生更柔和的边缘。

此 Python 示例创建一个淡蓝色卡片，带有深灰色内部阴影，并将其保存为 PPTX 文件。阴影方向为 225 度，距离为 7 点，模糊半径为 6 点：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![带内部阴影的淡蓝色矩形](inner_shadow_effect.png)

要移除内部阴影，请在形状的 effect format 上调用 [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect)。

### **应用、修改和移除预设阴影**

调用 [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect)，然后使用 [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) 选择 [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/)。要切换样式，可在同一形状上更改预设。调用 [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) 可在保留填充和轮廓的情况下移除阴影。

示例在每个阶段克隆矩形，以便您在一张幻灯片上并排比较四种状态。两个阴影均偏移 10 点。225° 的方向将第一个阴影放在矩形的左上方。45° 的方向将第二个阴影放在右下方。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| 原始 | 第一个预设 | 第二个预设 | 移除后 |
| :---: | :---: | :---: | :---: |
| ![无阴影](preset_shadow_original.png) | ![左上投影阴影](preset_shadow_top_left.png) | ![右下投影阴影](preset_shadow_bottom_right.png) | ![移除后无阴影](preset_shadow_removed.png) |

## **应用反射效果**

要在 Aspose.Slides for Python via Java 中应用反射效果，您可以为形状添加类似镜面的反射，并调整距离、透明度和大小等参数。此效果通过为形状提供更精致、专业的外观来提升演示文稿的美感。实现简单，只需几行代码，即可快速在多个元素上应用，实现一致的设计。

此 Python 代码演示如何将 [反射效果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) 应用于形状：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![反射效果](reflection_effect.png)

### **控制反射淡化**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) 和 [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) 指定淡化的 **起始位置** 和 **结束位置**，以渐变距离的百分比表示。[setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) 和 [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) 指定在这些位置的反射 **不透明度**。例如，位置为 0% 和 50%，不透明度为 80% 和 0% 时，反射在 80% 不透明度开始，并在渐变一半时完全透明。

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) 设置反射相对于形状的偏移角度。[setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) 设置不透明度变化的角度。示例将所有五个反射放置在各自矩形下方，并保持其缩放、距离和模糊相同。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # 起始位置（%），结束位置（%），起始不透明度（%），结束不透明度（%），淡化角度（度）。
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![一行中五个带标签的矩形。前四个反射向下淡化，最后一个向右淡化。](reflection_fade.png)

插图从左到右显示了五种设置。

- **基线。** 不透明度在反射的整个高度上从 80% 降至 0%。
- **后起。** 上半部分保持 80% 不透明度，淡化在下半途中开始。
- **前结束。** 反射在下半部途中达到 0% 不透明度，下半部透明。
- **不同不透明度。** 淡化跨越整个高度，起始不透明度为 50%，结束为 25%，因此底部边缘仍可见。
- **水平淡化。** 将最右侧矩形与最左侧的基线进行比较。两个反射都向下偏移 90°。将淡化角度从 90° 改为 0°，渐变会向右倾斜。

## **应用辉光效果**

要在 Aspose.Slides for Python via Java 中为形状应用辉光效果，您可以在形状周围添加柔和、发光的光晕，并调整颜色和大小等属性。此效果有助于突出形状，并为演示文稿添加吸引人、醒目的视觉元素。实现简便，只需少量代码，即可提升幻灯片的整体外观。

此 Python 代码演示如何将 [辉光效果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) 应用于形状：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![辉光效果](glow_effect.png)

## **应用柔和边缘效果**

要在 Aspose.Slides for Python via Java 中应用柔和边缘效果，您可以在形状边缘创建平滑、模糊的过渡。此效果增添更细腻、精致的外观，适用于需要柔和、柔软外观的设计。您可以轻松调整半径等参数，以在演示文稿的各种形状上实现所需效果。

此 Python 代码演示如何将 [柔和边缘效果](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) 应用于形状：

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![柔和边缘效果](soft_edges_effect.png)

## **应用模糊效果**

使用形状模糊可在保持形状可编辑的情况下软化其填充和轮廓。对形状的 effect format 调用 [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect)。半径以点为单位（1/72 英寸）：使用非负值，值越大模糊程度越强。半径为零时外观保持不变。

[getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) 设置控制效果的可见范围。设置为 `False` 时，模糊被裁剪到原始绘制范围（包括轮廓）。设置为 `True` 时，模糊可超出该范围。两种设置都不改变形状的位置或尺寸。

下面的比较在整个过程中使用相同的填充、轮廓和形状尺寸。顶部行使用 `grow = False`；底部行使用 `grow = True`。

![原始矩形与 5 点和 15 点模糊半径的比较，分别在 grow 禁用和启用情况下](shape_blur_comparison.png)

此 Python 示例创建一个橙色矩形，配以深蓝色轮廓，先应用 5 点模糊，然后再次调用 [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) 将其更新为 15 点模糊。它保存了两种模糊状态，然后调用 [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) 并保存无模糊的形状。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

形状模糊同时影响填充和轮廓。柔和边缘效果淡化形状的边缘，而阴影模糊仅软化阴影。图像转换效果作用于图像内容；本示例直接对形状的 effect format 应用模糊，而不将形状转换为图像。

## **应用填充覆盖**

形状的 [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) 方法返回其基本填充设置。调用 [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) 可添加第二层填充。对由 [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) 返回的覆盖层使用 [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) 来设置覆盖颜色。其 [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) 方法接受一个 [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) 值，用于控制两种填充的组合方式。

示例保留原始蓝色矩形用于比较。它对复制品应用纯色珊瑚覆盖，然后在下一个复制品上仅更改混合模式。最后一个复制品调用 [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) 移除覆盖，以显示基础填充。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

在 PowerPoint 中，`Multiply` 会使蓝色矩形变暗，`Screen` 会使其变亮。覆盖被移除后，最后的矩形与原始矩形相同。

![PowerPoint 中的四个矩形，从左到右：原始蓝色、使用 Multiply 变暗、使用 Screen 变亮、移除覆盖后再次为蓝色](fill_overlay_comparison.png)

## **常见问题**

**我可以对同一形状应用多个效果吗？**

是的，您可以在单个形状上组合不同的效果，如阴影、反射和辉光，以创建更具动态感的外观。

**我可以对哪些形状应用效果？**

您可以对各种形状应用效果，包括自动形状、图表、表格、图片、SmartArt 对象、OLE 对象等。

**我可以对组合形状应用效果吗？**

是的，您可以对组合形状应用效果。该效果将应用于整个组合。