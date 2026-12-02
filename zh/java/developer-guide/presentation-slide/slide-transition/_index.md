---
title: 使用 Java 管理演示文稿中的幻灯片切换
linktitle: 幻灯片切换
type: docs
weight: 80
url: /zh/java/slide-transition/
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
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Java 应用幻灯片切换、配置自动幻灯片前进，并自定义 Morph 及其他切换效果。"
---
## **概述**

幻灯片切换控制幻灯片在放映过程中出现的方式。使用 Aspose.Slides for Java，您可以为每张幻灯片选择切换效果，配置通过鼠标点击或计时器的前进方式，并调整针对特定效果的选项。本文使用 Java 示例演示如何应用切换、设置精确的切换持续时间、管理幻灯片计时以及在两张幻灯片之间创建 Morph 切换。示例还展示了如何将设置保存为 PPTX 文件。

## **添加幻灯片切换**

要应用切换，请使用 [Presentation](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) 类加载演示文稿，并通过 [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) 访问幻灯片的切换设置。使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 并传入来自 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 枚举的值，然后保存演示文稿。

以下示例对第一张幻灯片应用 Circle 切换，对第二张幻灯片应用 Comb 切换。请使用至少包含两张幻灯片的 `input.pptx` 文件。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb);

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **轮形切换**

[IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) 的 [setSpokes](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/#setSpokes-long-) 方法控制显示目标幻灯片的径向扇形数量。先使用 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 将幻灯片的切换类型设为 Wheel，然后通过 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 访问 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 并将其视为 [IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/)。

此示例创建两对相同的幻灯片：一张黑色幻灯片后跟一张带金色矩形的幻灯片。目标幻灯片的辐条数分别为 1 和 8，使用相同的速度（通过 [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) 设置）以及通过 [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) 明确设置的 8,000 毫秒持续时间，以便轻松观察差异。

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    float slideWidth = (float) presentation.getSlideSize().getSize().getWidth();
    float slideHeight = (float) presentation.getSlideSize().getSize().getHeight();

    ISlide blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(BackgroundType.OwnBackground);
    blackSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.BLACK);

    ISlide destinationSlide = presentation.getSlides().addClone(blackSlide);
    IAutoShape rectangle = destinationSlide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(FillType.Solid);
    Color gold = new Color(255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    long[] spokeCounts = { 1, 8 };
    for (int i = 0; i < spokeCounts.length; i++) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(TransitionType.Wheel);
        IWheelTransition wheelTransition = (IWheelTransition) transition.getValue();
        wheelTransition.setSpokes(spokeCounts[i]);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中打开输出演示文稿并运行放映。从幻灯片 1 前进到幻灯片 2，然后从幻灯片 3 前进到幻灯片 4。在 PowerPoint 播放时，验证后的辐条数为 1 时，以一次顺时针扫过的方式显示幻灯片；验证后的辐条数为 8 时，则通过八个径向扇形同时显示。目标内容和切换时间相同，唯一的区别在于显示扇形的数量。

## **设置 Flythrough 方向和弹跳**

在目标幻灯片上，先使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 将类型设为 `TransitionType.Flythrough`，然后将 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 的结果强制转换为 [IFlyThroughTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/)。所选类型决定可用的设置。将 [TransitionInOutDirectionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitioninoutdirectiontype/) 中的 `In` 或 `Out` 传递给 [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setDirection-int-) 以选择移动方向。将 `true` 传递给 [setBounce](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setBounce-boolean-) 为运动添加弹跳。

示例创建一张带矩形的幻灯片和一张带圆形的幻灯片，然后克隆该对。两个切换均使用向内方向，持续两秒。只有第二个带有弹跳。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    ISlide destinationWithBounce = presentation.getSlides().addClone(destination);

    for (ISlide slide : new ISlide[] { destination, destinationWithBounce }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Flythrough);
        transition.setDuration(2000);

        IFlyThroughTransition flythrough = (IFlyThroughTransition) transition.getValue();
        flythrough.setDirection(TransitionInOutDirectionType.In);
        flythrough.setBounce(slide == destinationWithBounce);
    }

    presentation.save("flythrough.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中打开 `flythrough.pptx` 并按 **F5** 开始放映。从幻灯片 1 前进到幻灯片 2 可看到无弹跳的运动，然后从幻灯片 3 前进到幻灯片 4 可看到带弹跳的效果。静态幻灯片图像仅显示形状的静止状态。

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **使用 Reveal 切换实现淡入黑色**

将目标幻灯片的切换类型设为 Reveal，然后在其 [IRevealTransition](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/) 设置上调用 [setThroughBlack](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/#setThroughBlack-boolean-)。示例创建一张青色源幻灯片和一张珊瑚色目标幻灯片，然后克隆两者。每对幻灯片均使用相同的两秒 Reveal 切换，只有第二对会在过渡时淡入黑色。

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addClone(source);
    ISlide[] slides = { source, destination };
    Color[] backgrounds = { new Color(0, 128, 128), new Color(255, 127, 80) };
    String[] labels = { "Source", "Destination" };

    for (int i = 0; i < slides.length; i++) {
        ISlide slide = slides[i];
        slide.getBackground().setType(BackgroundType.OwnBackground);
        slide.getBackground().getFillFormat().setFillType(FillType.Solid);
        slide.getBackground().getFillFormat().getSolidFillColor().setColor(backgrounds[i]);

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
        shape.getTextFrame().setText(labels[i]);
        shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    ISlide clonedDestination = presentation.getSlides().addClone(destination);
    for (ISlide slide : new ISlide[] { destination, clonedDestination }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Reveal);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(2000);

        IRevealTransition reveal = (IRevealTransition) transition.getValue();
        reveal.setDirection(TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide == clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中打开保存的演示文稿并启动放映。从幻灯片 1 前进到幻灯片 2 可看到青色直接淡入珊瑚色。然后从幻灯片 3 前进到幻灯片 4，屏幕会短暂暗至近乎黑色后再显示珊瑚色幻灯片。两张幻灯片均保持原始背景颜色。

下方行展示了每隔半秒的 PowerPoint 截图。比较每行的中间帧即可看到效果。

![PowerPoint playback with the fade through black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **添加高级幻灯片切换**

您可以配置幻灯片在屏幕上停留的时间以及是否通过鼠标点击前进。以下方法用于控制此行为：

- [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) 允许观众通过点击鼠标前进。
- [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) 启用自动前进。
- [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) 指定自动前进前的延迟（毫秒）。

同时启用点击和计时前进，可让观众点击或等待计时器继续。若只使用计时器，请将 [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) 设为 `false`。延迟决定何时自动前进，并不设置视觉切换效果的持续时间。

此示例为前三张幻灯片分配不同的切换效果，并分别在 3、5、7 秒后启用自动前进。鼠标点击同样可以前进这些幻灯片。请使用至少包含三张幻灯片的 `input.pptx` 文件。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        ISlideShowTransition thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

要检查是否已启用计时前进，请调用 [getAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getAdvanceAfter--)。仅存储的延迟并不表示计时器已激活。

下一个示例打开上述保存的文件，报告每个已启用的计时器，并对延迟大于两秒的幻灯片禁用自动前进。随后为这些幻灯片重新启用鼠标点击并保存更新后的设置。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("advanced-transitions.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            System.out.println("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **精确控制切换时间**

使用 [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) 可在毫秒级指定切换效果的精确长度。幻灯片的 [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) 方法通过 [ISlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/) 暴露这些设置：

| 方法 | 目的 |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) | 设置切换效果本身的持续时间（毫秒）。 |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) | 设置幻灯片自动前进前的延迟（毫秒）。将 `true` 传递给 [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) 以激活计时器。 |
| [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) | 从 [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/)（Slow、Medium、Fast）中选择预定义的速度类别。当未指定精确持续时间时使用。 |

[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) 仅控制切换效果本身；它不决定幻灯片的可视时长。自动前进的延迟需单独配置。当未设置显式持续时间时，Aspose.Slides 会根据切换类型和 [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) 的值推算效果时长。

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750‑ms transition duration and 5,000‑ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*The shared example gives each slide a 750‑ms Fade transition and separately enables automatic advancement at 5,000 ms. Transition duration controls the effect; advancement controls when to leave the slide. These bars are schematic settings, not a measured combined timeline.*
<!-- visual-explanation:slide-transition:end -->

### **对每张幻灯片应用相同的持续时间**

为保持节奏一致，可对每张幻灯片应用相同的效果和精确持续时间。此示例加载 `input.pptx`，从 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 选择 Fade，并为每个切换设定 750 毫秒的持续时间。随后分别在 5,000 毫秒后启用自动前进，并禁用鼠标点击前进，最后保存为 PPTX。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Fade);
        transition.setDuration(750);

        // 配置自动前进，独立于效果持续时间。
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **为各个幻灯片设置不同的持续时间**

不同幻灯片可以使用不同的效果时长。例如，对标题幻灯片使用短暂切换，对章节介绍使用较长切换。此示例为第一张幻灯片设置 500 毫秒，为第二张幻灯片设置 1,200 毫秒。请使用至少包含两张幻灯片的 `input.pptx` 文件。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Fade);
        firstTransition.setDuration(500);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **协调动画输出的切换**

在准备 [animated GIF](/slides/zh/java/convert-powerpoint-to-animated-gif/)、[HTML5 presentation](/slides/zh/java/export-to-html5/) 或 [video](/slides/zh/java/convert-powerpoint-to-video/) 时，需在导出前设置精确的切换持续时间，以匹配预期节奏。例如，在场景之间使用 600 毫秒的淡入，并分别为每张幻灯片设置独立的前进延迟，以留出旁白或内容的时间。

对于 GIF 和视频，需要将输出帧率与效果时长对应：600 毫秒在 30 fps 下约为 18 帧。HTML5 中，请在导出设置中启用动画切换。检查所选导出格式支持的效果和时序选项，并预览输出以确认同步。

### **读取现有切换持续时间**

在修改切换之前调用 [getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getDuration--) 可判断是否已存储显式值。`-1` 表示未设置显式持续时间；非负值表示已存储的毫秒数。未设置的值并非实际播放时长：Aspose.Slides 会根据切换类型和 [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) 推算时长。设置切换类型可能会初始化持续时间，因此请先检查原始设置。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        int duration = transition.getDuration();

        if (duration >= 0) {
            System.out.println("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            System.out.println("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **Morph 切换**

Morph 切换在连续幻灯片之间为对象的变化创建动画。要创建简单的 Morph 效果，只需克隆幻灯片，在克隆上移动或调整对象大小，然后对第二张幻灯片应用 Morph 切换。这样，切换会在原始状态和修改后状态之间对对应对象进行动画处理。

下面的示例创建一张带文本矩形的幻灯片，克隆该幻灯片，并在克隆上更改矩形的位置和大小。随后为第二张幻灯片从 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 中选择 Morph。将在支持 Morph 的演示文稿查看器中打开保存的文件，以在放映时查看效果。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide firstSlide = presentation.getSlides().get_Item(0);
    IAutoShape rectangle = firstSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    ISlide secondSlide = presentation.getSlides().addClone(firstSlide);
    IShape movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(TransitionType.Morph);

    presentation.save("morph-transition.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Morph 切换类型**

[TransitionMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/) 枚举控制 Morph 如何匹配和动画化内容：

- [ByObject](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByObject) 将每个形状视为整体对象。
- [ByWord](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByWord) 在可能的情况下按单词匹配并动画化文本。
- [ByChar](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByChar) 在可能的情况下按字符匹配并动画化文本。

使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 选择 Morph，然后访问 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 获取 [IMorphTransition](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/) 接口，并通过其 [setMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/#setMorphType-int-) 方法选择匹配模式。

此示例打开前一节创建的演示文稿，并将第二张幻灯片配置为基于单词的 Morph 动画。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(TransitionType.Morph);
        ITransitionValueBase transitionValue = transition.getValue();

        if (transitionValue instanceof IMorphTransition) {
            IMorphTransition morphTransition = (IMorphTransition) transitionValue;
            morphTransition.setMorphType(TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx);
        } else {
            System.out.println("Morph transition options are unavailable.");
        }
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **设置切换效果**

某些切换会暴露额外选项，例如方向或是否从黑色屏幕开始。可用选项取决于使用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 选定的切换。先设置类型，然后通过 [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) 获取相应接口。

以下示例对 `input.pptx` 的第一张幻灯片应用 Cut 切换。通过 [IOptionalBlackTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/) 调用 [setFromBlack](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/#setFromBlack-boolean-) 使切换从黑屏开始。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlideShowTransition transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(TransitionType.Cut);
    ITransitionValueBase transitionValue = transition.getValue();

    if (transitionValue instanceof IOptionalBlackTransition) {
        IOptionalBlackTransition cutTransition = (IOptionalBlackTransition) transitionValue;
        cutTransition.setFromBlack(true);
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **常见问题**

**我可以控制幻灯片切换的播放速度吗？**

可以。需要以毫秒为单位的精确效果时长时，请优先使用 [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-)。如果预定义的 [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/)（Slow、Medium、Fast）足够且未设置显式时长，则使用 [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-)。

**我可以为切换附加音频并使其循环吗？**

可以。使用 [setSound](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSound-com.aspose.slides.IAudio-) 关联嵌入音频，将 [TransitionSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/transitionsoundmode/) 中的 StartSound 传递给 [setSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundMode-int-)，并将 [setSoundLoop](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundLoop-boolean-) 设为 `true`。音频将循环播放，直至幻灯片放映中的下一个声音事件。

**将相同切换应用于每张幻灯片的最快方法是什么？**

遍历演示文稿的 [getSlides](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/#getSlides--) 集合，对每张幻灯片的切换调用 [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) 并传入相同的值。可在同一循环中设置计时和效果选项，以确保所有幻灯片行为一致。

**我如何检查幻灯片当前设置了哪种切换？**

对幻灯片的 [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) 结果调用 [getType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getType--) 即可。它返回 [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 枚举的值；None 表示未应用任何切换效果。