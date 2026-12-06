---
title: 在 Python 中创建和修改自定义动画行为
linktitle: 自定义动画
type: docs
weight: 151
url: /zh/python-net/custom-animation/
keywords:
- 自定义动画
- 动画行为
- 运动路径
- PowerPoint
- 演示文稿
- Python
- Aspose.Slides
description: "使用 Aspose.Slides for Python via .NET 在 PowerPoint 演示文稿中创建、检查和修改自定义动画行为和可编辑的运动路径。"
---
## **概述**

自定义动画行为允许您在动画效果中控制各个操作，例如更改颜色、旋转形状或遵循可编辑的运动路径。本指南展示了如何创建和组合行为、配置其时间、检查和修改现有动画，以及验证其属性在保存并重新打开演示文稿后仍能保留。

对于预定义效果和点击触发器，请参阅[形状动画](/slides/zh/python-net/shape-animation/)。

## **了解动画模型**

动画的组织结构为 **Timeline → Sequence → Effect → Behaviors**：

- 幻灯片的[timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/)包含其主序列和交互序列。
- [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/)包含效果，可能针对不同的形状。
- [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/)标识目标形状、预设、子类型以及效果时间。
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)包含实现该效果的操作：更改颜色、移动、旋转、设置属性等。

## **创建单个行为**

调用[Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/)来创建效果并访问其[behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)集合。预设可以自动填充此集合。扩展预设时保留其操作，或在有意替换时使用[clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/)。

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/)创建下面所示的八种行为类型。运动行为在[构建运动路径](#build-a-motion-path)中介绍。每个创建示例都是完整程序；后面的编辑示例会说明使用的输出文件。

### **旋转**

使用[create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/)创建旋转。[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/)指定相对角度（度）；[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/)和[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/)指定端点。

示例从 Spin 效果开始，将其预设操作替换为一个旋转行为，并将该操作的持续时间设为两秒。90 度的相对角度表示形状起始方向的四分之一转弯，因此无需显式指定起始角度。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` 包含一个形状和一个旋转行为。下面的集合、时间和旋转编辑示例均使用此文件。

### **缩放**

使用[create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/)并提供 X/Y 百分比： [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/)和[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/)描述起始和结束尺寸，而[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/)描述相对变化。这里的 100 表示原始尺寸。

示例在两秒内将两个维度从 100% 增长到 125%。使用相等的水平和垂直百分比可保持形状比例；不同的百分比会拉伸某一维度。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **颜色**

通过[ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/)选择 PowerPoint 在[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/)和[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/)填充颜色之间的插值方式。[ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/)对红、绿、蓝通道进行插值。HSL 使用色相、饱和度和亮度。对于 HSL，[ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/)选择在色相环上[顺时针或逆时针](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/)的路径。两种方向均从起始颜色过渡到结束颜色，形状本身保持不动。

示例使用[create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/)为三个矩形的填充从红色动画到蓝色。所有三个同时开始，运行六秒。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

在 PowerPoint 中打开 `color-spaces.pptx` 并按 **F5** 开始放映。观察填充在过渡过程中的中间状态。RGB 矩形经过深紫色，顺时针 HSL 矩形经过绿色，逆时针 HSL 矩形经过亮品红。

![三个矩形在 PowerPoint 中分别通过深紫色、绿色和品红色实现从红色到蓝色的变化。](color-spaces.gif)

### **过滤器**

使用[create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/)选择擦除方式。[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/)、[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/)和[reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/)指定过滤器、方向以及是显示还是隐藏形状。

本示例配置了一个两秒的擦除效果，使用右方向子类型来显示形状。过滤器设置属于效果内部的行为，因此在移除预设的原始操作后再进行配置。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **属性**

使用[create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/)为不透明度添加动画。[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/)、[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/)和[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/)都是使用[value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/)和[calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/)解释的字符串。请选择端点或相对偏移，而不是同时设置全部三个。

此处选定的属性为不透明度，数值字符串表示从 25% 不透明度变化到完全不透明。线性插值描述了这些值之间的渐变。当将此示例改用于其他属性时，请选择适合该属性的值类型和端点值。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **设置**

使用[create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/)通过[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/)赋予可见性。设置行为不会在端点之间进行插值。

示例选择可见性属性，并在行为运行时将字符串 `visible` 赋给它。矩形在此最小示例中本已可见，因此单独的赋值可能看不出明显的视觉变化。此类操作在更大的效果中很有用，例如同时控制形状何时隐藏或显示。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **命令**

使用[create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/)并配置[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/)、[command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/)和[shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/)。在工作目录中放置名为 `sample.wav` 的 WAV 录音。示例通过[add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/)将其嵌入，并为音频帧附加播放命令。

音频帧既是效果的目标也是命令的目标。这将播放请求与嵌入的录音关联起来；单独的命令字符串并不指明要控制的媒体对象。该效果配置为在放映期间点击时启动。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

保存后，命令存储在 `command.pptx` 中；它不会播放录音。播放需要支持该命令及其媒体目标的放映播放器。

## **管理行为集合**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) 支持 [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/)、[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/)、[remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/)、[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/)。本示例打开 `rotation.pptx`，添加缩放行为，将其移动到旋转之前，并删除旋转。删除后重新插入同一对象会改变其存储位置而不产生副本。

编辑顺序将集合从 rotation–scale 变为 scale–rotation，随后仅剩 scale。索引始终指向当前集合，因此删除使用的是重新排序后旋转的新的索引。最终枚举确认将保存的行为。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

输出为 `ScaleEffect`：仅保留下缩放。集合顺序本身并不安排行为按顺序执行。仅在要替换全部操作时才清空集合。

## **配置行为时间**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) 公开 [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/)，独立于 [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/)。效果时间调度整个效果；行为时间描述其中的单个操作。

### **设置持续时间、延迟、重复和加速**

打开 `rotation.pptx` 并以秒为单位设置 [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) 和 [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/)，然后配置 [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/)。[accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) 与 [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) 为持续时间的比例，确保它们的和最多为 1。

输入文件即旋转示例中创建的文件，已知第一个行为是旋转。本示例仅更改该行为的时间；其 90 度角度保持不变。将角度与时间分离，使得在不重新构建动画的情况下更容易调节速度。

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

该行为使用两秒持续时间、半秒延迟，重复计数为 3。其持续时间的前后 20% 用于加速和减速。

其他重复策略包括 [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/)、[repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/)、[repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/)，请选择一种策略而不要全部同时启用。[auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) 在正向播放后进行反向播放。加速和减速只适用于连续变化，不适用于离散赋值或命令。

## **构建运动路径**

使用[create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/)创建运动。[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/)、[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/)和[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/)描述基于百分比的坐标或偏移。若需可编辑路径，请创建[MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/)并将其分配给[MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/)。[MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/)存储路径命令。

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) 选择操作：

| 命令 | 点数 | 含义 |
| --- | --- | --- |
| MOVE_TO | One | 设置起始位置。 |
| LINE_TO | One | 沿直线段移动至其终点。 |
| CURVE_TO | Three | 按两控制点和终点定义的三次曲线进行跟随。 |
| CLOSE_LOOP | None | 返回起始位置。 |
| END | None | 完成路径。 |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) 描述点的编辑特性，例如拐角点或平滑点。它不取代命令类型。下面的曲线示例使用曲线点类型，直线段使用拐角点类型。

路径坐标相对于幻灯片尺寸归一化：X 位移 0.25 表示幻灯片宽度的四分之一，而不是 0.25 点。正向 Y 向下。绝对命令在路径坐标系中指定位置；相对命令指定相对于当前位置信息的偏移。这与[origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/)（选择路径参考框架）以及[path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/)（控制形状移动时路径的行为）是分开的。

### **创建直线路径**

创建包含起始点、一个直线段以及结束命令的运动行为。[MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/)接受命令类型、其点、点类型以及相对坐标标志。

起始命令建立 (0, 0)，直线在 (0.25, 0) 结束，使路径在水平方向上位移幻灯片宽度的四分之一。结束命令不带坐标点。路径分配后，将运动行为添加到效果中即可将该路线关联到矩形。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

`motion.pptx` 包含一个具有三个路径命令的运动行为。下面的文件编辑示例都使用此已知结构。

### **比较绝对坐标与相对坐标**

这两个路径对象描述相同的路线。绝对命令在 (0.3, 0.1) 结束；相对命令在当前位置信息上添加 (0.1, 0.1)，即从 (0.2, 0) 偏移。

两条路径起点相同。对于相对直线，将其 X、Y 偏移加到当前位置信息即得到终点；对于绝对直线，直接读取终点坐标。若不转换坐标而仅切换标志，会得到不同的路线。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

将任一路径分配给运动行为，即可在演示文稿中使用。最后的布尔参数决定该命令使用相对坐标。

<!-- visual-explanation:custom-animation:start -->
[![等价路线起点为 .2,0，终点为 .3,.1，可使用绝对终点或相对 .1,.1 偏移实现。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*两条路径命令均在 (0.3, 0.1) 结束。绝对命令直接指定该终点；相对命令在当前位址 (0.2, 0) 上添加 (0.1, 0.1)。图示的是路径坐标的算术关系，而非幻灯片像素的实际测量。*
<!-- visual-explanation:custom-animation:end -->

### **用曲线替换直线**

打开 `motion.pptx` 并将其直线命令替换为三次曲线。先提供两个控制点，再提供终点。

起始位置由前一条命令提供。前两个点决定曲线的形状，第三个点为曲线的终点；它们并非三个连续的目的地。一次性更新命令类型、点编辑类型以及点数组，可保持段落与新几何形状的一致性。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

`curve.pptx` 中的路径仍保留三条命令，只是其中的中间命令改为曲线。

## **检查并编辑已保存的路径**

每个[MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) 公开 [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/)、[command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/)、[points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/)、[is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/)。下面的示例使用 `motion.pptx` 中已知的三条命令路径。对任意输入文件，请先定位目标效果，并在按索引编辑前检查命令类型和点数。

### **读取命令和坐标**

读取路径而不修改它。结束和闭合循环命令不需要点，因此需要为 `None` 点数组做好准备。

输出在列出点之前，将每个命令与其相对坐标标志配对。这样可在修改路径前区分是端点还是偏移。曲线会列出三个点，而本文件中的直线仅列出一个点。

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

列表包含起始点、一个绝对直线（终点为 (0.25, 0)）以及结束命令。

### **更改端点**

打开 `motion.pptx` 并替换直线的点数组，以移动其端点。

在输入文件中，索引 0 为起始命令，索引 1 为直线。替换直线的单点会改变其目的地，而不影响命令类型、时间或在集合中的位置。因为该命令使用绝对坐标，新点对指定的是位置而非增量偏移。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

`motion-endpoint.pptx` 中的直线终点为 (0.4, 0.1)；原文件保持不变。

### **替换段落**

使用[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/)和[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/)在 `motion.pptx` 中替换直线。插入会将旧直线向后移至索引 2。

此示例展示了替换命令对象而不是编辑其已有坐标。插入后，集合暂时包含起始命令、新直线、旧直线和结束命令。移除索引 2 后，旧直线被丢弃，新的路线保留下来。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

保存的路径仍然有三条命令，新的直线终点为 (0.2, 0.1)，结束命令仍在最后。

## **修改并验证现有行为**

当行为的索引未知时，可按类型进行选择。本示例打开 `rotation.pptx`，找到其 [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/)，更改角度，并在重新打开后检查保存的值。

类型检查使循环能够跳过非旋转的行为。第二次加载将已保存的文件读入一个独立的演示文稿对象，从而比较的是持久化数据而非内存中的值。此示例仍假设已知效果位于主序列的首位；按类型选择行为并不能在任意演示文稿中定位正确的效果。

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

输出为 `Rotation preserved: True`。对其他行为使用相同的类型检查模式。若要进行完整的保留检查，请比较目标形状、效果、行为类型与顺序、时间以及路径命令。对浮点值使用数值容差。对于动画布局未知的演示文稿，请参阅[读取形状动画](/slides/zh/python-net/shape-animation/#read-shape-animations)以遍历主序列和交互序列。

## **行为顺序、预设与播放**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) 中的顺序是效果操作的存储顺序。它并非播放列表，不能保证每个行为自动等待前一个行为完成。调度由时间和封闭的效果决定。行为可以重叠，对同一属性的操作可能通过[additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/)和[accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/)产生交互。不要仅通过重新排序集合来实现“先移动后旋转”；请使用显式时间或如[形状动画](/slides/zh/python-net/shape-animation/)中所述的独立效果。

效果的[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/)和[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/)描述其预设。它们并不能完整描述已编辑的行为树。自定义行为前请先选择预设和子类型：更改预设会重建集合并丢弃您自定义的操作。例如，将自定义的 Spin 效果改为 Fade 可能会用设置和过滤器行为替换其旋转行为。更改预设或子类型后请再次检查集合。清除预设行为也可能删除预设所需的可见性或初始化操作。示例故意使用可见形状并替换行为，而不重新构建每个预设的实现。

## **格式兼容性**

保留的行为树并不保证在所有查看器或导出渲染器中拥有完全相同的播放效果。请分别检查保存的数据和渲染输出。

| 格式或输出 | 需要验证的内容 |
| --- | --- |
| PPTX | 作为这些示例的主要格式使用。重新打开以验证可编辑的行为树，然后在目标 PowerPoint 版本中检查播放效果。 |
| PPT | 传统二进制表示可能与 PPTX 不同。请进行单独的保存‑重新打开循环并测试播放；不要仅凭 PPTX 成功输出就推断对所有自定义组合的支持。 |
| PDF、PNG、JPEG 及其他静态幻灯片图像 | 包含静态幻灯片表示，不包含可播放的行为时间轴或保证的最终动画帧。 |
| [HTML5](/slides/zh/python-net/export-to-html5/) | 在导出选项中启用形状动画时可播放受支持的动画。请在浏览器中测试自定义组合。 |
| [Animated GIF](/slides/zh/python-net/convert-powerpoint-to-animated-gif/) | 存储渲染的帧，而非可编辑的行为或点击触发的交互。请检查实际渲染的运动。 |
| [Video](/slides/zh/python-net/convert-powerpoint-to-video/) | 渲染动画帧并编码为视频。支持受渲染器的[支持的动画和效果](/slides/zh/python-net/convert-powerpoint-to-video/#supported-animations-and-effects)限制；命令和交互事件不会成为可编辑的时间轴。 |

## **常见问题**

**为什么我的效果在未添加任何行为前就已经包含行为？**

创建预定义效果时可能会生成其底层操作。检查这些操作后再决定是扩展预设还是替换其行为。

**将行为移动到集合开头会使其先播放吗？**

不一定。集合顺序并不能代替时间设置。请检查延迟、持续时间以及同一属性上操作之间的相互作用。

**为什么结束命令没有点？**

它标记路径的结束，不需要坐标。在检查从文件读取的路径时，请留意可能出现的 `None` 点数组。

**仅完成一次往返保存就足以确认播放吗？**

不是。重新打开只能确认您检查的属性是否被保留。还需单独测试放映播放器或动画导出，以确认其视觉表现。