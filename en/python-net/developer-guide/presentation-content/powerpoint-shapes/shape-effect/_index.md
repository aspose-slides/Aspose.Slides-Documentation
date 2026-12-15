---
title: Apply Shape Effects in Presentations with Python
linktitle: Shape Effect
type: docs
weight: 30
url: /python-net/shape-effect
keywords:
- shape effect
- shadow effect
- reflection effect
- glow effect
- soft edges effect
- effect format
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Transform your PPT, PPTX and ODP files with advanced shape effects using Aspose.Slides for Python—create striking, professional slides in seconds."
---

## **Introduction**

While effects in PowerPoint can be used to make a shape stand out, they differ from [gradient fills](/slides/python-net/shape-gradient-fills/#gradient-fill) and [outlines](/slides/python-net/format-shape-outlines/). Using PowerPoint effects, you can create convincing reflections on a shape, spread a shape's glow, etc.

![Shape effect](shape-effect.png)

PowerPoint provides six effects that can be applied to shapes. You can apply one or more effects to a shape.

Some combinations of effects look better than others. For this reason, PowerPoint has options under **Preset**. The Preset options are essentially a known good-looking combination of two or more effects. This way, by selecting a preset, you won't have to waste time testing or combining different effects to find a nice combination.

Aspose.Slides provides properties and methods under the [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) class that allow you to apply the same effects to shapes in PowerPoint presentations.

## **Apply a Shadow Effect**

Aspose.Slides for Python via .NET supports outer and inner shadows for shapes. You can customize their color, direction, distance, and blur radius to match your presentation's design.

### **Apply an Outer Shadow**

Use an outer shadow to make a card or panel stand out against the slide background. The shadow extends beyond the shape's edges, creating the impression that the shape is raised above the slide. Adjust its color, direction, distance, and blur radius to match the lighting and styling of your template.

This Python code shows how to apply the [outer shadow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) to a rectangle:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Shadow effect](shadow_effect.png)

#### **Control the Shadow Direction When a Shape Rotates**

By default, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) is `True`, so the shadow turns with the shape. To make shapes with different rotations appear lit from the same direction, set this property to `False` and give their shadows the same [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

The example creates two arrows with gray shadows offset 42 points to the right (`direction = 0`). It then duplicates the slide and rotates both arrows 90° clockwise.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

On the second slide, the left arrow casts its shadow downward, while the right arrow still casts its shadow to the right. The configured direction remains 0° for both shadows.

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **Apply an Inner Shadow**

When reproducing a template's visual styling, use an inner shadow to give a card or panel a recessed appearance. An outer shadow extends outside the shape and makes it appear raised, while an inner shadow shades the inside of its edges.

Call [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/), then configure [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). Larger blur-radius values produce softer edges.

This Python example creates a light blue card with a dark gray inner shadow and saves it as a PPTX file:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

To remove the inner shadow, call [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) on the shape's effect format.

### **Apply, Change, and Remove a Preset Shadow**

Call [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) and set the shadow’s [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) property to a [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) value. To switch styles, change the preset on the same shape. Call [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) to remove the shadow while preserving the fill and outline.

This example shows four stages side by side on one slide. It clones the rectangle before each change so you can compare the results. Both shadows are offset by 10 points. A direction of 225° places the first shadow above and to the left of the rectangle, and 45° places the second below and to the right.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| Original | First preset | Second preset | After removal |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![Top-left drop shadow](preset_shadow_top_left.png) | ![Bottom-right drop shadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Apply a Reflection Effect**

To apply a reflection effect in Aspose.Slides for Python via .NET, you can add a mirror-like reflection to shapes, adjusting parameters such as distance, transparency, and size. This effect enhances the aesthetic of your presentations by giving shapes a more polished and sophisticated look. It’s easy to implement with simple code, enabling quick application across multiple elements for a consistent design.

This Python code shows how to apply the [reflection effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) to a shape:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Reflection effect](reflection_effect.png)

### **Control the Reflection Fade**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) and [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) specify **where** the fade starts and ends, as percentages of the distance along the gradient. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) and [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) specify **how opaque** the reflection is at those positions. For example, with positions of 0% and 50% and opacities of 80% and 0%, the reflection starts at 80% opacity and becomes fully transparent halfway along the gradient.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) sets the angle at which the reflection is offset from the shape. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) sets the angle along which the opacity changes. The example places all five reflections below their rectangles and keeps their scale, distance, and blur identical.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![Five labeled rectangles in one row. The first four reflections fade downward and the last fades to the right.](reflection_fade.png)

The illustration shows the five settings from left to right.

- **Baseline.** Opacity decreases from 80% to 0% over the full height of the reflection.
- **Later start.** The upper half stays at 80% opacity. The fade begins halfway down.
- **Earlier end.** The reflection reaches 0% opacity halfway down, leaving the lower half transparent.
- **Different opacities.** The fade spans the full height, starting at 50% opacity and ending at 25%, so the bottom edge remains visible.
- **Horizontal fade.** Compare the last rectangle with the baseline at the far left. Both reflections are offset downward at 90°. Changing the fade angle from 90° to 0° turns the gradient to the right.

## **Apply a Glow Effect**

To apply a glow effect to a shape in Aspose.Slides for Python via .NET, you can add a soft, luminous aura around shapes, adjusting properties like color and size. This effect helps make shapes stand out and adds an attractive, eye-catching visual element to your presentation. It's easy to implement with minimal code, enhancing the overall look of your slides.

This Python code shows how to apply the [glow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) to a shape:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Glow effect](glow_effect.png)

## **Apply a Soft Edges Effect**

To apply a soft edges effect in Aspose.Slides for Python via .NET, you can create a smooth, blurred transition around the edges of a shape. This effect adds a more subtle and refined look, perfect for designs that need a gentle, softer appearance. You can easily adjust parameters like radius to achieve the desired effect across various shapes in your presentation.

This Python code shows how to apply the [soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) to a shape:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Soft edges effect](soft_edges_effect.png)

## **Apply a Blur Effect**

Use shape blur to soften a shape's fill and outline while keeping the shape editable. Call [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) on the shape's effect format. The radius is measured in points (1/72 inch): use a nonnegative value, with larger values producing stronger blur. A radius of zero leaves the appearance unchanged.

The [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) setting controls the visible bounds of the effect. With `False`, the blur is clipped to the original painted bounds, including the outline. With `True`, the blur can extend beyond those bounds. Neither setting changes the shape's position or dimensions.

The comparison below uses the same fill, outline, and shape dimensions throughout. The top row uses `grow = False`; the bottom row uses `grow = True`.

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

This Python example creates an orange rectangle with a dark blue outline, applies a 5-point blur, and then updates it to a 15-point blur by calling [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) again. It saves both blurred states, then calls [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) and saves the shape without blur.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

Shape blur affects the fill and outline together. A soft edges effect fades the shape's edges, while shadow blur softens only the shadow. Image transformation effects operate on image content; this example applies blur directly to the shape's effect format without converting the shape to an image.

## **Apply a Fill Overlay**

A shape's [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) defines its base fill. Call [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) to add a second fill. Use the [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) of the [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) to set the overlay color. Its [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) property takes a [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) value that controls how the two fills combine.

The example keeps the original blue rectangle for comparison. It applies a solid coral overlay to a copy, then changes only the blend mode on the next copy. On the last copy, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) removes the overlay to reveal the base fill.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

In PowerPoint, `MULTIPLY` darkens the blue rectangle and `SCREEN` lightens it. After the overlay is removed, the last rectangle matches the original.

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **Check Effective Shape Effects**

A shape can inherit effects from its theme even when it has no local effects. To check for effects assigned directly to a shape, read [is_no_effects](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/is_no_effects/) on the shape's [effect_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/effect_format/). To include inherited effects, call [get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/get_effective/) and read [is_no_effects](https://reference.aspose.com/slides/python-net/aspose.slides/ieffectformateffectivedata/is_no_effects/) on the returned [IEffectFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ieffectformateffectivedata/) object.

The following example applies a glow directly to the first rectangle. The second rectangle inherits an outer shadow because its [effect_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/effect_style_index/) selects the third effect style in the default presentation theme. An index of 0 keeps the first and third rectangles from inheriting theme effects.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    direct = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 50, 150, 100)
    direct.name = "Direct effects"
    direct.shape_style.effect_style_index = 0
    direct.effect_format.enable_glow_effect()
    direct.effect_format.glow_effect.radius = 7
    direct.effect_format.glow_effect.color.color = slides.Color.red

    inherited = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 200, 50, 150, 100)
    inherited.name = "Inherited effects"
    inherited.shape_style.effect_style_index = 3

    plain = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 380, 50, 150, 100)
    plain.name = "No effects"
    plain.shape_style.effect_style_index = 0

    for shape in shapes:
        local = shape.effect_format
        effective = local.get_effective()

        print(shape.name)
        print(f"  Local is_no_effects: {local.is_no_effects}")
        print(f"  Effective is_no_effects: {effective.is_no_effects}")

        if effective.is_no_effects:
            continue

        glow = effective.glow_effect
        if glow is not None:
            print(f"  Glow: radius = {glow.radius:.2f} pt")

        shadow = effective.outer_shadow_effect
        if shadow is not None:
            print(f"  Outer shadow: distance = {shadow.distance:.2f} pt")
```

The second rectangle is the only one whose local and effective values differ. The example checks each effect for a value other than `None` before reading its parameters.

```text
Direct effects
  Local is_no_effects: False
  Effective is_no_effects: False
  Glow: radius = 7.00 pt
Inherited effects
  Local is_no_effects: True
  Effective is_no_effects: False
  Outer shadow: distance = 1.81 pt
No effects
  Local is_no_effects: True
  Effective is_no_effects: True
```

[is_no_effects](https://reference.aspose.com/slides/python-net/aspose.slides/ieffectformateffectivedata/is_no_effects/) covers only effects represented by the effect format. A shape can still have animations, fills, outlines, and other visual features when this property is `True`.

Effective data is a snapshot. After changing the presentation's formatting, call [get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/get_effective/) again to obtain a new snapshot. For more on how inherited formatting is resolved, see [Shape Effective Properties](/slides/python-net/shape-effective-properties/).

## **FAQ**

**Can I apply multiple effects to the same shape?**

Yes, you can combine different effects, such as shadow, reflection, and glow, on a single shape to create a more dynamic appearance.

**What shapes can I apply effects to?**

You can apply effects to various shapes, including autoshapes, charts, tables, pictures, SmartArt objects, OLE objects, and more.

**Can I apply effects to grouped shapes?**

Yes, you can apply effects to grouped shapes. The effect will apply to the entire group.
