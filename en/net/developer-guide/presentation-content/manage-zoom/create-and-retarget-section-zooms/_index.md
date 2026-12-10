---
title: Create and Retarget Section Zooms in .NET
linktitle: Section Zooms
type: docs
weight: 20
url: /net/create-and-retarget-section-zooms/
keywords:
- section zoom
- section zoom frame
- PowerPoint navigation
- target section
- .NET
- C#
- Aspose.Slides
description: "Create section zooms, change their target sections, and customize previews, borders, and transitions with Aspose.Slides for .NET."
---

## **Overview**

A section zoom links to a section in your presentation. Use it to revisit a topic or show how different parts of the presentation connect.

![Selecting a section for a section zoom](seczoomsel.png)

For section zoom objects, Aspose.Slides provides the [ISectionZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/isectionzoomframe/) interface and methods on the [IShapeCollection](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/) interface.

## **Create Section Zoom Frames**

Create a section with [ISectionCollection.AddSection](https://reference.aspose.com/slides/net/aspose.slides/isectioncollection/addsection/), then pass the returned section to [IShapeCollection.AddSectionZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addsectionzoomframe/). This example places a section zoom on the first slide and links it to a section beginning with a colored slide. The frame's position and dimensions are specified in points, and the presentation is saved as PPTX.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.YellowGreen;
slide.Background.Type = BackgroundType.OwnBackground;

var section = presentation.Sections.AddSection("Section 1", slide);
var sectionZoomFrame = overviewSlide.Shapes.AddSectionZoomFrame(20, 20, 300, 200, section);

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **Create Section Zoom Frames with Custom Images**

The image overload of [IShapeCollection.AddSectionZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addsectionzoomframe/) lets you display a custom preview without changing the destination section. This example requires a local image, which is loaded with [Images.FromFile](https://reference.aspose.com/slides/net/aspose.slides/images/fromfile/) and added through [IImageCollection.AddImage](https://reference.aspose.com/slides/net/aspose.slides/iimagecollection/addimage/). The saved presentation contains a section zoom on the first slide linked to the newly created section.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.YellowGreen;
slide.Background.Type = BackgroundType.OwnBackground;

using var image = Images.FromFile("image.png");
var previewImage = presentation.Images.AddImage(image);

var section = presentation.Sections.AddSection("Section 1", slide);
var sectionZoomFrame = overviewSlide.Shapes.AddSectionZoomFrame(20, 20, 300, 200, section, previewImage);

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **Change a Section Zoom's Target Section**

Use [ISectionZoomFrame.TargetSection](https://reference.aspose.com/slides/net/aspose.slides/isectionzoomframe/targetsection/) to redirect an existing section zoom without recreating it. Choose a populated section from the same presentation's [Sections](https://reference.aspose.com/slides/net/aspose.slides/presentation/sections/) collection. Assigning an empty section leaves the current target unchanged, so check [ISection.GetSlidesListOfSection](https://reference.aspose.com/slides/net/aspose.slides/isection/getslideslistofsection/) before assigning it. See [Manage Slide Sections](/slides/net/slide-section/) for more about sections.

The following example loads a presentation file, which must contain multiple populated sections, an existing section zoom named `Section navigation`, and a section with the unique name `Results`. It searches all slides for the zoom and finds the destination by name rather than by a collection index that can change when sections are reordered. If names are not unique, use [ISection.SectionId](https://reference.aspose.com/slides/net/aspose.slides/isection/sectionid/) to identify the destination instead.

```csharp
using System;
using System.Linq;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("section-zoom.pptx");

var zoom = presentation.Slides.SelectMany(slide => slide.Shapes).OfType<ISectionZoomFrame>().FirstOrDefault(shape => shape.Name == "Section navigation");
var targetSection = presentation.Sections.FirstOrDefault(section => section.Name == "Results");

if (zoom == null || targetSection == null)
{
    Console.WriteLine("The section zoom or destination section was not found.");
}
else if (targetSection.GetSlidesListOfSection().Count == 0)
{
    Console.WriteLine("The destination section is empty.");
}
else
{
    Console.WriteLine($"Current section: {zoom.TargetSection?.Name}");
    zoom.TargetSection = targetSection;
    presentation.Save("section-zoom-updated.pptx", SaveFormat.Pptx);
}
```

## **Format Section Zoom Frames**

This example moves and resizes a section zoom to 100 by 75 points, assigns a local image through [IZoomObject.ZoomImage](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/zoomimage/), and applies a 2.5-point, dash-dot brown border. It enables [IZoomObject.ReturnToParent](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/returntoparent/) to return to the originating slide after the section, disables [IZoomObject.ShowBackground](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/showbackground/), and sets [IZoomObject.TransitionDuration](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/transitionduration/) to 1.5 seconds. A local image is required for the custom preview.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.YellowGreen;
slide.Background.Type = BackgroundType.OwnBackground;

var section = presentation.Sections.AddSection("Section 1", slide);

var sectionZoomFrame = overviewSlide.Shapes.AddSectionZoomFrame(20, 20, 300, 200, section);
sectionZoomFrame.X = 100;
sectionZoomFrame.Y = 300;
sectionZoomFrame.Width = 100;
sectionZoomFrame.Height = 75;

using var image = Images.FromFile("image.png");
var previewImage = presentation.Images.AddImage(image);

sectionZoomFrame.ZoomImage = previewImage;

sectionZoomFrame.ReturnToParent = true;
sectionZoomFrame.ShowBackground = false;

sectionZoomFrame.LineFormat.FillFormat.FillType = FillType.Solid;
sectionZoomFrame.LineFormat.FillFormat.SolidFillColor.Color = Color.Brown;
sectionZoomFrame.LineFormat.DashStyle = LineDashStyle.DashDot;
sectionZoomFrame.LineFormat.Width = 2.5f;

sectionZoomFrame.TransitionDuration = 1.5f;

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **FAQ**

**How do I return to the original slide after presenting a section?**

Set [IZoomObject.ReturnToParent](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/returntoparent/) to `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [IZoomObject.TransitionDuration](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/transitionduration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
