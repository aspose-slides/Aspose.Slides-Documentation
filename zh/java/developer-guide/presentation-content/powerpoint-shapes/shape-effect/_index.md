---
title: 使用 Java 在演示文稿中应用形状效果
linktitle: 形状效果
type: docs
weight: 30
url: /zh/java/shape-effect/
keywords:
- 形状效果
- 阴影效果
- 反射效果
- 辉光效果
- 柔化边缘效果
- 效果格式
- PowerPoint
- 演示文稿
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Java 将 PPT 和 PPTX 文件转化为高级形状效果——几秒钟内创建引人注目、专业的幻灯片。"
---
## **介绍**

虽然 PowerPoint 中的效果可用于让形状突出，但它们不同于 [填充](/slides/zh/java/shape-formatting/#gradient-fill) 或轮廓。使用 PowerPoint 效果，您可以在形状上创建逼真的反射、扩散形状的辉光等。

![形状效果](shape-effect.png)

PowerPoint 提供六种可应用于形状的效果。您可以对一个形状应用一个或多个效果。

某些效果组合比其他组合更好看。为此，PowerPoint 在 **Preset** 下提供选项。Preset 选项是已知效果良好的两种或以上效果的组合。这样，通过选择预设，您无需浪费时间测试或组合不同的效果来寻找合适的组合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) 类下提供属性和方法，允许您在 PowerPoint 演示文稿中对形状应用相同的效果。

## **应用阴影效果**

Aspose.Slides for Java 支持形状的外部和内部阴影。您可以自定义它们的颜色、方向、距离和模糊半径，以匹配您的演示文稿设计。

### **应用外部阴影**

使用外部阴影可以使卡片或面板在幻灯片背景上突出。阴影延伸到形状边缘之外，产生形状悬浮在幻灯片上的感觉。调整其颜色、方向、距离和模糊半径，以匹配模板的光照和样式。

下面的 Java 代码展示了如何将 [外部阴影效果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) 应用于矩形：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![阴影效果](shadow_effect.png)

#### **在形状旋转时控制阴影方向**

默认情况下，外部阴影会随形状旋转。为了使不同旋转角度的形状看起来都来自同一方向的光照，请使用 `false` 调用 [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-)，并使用 [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) 为它们的阴影设置相同的方向。

示例创建了两个带有向右偏移 42 点（0°）灰色阴影的蓝色箭头。随后复制幻灯片并将两个箭头顺时针旋转 90°。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在第二张幻灯片中，左侧箭头的阴影向下投射，而右侧箭头的阴影仍然向右。两者的配置方向仍为 0°。

![PowerPoint 渲染在 90° 旋转前后。两个阴影最初位于右侧。旋转后，左箭头的阴影移动到下方，右箭头的阴影仍保持在右侧。](arrow-shadow-rotation.png)

### **应用内部阴影**

在复现模板的视觉样式时，使用内部阴影可以为卡片或面板营造凹陷的外观。外部阴影延伸至形状外部，使其看起来凸起，而内部阴影则对其边缘内部进行阴暗处理。

调用 [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--)，然后配置由 [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) 返回的阴影。较大的模糊半径值会产生更柔和的边缘。

下面的 Java 示例创建了一个带有深灰色内部阴影的淡蓝色卡片，并将其保存为 PPTX 文件。阴影方向为 225 度，距离为 7 点，模糊半径为 6 点：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![带内部阴影的淡蓝色矩形](inner_shadow_effect.png)

要移除内部阴影，请在形状的效果格式上调用 [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--)。

### **应用、修改和移除预设阴影**

调用 [enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) 并使用 [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) 来选择 [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/)。要切换样式，可在同一形状上更改预设。调用 [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) 可在保留填充和轮廓的情况下移除阴影。

此示例在一张幻灯片上并排展示四个阶段。两个阴影均偏移 10 点。225° 的方向将第一个阴影置于矩形的左上方，45° 的方向将第二个阴影置于右下方。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 原始 | 第一个预设 | 第二个预设 | 移除后 |
| :---: | :---: | :---: | :---: |
| ![无阴影](preset_shadow_original.png) | ![左上投影](preset_shadow_top_left.png) | ![右下投影](preset_shadow_bottom_right.png) | ![移除后无阴影](preset_shadow_removed.png) |

## **应用反射效果**

在 Aspose.Slides for Java 中应用反射效果时，您可以为形状添加镜面反射，并调整距离、透明度和大小等参数。此效果通过为形状提供更精致、专业的外观来提升演示文稿的美感。使用简短代码即可轻松实现，可在多个元素上快速应用以保持设计的一致性。

下面的 Java 代码展示了如何将 [reflection effect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) 应用于形状：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![反射效果](reflection_effect.png)

### **控制反射淡化**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) 和 [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) 指定淡化的 **起始位置** 和 **结束位置**，以梯度距离的百分比表示。[setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) 和 [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) 指定在这些位置的 **透明度**。例如，起始位置为 0% 且结束位置为 50%，不透明度分别为 80% 和 0%，则反射在 80% 不透明度开始，并在梯度中点完全透明。

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) 设置反射相对于形状的偏移角度。[setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) 设置透明度变化的角度。示例将所有五个反射放置在矩形下方，并保持它们的比例、距离和模糊相同。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // 起始位置 (%), 结束位置 (%), 起始不透明度 (%), 结束不透明度 (%), 淡化角度 (度).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![一行中标记的五个矩形。前四个反射向下淡化，最后一个向右淡化。](reflection_fade.png)

示意图从左到右展示了这五种设置。

- **基线。** 透明度从 80% 降至 0%，覆盖整个反射高度。
- **延迟开始。** 上半部分保持 80% 不透明度，淡化在中途开始。
- **提前结束。** 反射在中途达到 0% 不透明度，下半部分保持透明。
- **不同不透明度。** 淡化跨越整个高度，起始 50% 不透明度，结束 25%，因此底边仍可见。
- **水平淡化。** 将最右侧矩形与最左侧的基线进行比较。两个反射均向下偏移 90°。将淡化角度从 90° 改为 0° 可将梯度转向右侧。

## **应用辉光效果**

在 Aspose.Slides for Java 中为形状应用辉光效果时，您可以在形状周围添加柔和、发光的光晕，并调整颜色和大小等属性。此效果有助于突出形状，并为演示文稿增添吸引人、引人注目的视觉元素。使用极少量代码即可轻松实现，提升幻灯片的整体外观。

下面的 Java 代码展示了如何将 [glow effect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) 应用于形状：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![辉光效果](glow_effect.png)

## **应用柔化边缘效果**

在 Aspose.Slides for Java 中应用柔化边缘效果时，您可以在形状的边缘创建平滑、模糊的过渡。此效果增添更细腻、精致的外观，适用于需要柔和外观的设计。您可以轻松调整半径等参数，以在演示文稿中的不同形状上实现所需效果。

下面的 Java 代码展示了如何将 [soft edges effect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) 应用于形状：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![柔化边缘效果](soft_edges_effect.png)

## **应用模糊效果**

使用形状模糊可柔化形状的填充和轮廓，同时保持形状可编辑。对形状的效果格式调用 [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-)。半径以点为单位（1/72 英寸）：使用非负值，值越大模糊程度越强。半径为零时外观保持不变。

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) 设置控制效果的可见范围。设为 `false` 时，模糊被限制在原始绘制范围（包括轮廓）内。设为 `true` 时，模糊可超出该范围。两者均不改变形状的位置或尺寸。

下面的比较始终使用相同的填充、轮廓和形状尺寸。上行使用 `grow = false`；下行使用 `grow = true`。

![原始矩形与模糊半径为 5 点和 15 点的比较，分别在关闭和启用 grow 时的效果](shape_blur_comparison.png)

此 Java 示例创建了一个带深蓝轮廓的橙色矩形，先应用 5 点模糊，然后再次调用 [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) 将模糊升级为 15 点。它保存了两种模糊状态，随后调用 [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) 并保存未模糊的形状。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

形状模糊同时影响填充和轮廓。柔化边缘效果仅淡化形状的边缘，而阴影模糊仅柔化阴影本身。图像转换效果作用于图像内容；本示例直接对形状的效果格式应用模糊，而未将形状转换为图像。

## **应用填充叠加**

形状的 [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) 方法返回其基础填充设置。调用 [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) 可添加第二层填充。使用 [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) 获取由 [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) 返回的叠加对象，以设置叠加颜色。其 [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) 方法接受一个 [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) 值，用于控制两种填充的组合方式。

示例保留原始蓝色矩形用于比较。它在副本上应用实心珊瑚色叠加，然后在下一个副本上仅更改混合模式。最后一个副本调用 [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) 移除叠加，以显示基础填充。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中，`Multiply` 会加深蓝色矩形，而 `Screen` 会使其变亮。叠加被移除后，最后的矩形与原始矩形相同。

![PowerPoint 中的四个矩形，左至右分别为：原始蓝色、使用 Multiply 加深、使用 Screen 变亮以及移除叠加后再次呈蓝色](fill_overlay_comparison.png)

## **常见问题**

**我可以对同一个形状应用多个效果吗？**

是的，您可以在同一个形状上组合不同的效果，如阴影、反射和辉光，以创建更具动感的外观。

**我可以对哪些形状应用效果？**

您可以对各种形状应用效果，包括自动形状、图表、表格、图片、SmartArt 对象、OLE 对象等。

**我可以对组合形状应用效果吗？**

是的，您可以对组合形状应用效果。该效果将应用于整个组合。