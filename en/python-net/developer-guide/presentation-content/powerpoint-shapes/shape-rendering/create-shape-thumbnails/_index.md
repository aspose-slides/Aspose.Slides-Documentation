---
title: Create Thumbnails of Presentation Shapes in Python
linktitle: Shape Thumbnails
type: docs
weight: 10
url: /python-net/create-shape-thumbnails/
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
- Python
- Aspose.Slides
description: "Create PNG thumbnails of individual PowerPoint shapes, control image scale, and compare frame and visual bounds with Aspose.Slides for Python via .NET."
---

## **Introduction**

A shape thumbnail lets you preview an individual PowerPoint object, such as a chart or a diagram. With Aspose.Slides for Python via .NET, you can set the image scale and choose how much of the shape to include. For rotated shapes or shapes with thick outlines, you can also measure the area they occupy before creating the thumbnail.

## **Generate a Shape Thumbnail from a Slide**

Call [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) without arguments to render the shape at its default scale.

```python
import aspose.slides as slides

with slides.Presentation("hello_world.pptx") as presentation:
    slide = presentation.slides[0]
    if len(slide.shapes) == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.shapes[0]
        with shape.get_image() as thumbnail:
            thumbnail.save("shape_thumbnail.png", slides.ImageFormat.PNG)
```

## **Generate a User-Defined Scaling Factor Thumbnail**

Set [ShapeThumbnailBounds](https://reference.aspose.com/slides/python-net/aspose.slides/shapethumbnailbounds/) to `SHAPE` when calling [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/). A scale factor of `2` on both axes doubles the thumbnail's width and height without resizing the shape on the slide.

```python
import aspose.slides as slides

with slides.Presentation("hello_world.pptx") as presentation:
    slide = presentation.slides[0]
    if len(slide.shapes) == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.shapes[0]
        scale = 2.0
        with shape.get_image(slides.ShapeThumbnailBounds.SHAPE, scale, scale) as thumbnail:
            thumbnail.save("scaling_factor.png", slides.ImageFormat.PNG)
```

## **Create a Bounds-Based Shape Appearance Thumbnail**

Call [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) with [ShapeThumbnailBounds](https://reference.aspose.com/slides/python-net/aspose.slides/shapethumbnailbounds/) set to `APPEARANCE` to include effects such as shadows and clip the thumbnail at the slide edges. A scale of `1` keeps the original scale.

```python
import aspose.slides as slides

with slides.Presentation("hello_world.pptx") as presentation:
    slide = presentation.slides[0]
    if len(slide.shapes) == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.shapes[0]
        scale = 1.0
        with shape.get_image(slides.ShapeThumbnailBounds.APPEARANCE, scale, scale) as thumbnail:
            thumbnail.save("appearance_bounds.png", slides.ImageFormat.PNG)
```

## **Get the Actual Visual Bounds of a Shape**

The frame properties of a [Shape](https://reference.aspose.com/slides/python-net/aspose.slides/shape/)—`Shape.x`, `Shape.y`, `Shape.width`, and `Shape.height`—describe the rectangle stored in the presentation model. The content that is actually rendered can extend beyond that frame or occupy a different axis-aligned rectangle. Rotation, outlines, arrowheads, text layout and overflow, generated SmartArt geometry, and other rendering effects can all change the occupied area.

Use [Shape.get_visual_bounds](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_visual_bounds/) to calculate that occupied area without creating an image. The method returns a floating-point rectangle in slide coordinates. The returned rectangle is not clipped to the slide, so its coordinates can be negative when content extends beyond the slide origin.

Before calling the method, check that the first slide contains at least one shape and that the object at index `0` is an instance of [Shape](https://reference.aspose.com/slides/python-net/aspose.slides/shape/).

The example prints the first shape's frame bounds and the rectangle returned by [Shape.get_visual_bounds](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_visual_bounds/) on slide 1 of `example.pptx`. Try a rotated arrow to see how the two rectangles differ.

```python
import aspose.slides as slides

with slides.Presentation("example.pptx") as presentation:
    slide = presentation.slides[0]
    if len(slide.shapes) == 0 or not isinstance(slide.shapes[0], slides.Shape):
        print("No supported shape was found at index 0.")
    else:
        shape = slide.shapes[0]

        visual_bounds = shape.get_visual_bounds()
        frame_values = (shape.x, shape.y, shape.width, shape.height)
        visual_values = (visual_bounds.x, visual_bounds.y, visual_bounds.width, visual_bounds.height)

        print(f"Frame bounds (x, y, width, height): {frame_values}")
        print(f"Visual bounds (x, y, width, height): {visual_values}")
```

The same rectangle can be used to align nearby shapes to its `left`, `right`, `top`, or `bottom` edge; reserve enough space in a generated layout; or detect content outside a permitted region. Visual bounds are especially useful for SmartArt, text boxes, arrows, pictures, rotated shapes, and group shapes, where the stored frame may not represent the full rendered result.

Use [Shape.get_visual_bounds](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_visual_bounds/) when you need coordinates for layout or validation and do not need a bitmap. Use [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) when you need to render the shape. With [ShapeThumbnailBounds](https://reference.aspose.com/slides/python-net/aspose.slides/shapethumbnailbounds/), `ShapeThumbnailBounds.SHAPE` sizes the image from the shape bounds, including outline settings, while `ShapeThumbnailBounds.APPEARANCE` sizes it from the shape's appearance and restricts the result to the slide bounds. In contrast, `Shape.get_visual_bounds` returns only the calculated rectangle and does not clip it to the slide.

<!-- visual-explanation:shape-thumbnail-bounds:start -->
[![A rotated outlined arrow crosses the slide’s left edge. Its uncut visual bounds, stored frame and actual thumbnails differ.](visual-shape-thumbnail-bounds-06704045c8a9.svg)](visual-shape-thumbnail-bounds-06704045c8a9.svg)

*The rotated arrow extends left of the slide. Its visual bounds include that area. The Appearance thumbnail clips at the slide edge.*
<!-- visual-explanation:shape-thumbnail-bounds:end -->

## **FAQ**

**What image formats can be used when saving shape thumbnails?**

You can save thumbnails as [PNG, JPEG, BMP, GIF, TIFF](https://reference.aspose.com/slides/python-net/aspose.slides/imageformat/). For vector output, [export the shape to SVG](/slides/python-net/export-shape-to-svg/).

**What is the difference between SHAPE and APPEARANCE bounds when rendering a thumbnail?**

`SHAPE` uses the shape’s geometry; `APPEARANCE` takes [visual effects](/slides/python-net/shape-effect) (shadows, glows, etc.) into account.

**What happens if a shape is marked as hidden? Will it still render as a thumbnail?**

A hidden shape remains part of the model and can be rendered; the hidden flag affects slideshow display but does not prevent generating the shape’s image.

**Are group shapes, charts, SmartArt, and other complex objects supported?**

Yes. Any object represented as [Shape](https://reference.aspose.com/slides/python-net/aspose.slides/shape/) (including [GroupShape](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/), [Chart](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/), and [SmartArt](https://reference.aspose.com/slides/python-net/aspose.slides.smartart/smartart/)) can be saved as a thumbnail or as SVG.

**Do system-installed fonts affect the quality of thumbnails for text shapes?**

Yes. You should [provide the required fonts](/slides/python-net/custom-font/) (or [configure font substitutions](/slides/python-net/font-substitution/)) to avoid unwanted fallbacks and text reflow.
