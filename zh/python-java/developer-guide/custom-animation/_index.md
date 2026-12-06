---
title: 使用 Java 的 Python 创建和修改自定义动画行为
linktitle: 自定义动画
type: docs
weight: 151
url: /zh/python-java/custom-animation/
keywords:
- 自定义动画
- 动画行为
- 运动路径
- PowerPoint
- 演示文稿
- Python
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Python via Java 在 PowerPoint 演示文稿中创建、检查和修改自定义动画行为和可编辑的运动路径。"
---
## **概述**

自定义动画行为让您能够控制动画效果中的各个操作，例如更改颜色、旋转形状或沿可编辑的运动路径移动。本指南展示了如何创建和组合行为、配置它们的时序、检查和修改现有动画，以及验证它们的属性在保存并重新打开演示文稿后仍然保留。

对于预定义效果和点击触发，请参阅[形状动画](/slides/zh/python-java/shape-animation/)。

## **了解动画模型**

- The [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) 方法返回幻灯片时间轴，其中包含其主序列和交互序列。
- A [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) 包含效果，可能针对不同的形状。
- An [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) 标识目标形状、预设、子类型以及效果时间。
- The collection returned by [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) 包含实现该效果的操作：更改颜色、移动、旋转、设置属性等。

## **创建单个行为**

Call [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) 创建效果并访问 [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) 集合。预设可以自动填充此集合。延伸预设时保留其操作，或在有意替换时使用 [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear)。

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) 创建下面示例中展示的八种行为类型。运动相关内容请参阅[Build a Motion Path](#build-a-motion-path)。每段代码示例都包含所需的导入，并在必要时启动 JVM。Java 点对象和数组通过 JPype 创建，以满足 API 的需求。后续编辑示例会说明使用的输出文件。

### **旋转**

Use [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) 创建旋转。[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) 指定相对角度（单位：度）；[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) 和 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) 指定端点。

示例以 Spin 效果开始，将其预设操作替换为一个旋转行为，并为该操作设置两秒持续时间。相对角度 90 度表示相对于形状起始方向的四分之一转弯，因此无需显式指定起始角度。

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

`rotation.pptx` 包含一个形状和一个旋转行为。下面的集合、时序以及旋转编辑示例均使用此文件。

### **缩放**

Use [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) 并使用 X/Y 百分比：[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) 和 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) 描述起始和结束尺寸，而 [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) 描述相对变化。这里，100 表示原始尺寸。

示例在两秒内将两个维度从 100% 放大到 125%。使用相同的水平和垂直百分比可保持形状比例；不同的百分比会使一个维度相对于另一个维度被拉伸。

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

### **颜色**

选择 PowerPoint 在 [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) 与 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) 填充颜色之间的插值方式，使用 [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace)。[ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) 对红、绿、蓝通道进行插值。HSL 使用色相、饱和度和亮度。对于 HSL，[ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) 选择沿色相环的[顺时针或逆时针](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/)路径。两种方向都从起始颜色播放到结束颜色，形状位置保持不变。

示例使用 [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) 为三个矩形的填充从红色动画到蓝色。三者同时开始，持续六秒。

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

打开 `color-spaces.pptx` 并在 PowerPoint 中按 **F5** 开始放映。观察填充在过渡过程中的中间状态。RGB 矩形经过深紫色，顺时针 HSL 矩形经过绿色，逆时针 HSL 矩形经过亮品红。

![三个矩形在 PowerPoint 中分别通过深紫色、绿色和品红色从红色动画到蓝色。](color-spaces.gif)

### **过滤**

Use [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) 选择擦除方式。[getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType)、[getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype) 和 [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) 分别指定过滤器、方向以及是显示还是隐藏形状。

此示例配置一个两秒的擦除，以右方向子类型显示形状。过滤器设置属于效果内部的行为，因此在删除预设原始操作后进行配置。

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

### **属性**

Use [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) 为不透明度添加动画。[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom)、[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo) 与 [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) 是字符串，分别由 [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) 和 [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode) 解释。请选择端点或相对偏移，而不是同时设置全部三个。

此处选择的属性是 opacity，数值字符串表示从 25% 不透明度变为完全不透明。线性插值描述了这些值之间的渐变。当将示例改用于其他属性时，请选择适合该属性的数值类型和端点值。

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

### **设置**

Use [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) 通过 [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo) 赋值可见性。Set 行为不在端点之间进行插值。

示例选择可见性属性，并在行为运行时将字符串 `visible` 赋给它。该矩形在此最小演示文稿中已经可见，因此单独赋值可能不会产生明显的视觉变化。此类操作在更大的效果中有用，例如同时控制形状何时隐藏或显示。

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

### **命令**

Use [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) 并配置 [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType)、[getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString) 与 [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget)。将名为 `sample.wav` 的 WAV 录音放入工作目录。示例使用 [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) 将其嵌入，并向音频帧附加播放命令。

音频帧既是效果的目标，也是命令的目标。这样即可将播放请求关联到嵌入的录音；仅有命令字符串本身并不能指明要控制的媒体对象。该效果配置为在放映期间点击时启动。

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

保存后命令保存在 `command.pptx` 中；它不会播放录音。播放需要支持该命令及其媒体目标的放映播放器。

## **管理行为集合**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) 支持 [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add)、[insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert)、[remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove) 与 [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt)。本例打开 `rotation.pptx`，添加缩放，将其移动到旋转之前，并删除旋转。删除并重新插入同一对象会改变其存储位置而不会创建副本。

编辑顺序将集合从 rotation–scale 变为 scale–rotation，随后仅剩 scale。索引指向当前集合，因此在重新排序后删除使用的是旋转的新索引。最终枚举确认将被保存的行为。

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

输出为 `ScaleEffect`：仅剩缩放。集合顺序本身并不会让行为依次执行。仅在全部替换其操作时才清除集合。

## **配置行为时序**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) 暴露 [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/)，独立于 [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming)。Effect 的时序安排整个效果；behavior 的时序描述其内部的一个操作。

### **设置持续时间、延迟、重复和加速**

Open `rotation.pptx` 并在秒为单位设置持续时间 ([getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)) 与触发延迟 ([getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime))，随后通过 [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount) 配置重复次数。[getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) 与 [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) 为持续时间的分数，保持它们的和不超过 1。

输入文件为旋转示例中创建的文件，已知第一个行为是旋转。此示例仅更改该行为的时序；其 90 度角保持不变。将角度与时序分离，可在不重建动画的情况下更容易调整节奏。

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

该行为使用两秒持续时间、半秒延迟和 3 次重复。其持续时间的前后 20% 用于加速和减速。

其他重复策略包括 [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide) 与 [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick)；请选择一种策略，而不是同时启用全部。[getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) 在正向播放后反向播放。加速和减速适用于连续变化，而非离散赋值或命令。

## **构建运动路径**

Use [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) 创建运动。其 [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom)、[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo) 与 [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) 描述基于百分比的坐标或偏移。若需可编辑路径，请创建 [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) 并使用 [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath) 进行赋值。[MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) 保存路径指令。

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) 选择操作：

| 命令 | 点数 | 含义 |
| --- | --- | --- |
| MoveTo | One | 设置起始位置。 |
| LineTo | One | 沿直线段移动到其终点。 |
| CurveTo | Three | 跟随由两个控制点和一个终点定义的三次曲线。 |
| CloseLoop | None | 返回到起始位置。 |
| End | None | 完成路径。 |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) 描述点的编辑特性，如拐角点或平滑点。它不替代命令类型。曲线示例使用曲线点类型，直线段使用拐角点类型。

路径坐标相对于幻灯片尺寸进行归一化：X 位移 0.25 表示幻灯片宽度的四分之一，而不是 0.25 点。正 Y 向下。绝对命令在路径坐标系中指定位置，相对命令指定相对于当前位置的偏移。这与 [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin)（选择路径参考框架）以及 [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode)（控制形状移动时路径如何移动）是分离的。

### **创建直线路径**

创建一个包含起始点、一个直线段和结束指令的运动行为。[MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) 接受命令类型、其点、点类型以及相对坐标标志。

起始指令建立 (0, 0)，直线在 (0.25, 0) 结束，使路径在水平方向上位移幻灯片宽度的四分之一。结束指令没有坐标点。路径分配后，将运动行为添加到效果中即可将该路线关联到矩形。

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

`motion.pptx` 包含一个运动行为和三个路径指令。以下文件编辑示例基于此已知结构。

### **比较绝对坐标和相对坐标**

这两个路径对象描述相同的路线。绝对指令在 (0.3, 0.1) 结束；相对指令在当前位姿上再加 (0.1, 0.1)，得到 (0.2, 0)。

两个路径起点相同。对于相对直线，需将其 X、Y 偏移加到当前位姿上得到终点；对于绝对直线，则直接读取终点。仅切换标志而不转换坐标会产生不同的路线。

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

将任意路径赋给运动行为即可在演示文稿中使用。最后的布尔参数决定该指令使用相对坐标。

### **用曲线替换直线**

Open `motion.pptx` 并将其直线指令替换为三次曲线。先提供两个控制点，再提供终点。

起始位置由前面的指令提供。前两个点塑造曲线，第三个点是曲线的终点，它们并非三个连续的目的地。同步更新指令类型、点编辑类型和点数组，可保持段落与新几何形状的一致性。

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

`curve.pptx` 中的路径仍然有三个指令；其中间指令现在定义为曲线。

<!-- visual-explanation:custom-animation:start -->
[![橙色直线段在 .25,0 结束；其蓝色曲线替代使用两个标记的控制点并在 .3,.1 结束。](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*原始直线在 (0.25, 0) 结束。其蓝色曲线替代使用控制点 (0.1, 0) 和 (0.2, 0.1)，然后在 (0.3, 0.1) 结束。前一指令提供起始点；控制点并非连续的目的地。*
<!-- visual-explanation:custom-animation:end -->

## **检查并编辑已保存的路径**

Each [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) exposes [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints)、[getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType)、[getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType) 与 [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative)。以下示例使用 `motion.pptx` 中已知的三指令路径。对于任意输入，请先定位目标效果并检查指令类型及点数，再通过索引进行编辑。

### **读取命令和坐标**

读取路径而不修改。结束指令和闭合环指令不需要点，因此需为 null 点数组做好准备。

输出在列出点之前，将每个数值指令类型与其相对坐标标志配对。这使您在修改路径前能够区分是端点还是偏移。曲线会列出三个点，而本文件中的直线仅列出一个点。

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

列表包含起始点、一个绝对直线在 (0.25, 0) 结束，以及一个结束指令。

### **更改端点**

Open `motion.pptx` 并替换直线的点数组以移动其端点。

在输入文件中，索引 0 为起始指令，索引 1 为直线。替换直线的单一点会改变其目的地，而不影响指令类型、时序或在集合中的位置。由于该指令使用绝对坐标，新点对指定的是位置而非增量偏移。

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

`motion-endpoint.pptx` 中的直线在 (0.4, 0.1) 结束；原文件保持不变。

### **替换段**

Use [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) and [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) 替换 `motion.pptx` 中的直线。插入会将旧直线移到索引 2。

该示例演示了替换指令对象，而不是编辑其已有坐标。插入后，集合暂时包含起始指令、新直线、旧直线和结束指令。随后删除索引 2 即可丢弃旧直线，留下新路线。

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

保存后的路径仍有三条指令，新直线在 (0.2, 0.1) 结束，结束指令位于最后。

## **修改并验证现有行为**

当行为的索引未知时，可按类型选取。本例打开 `rotation.pptx`，找到其 [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/)，更改角度，并在重新打开后检查保存的值。

类型检查使循环能够跳过非旋转行为。第二次加载将已保存的文件读取到单独的演示对象中，从而比较的是持久化数据而非仍在内存中的值。该示例仍假设已知效果是主序列中的第一个；按类型选取行为并不能在任意演示文稿中定位正确的效果。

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

输出为 `Rotation preserved: True`。对其他行为同样使用此类型检查模式。要进行完整的保留检查，请比较目标形状、效果、行为类型及顺序、时序以及路径指令。对浮点值使用数值容差。对于动画布局未知的演示文稿，请参阅[读取形状动画](/slides/zh/python-java/shape-animation/#read-shape-animations)以遍历主序列和交互序列。

## **行为顺序、预设和播放**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) 中的顺序是效果操作的存储顺序。它并不是一个播放列表，行为不会自动等待前一个完成。时序和封装的效果决定调度。行为可以重叠，对同一属性的操作可能通过 [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) 与 [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate) 产生交互。不要仅靠集合重新排序来实现“先移动后旋转”；请使用显式时序或如[形状动画](/slides/zh/python-java/shape-animation/)中所述的独立效果。

效果的 [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) 与 [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) 描述其预设。它们并非编辑后行为树的完整描述。请在自定义行为前先选择预设和子类型：更改预设会重建集合并丢弃自定义操作。例如，将已自定义的 Spin 效果改为 Fade 会用 set 与 filter 行为替换其旋转行为。更改预设或子类型后请再次检查集合。清除预设行为可能会移除预设所需的可见性或初始化操作。示例使用可见形状并替换行为，而不重建每个预设的实现。

## **格式兼容性**

已保留的行为树并不保证在所有查看器或导出渲染器中拥有完全相同的播放效果。请分别检查保存的数据和渲染输出。

| 格式或输出 | 验证内容 |
| --- | --- |
| PPTX | 作为本示例的主要格式使用。重新打开以验证可编辑的行为树，然后在目标 PowerPoint 版本中检查播放效果。 |
| PPT | 传统二进制表示可能与 PPTX 不同。请单独进行保存‑重新打开循环并播放测试；不要仅凭 PPTX 成功输出推断对所有自定义组合的支持。 |
| PDF、PNG、JPEG 等静态幻灯片图像 | 包含静态幻灯片表示，不是可播放的行为时间线，也不保证最终动画帧的准确性。 |
| [HTML5](/slides/zh/python-java/export-to-html5/) | 在导出选项中启用形状动画时可以播放受支持的动画。请在浏览器中测试自定义组合。 |
| [动画 GIF](/slides/zh/python-java/convert-powerpoint-to-animated-gif/) | 保存渲染的帧，而不是可编辑的行为或点击触发的交互。请检查实际渲染的运动。 |
| [视频](/slides/zh/python-java/convert-powerpoint-to-video/) | 渲染动画帧并编码为视频。支持范围受渲染器的[支持的动画和效果](/slides/zh/python-java/convert-powerpoint-to-video/#supported-animations-and-effects)限制；命令和交互事件不会成为可编辑的时间线。 |

## **常见问题**

**为什么我的效果在我添加任何行为之前就已经包含行为？**  
创建预定义效果时可能会自动生成其底层操作。请先检查这些操作，再决定是扩展预设还是替换其行为。

**将行为移动到集合开头会让它先播放吗？**  
不一定。集合顺序并不能代替时序。请检查延迟、持续时间以及对同一属性的操作之间的交互。

**为什么结束指令没有点？**  
结束指令标记路径的结束，不需要坐标。在检查从文件读取的路径时，请留意可能为 null 的点数组。

**成功的往返保存足以确认播放吗？**  
否。重新打开只能确认您检查的属性得到保留。仍需在幻灯片放映播放器或动画导出中单独测试，以确认其视觉行为。