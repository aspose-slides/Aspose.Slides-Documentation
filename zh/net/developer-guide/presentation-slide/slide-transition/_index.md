---
title: 在 .NET 中管理演示文稿的幻灯片切换
linktitle: 幻灯片切换
type: docs
weight: 90
url: /zh/net/slide-transition/
keywords:
- 幻灯片切换
- 添加幻灯片切换
- 应用幻灯片切换
- 高级幻灯片切换
- Morph 切换
- 切换类型
- 切换效果
- PowerPoint
- OpenDocument
- 演示文稿
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 应用幻灯片切换、配置自动幻灯片前进，并自定义 Morph 和其他切换效果。"
---
## **概述**

幻灯片切换控制幻灯片在放映期间的出现方式。使用 Aspose.Slides for .NET，您可以为每张幻灯片选择切换效果，配置通过鼠标点击或计时器的前进方式，并调整特定于效果的选项。本文使用 C# 示例演示如何应用切换、设置精确的切换持续时间、管理幻灯片计时，并在两张幻灯片之间创建 Morph 切换。这些示例还展示了如何将设置保存为 PPTX 文件。

## **添加幻灯片切换**

要应用切换，使用 [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) 类加载演示文稿并访问幻灯片的 [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) 属性。将其 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 设置为来自 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 枚举中的某个值，然后保存演示文稿。

下面的示例对第一张幻灯片应用 Circle 切换，对第二张幻灯片应用 Comb 切换。请使用至少包含两张幻灯片的 `input.pptx` 文件。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **轮形切换**

[IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) 的 [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) 属性控制显示目标幻灯片的径向扇形数量。在访问 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/)（作为 [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/)）之前，将幻灯片的切换 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 设置为来自 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 的 Wheel。

此示例创建了两组相同的幻灯片：一张黑色幻灯片后跟一张带金色矩形的幻灯片。目标幻灯片的扇形数分别为 1 和 8，具有相同的 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) 和明确的 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) 为 8000 毫秒，以便轻松观察差异。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

在 PowerPoint 中打开输出的演示文稿并运行放映。从幻灯片 1 前进到幻灯片 2，然后从幻灯片 3 前进到幻灯片 4。在 PowerPoint 播放时，验证的扇形计数为 1 时，以一次顺时针扫过的方式显示幻灯片；验证的计数为 8 时，则同时通过八个径向扇形显示。目标内容和切换时间相同，唯一的区别在于显示扇形的数量。

## **设置 Flythrough 方向和弹跳**

在目标幻灯片上，将切换 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 设置为 `TransitionType.Flythrough`，随后将 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) 作为 [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/) 访问。所选类型决定可用的设置。将 [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) 设置为来自 [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/) 的 `In` 或 `Out`，以选择移动方向。启用 [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) 可为移动添加弹跳效果。

示例创建了一张包含矩形的幻灯片和一张包含圆形的幻灯片，然后克隆该对幻灯片。两次切换均使用向内方向，持续两秒。仅第二个切换具有弹跳效果。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

在 PowerPoint 中打开 `flythrough.pptx` 并按 **F5** 开始放映。从幻灯片 1 前进到幻灯片 2，可看到没有弹跳的移动；随后从幻灯片 3 前进到幻灯片 4，则可看到带弹跳的移动。静态幻灯片图像仅显示形状的静止状态。

![左侧为无弹跳的向内 Flythrough 过渡，右侧为带弹跳的向内 Flythrough 过渡的并列 PowerPoint 播放。](flythrough-bounce.gif)

## **使用 Reveal 切换淡入至黑色**

将目标幻灯片的切换类型设置为 Reveal，然后使用 [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) 设置 [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/)。示例创建了一张青色源幻灯片和一张珊瑚色目标幻灯片，并克隆两者，以便比较关闭和开启淡入效果时相同的两秒切换。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

在 PowerPoint 放映中，从幻灯片 1 前进到幻灯片 2。青色直接淡入珊瑚色。随后从幻灯片 3 前进到幻灯片 4。屏幕会短暂变暗至接近黑色，然后显示珊瑚色幻灯片。两张幻灯片均保持其原始背景颜色。

下面的行显示了 PowerPoint 每隔半秒的帧。比较每行的中间帧即可观察该设置的效果。

![PowerPoint 播放：上行为关闭 ThroughBlack，下行为启用 ThroughBlack。仅下行通过接近黑色。](reveal-through-black.png)

## **添加高级幻灯片切换**

您可以配置幻灯片在屏幕上停留的时长以及是否通过鼠标点击来前进放映。以下属性控制此行为：

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) 允许观众通过点击鼠标前进。
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) 启用自动前进。
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) 指定自动前进前的延迟（毫秒）。

同时启用点击和计时前进，使观众可点击继续或等待计时器。若仅使用计时器，将 [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) 设置为 `false`。该延迟控制放映何时前进；它不决定可视切换效果的持续时间。

此示例为前三张幻灯片分配不同的效果，并分别在 3、5、7 秒后启用自动前进。鼠标点击同样可以前进这些幻灯片。请使用至少包含三张幻灯片的 `input.pptx` 文件。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

要检查是否启用了计时前进，请读取 [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/)。仅有存储的延迟并不表示计时器已激活。

下面的示例打开上述保存的文件，报告每个已启用的计时器，并对延迟超过两秒的幻灯片禁用自动前进。对这些幻灯片启用鼠标点击，并保存更新后的设置。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **精确控制切换时机**

使用 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) 可指定切换效果的精确时长（毫秒）。幻灯片的 [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) 属性通过 [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/) 公开这些设置：

| Property | Purpose |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | 设置切换效果本身的持续时间（毫秒）。 |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | 设置幻灯片自动前进前的延迟（毫秒）。启用 [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) 可激活此计时器。 |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | 从 [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) 中选择预定义的速度类别：Slow、Medium 或 Fast。当未指定精确时长时使用此设置。 |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) 仅控制切换效果；它不决定幻灯片的可见时长。请单独配置自动前进延迟。当未设置显式时长时，Aspose.Slides 会根据切换类型和 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) 值确定效果时长。

### **对每张幻灯片应用相同的时长**

为保持统一节奏，对每张幻灯片应用相同的效果和精确时长。此示例加载 `input.pptx`，从 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 中选择 Fade，并为每个切换设置 750 毫秒的时长。它分别在 5,000 毫秒后启用自动前进并禁用鼠标点击前进，随后将结果保存为 PPTX。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // 独立于效果时长配置自动前进。
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **为单个幻灯片设置不同的时长**

不同的幻灯片可以使用不同的效果时长。例如，对标题幻灯片使用短暂的切换，对章节介绍使用较长的切换。此示例为第一张幻灯片设置 500 毫秒，为第二张幻灯片设置 1,200 毫秒。请使用至少包含两张幻灯片的 `input.pptx` 文件。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **将切换与动画输出同步**

在准备 [animated GIF](/slides/zh/net/convert-powerpoint-to-animated-gif/)、[HTML5 presentation](/slides/zh/net/export-to-html5/) 或 [video](/slides/zh/net/convert-powerpoint-to-video/) 时，请在导出前设置精确的切换时长，以匹配预期的节奏。例如，在场景之间使用 600 毫秒的淡入，并分别调整每张幻灯片的前进延迟，以留出旁白或内容的时间。

对于 GIF 和视频，请将输出帧率与效果时长匹配：600 毫秒在 30 帧/秒下对应 18 帧。对 HTML5，在导出设置中启用动画切换。检查所选导出格式支持的效果和时机选项，并预览输出以确认同步。

### **读取已存在的切换时长**

在修改切换前读取 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) 以判断是否存有显式值。值为 `-1` 表示未设置显式时长；非负值指定以毫秒为单位的存储时长。未设置的值并非计算得到的播放时长：Aspose.Slides 会根据切换类型和 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) 确定该时长。设置切换类型可能会初始化时长，因此请先检查原始设置。

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **Morph 切换**

Morph 切换会对连续幻灯片上的对象变化进行动画处理。要创建简单的 Morph 效果，克隆一张幻灯片，在克隆上移动或调整对象大小，然后对第二张幻灯片应用 Morph 切换。这样切换会在对应的对象之间实现从原始状态到修改后状态的动画。

下面的示例创建一张包含文本矩形的幻灯片，克隆该幻灯片，并在克隆上更改矩形的位置和大小。随后为第二张幻灯片从 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 枚举中选择 Morph。使用支持 Morph 的演示文稿查看器打开保存的文件即可在放映时看到效果。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **Morph 切换类型**

[TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) 枚举控制 Morph 如何匹配和动画化内容：

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) 将每个形状视为整体对象。
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) 通过匹配单词（如果可能）来动画化文本。
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) 通过匹配字符（如果可能）来动画化文本。

在访问其 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) 之前，将切换 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 设置为 Morph。随后该值提供 [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/) 接口，其 [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) 属性用于选择匹配模式。

此示例打开上一节创建的演示文稿，并将第二张幻灯片配置为使用基于单词的 Morph 动画。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

<!-- visual-explanation:slide-transition:start -->
[![Morph matching units shown as a whole shape, individual words, and individual characters.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph can match whole shapes, words or characters where possible. These boxes identify matching units rather than observed motion. The example selects ByWord on the second slide.*
<!-- visual-explanation:slide-transition:end -->

## **设置切换效果**

某些切换会暴露额外选项，例如方向或是否从黑屏开始。可用选项取决于所选的切换 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)。请先设置类型，然后从其 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) 中使用相应的接口。

下面的示例对 `input.pptx` 的第一张幻灯片应用 Cut 切换。它通过 [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) 设置 [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/)，使切换从黑屏开始。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **常见问题**

**我可以控制幻灯片切换的播放速度吗？**

可以。当您需要以毫秒为单位的精确效果时长时，请优先使用 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/)。当预定义的 [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) 类别（Slow、Medium 或 Fast）足够且未设置显式时长时，请使用 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/)。这些设置独立于自动前进延迟，专门控制切换效果。

**我可以将音频附加到切换并让其循环吗？**

可以。将嵌入的音频分配给 [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/)，将 [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) 设置为来自 [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) 枚举的 StartSound，并启用 [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/)。音频会循环播放，直至放映中下一个声音事件。

**将相同的切换快速应用于每张幻灯片的最快方法是什么？**

遍历演示文稿的 [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) 集合，为每张幻灯片的切换 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 设置相同的值。在同一循环中设置所有计时和效果选项，以保持各幻灯片行为一致。

**我如何检查幻灯片当前设置的切换是哪一个？**

读取幻灯片的 [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) 中的 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 属性。它返回 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 枚举中的一个值；None 表示未应用任何切换效果。