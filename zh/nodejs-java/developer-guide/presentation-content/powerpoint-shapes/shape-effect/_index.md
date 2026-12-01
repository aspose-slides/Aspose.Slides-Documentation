---
title: 在演示文稿中使用 JavaScript 应用形状效果
linktitle: 形状效果
type: docs
weight: 30
url: /zh/nodejs-java/shape-effect/
keywords:
- 形状效果
- 阴影效果
- 反射效果
- 发光效果
- 柔边效果
- 效果格式
- PowerPoint
- 演示文稿
- Node.js
- JavaScript
- Aspose.Slides
description: "使用 JavaScript 和 Aspose.Slides for Node.js 将您的 PPT 和 PPTX 文件转化为高级形状效果——在几秒钟内创建引人注目、专业的幻灯片。"
---
## **介绍**

虽然 PowerPoint 中的效果可用于突出显示形状，但它们不同于 [填充](/slides/zh/nodejs-java/shape-formatting/#gradient-fill) 或轮廓。使用 PowerPoint 效果，您可以在形状上创建逼真的反射、扩展形状的发光等。

![形状效果](shape-effect.png)

PowerPoint 提供了六种可应用于形状的效果。您可以对一个形状应用一个或多个效果。

某些效果组合比其他组合更好看。为此，PowerPoint 在 **Preset** 下提供了选项。Preset 选项是已知效果良好的两种或多种效果的组合。这样，通过选择预设，您无需花时间测试或组合不同的效果来找到合适的组合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/) 类下提供属性和方法，允许您在 PowerPoint 演示文稿中对形状应用相同的效果。

## **应用阴影效果**

Aspose.Slides for Node.js via Java 支持形状的外部和内部阴影。您可以自定义其颜色、方向、距离和模糊半径，以匹配演示文稿的设计。

### **应用外部阴影**

使用外部阴影使卡片或面板在幻灯片背景上突出。阴影延伸到形状的边缘之外，营造形状在幻灯片上方的提升感。调整其颜色、方向、距离和模糊半径，以匹配模板的光照和样式。

下面的 JavaScript 代码展示了如何将[外部阴影效果](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getOuterShadowEffect) 应用于矩形：

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 169, 169, 169);
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(color);
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![阴影效果](shadow_effect.png)

#### **在形状旋转时控制阴影方向**

默认情况下，外部阴影会随形状旋转。若要使不同旋转角度的形状看起来光源方向相同，请将 [setRotateShadowWithShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setRotateShadowWithShape) 的参数设为 `false`，并使用 [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setDirection) 为它们的阴影设定相同的方向。

示例创建了两个带有灰色阴影、向右偏移 42 磅（0°）的蓝色箭头。随后复制幻灯片并将两个箭头顺时针旋转 90°。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const before = presentation.getSlides().get_Item(0);
    
    const left = before.getShapes().addAutoShape(aspose.slides.ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    left.getFillFormat().getSolidFillColor().setColor(fillColor);
    left.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    left.getEffectFormat().enableOuterShadowEffect();
    const shadow = left.getEffectFormat().getOuterShadowEffect();
    const shadowColor = java.getStaticFieldValue("java.awt.Color", "GRAY");
    shadow.getShadowColor().setColor(shadowColor);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    const right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    const after = presentation.getSlides().addClone(before);
    const arrows = after.getShapes();
    for (let i = 0; i < arrows.size(); i++) {
        arrows.get_Item(i).setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在第二张幻灯片上，左侧箭头的阴影投向下方，而右侧箭头的阴影仍向右投射。两者的配置方向仍保持为 0°。

![PowerPoint 在 90° 旋转前后的渲染。两个阴影最初在右侧。旋转后，左侧箭头的阴影移动到下方，右侧箭头的阴影仍保持在右侧。](arrow-shadow-rotation.png)

### **应用内部阴影**

在复现模板的视觉样式时，可使用内部阴影为卡片或面板营造凹陷效果。外部阴影延伸到形状外部，使其看起来凸起；而内部阴影则在其边缘内部进行遮蔽。

调用 [enableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableInnerShadowEffect)，然后配置由 [getInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getInnerShadowEffect) 返回的阴影。较大的模糊半径值会产生更柔和的边缘。

以下 JavaScript 示例创建了一个浅蓝色卡片，带有深灰色内部阴影，并将其保存为 PPTX 文件。阴影方向为 225 度，距离为 7 磅，模糊半径为 6 磅：

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 173, 216, 230);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    shape.getEffectFormat().enableInnerShadowEffect();
    const shadow = shape.getEffectFormat().getInnerShadowEffect();
    const color = java.newInstanceSync("java.awt.Color", 105, 105, 105);
    shadow.getShadowColor().setColor(color);
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![带内部阴影的浅蓝色矩形](inner_shadow_effect.png)

要移除内部阴影，请在形状的 EffectFormat 上调用 [disableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableInnerShadowEffect)。

### **应用、修改和移除预设阴影**

调用 [enablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enablePresetShadowEffect) 并使用 [setPreset](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadow/#setPreset) 选择一个 [PresetShadowType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadowtype/)。要切换样式，可在同一形状上更改预设。调用 [disablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disablePresetShadowEffect) 可在保留填充和轮廓的情况下移除阴影。

此示例在同一张幻灯片上并排展示了四个阶段。两个阴影均向右下偏移 10 磅。225° 的方向将第一个阴影放置在矩形的左上方，45° 的方向将第二个阴影放置在右下方。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, aspose.slides.SlideSizeScaleType.DoNotScale);
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const shape = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 70, 130, 180);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    const shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(aspose.slides.PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(aspose.slides.PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 原始 | 第一个预设 | 第二个预设 | 移除后 |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **应用反射效果**

在 Aspose.Slides for Node.js via Java 中应用反射效果时，您可以为形状添加镜面反射，并调整距离、透明度和大小等参数。此效果通过为形状赋予更精致、专业的外观来提升演示的美感。使用简单代码即可轻松实现，能够快速在多个元素上统一应用，以保持设计一致性。

下面的 JavaScript 代码展示了如何将[反射效果](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getReflectionEffect) 应用于形状：

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![反射效果](reflection_effect.png)

### **控制反射渐变**

[setStartPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartPosAlpha) 和 [setEndPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndPosAlpha) 指定渐变的**起始**和**结束**位置，使用沿渐变距离的百分比表示。[setStartReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartReflectionOpacity) 和 [setEndReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndReflectionOpacity) 指定反射在这些位置的**不透明度**。例如，当位置为 0% 和 50%，不透明度为 80% 和 0% 时，反射在 0% 位置以 80% 不透明度开始，并在渐变中点完全透明。

[setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setDirection) 设置反射相对于形状的偏移角度。[setFadeDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setFadeDirection) 设置不透明度变化的角度。示例将全部五个反射放置在各自矩形的下方，并保持其比例、距离和模糊相同。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, aspose.slides.SlideSizeScaleType.DoNotScale);
    const slide = presentation.getSlides().get_Item(0);

    // 起始位置 (%), 结束位置 (%), 起始不透明度 (%), 结束不透明度 (%), 淡入角度 (度).
    const settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    for (let i = 0; i < settings.length; i++) {
        const fade = settings[i];
        const x = 16 + 144 * i;

        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        const reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(java.newByte(aspose.slides.RectangleAlignment.Bottom));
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

    presentation.save("reflection_fade.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![一行中五个标记矩形。前四个反射向下渐变，最后一个向右渐变。](reflection_fade.png)

插图从左到右展示了这五种设置。

- **Baseline.** 不透明度从 80% 下降到 0%，贯穿整个反射的高度。
- **Later start.** 上半部分保持 80% 不透明度，渐变在下方一半开始。
- **Earlier end.** 反射在下方一半达到 0% 不透明度，下半部分保持透明。
- **Different opacities.** 渐变覆盖整个高度，起始不透明度为 50%，结束为 25%，因此底部边缘仍可见。
- **Horizontal fade.** 将最右侧的矩形与最左侧的基线进行比较。两个反射均以 90° 向下偏移。将渐变角度从 90° 改为 0° 可使渐变向右。

## **应用发光效果**

在 Aspose.Slides for Node.js via Java 中向形状应用发光效果时，您可以在形状周围添加柔和、发光的光环，并可调节颜色、大小等属性。此效果有助于突出形状，使演示文稿更具吸引力和视觉冲击力。只需少量代码即可轻松实现，提升幻灯片的整体外观。

下面的 JavaScript 代码展示了如何将[发光效果](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getGlowEffect) 应用于形状：

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    const color = java.getStaticFieldValue("java.awt.Color", "MAGENTA");
    shape.getEffectFormat().getGlowEffect().getColor().setColor(color);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![发光效果](glow_effect.png)

## **应用柔边效果**

在 Aspose.Slides for Node.js via Java 中应用柔边效果时，您可以在形状的边缘创建平滑、模糊的过渡。此效果可增添更细腻、精致的外观，适用于需要柔和外观的设计。您可以轻松调整半径等参数，以在演示文稿的不同形状上实现所需效果。

下面的 JavaScript 代码展示了如何将[柔边效果](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getSoftEdgeEffect) 应用于形状：

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![柔边效果](soft_edges_effect.png)

## **应用模糊效果**

使用形状模糊可软化形状的填充和轮廓，同时保持形状可编辑。对形状的 EffectFormat 调用 [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect)。半径以磅为单位（1/72 英寸）：使用非负值，值越大模糊效果越强。半径为零时外观保持不变。

[getGrow](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blur/#getGrow) 设置控制效果的可见范围。设置为 `false` 时，模糊被限制在原始绘制范围内，包括轮廓；设置为 `true` 时，模糊可超出该范围。这两种设置都不会改变形状的位置或尺寸。

下面的对比在整个示例中使用相同的填充、轮廓和形状尺寸。顶部行使用 `grow = false`；底部行使用 `grow = true`。

![原始矩形与模糊半径为 5 和 15 磅的对比，分别在禁用和启用 grow 时的效果](shape_blur_comparison.png)

以下 JavaScript 示例创建一个橙色矩形，带深蓝色轮廓，先应用 5 磅模糊，然后再次调用 [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) 将其更新为 15 磅模糊。它保存了两个模糊状态，然后调用 [disableBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableBlurEffect) 并保存无模糊的形状。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const fillColor = java.newInstanceSync("java.awt.Color", 255, 165, 0);
    shape.getFillFormat().getSolidFillColor().setColor(fillColor);
    shape.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const lineColor = java.newInstanceSync("java.awt.Color", 0, 0, 139);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(lineColor);
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", aspose.slides.SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

形状模糊同时作用于填充和轮廓。柔边效果仅淡化形状的边缘，而阴影模糊只软化阴影。图像变换效果作用于图像内容；本示例直接在形状的 EffectFormat 上应用模糊，而不将形状转换为图像。

## **应用填充叠加**

形状的 [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getFillFormat) 方法返回其基础填充设置。调用 [enableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableFillOverlayEffect) 可添加第二层填充。使用 [getFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getFillOverlayEffect) 返回的叠加对象上的 [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#getFillFormat) 设置叠加颜色。其 [setBlend](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#setBlend) 方法接受一个 [FillBlendMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillblendmode/) 值，用于控制两层填充的混合方式。

示例保留原始蓝色矩形用于对比。它在复制品上应用纯珊瑚色叠加，然后在下一个复制品上仅更改混合模式。最后一个复制品上调用 [disableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableFillOverlayEffect) 移除叠加，以显示基础填充。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const original = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const baseColor = java.newInstanceSync("java.awt.Color", 80, 140, 200);
    original.getFillFormat().getSolidFillColor().setColor(baseColor);
    original.getLineFormat().getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));

    const multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    const overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    const overlayColor = java.newInstanceSync("java.awt.Color", 200, 100, 80);
    overlay.getFillFormat().getSolidFillColor().setColor(overlayColor);
    overlay.setBlend(aspose.slides.FillBlendMode.Multiply);

    const screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(aspose.slides.FillBlendMode.Screen);

    const removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

在 PowerPoint 中，`Multiply` 会使蓝色矩形变暗，而 `Screen` 会使其变亮。叠加移除后，最后的矩形与原始矩形相同。

![PowerPoint 中的四个矩形，从左到右依次为：原始蓝色、使用 Multiply 加深、使用 Screen 加亮、移除叠加后重新变为蓝色](fill_overlay_comparison.png)

## **常见问题**

**我可以对同一形状应用多个效果吗？**

是的，您可以在单个形状上组合不同的效果，如阴影、反射和发光，以产生更具动感的外观。

**我可以对哪些形状应用效果？**

您可以对多种形状应用效果，包括自动形状、图表、表格、图片、SmartArt 对象、OLE 对象等。

**我可以对组合形状应用效果吗？**

是的，您可以对组合形状应用效果。该效果将作用于整个组合。