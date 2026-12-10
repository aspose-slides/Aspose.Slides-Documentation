---
title: Create and Format Slide Zooms in .NET
linktitle: Slide Zooms
type: docs
weight: 10
url: /net/create-and-format-slide-zooms/
keywords:
- slide zoom
- slide zoom frame
- PowerPoint navigation
- shape stacking order
- .NET
- C#
- Aspose.Slides
description: "Create slide zooms, insert them between shapes, replace preview images, and format frames with Aspose.Slides for .NET."
---

## **Overview**

A slide zoom is a clickable preview of another slide. Place several previews on an overview slide so you can open related slides in any order during a slide show.

![Selecting slides for a slide zoom](slidezoomsel.png)

For slide zoom objects, Aspose.Slides provides the [ZoomImageType](https://reference.aspose.com/slides/net/aspose.slides/zoomimagetype/) enumeration, the [IZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/izoomframe/) interface, and methods on the [IShapeCollection](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/) interface.

## **Create Zoom Frames**

Use [IShapeCollection.AddZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addzoomframe/) to place links to individual slides on an overview slide. This example creates two target slides with distinct backgrounds and labels, then adds a preview of each to the first slide and saves the presentation as PPTX. Frame positions and dimensions are specified in points.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var secondSlide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
var thirdSlide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);

secondSlide.Background.Type = BackgroundType.OwnBackground;
secondSlide.Background.FillFormat.FillType = FillType.Solid;
secondSlide.Background.FillFormat.SolidFillColor.Color = Color.Cyan;

var textBox = secondSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
textBox.TextFrame.Text = "Second Slide";

thirdSlide.Background.Type = BackgroundType.OwnBackground;
thirdSlide.Background.FillFormat.FillType = FillType.Solid;
thirdSlide.Background.FillFormat.SolidFillColor.Color = Color.DarkKhaki;

textBox = thirdSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
textBox.TextFrame.Text = "Third Slide";

overviewSlide.Shapes.AddZoomFrame(20, 20, 250, 200, secondSlide);
overviewSlide.Shapes.AddZoomFrame(200, 250, 250, 200, thirdSlide);

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **Insert a Slide Zoom Between Shapes**

Use [IShapeCollection.InsertZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/insertzoomframe/) to choose where a slide zoom appears in the stacking order. The first argument is a zero-based index in the navigation slide's shape collection. The last argument identifies the target slide, which must belong to the same presentation.

In this example, the background rectangle starts at index `0` and the circle at index `1`. Inserting the zoom at index `1` shifts every existing shape at or after that position up by one index. The zoom now sits above the rectangle, and the circle at index `2` overlaps only the upper-right corner of the preview.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();

var navigationSlide = presentation.Slides[0];
var targetSlide = presentation.Slides.AddEmptySlide(navigationSlide.LayoutSlide);

var title = targetSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 180, 520, 120);
title.TextFrame.Text = "Project details";
title.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 40;

var shapes = navigationSlide.Shapes;
var background = shapes.AddAutoShape(ShapeType.Rectangle, 70, 45, 580, 440);
background.FillFormat.FillType = FillType.Solid;
background.FillFormat.SolidFillColor.Color = Color.MidnightBlue;

var circle = shapes.AddAutoShape(ShapeType.Ellipse, 565, 60, 64, 64);
circle.FillFormat.FillType = FillType.Solid;
circle.FillFormat.SolidFillColor.Color = Color.Gold;

shapes.InsertZoomFrame(1, 120, 85, 480, 360, targetSlide);

presentation.Save("slide-zoom.pptx", SaveFormat.Pptx);
```

![Navigation slide with a dark blue rectangle behind the zoom preview and a gold circle over its upper-right corner](insert-slide-zoom.png)

In PowerPoint slide show mode, click the exposed part of the preview to open the target slide.

## **Create Zoom Frames with Custom Images**

Pass a custom image to [IShapeCollection.AddZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addzoomframe/) to replace the target slide's default preview. This example requires a local image, loads it with [Images.FromFile](https://reference.aspose.com/slides/net/aspose.slides/images/fromfile/), and adds it to the presentation using [IImageCollection.AddImage](https://reference.aspose.com/slides/net/aspose.slides/iimagecollection/addimage/). The resulting frame displays that image while still linking to the second slide.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.Type = BackgroundType.OwnBackground;
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Cyan;

var textBox = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
textBox.TextFrame.Text = "Second Slide";

using var image = Images.FromFile("image.png");
var previewImage = presentation.Images.AddImage(image);

overviewSlide.Shapes.AddZoomFrame(20, 20, 300, 200, slide, previewImage);

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **Format Zoom Frames**

This example customizes two slide zoom frames. It assigns a local image to the first frame through [IZoomObject.ZoomImage](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/zoomimage/), and gives the second frame a five-point, dash-dot pink border through [IShape.LineFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/lineformat/). Setting [IZoomObject.ShowBackground](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/showbackground/) to `false` hides the second frame's background. A local image is required for the custom preview; both frames retain their slide targets in the saved PPTX.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var secondSlide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
var thirdSlide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);

secondSlide.Background.Type = BackgroundType.OwnBackground;
secondSlide.Background.FillFormat.FillType = FillType.Solid;
secondSlide.Background.FillFormat.SolidFillColor.Color = Color.Cyan;

var textBox = secondSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
textBox.TextFrame.Text = "Second Slide";

thirdSlide.Background.Type = BackgroundType.OwnBackground;
thirdSlide.Background.FillFormat.FillType = FillType.Solid;
thirdSlide.Background.FillFormat.SolidFillColor.Color = Color.DarkKhaki;

textBox = thirdSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
textBox.TextFrame.Text = "Third Slide";

var firstZoomFrame = overviewSlide.Shapes.AddZoomFrame(20, 20, 250, 200, secondSlide);
var secondZoomFrame = overviewSlide.Shapes.AddZoomFrame(200, 250, 250, 200, thirdSlide);

using var image = Images.FromFile("image.png");
var previewImage = presentation.Images.AddImage(image);

firstZoomFrame.ZoomImage = previewImage;

secondZoomFrame.LineFormat.Width = 5;
secondZoomFrame.LineFormat.FillFormat.FillType = FillType.Solid;
secondZoomFrame.LineFormat.FillFormat.SolidFillColor.Color = Color.HotPink;
secondZoomFrame.LineFormat.DashStyle = LineDashStyle.DashDot;

secondZoomFrame.ShowBackground = false;

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **FAQ**

**How do I return to the overview slide after viewing a slide?**

Set [IZoomObject.ReturnToParent](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/returntoparent/) to `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [IZoomObject.TransitionDuration](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/transitionduration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
