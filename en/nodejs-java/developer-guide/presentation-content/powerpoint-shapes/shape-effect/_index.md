---
title: Apply Shape Effects in Presentations Using JavaScript
linktitle: Shape Effect
type: docs
weight: 30
url: /nodejs-java/shape-effect/
keywords:
- shape effect
- shadow effect
- reflection effect
- glow effect
- soft edges effect
- effect format
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Transform your PPT and PPTX files with advanced shape effects using JavaScript and Aspose.Slides for Node.js—create striking, professional slides in seconds."
---

## **Introduction**

While effects in PowerPoint can be used to make a shape stand out, they differ from [gradient fills](/slides/nodejs-java/shape-gradient-fills/#gradient-fill) and [outlines](/slides/nodejs-java/format-shape-outlines/). Using PowerPoint effects, you can create convincing reflections on a shape, spread a shape's glow, etc.

![Shape effect](shape-effect.png)

PowerPoint provides six effects that can be applied to shapes. You can apply one or more effects to a shape.

Some combinations of effects look better than others. For this reason, PowerPoint provides options under **Preset**. The Preset options are combinations of two or more effects that are known to look good. This way, by selecting a preset, you won't have to waste time testing or combining different effects to find a nice combination.

Aspose.Slides provides properties and methods under the [EffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/) class that allow you to apply the same effects to shapes in PowerPoint presentations.

## **Apply a Shadow Effect**

Aspose.Slides for Node.js via Java supports outer and inner shadows for shapes. You can customize their color, direction, distance, and blur radius to match your presentation's design.

### **Apply an Outer Shadow**

Use an outer shadow to make a card or panel stand out against the slide background. The shadow extends beyond the shape's edges, creating the impression that the shape is raised above the slide. Adjust its color, direction, distance, and blur radius to match the lighting and styling of your template.

This JavaScript code shows how to apply the [outer shadow effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getOuterShadowEffect) to a rectangle:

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

![Shadow effect](shadow_effect.png)

#### **Control the Shadow Direction When a Shape Rotates**

By default, the outer shadow rotates with the shape. To make shapes with different rotations appear lit from the same direction, call [setRotateShadowWithShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setRotateShadowWithShape) with `false` and use [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/outershadow/#setDirection) to give their shadows the same direction.

The example creates two blue arrows with gray shadows offset 42 points to the right (0°). It then duplicates the slide and rotates both arrows 90° clockwise.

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

On the second slide, the left arrow casts its shadow downward, while the right arrow still casts its shadow to the right. The configured direction remains 0° for both shadows.

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **Apply an Inner Shadow**

When reproducing a template's visual styling, use an inner shadow to give a card or panel a recessed appearance. An outer shadow extends outside the shape and makes it appear raised, while an inner shadow shades the inside of its edges.

Call [enableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableInnerShadowEffect), then configure the shadow returned by [getInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getInnerShadowEffect). Larger blur radius values produce softer edges.

This JavaScript example creates a light blue card with a dark gray inner shadow and saves it as a PPTX file. The shadow direction is 225 degrees, its distance is 7 points, and its blur radius is 6 points:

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

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

To remove the inner shadow, call [disableInnerShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableInnerShadowEffect) on the shape's effect format.

### **Apply, Change, and Remove a Preset Shadow**

Call [enablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enablePresetShadowEffect) and use [setPreset](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadow/#setPreset) to select a [PresetShadowType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presetshadowtype/). To switch styles, change the preset on the same shape. Call [disablePresetShadowEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disablePresetShadowEffect) to remove the shadow while preserving the fill and outline.

This example shows four stages side by side on one slide. Both shadows are offset by 10 points. A direction of 225° places the first shadow above and to the left of the rectangle, and 45° places the second below and to the right.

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

| Original | First preset | Second preset | After removal |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Apply a Reflection Effect**

To apply a reflection effect in Aspose.Slides for Node.js via Java, you can add a mirror-like reflection to shapes, adjusting parameters such as distance, transparency, and size. This effect enhances the aesthetic of your presentations by giving shapes a more polished and sophisticated look. It’s easy to implement with simple code, enabling quick application across multiple elements for a consistent design.

This JavaScript code shows how to apply the [reflection effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getReflectionEffect) to a shape:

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

![Reflection effect](reflection_effect.png)

### **Control the Reflection Fade**

[setStartPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartPosAlpha) and [setEndPosAlpha](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndPosAlpha) specify **where** the fade starts and ends, as percentages of the distance along the gradient. [setStartReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setStartReflectionOpacity) and [setEndReflectionOpacity](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setEndReflectionOpacity) specify **how opaque** the reflection is at those positions. For example, with positions of 0% and 50% and opacities of 80% and 0%, the reflection starts at 80% opacity and becomes fully transparent halfway along the gradient.

[setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setDirection) sets the angle at which the reflection is offset from the shape. [setFadeDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/reflection/#setFadeDirection) sets the angle along which the opacity changes. The example places all five reflections below their rectangles and keeps their scale, distance, and blur identical.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, aspose.slides.SlideSizeScaleType.DoNotScale);
    const slide = presentation.getSlides().get_Item(0);

    // Start position (%), end position (%), start opacity (%), end opacity (%), fade angle (degrees).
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

![Five labeled rectangles in one row. The first four reflections fade downward and the last fades to the right.](reflection_fade.png)

The illustration shows the five settings from left to right.

- **Baseline.** Opacity decreases from 80% to 0% over the full height of the reflection.
- **Later start.** The upper half stays at 80% opacity. The fade begins halfway down.
- **Earlier end.** The reflection reaches 0% opacity halfway down, leaving the lower half transparent.
- **Different opacities.** The fade spans the full height, starting at 50% opacity and ending at 25%, so the bottom edge remains visible.
- **Horizontal fade.** Compare the last rectangle with the baseline at the far left. Both reflections are offset downward at 90°. Changing the fade angle from 90° to 0° turns the gradient to the right.

## **Apply a Glow Effect**

To apply a glow effect to a shape in Aspose.Slides for Node.js via Java, you can add a soft, luminous aura around shapes, adjusting properties like color and size. This effect helps make shapes stand out and adds an attractive, eye-catching visual element to your presentation. It's easy to implement with minimal code, enhancing the overall look of your slides.

This JavaScript code shows how to apply the [glow effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getGlowEffect) to a shape:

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

![Glow effect](glow_effect.png)

## **Apply a Soft Edges Effect**

To apply a soft edges effect in Aspose.Slides for Node.js via Java, you can create a smooth, blurred transition around the edges of a shape. This effect adds a more subtle and refined look, perfect for designs that need a gentle, softer appearance. You can easily adjust parameters like radius to achieve the desired effect across various shapes in your presentation.

This JavaScript code shows how to apply the [soft edges effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getSoftEdgeEffect) to a shape:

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

![Soft edges effect](soft_edges_effect.png)

## **Apply a Blur Effect**

Use shape blur to soften a shape's fill and outline while keeping the shape editable. Call [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) on the shape's effect format. The radius is measured in points (1/72 inch): use a nonnegative value, with larger values producing stronger blur. A radius of zero leaves the appearance unchanged.

The [getGrow](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blur/#getGrow) setting controls the visible bounds of the effect. With `false`, the blur is clipped to the original painted bounds, including the outline. With `true`, the blur can extend beyond those bounds. Neither setting changes the shape's position or dimensions.

The comparison below uses the same fill, outline, and shape dimensions throughout. The top row uses `grow = false`; the bottom row uses `grow = true`.

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

This JavaScript example creates an orange rectangle with a dark blue outline, applies a 5-point blur, and then updates it to a 15-point blur by calling [setBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#setBlurEffect) again. It saves both blurred states, then calls [disableBlurEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableBlurEffect) and saves the shape without blur.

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

Shape blur affects the fill and outline together. A soft edges effect fades the shape's edges, while shadow blur softens only the shadow. Image transformation effects operate on image content; this example applies blur directly to the shape's effect format without converting the shape to an image.

## **Apply a Fill Overlay**

A shape's [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getFillFormat) method returns its base fill settings. Call [enableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#enableFillOverlayEffect) to add a second fill. Use [getFillFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#getFillFormat) on the overlay returned by [getFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getFillOverlayEffect) to set the overlay color. Its [setBlend](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filloverlay/#setBlend) method takes a [FillBlendMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillblendmode/) value that controls how the two fills combine.

The example keeps the original blue rectangle for comparison. It applies a solid coral overlay to a copy, then changes only the blend mode on the next copy. On the last copy, [disableFillOverlayEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#disableFillOverlayEffect) removes the overlay to reveal the base fill.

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

In PowerPoint, `Multiply` darkens the blue rectangle and `Screen` lightens it. After the overlay is removed, the last rectangle matches the original.

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **Check Effective Shape Effects**

A shape can inherit effects from its theme even when it has no local effects. To check for effects assigned directly to a shape, call [isNoEffects](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#isNoEffects) on the object returned by the shape's [getEffectFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getEffectFormat). To include inherited effects, call [getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getEffective) and call [isNoEffects](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#isNoEffects) on the returned [EffectFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getEffective) object.

The following example applies a glow directly to the first rectangle. The second rectangle inherits an outer shadow because the call to [setEffectStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setEffectStyleIndex) selects the third effect style in the default presentation theme. An index of 0 keeps the first and third rectangles from inheriting theme effects.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const direct = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 50, 150, 100);
    direct.setName("Direct effects");
    direct.getShapeStyle().setEffectStyleIndex(java.newLong(0));
    direct.getEffectFormat().enableGlowEffect();
    direct.getEffectFormat().getGlowEffect().setRadius(7);
    direct.getEffectFormat().getGlowEffect().getColor().setColor(java.newInstanceSync("java.awt.Color", 255, 0, 0));

    const inherited = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 200, 50, 150, 100);
    inherited.setName("Inherited effects");
    inherited.getShapeStyle().setEffectStyleIndex(java.newLong(3));

    const plain = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 380, 50, 150, 100);
    plain.setName("No effects");
    plain.getShapeStyle().setEffectStyleIndex(java.newLong(0));

    for (let i = 0; i < shapes.size(); i++) {
        const shape = shapes.get_Item(i);
        const local = shape.getEffectFormat();
        const effective = local.getEffective();

        console.log(shape.getName());
        console.log("  Local isNoEffects: " + local.isNoEffects());
        console.log("  Effective isNoEffects: " + effective.isNoEffects());

        if (effective.isNoEffects()) {
            continue;
        }

        const glow = effective.getGlowEffect();
        if (glow != null) {
            console.log("  Glow: radius = " + glow.getRadius().toFixed(2) + " pt");
        }

        const shadow = effective.getOuterShadowEffect();
        if (shadow != null) {
            console.log("  Outer shadow: distance = " + shadow.getDistance().toFixed(2) + " pt");
        }
    }
} finally {
    presentation.dispose();
}
```

The second rectangle is the only one whose local and effective values differ. The example checks each effect for a non-null value before reading its parameters.

```text
Direct effects
  Local isNoEffects: false
  Effective isNoEffects: false
  Glow: radius = 7.00 pt
Inherited effects
  Local isNoEffects: true
  Effective isNoEffects: false
  Outer shadow: distance = 1.81 pt
No effects
  Local isNoEffects: true
  Effective isNoEffects: true
```

[isNoEffects](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#isNoEffects) covers only effects represented by the effect format. A shape can still have animations, fills, outlines, and other visual features when this method returns `true`.

Effective data is a snapshot. After changing the presentation's formatting, call [getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effectformat/#getEffective) again to obtain a new snapshot. For more on how inherited formatting is resolved, see [Shape Effective Properties](/slides/nodejs-java/shape-effective-properties/).

## **FAQ**

**Can I apply multiple effects to the same shape?**

Yes, you can combine different effects, such as shadow, reflection, and glow, on a single shape to create a more dynamic appearance.

**What shapes can I apply effects to?**

You can apply effects to various shapes, including autoshapes, charts, tables, pictures, SmartArt objects, OLE objects, and more.

**Can I apply effects to grouped shapes?**

Yes, you can apply effects to grouped shapes. The effect will apply to the entire group.
