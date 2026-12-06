---
title: 在 .NET 中创建和修改自定义动画行为
linktitle: 自定义动画
type: docs
weight: 151
url: /zh/net/custom-animation/
keywords:
- 自定义动画
- 动画行为
- 运动路径
- PowerPoint
- 演示文稿
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 在 PowerPoint 演示文稿中创建、检查和修改自定义动画行为以及可编辑的运动路径。"
---
## **概览**

自定义动画行为让您能够控制动画效果中的各个操作，例如更改颜色、旋转形状或沿可编辑的运动路径移动。本指南展示了如何创建和组合行为、配置其时间、检查并修改现有动画，以及验证其属性在保存并重新打开演示文稿后仍然保持。

对于预定义效果和点击触发，请参阅[形状动画](/slides/zh/net/shape-animation/)。

## **了解动画模型**

动画的组织结构为 **Timeline → Sequence → Effect → Behaviors**：

- 幻灯片的[时间轴](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/)包含其主序列和交互式序列。
- 一个[ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/)包含效果，可能针对不同的形状。
- 一个[IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/)标识目标形状、预设、子类型以及效果时机。
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/)包含实现该效果的操作：更改颜色、移动、旋转、设置属性等。

## **创建单个行为**

调用[ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/)创建效果并访问其[Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/)集合。预设可以自动填充此集合。扩展预设时保留其操作，或在有意替换时使用[Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/)。

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/)创建下面展示的八种行为类型。运动行为在[构建运动路径](#build-a-motion-path)中介绍。每个创建示例都是完整程序；后续编辑示例会说明使用的输出文件。

### **旋转**

使用[CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/)创建旋转。[By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/)指定相对角度（度）；[From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/)和[To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/)指定端点。

示例首先使用 Spin 效果，将其预设操作替换为一个旋转行为，并为该操作设置两秒持续时间。90 度的相对角度表示相对于形状起始方向的四分之一转弯，因此无需显式设置起始角度。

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

`rotation.pptx` 包含一个形状和一个旋转行为。下面的集合、时间和旋转编辑示例均使用此文件。

### **缩放**

使用[CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/)并提供 X/Y 百分比：[`From`](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/)和[`To`](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/)描述起始和结束尺寸，而[`By`](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/)描述相对变化。这里的 100 表示原始尺寸。

示例将两个维度从 100% 增大到 125%，持续两秒。使用相等的水平和垂直百分比可保持形状比例；不同的百分比会使某一维度拉伸更多。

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

### **颜色**

通过[IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/)选择 PowerPoint 在[`From`](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/)和[`To`](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/)填充颜色之间的插值方式。[ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/)对红、绿、蓝通道进行插值。HSL 使用色相、饱和度和亮度。对于 HSL，[IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/)选择沿色相环的[顺时针或逆时针](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/)路径。两种方向都从起始颜色播放到结束颜色，形状保持在原位。

示例使用[CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/)为三个矩形的填充颜色从红色动画到蓝色。所有三个同时开始，运行六秒。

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

打开 `color-spaces.pptx` 在 PowerPoint 中并按 **F5** 开始放映。观察填充在过渡过程中的中间颜色。RGB 矩形经过深紫色，顺时针 HSL 矩形经过绿色，逆时针 HSL 矩形经过亮品红。

![三个矩形在 PowerPoint 中分别通过深紫色、绿色和品红色从红色变为蓝色。](color-spaces.gif)

### **筛选**

使用[CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/)选择擦除类型。[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/)、[Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/)和[Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/)分别指定筛选器、方向以及是显示还是隐藏形状。

本示例配置一个两秒的擦除，使用右方向子类型显示形状。筛选设置属于效果内部的行为，因此在移除预设的原始操作后再进行配置。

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

### **属性**

使用[CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/)为不透明度动画。[`From`](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/)、[`To`](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/)和[`By`](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/)都是字符串，依据[ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/)和[CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/)进行解释。请选择端点或相对偏移，而不是同时设置全部三个。

这里选择的属性是不透明度，数值字符串表示从 25% 不透明度变化到完全不透明。线性插值描述了这些值之间的渐变。当将此示例改用于其他属性时，请为该属性选择合适的值类型和端点值。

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

### **设置**

使用[CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/)通过[`To`](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/)赋值可见性。设置行为不在端点之间进行插值。

示例选择可见性属性，并在行为运行时将字符串 `visible` 赋给它。该矩形在此最小示例中已经可见，因此单独执行此赋值可能看不出明显的视觉变化。这类操作在更大的效果中有用，例如配合控制形状何时隐藏或显示。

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

### **命令**

使用[CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/)并配置[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/)、[CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/)和[ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/)。将名为 `sample.wav` 的 WAV 录音放置在工作目录中。本示例使用[AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/)将其嵌入，并将播放命令附加到音频帧。

音频帧既是效果的目标也是命令的目标。这将播放请求关联到嵌入的录音；单独的命令字符串并未指明要控制哪个媒体对象。该效果配置为在幻灯片放映期间点击时启动。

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

保存后命令存储在 `command.pptx` 中；它不会播放录音。播放需要支持该命令及其媒体目标的幻灯片播放器。

## **管理行为集合**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/)支持[Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/)、[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/)、[Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/)、[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/)。本示例打开 `rotation.pptx`，添加缩放行为，将其在旋转之前插入，并删除旋转。删除后重新插入同一对象会更改其存储位置而不会产生副本。

编辑顺序将集合从 rotation–scale 变为 scale–rotation，随后仅剩 scale。索引指向当前集合，所以删除使用的是重新排序后旋转的新索引。最终枚举确认将保存的行为。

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

输出为 `ScaleEffect`：仅保留缩放。集合顺序本身并不安排行为依次执行。仅在替换全部操作时才清空集合。

## **配置行为时间**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/)公开[ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/)，独立于[IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/)。效果时间安排外部效果；行为时间描述其内部的操作。

### **设置持续时间、延迟、重复和加速**

打开 `rotation.pptx` 并以秒为单位设置[Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/)和[TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/)，然后配置[RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/)。[Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/)和[Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/)是持续时间的分数；它们的总和最多为 1。

输入文件为旋转示例中创建的文件，已知第一个行为是旋转。本示例仅更改该行为的时间；其 90 度角保持不变。将角度与时间分离，使得在不重新构建动画的情况下更易调整速度。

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

该行为使用两秒持续时间、半秒延迟和 3 次重复。其持续时间的前后 20% 用于加速和减速。

其它重复策略包括[RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/)、[RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/)、[RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/)，请选择一种策略，而不是同时启用全部。[AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/)在正向播放后倒放动画。加速和减速仅适用于连续变化，不适用于离散赋值或命令。

## **构建运动路径**

使用[CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/)创建运动。[From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/)、[To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/)和[By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/)描述基于百分比的坐标或偏移量。若需可编辑路线，创建[MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/)并将其分配给[IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/)。[IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/)存储路径命令。

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/)选择操作：

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | 设置起始位置。 |
| LineTo | One | 沿直线段移动到其终点。 |
| CurveTo | Three | 通过两个控制点和一个终点定义的三次曲线。 |
| CloseLoop | None | 返回起始位置。 |
| End | None | 完成路径。 |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/)描述点编辑特性，如拐角点或平滑点。它不替代命令类型。曲线示例使用曲线点类型，直线段使用拐角点类型。

路径坐标相对于幻灯片尺寸进行归一化：X 位移 0.25 表示幻灯片宽度的四分之一，而不是 0.25 点。正向 Y 向下。绝对命令在路径坐标系中指定位置；相对命令指定相对于当前位置信息的偏移。这与[Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/)（选择路径参考框架）以及[PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/)（控制形状移动时路径如何移动）分离。

### **创建直线路径**

创建包含起始点、一个直线段和结束命令的运动行为。[IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/)接受命令类型、其点、点类型以及相对坐标标志。

起始命令设为 (0, 0)，直线以 (0.25, 0) 结束，使路径水平位移为幻灯片宽度的四分之一。结束命令没有坐标点。路径分配后，将运动行为添加到效果即可将该路线关联到矩形。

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

`motion.pptx` 包含一个运动行为和三个路径命令。以下文件编辑示例使用此已知结构。

### **比较绝对坐标和相对坐标**

这两个路径对象描述相同的路线。绝对命令以 (0.3, 0.1) 结束；相对命令在当前位姿上加上 (0.1, 0.1)，得到 (0.2, 0)。

两条路径起点相同。对于相对直线，将其 X、Y 偏移量加到当前位姿即可得到终点；对于绝对直线，直接读取终点。若不转换坐标而仅切换标志，将得到不同的路线。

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

将任一路径分配给运动行为即可在演示文稿中使用。最后的布尔参数用于为该命令选择相对坐标。

<!-- visual-explanation:custom-animation:start -->
[![等价路线从 .2,0 开始，以 .3,.1 结束，无论使用绝对端点还是相对 .1,.1 偏移。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*两个路径命令都以 (0.3, 0.1) 结束。绝对命令直接指定该端点；相对命令在当前位姿 (0.2, 0) 上加上 (0.1, 0.1)。图示展示的是路径坐标的算术运算，而非实际幻灯片像素。*
<!-- visual-explanation:custom-animation:end -->

### **用曲线替换直线**

打开 `motion.pptx` 并将其直线命令替换为三次曲线。先提供两个控制点，再提供终点。

起始位置由前一命令提供。前两个点定义曲线形状，第三个点为曲线的终点；它们不是连续的三个目的地。统一更新命令类型、点编辑类型和点数组，可使段落与新几何保持一致。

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

`curve.pptx` 中的路径仍包含三条命令，只是其中的中间命令现在定义为曲线。

## **检查并编辑已保存的路径**

每个[IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/)公开[Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/)、[CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/)、[PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/)和[IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/)。以下示例使用 `motion.pptx` 中已知的三命令路径。对任意输入文件，在编辑前请先定位目标效果并检查命令类型和点数量。

### **读取命令和坐标**

在不修改路径的情况下读取。结束和闭环命令不需要点，因此要允许空点数组。

输出在列出点之前，将每个命令与其相对坐标标志配对。这使您在修改路径前能够区分端点和偏移。曲线会列出三个点，而本文件中的直线仅列出一个点。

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

列表包含起始点、以 (0.25, 0) 结束的绝对直线以及结束命令。

### **更改端点**

打开 `motion.pptx` 并替换直线的点数组，以移动其端点。

在输入文件中，索引 0 为起始命令，索引 1 为直线。替换直线的单个点会改变其目的地，而不改变命令类型、时间或在集合中的位置。由于该命令使用绝对坐标，新对指定的是位置而非偏移量。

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

`motion-endpoint.pptx` 中的直线结束于 (0.4, 0.1)；原文件保持不变。

### **替换段落**

使用[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/)和[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/)替换 `motion.pptx` 中的直线。插入后原直线会移至索引 2。

此示例展示了替换命令对象而非编辑其已有坐标。插入后集合临时包含：起始命令、新直线、旧直线、结束命令。删除索引 2 可丢弃旧直线，保留新路线。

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

保存的路径仍有三条命令，新的直线结束于 (0.2, 0.1)，结束命令位于最后。

## **修改并验证已有行为**

当行为索引未知时，可按类型选择。本示例打开 `rotation.pptx`，找到其[IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/)，更改角度，并在重新打开后检查保存的数值。

类型检查使循环能够跳过非旋转行为。第二次加载将已保存的文件读取到单独的演示对象中，从而比较的是持久化数据，而不是内存中仍存的值。该示例仍假设已知的效果位于主序列的首位；按类型选择行为并不能在任意演示文稿中定位正确的效果。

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

输出为 `Rotation preserved: True`。对其他行为使用相同的类型检查模式。要进行完整的保留检查，请比较目标形状、效果、行为类型及顺序、时间以及路径命令。对浮点值使用数值容差。对于动画布局未知的演示文稿，请参阅[读取形状动画](/slides/zh/net/shape-animation/#read-shape-animations)以遍历主序列和交互序列。

## **行为顺序、预设与播放**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) 中的顺序是效果操作的存储顺序。它并不是一个播放列表，行为不会自动等待前一个完成。时间和外部效果决定调度。行为可以重叠，对同一属性的操作可能通过[Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/)和[Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/)产生交互。不要仅靠集合重新排序来实现 “先移动后旋转”；请使用显式时间或在 [形状动画](/slides/zh/net/shape-animation/) 中描述的独立效果。

效果的[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/)和[Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/)描述其预设。它们并未完整描述已编辑的行为树。请先选择预设和子类型，再自定义行为：更改预设会重新构建集合并丢弃自定义操作。例如，将自定义的 Spin 效果改为 Fade 会用设置和筛选行为替换其旋转行为。更改预设或子类型后请再次检查集合。清除预设行为也可能移除预设所需的可见性或初始化操作。示例故意使用可见形状并替换其行为，而不是重建每个预设的实现。

## **格式兼容性**

已保留的行为树并不保证在每个查看器或导出渲染器中具有完全相同的播放效果。请分别检查保存的数据和渲染输出。

| 格式或输出 | 需要验证的内容 |
| --- | --- |
| PPTX | 作为本示例的主要格式使用。重新打开以验证可编辑的行为树，然后在目标 PowerPoint 版本中检查播放。 |
| PPT | 传统二进制表示可能与 PPTX 不同。进行单独的保存‑重新打开循环和播放测试；不要仅凭 PPTX 成功输出就推断对所有自定义组合的支持。 |
| PDF、PNG、JPEG 及其他静态幻灯片图像 | 包含静态幻灯片表示，未包含可播放的行为时间线或保证的最终动画帧。 |
| [HTML5](/slides/zh/net/export-to-html5/) | 在导出选项中启用形状动画时可播放受支持的动画。请在浏览器中测试自定义组合。 |
| [Animated GIF](/slides/zh/net/convert-powerpoint-to-animated-gif/) | 存储渲染帧，而非可编辑行为或点击触发的交互。请检查实际渲染的运动。 |
| [Video](/slides/zh/net/convert-powerpoint-to-video/) | 渲染动画帧并编码为视频。支持受限于渲染器的[受支持动画和效果](/slides/zh/net/convert-powerpoint-to-video/#supported-animations-and-effects)；命令和交互事件不会成为可编辑时间线。 |

## **常见问题**

**为什么我的效果在我添加任何行为之前就已经包含行为？**

创建预定义效果时可能会生成其底层操作。请先检查它们，再决定是扩展预设还是替换其行为。

**将行为移动到开头就会先播放吗？**

不一定。集合顺序并不能替代时间安排。请检查延迟、持续时间以及同一属性的操作之间的交互。

**为什么结束命令没有点？**

它标记路径的结束，不需要坐标。检查从文件读取的路径时，请留意可能出现的空点数组。

**一次成功的往返保存足以确认播放吗？**

不行。重新打开只能确认您检查的属性是否被保留。仍需在幻灯片播放器或动画导出中单独测试其视觉表现。