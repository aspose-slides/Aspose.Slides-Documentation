---
title: Create Thumbnails of Presentation Shapes in Python via Java
linktitle: Shape Thumbnails
type: docs
weight: 10
url: /python-java/create-shape-thumbnails/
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
- Java
- Aspose.Slides
description: "Create PNG thumbnails of individual PowerPoint shapes, control image scale, and compare frame and visual bounds with Aspose.Slides for Python via Java."
---

## **Introduction**

A shape thumbnail lets you preview an individual PowerPoint object, such as a chart or a diagram. With Aspose.Slides for Python via Java, you can set the image scale and choose how much of the shape to include. For rotated shapes or shapes with thick outlines, you can also measure the area they occupy before creating the thumbnail.

## **Generate a Shape Thumbnail from a Slide**

Call [Shape.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getImage) without arguments to render the shape at its default scale. The first three examples save the first shape on slide 1 of `Thumbnail.pptx` as a PNG file.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ImageFormat, Presentation

presentation = Presentation("Thumbnail.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    if slide.getShapes().size() == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.getShapes().get_Item(0)
        image = shape.getImage()
        try:
            image.save("shape-thumbnail.png", ImageFormat.Png)
        finally:
            image.dispose()
finally:
    presentation.dispose()
```

## **Generate a Thumbnail with a User-Defined Scaling Factor**

Set [ShapeThumbnailBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shapethumbnailbounds/) to `Shape` when calling [Shape.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getImage). A scale factor of `2` on both axes doubles the thumbnail's width and height without resizing the shape on the slide.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ImageFormat, Presentation, ShapeThumbnailBounds

presentation = Presentation("Thumbnail.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    if slide.getShapes().size() == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.getShapes().get_Item(0)
        scale = 2.0
        image = shape.getImage(ShapeThumbnailBounds.Shape, scale, scale)
        try:
            image.save("scaled-thumbnail.png", ImageFormat.Png)
        finally:
            image.dispose()
finally:
    presentation.dispose()
```

## **Create a Bounds-Based Shape Appearance Thumbnail**

Call [Shape.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getImage) with [ShapeThumbnailBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shapethumbnailbounds/) set to `Appearance` to include effects such as shadows and clip the thumbnail at the slide edges. A scale of `1` keeps the original scale.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ImageFormat, Presentation, ShapeThumbnailBounds

presentation = Presentation("Thumbnail.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    if slide.getShapes().size() == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.getShapes().get_Item(0)
        scale = 1.0
        image = shape.getImage(ShapeThumbnailBounds.Appearance, scale, scale)
        try:
            image.save("appearance-thumbnail.png", ImageFormat.Png)
        finally:
            image.dispose()
finally:
    presentation.dispose()
```

## **Get the Actual Visual Bounds of a Shape**

The frame properties of [Shape](https://reference.aspose.com/slides/python-java/aspose.slides/shape/)—its [getX](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getX), [getY](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getY), [getWidth](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getWidth), and [getHeight](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getHeight) methods—describe the rectangle stored in the presentation model. The content that is actually rendered can extend beyond that frame or occupy a different axis-aligned rectangle. Rotation, outlines, arrowheads, text layout and overflow, generated SmartArt geometry, and other rendering effects can all change the occupied area.

Use [Shape.getVisualBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getVisualBounds) to calculate that occupied area without creating an image. The method returns a [Rectangle2D.Float](https://docs.oracle.com/javase/8/docs/api/java/awt/geom/Rectangle2D.Float.html) in slide coordinates. The returned rectangle is not clipped to the slide, so its coordinates can be negative when content extends beyond the slide origin.

The example prints the first shape's frame bounds and the rectangle returned by [Shape.getVisualBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getVisualBounds) on slide 1 of `example.pptx`. Try a rotated arrow to see how the two rectangles differ.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation
from java.awt.geom import Rectangle2D

presentation = Presentation("example.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    if slide.getShapes().size() == 0:
        print("Slide 1 has no shapes.")
    else:
        shape = slide.getShapes().get_Item(0)
        visual_bounds = shape.getVisualBounds()
        frame_bounds = Rectangle2D.Float(shape.getX(), shape.getY(), shape.getWidth(), shape.getHeight())

        print("Frame bounds:", frame_bounds)
        print("Visual bounds:", visual_bounds)
finally:
    presentation.dispose()
```

The same [Rectangle2D.Float](https://docs.oracle.com/javase/8/docs/api/java/awt/geom/Rectangle2D.Float.html) can be used to align nearby shapes to its left, right, top, or bottom edge; reserve enough space in a generated layout; or detect content outside a permitted region. Visual bounds are especially useful for SmartArt, text boxes, arrows, pictures, rotated shapes, and group shapes, where the stored frame may not represent the full rendered result.

Use [Shape.getVisualBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getVisualBounds) when you need coordinates for layout or validation and do not need a bitmap. Use [Shape.getImage](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getImage) when you need to render the shape. With [ShapeThumbnailBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shapethumbnailbounds/), [ShapeThumbnailBounds.Shape](https://reference.aspose.com/slides/python-java/aspose.slides/shapethumbnailbounds/#Shape) sizes the image from the shape bounds, including outline settings, while [ShapeThumbnailBounds.Appearance](https://reference.aspose.com/slides/python-java/aspose.slides/shapethumbnailbounds/#Appearance) sizes it from the shape's appearance and restricts the result to the slide bounds. In contrast, [Shape.getVisualBounds](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getVisualBounds) returns only the calculated rectangle and does not clip it to the slide.


<!-- visual-explanation:shape-thumbnail-bounds:start -->
[![A rotated outlined arrow crosses the slide’s left edge. Its uncut visual bounds, stored frame and actual thumbnails differ.](visual-shape-thumbnail-bounds-06704045c8a9.svg)](visual-shape-thumbnail-bounds-06704045c8a9.svg)

*The rotated arrow extends left of the slide. Its visual bounds include that area. The Appearance thumbnail clips at the slide edge.*
<!-- visual-explanation:shape-thumbnail-bounds:end -->

## **FAQ**

**What image formats can be used when saving shape thumbnails?**

You can save thumbnails as [PNG, JPEG, BMP, GIF, or TIFF](https://reference.aspose.com/slides/python-java/aspose.slides/imageformat/). For vector output, [export the shape to SVG](/slides/python-java/export-shape-to-svg/).

**What is the difference between Shape and Appearance bounds when rendering a thumbnail?**

`Shape` uses the shape’s geometry; `Appearance` takes [visual effects](/slides/python-java/shape-effect/) (shadows, glows, etc.) into account.

**What happens if a shape is marked as hidden? Will it still render as a thumbnail?**

A hidden shape remains part of the model and can be rendered; the hidden flag affects slideshow display but does not prevent generating the shape’s image.

**Are group shapes, charts, SmartArt, and other complex objects supported?**

Yes. Any object represented as [Shape](https://reference.aspose.com/slides/python-java/aspose.slides/shape/) (including [GroupShape](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/), [Chart](https://reference.aspose.com/slides/python-java/aspose.slides/chart/), and [SmartArt](https://reference.aspose.com/slides/python-java/aspose.slides/smartart/)) can be saved as a thumbnail or as SVG.

**Do system-installed fonts affect the quality of thumbnails for text shapes?**

Yes. You should [provide the required fonts](/slides/python-java/custom-font/) (or [configure font substitutions](/slides/python-java/font-substitution/)) to avoid unwanted fallbacks and text reflow.
