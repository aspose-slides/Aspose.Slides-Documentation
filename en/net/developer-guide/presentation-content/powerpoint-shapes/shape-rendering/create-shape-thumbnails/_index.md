---
title: Create Thumbnails of Presentation Shapes in .NET
linktitle: Shape Thumbnails
type: docs
weight: 10
url: /net/create-shape-thumbnails/
keywords:
- shape thumbnail
- shape image
- render shape
- shape rendering
- visual bounds
- shape bounds
- PowerPoint
- OpenDocument
- presentation
- .NET
- C#
- Aspose.Slides
description: "Create PNG thumbnails of individual PowerPoint shapes, control image scale, and compare frame and visual bounds with Aspose.Slides for .NET."
---

## **Introduction**

A shape thumbnail lets you preview an individual PowerPoint object, such as a chart or a diagram. With Aspose.Slides for .NET, you can set the image scale and choose how much of the shape to include. For rotated shapes or shapes with thick outlines, you can also measure the area they occupy before creating the thumbnail.

## **Generate a Shape Thumbnail from a Slide**

Call [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) without arguments to render the shape at its default scale.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("HelloWorld.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0)
{
    Console.WriteLine("Slide 1 has no shapes.");
    return;
}

var shape = slide.Shapes[0];
using var image = shape.GetImage();
image.Save("Shape_thumbnail_out.png", ImageFormat.Png);
```

## **Generate a User-Defined Scaling Factor Thumbnail**

Set [ShapeThumbnailBounds](https://reference.aspose.com/slides/net/aspose.slides/shapethumbnailbounds/) to `Shape` when calling [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/). A scale factor of `2` on both axes doubles the thumbnail's width and height without resizing the shape on the slide.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("HelloWorld.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0)
{
    Console.WriteLine("Slide 1 has no shapes.");
    return;
}

var shape = slide.Shapes[0];
var scale = 2f;
using var image = shape.GetImage(ShapeThumbnailBounds.Shape, scale, scale);
image.Save("Scaling Factor Thumbnail_out.png", ImageFormat.Png);
```

## **Create a Bounds-Based Shape Appearance Thumbnail**

Call [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) with [ShapeThumbnailBounds](https://reference.aspose.com/slides/net/aspose.slides/shapethumbnailbounds/) set to `Appearance` to include effects such as shadows and clip the thumbnail at the slide edges. A scale of `1` keeps the original scale.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("HelloWorld.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0)
{
    Console.WriteLine("Slide 1 has no shapes.");
    return;
}

var shape = slide.Shapes[0];
var scale = 1f;
using var image = shape.GetImage(ShapeThumbnailBounds.Appearance, scale, scale);
image.Save("Shape_thumbnail_Bound_Shape_out.png", ImageFormat.Png);
```

## **Get the Actual Visual Bounds of a Shape**

The frame properties of [IShape](https://reference.aspose.com/slides/net/aspose.slides/ishape/)—its `X`, `Y`, `Width`, and `Height` properties—describe the rectangle stored in the presentation model. The content that is actually rendered can extend beyond that frame or occupy a different axis-aligned rectangle. Rotation, outlines, arrowheads, text layout and overflow, generated SmartArt geometry, and other rendering effects can all change the occupied area.

Use [GetVisualBounds](https://reference.aspose.com/slides/net/aspose.slides/shape/getvisualbounds/) to calculate that occupied area without creating an image. The method returns a [RectangleF](https://learn.microsoft.com/en-us/dotnet/api/system.drawing.rectanglef) in slide coordinates. The returned rectangle is not clipped to the slide, so its coordinates can be negative when content extends beyond the slide origin.

[GetVisualBounds](https://reference.aspose.com/slides/net/aspose.slides/shape/getvisualbounds/) is not currently declared by the [IShape](https://reference.aspose.com/slides/net/aspose.slides/ishape/) interface. Therefore, check the concrete type before calling the method.

The example prints the first shape's frame bounds and the rectangle returned by [Shape.GetVisualBounds](https://reference.aspose.com/slides/net/aspose.slides/shape/getvisualbounds/) on slide 1 of `example.pptx`. Try a rotated arrow to see how the two rectangles differ.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation("example.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0 || slide.Shapes[0] is not Shape shape)
{
    Console.WriteLine("No supported shape was found at index 0.");
    return;
}

var visualBounds = shape.GetVisualBounds();
var frameBounds = new RectangleF(shape.X, shape.Y, shape.Width, shape.Height);

Console.WriteLine($"Frame bounds: {frameBounds}");
Console.WriteLine($"Visual bounds: {visualBounds}");
```

The same [RectangleF](https://learn.microsoft.com/en-us/dotnet/api/system.drawing.rectanglef) can be used to align nearby shapes to its `Left`, `Right`, `Top`, or `Bottom` edge; reserve enough space in a generated layout; or detect content outside a permitted region. Visual bounds are especially useful for SmartArt, text boxes, arrows, pictures, rotated shapes, and group shapes, where the stored frame may not represent the full rendered result.

Use [GetVisualBounds](https://reference.aspose.com/slides/net/aspose.slides/shape/getvisualbounds/) when you need coordinates for layout or validation and do not need a bitmap. Use [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) when you need to render the shape. With [ShapeThumbnailBounds](https://reference.aspose.com/slides/net/aspose.slides/shapethumbnailbounds/), `ShapeThumbnailBounds.Shape` sizes the image from the shape bounds, including outline settings, while `ShapeThumbnailBounds.Appearance` sizes it from the shape's appearance and restricts the result to the slide bounds. In contrast, [GetVisualBounds](https://reference.aspose.com/slides/net/aspose.slides/shape/getvisualbounds/) returns only the calculated rectangle and does not clip it to the slide.


<!-- visual-explanation:shape-thumbnail-bounds:start -->
[![A rotated outlined arrow crosses the slide’s left edge. Its uncut visual bounds, stored frame and actual thumbnails differ.](visual-shape-thumbnail-bounds-06704045c8a9.svg)](visual-shape-thumbnail-bounds-06704045c8a9.svg)

*The rotated arrow extends left of the slide. Its visual bounds include that area. The Appearance thumbnail clips at the slide edge.*
<!-- visual-explanation:shape-thumbnail-bounds:end -->

## **FAQ**

**What image formats can be used when saving shape thumbnails?**

You can save thumbnails as [PNG, JPEG, BMP, GIF, TIFF](https://reference.aspose.com/slides/net/aspose.slides/imageformat/). For vector output, [export the shape to SVG](/slides/net/export-shape-to-svg/).

**What is the difference between Shape and Appearance bounds when rendering a thumbnail?**

`Shape` uses the shape’s geometry; `Appearance` takes [visual effects](/slides/net/shape-effect/) (shadows, glows, etc.) into account.

**What happens if a shape is marked as hidden? Will it still render as a thumbnail?**

A hidden shape remains part of the model and can be rendered; the hidden flag affects slideshow display but does not prevent generating the shape’s image.

**Are group shapes, charts, SmartArt, and other complex objects supported?**

Yes. Any object represented as [Shape](https://reference.aspose.com/slides/net/aspose.slides/shape/) (including [GroupShape](https://reference.aspose.com/slides/net/aspose.slides/groupshape/), [Chart](https://reference.aspose.com/slides/net/aspose.slides.charts/chart/), and [SmartArt](https://reference.aspose.com/slides/net/aspose.slides.smartart/smartart/)) can be saved as a thumbnail or as SVG.

**Do system-installed fonts affect the quality of thumbnails for text shapes?**

Yes. You should [provide the required fonts](/slides/net/custom-font/) (or [configure font substitutions](/slides/net/font-substitution/)) to avoid unwanted fallbacks and text reflow.
