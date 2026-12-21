---
title: Create Thumbnails of Presentation Shapes in C++
linktitle: Shape Thumbnails
type: docs
weight: 10
url: /cpp/shape-thumbnails/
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
- C++
- Aspose.Slides
description: "Create PNG thumbnails of individual PowerPoint shapes, control image scale, and compare frame and visual bounds with Aspose.Slides for C++."
---

## **Introduction**

A shape thumbnail lets you preview an individual PowerPoint object, such as a chart or a diagram. With Aspose.Slides for C++, you can set the image scale and choose how much of the shape to include. For rotated shapes or shapes with thick outlines, you can also measure the area they occupy before creating the thumbnail.

## **Generate a Shape Thumbnail from a Slide**

Call [IShape::GetImage](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/getimage/) without arguments to render the shape at its default scale.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <IImage.h>
#include <ImageFormat.h>
#include <system/console.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"HelloWorld.pptx");
auto slide = presentation->get_Slide(0);

if (slide->get_Shapes()->get_Count() == 0)
{
    Console::WriteLine(u"Slide 1 has no shapes.");
    presentation->Dispose();
    return;
}

auto shape = slide->get_Shape(0);
auto image = shape->GetImage();
image->Save(u"Shape_thumbnail_out.png", ImageFormat::Png);
image->Dispose();

presentation->Dispose();
```

## **Generate a User-Defined Scaling Factor Thumbnail**

Set [ShapeThumbnailBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shapethumbnailbounds/) to `Shape` when calling [IShape::GetImage](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/getimage/). A scale factor of `2` on both axes doubles the thumbnail's width and height without resizing the shape on the slide.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeThumbnailBounds.h>
#include <IImage.h>
#include <ImageFormat.h>
#include <system/console.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"HelloWorld.pptx");
auto slide = presentation->get_Slide(0);

if (slide->get_Shapes()->get_Count() == 0)
{
    Console::WriteLine(u"Slide 1 has no shapes.");
    presentation->Dispose();
    return;
}

auto shape = slide->get_Shape(0);
auto scale = 2.0f;
auto image = shape->GetImage(ShapeThumbnailBounds::Shape, scale, scale);
image->Save(u"Scaling Factor Thumbnail_out.png", ImageFormat::Png);
image->Dispose();

presentation->Dispose();
```

## **Create a Bounds-Based Shape Appearance Thumbnail**

Call [IShape::GetImage](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/getimage/) with [ShapeThumbnailBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shapethumbnailbounds/) set to `Appearance` to include effects such as shadows and clip the thumbnail at the slide edges. A scale of `1` keeps the original scale.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeThumbnailBounds.h>
#include <IImage.h>
#include <ImageFormat.h>
#include <system/console.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"HelloWorld.pptx");
auto slide = presentation->get_Slide(0);

if (slide->get_Shapes()->get_Count() == 0)
{
    Console::WriteLine(u"Slide 1 has no shapes.");
    presentation->Dispose();
    return;
}

auto shape = slide->get_Shape(0);
auto scale = 1.0f;
auto image = shape->GetImage(ShapeThumbnailBounds::Appearance, scale, scale);
image->Save(u"Shape_thumbnail_Bound_Shape_out.png", ImageFormat::Png);
image->Dispose();

presentation->Dispose();
```

## **Get the Actual Visual Bounds of a Shape**

The frame properties of [IShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/)—`IShape::get_X`, `IShape::get_Y`, `IShape::get_Width`, and `IShape::get_Height`—describe the rectangle stored in the presentation model. The content that is actually rendered can extend beyond that frame or occupy a different axis-aligned rectangle. Rotation, outlines, arrowheads, text layout and overflow, generated SmartArt geometry, and other rendering effects can all change the occupied area.

Use [Shape::GetVisualBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shape/getvisualbounds/) to calculate that occupied area without creating an image. The method returns a [RectangleF](https://reference.aspose.com/slides/cpp/system.drawing/rectanglef/) in slide coordinates. The returned rectangle is not clipped to the slide, so its coordinates can be negative when content extends beyond the slide origin.

[Shape::GetVisualBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shape/getvisualbounds/) is not currently declared by the [IShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/) interface. Therefore, check the concrete type before calling the method.

The example prints the first shape's frame bounds and the rectangle returned by [Shape::GetVisualBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shape/getvisualbounds/) on slide 1 of `example.pptx`. Try a rotated arrow to see how the two rectangles differ.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/Shape.h>
#include <drawing/rectangle_f.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"example.pptx");
auto slide = presentation->get_Slide(0);

if (slide->get_Shapes()->get_Count() == 0 || !ObjectExt::Is<Shape>(slide->get_Shape(0)))
{
    Console::WriteLine(u"No supported shape was found at index 0.");
    presentation->Dispose();
    return;
}

auto shape = ExplicitCast<Shape>(slide->get_Shape(0));
auto visualBounds = shape->GetVisualBounds();
auto frameBounds = RectangleF(shape->get_X(), shape->get_Y(), shape->get_Width(), shape->get_Height());

Console::WriteLine(u"Frame bounds: {0}", frameBounds);
Console::WriteLine(u"Visual bounds: {0}", visualBounds);

presentation->Dispose();
```

The same [RectangleF](https://reference.aspose.com/slides/cpp/system.drawing/rectanglef/) can be used to align nearby shapes to its `RectangleF::get_Left`, `RectangleF::get_Right`, `RectangleF::get_Top`, or `RectangleF::get_Bottom` edge; reserve enough space in a generated layout; or detect content outside a permitted region. Visual bounds are especially useful for SmartArt, text boxes, arrows, pictures, rotated shapes, and group shapes, where the stored frame may not represent the full rendered result.

Use [Shape::GetVisualBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shape/getvisualbounds/) when you need coordinates for layout or validation and do not need a bitmap. Use [IShape::GetImage](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/getimage/) when you need to render the shape. With [ShapeThumbnailBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shapethumbnailbounds/), `ShapeThumbnailBounds::Shape` sizes the image from the shape bounds, including outline settings, while `ShapeThumbnailBounds::Appearance` sizes it from the shape's appearance and restricts the result to the slide bounds. In contrast, [Shape::GetVisualBounds](https://reference.aspose.com/slides/cpp/aspose.slides/shape/getvisualbounds/) returns only the calculated rectangle and does not clip it to the slide.

<!-- visual-explanation:shape-thumbnail-bounds:start -->
[![A rectangle’s shadow extends beyond the slide’s right edge. Shape and Appearance thumbnails show different crops of the rectangle and shadow.](visual-shape-thumbnail-bounds-2f4141e8a2fe.svg)](visual-shape-thumbnail-bounds-2f4141e8a2fe.svg)

*The shadow extends past the slide’s right edge. The Appearance thumbnail is clipped at that edge.*
<!-- visual-explanation:shape-thumbnail-bounds:end -->

## **FAQ**

**What image formats can be used when saving shape thumbnails?**

You can save thumbnails as [PNG, JPEG, BMP, GIF, TIFF](https://reference.aspose.com/slides/cpp/aspose.slides/imageformat/). For vector output, [export the shape to SVG](/slides/cpp/export-shape-to-svg/).

**What is the difference between Shape and Appearance bounds when rendering a thumbnail?**

`Shape` uses the shape’s geometry; `Appearance` takes [visual effects](/slides/cpp/shape-effect/) (shadows, glows, etc.) into account.

**What happens if a shape is marked as hidden? Will it still render as a thumbnail?**

A hidden shape remains part of the model and can be rendered; the hidden flag affects slideshow display but does not prevent generating the shape’s image.

**Are group shapes, charts, SmartArt, and other complex objects supported?**

Yes. Any object represented as [Shape](https://reference.aspose.com/slides/cpp/aspose.slides/shape/) (including [GroupShape](https://reference.aspose.com/slides/cpp/aspose.slides/groupshape/), [Chart](https://reference.aspose.com/slides/cpp/aspose.slides.charts/chart/), and [SmartArt](https://reference.aspose.com/slides/cpp/aspose.slides.smartart/smartart/)) can be saved as a thumbnail or as SVG.

**Do system-installed fonts affect the quality of thumbnails for text shapes?**

Yes. You should [provide the required fonts](/slides/cpp/custom-font/) (or [configure font substitutions](/slides/cpp/font-substitution/)) to avoid unwanted fallbacks and text reflow.
