---
title: Apply Shape Effects in Presentations in .NET
linktitle: Shape Effect
type: docs
weight: 30
url: /net/shape-effect/
keywords:
- shape effect
- shadow effect
- reflection effect
- glow effect
- soft edges effect
- effect format
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Transform your PPT and PPTX files with advanced shape effects using Aspose.Slides for .NET—create striking, professional slides in seconds."
---

## **Introduction**

While effects in PowerPoint can be used to make a shape stand out, they differ from [gradient fills](/slides/net/shape-gradient-fills/#gradient-fill) and [outlines](/slides/net/format-shape-outlines/). Using PowerPoint effects, you can create convincing reflections on a shape, spread a shape's glow, etc.

![Shape effect](shape-effect.png)

PowerPoint provides six effects that can be applied to shapes. You can apply one or more effects to a shape.

Some combinations of effects look better than others. For this reason, PowerPoint has options under **Preset**. The Preset options are essentially a known good-looking combination of two or more effects. This way, by selecting a preset, you won't have to waste time testing or combining different effects to find a nice combination.

Aspose.Slides provides properties and methods under the [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) class that allow you to apply the same effects to shapes in PowerPoint presentations.

## **Apply a Shadow Effect**

Aspose.Slides for .NET supports outer and inner shadows for shapes. You can customize their color, direction, distance, and blur radius to match your presentation's design.

### **Apply an Outer Shadow**

Use an outer shadow to make a card or panel stand out against the slide background. The shadow extends beyond the shape's edges, creating the impression that the shape is raised above the slide. Adjust its color, direction, distance, and blur radius to match the lighting and styling of your template.

This C# code shows how to apply the [outer shadow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) to a rectangle:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![Shadow effect](shadow_effect.png)

#### **Control the Shadow Direction When a Shape Rotates**

By default, [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) is `true`, so the shadow turns with the shape. To make shapes with different rotations appear lit from the same direction, set this property to `false` and give their shadows the same [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/).

The example creates two arrows with gray shadows offset to the right (`Direction = 0`). It then duplicates the slide and rotates both arrows 90° clockwise.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

On the second slide, the left arrow casts its shadow downward, while the right arrow still casts its shadow to the right. The configured direction remains 0° for both shadows.

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **Apply an Inner Shadow**

When reproducing a template's visual styling, use an inner shadow to give a card or panel a recessed appearance. An outer shadow extends outside the shape and makes it appear raised, while an inner shadow shades the inside of its edges.

Call [EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/), then configure [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/). Larger values produce softer edges.

This C# example creates a light blue card with a dark gray inner shadow and saves it as a PPTX file:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

To remove the inner shadow, call [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) on the shape's effect format.

### **Apply, Change, and Remove a Preset Shadow**

Call [EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) and set [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) to a named [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/). To switch styles, change the preset on the same shape. Call [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) to remove the shadow while preserving the fill and outline.

This example keeps a copy of the rectangle at each stage. Both shadows are offset by 10 points. A direction of 225° places the first shadow above and to the left of the rectangle, and 45° places the second below and to the right.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| Original | First preset | Second preset | After removal |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **Apply a Reflection Effect**

To apply a reflection effect in Aspose.Slides for .NET, you can add a mirror-like reflection to shapes, adjusting parameters such as distance, transparency, and size. This effect enhances the aesthetic of your presentations by giving shapes a more polished and sophisticated look. It’s easy to implement with simple code, enabling quick application across multiple elements for a consistent design.

This C# code shows how to apply the [reflection effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) to a shape:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![Reflection effect](reflection_effect.png)

### **Control the Reflection Fade**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) and [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) specify **where** the fade starts and ends, as percentages of the distance along the gradient. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) and [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) specify **how opaque** the reflection is at those positions. For example, with positions of 0% and 50% and opacities of 80% and 0%, the reflection starts at 80% opacity and becomes fully transparent halfway along the gradient.

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) sets the angle at which the reflection is offset from the shape. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) sets the angle along which the opacity changes. The example places all five reflections below their rectangles and keeps their scale, distance, and blur identical.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var settings = new (int StartPos, int EndPos, int StartOpacity, int EndOpacity, int FadeAngle)[]
{
    (0, 100, 80, 0, 90),
    (50, 100, 80, 0, 90),
    (0, 50, 80, 0, 90),
    (0, 100, 50, 25, 90),
    (0, 100, 80, 0, 0)
};

for (int i = 0; i < settings.Length; i++)
{
    var fade = settings[i];
    var x = 16 + 144 * i;
    
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
    shape.EffectFormat.EnableReflectionEffect();
    var reflection = shape.EffectFormat.ReflectionEffect;
    reflection.RectangleAlign = RectangleAlignment.Bottom;
    reflection.Direction = 90;
    reflection.Distance = 6;
    reflection.ScaleHorizontal = 100;
    reflection.ScaleVertical = -100;
    reflection.BlurRadius = 0;
    reflection.StartPosAlpha = fade.StartPos;
    reflection.EndPosAlpha = fade.EndPos;
    reflection.StartReflectionOpacity = fade.StartOpacity;
    reflection.EndReflectionOpacity = fade.EndOpacity;
    reflection.FadeDirection = fade.FadeAngle;
}

presentation.Save("reflection_fade.pptx", SaveFormat.Pptx);
```

![Five labeled rectangles in one row. The first four reflections fade downward and the last fades to the right.](reflection_fade.png)

The illustration shows the five settings from left to right.

- **Baseline.** Opacity decreases from 80% to 0% over the full height of the reflection.
- **Later start.** The upper half stays at 80% opacity. The fade begins halfway down.
- **Earlier end.** The reflection reaches 0% opacity halfway down, leaving the lower half transparent.
- **Different opacities.** The fade spans the full height, starting at 50% opacity and ending at 25%, so the bottom edge remains visible.
- **Horizontal fade.** Compare the last rectangle with the baseline at the far left. Both reflections are offset downward at 90°. Changing the fade angle from 90° to 0° turns the gradient to the right.

## **Apply a Glow Effect**

To apply a glow effect to a shape in Aspose.Slides for .NET, you can add a soft, luminous aura around shapes, adjusting properties like color and size. This effect helps make shapes stand out and adds an attractive, eye-catching visual element to your presentation. It's easy to implement with minimal code, enhancing the overall look of your slides.

This C# code shows how to apply the [glow effect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) to a shape:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![Glow effect](glow_effect.png)

## **Apply a Soft Edges Effect**

To apply a soft edges effect in Aspose.Slides for .NET, you can create a smooth, blurred transition around the edges of a shape. This effect adds a more subtle and refined look, perfect for designs that need a gentle, softer appearance. You can easily adjust parameters like radius to achieve the desired effect across various shapes in your presentation.

This C# code shows how to apply the [soft edges](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) to a shape:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![Soft edges effect](soft_edges_effect.png)

## **Apply a Blur Effect**

Use shape blur to soften a shape's fill and outline while keeping the shape editable. Call [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) on the shape's effect format. The radius is measured in points (1/72 inch): use a nonnegative value, with larger values producing stronger blur. A radius of zero leaves the appearance unchanged.

The [Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) setting controls the visible bounds of the effect. With `false`, the blur is clipped to the original painted bounds, including the outline. With `true`, the blur can extend beyond those bounds. Neither setting changes the shape's position or dimensions.

The comparison below uses the same fill, outline, and shape dimensions throughout. The top row uses `grow = false`; the bottom row uses `grow = true`.

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

This C# example creates an orange rectangle with a dark blue outline, applies a 5-point blur, and then updates it to a 15-point blur by calling [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) again. It saves both blurred states, then calls [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) and saves the shape without blur.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

Shape blur affects the fill and outline together. A soft edges effect fades the shape's edges, while shadow blur softens only the shadow. Image transformation effects operate on image content; this example applies blur directly to the shape's effect format without converting the shape to an image.

## **Apply a Fill Overlay**

A shape's [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) defines its base fill. Call [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) to add a second fill. Use the [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) of the [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) to set the overlay color. Its [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) property takes a [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) value that controls how the two fills combine.

The example keeps the original blue rectangle for comparison. It applies a solid coral overlay to a copy, then changes only the blend mode on the next copy. On the last copy, [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) removes the overlay to reveal the base fill.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

In PowerPoint, `Multiply` darkens the blue rectangle and `Screen` lightens it. After the overlay is removed, the last rectangle matches the original.

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **Check Effective Shape Effects**

A shape can inherit effects from its theme even when it has no local effects. To check for effects assigned directly to a shape, read [IsNoEffects](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/isnoeffects/) on the shape's [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/effectformat/). To include inherited effects, call [GetEffective](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/geteffective/) and read [IsNoEffects](https://reference.aspose.com/slides/net/aspose.slides/ieffectformateffectivedata/isnoeffects/) on the returned [IEffectFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ieffectformateffectivedata/) object.

The following example applies a glow directly to the first rectangle. The second rectangle inherits an outer shadow because its [EffectStyleIndex](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/effectstyleindex/) selects the third effect style in the default presentation theme. An index of 0 keeps the first and third rectangles from inheriting theme effects.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var direct = shapes.AddAutoShape(ShapeType.Rectangle, 20, 50, 150, 100);
direct.Name = "Direct effects";
direct.ShapeStyle.EffectStyleIndex = 0;
direct.EffectFormat.EnableGlowEffect();
direct.EffectFormat.GlowEffect.Radius = 7;
direct.EffectFormat.GlowEffect.Color.Color = System.Drawing.Color.Red;

var inherited = shapes.AddAutoShape(ShapeType.Rectangle, 200, 50, 150, 100);
inherited.Name = "Inherited effects";
inherited.ShapeStyle.EffectStyleIndex = 3;

var plain = shapes.AddAutoShape(ShapeType.Rectangle, 380, 50, 150, 100);
plain.Name = "No effects";
plain.ShapeStyle.EffectStyleIndex = 0;

foreach (IShape shape in shapes)
{
    var local = shape.EffectFormat;
    var effective = local.GetEffective();

    Console.WriteLine(shape.Name);
    Console.WriteLine($"  Local IsNoEffects: {local.IsNoEffects}");
    Console.WriteLine($"  Effective IsNoEffects: {effective.IsNoEffects}");

    if (effective.IsNoEffects)
        continue;

    if (effective.GlowEffect is { } glow)
        Console.WriteLine($"  Glow: radius = {glow.Radius:F2} pt");

    if (effective.OuterShadowEffect is { } shadow)
        Console.WriteLine($"  Outer shadow: distance = {shadow.Distance:F2} pt");
}
```

The second rectangle is the only one whose local and effective values differ. The example checks each effect for a non-null value before reading its parameters.

```text
Direct effects
  Local IsNoEffects: False
  Effective IsNoEffects: False
  Glow: radius = 7.00 pt
Inherited effects
  Local IsNoEffects: True
  Effective IsNoEffects: False
  Outer shadow: distance = 1.81 pt
No effects
  Local IsNoEffects: True
  Effective IsNoEffects: True
```

[IsNoEffects](https://reference.aspose.com/slides/net/aspose.slides/ieffectformateffectivedata/isnoeffects/) covers only effects represented by the effect format. A shape can still have animations, fills, outlines, and other visual features when this property is `true`.

Effective data is a snapshot. After changing the presentation's formatting, call [GetEffective](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/geteffective/) again to obtain a new snapshot. For more on how inherited formatting is resolved, see [Shape Effective Properties](/slides/net/shape-effective-properties/).

## **FAQ**

**Can I apply multiple effects to the same shape?**

Yes, you can combine different effects, such as shadow, reflection, and glow, on a single shape to create a more dynamic appearance.

**What shapes can I apply effects to?**

You can apply effects to various shapes, including autoshapes, charts, tables, pictures, SmartArt objects, OLE objects, and more.

**Can I apply effects to grouped shapes?**

Yes, you can apply effects to grouped shapes. The effect will apply to the entire group.
