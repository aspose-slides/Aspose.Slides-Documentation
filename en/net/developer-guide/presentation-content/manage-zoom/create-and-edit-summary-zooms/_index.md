---
title: Create and Edit Summary Zooms in .NET
linktitle: Summary Zooms
type: docs
weight: 30
url: /net/create-and-edit-summary-zooms/
keywords:
- summary zoom
- summary zoom frame
- PowerPoint navigation
- summary zoom entry
- .NET
- C#
- Aspose.Slides
description: "Create a summary zoom, add or remove entries, find an entry by target section, and format its preview with Aspose.Slides for .NET."
---

## **Overview**

A summary zoom provides an overview of presentation sections. During a slide show, you can use it to jump to a section, skip ahead, or revisit a topic without following the slide order.

![Selecting sections for a summary zoom](sumzoomsel.png)

For summary zoom objects, Aspose.Slides provides the [ISummaryZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomframe/), [ISummaryZoomSection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomsection/), and [ISummaryZoomSectionCollection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomsectioncollection/) interfaces and methods on the [IShapeCollection](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/) interface.

## **Create a Summary Zoom**

Use [IShapeCollection.AddSummaryZoomFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addsummaryzoomframe/) to create an overview of the presentation's sections. This example creates four sections with distinct slide backgrounds and adds a summary zoom to the first slide. The frame's position and dimensions are specified in points, and the resulting overview is saved in a PPTX presentation.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Brown;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 1", slide);

slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Aqua;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 2", slide);

slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Chartreuse;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 3", slide);

slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.DarkGreen;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 4", slide);

var summaryZoomFrame = overviewSlide.Shapes.AddSummaryZoomFrame(150, 50, 300, 200);

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **Add and Remove a Summary Zoom Section**

A summary zoom stores its [ISummaryZoomSection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomsection/) objects in [ISummaryZoomFrame.SummaryZoomCollection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomframe/summaryzoomcollection/). This example creates an overview of two sections, adds a third section using [ISummaryZoomSectionCollection.AddSummaryZoomSection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomsectioncollection/addsummaryzoomsection/), and removes the first section's entry using [ISummaryZoomSectionCollection.RemoveSummaryZoomSection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomsectioncollection/removesummaryzoomsection/). Removing the entry leaves the presentation section and its slides intact.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Brown;
slide.Background.Type = BackgroundType.OwnBackground;

var firstSection = presentation.Sections.AddSection("Section 1", slide);

slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Aqua;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 2", slide);

var summaryZoomFrame = overviewSlide.Shapes.AddSummaryZoomFrame(150, 50, 300, 200);

slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Chartreuse;
slide.Background.Type = BackgroundType.OwnBackground;

var thirdSection = presentation.Sections.AddSection("Section 3", slide);

summaryZoomFrame.SummaryZoomCollection.AddSummaryZoomSection(thirdSection);

summaryZoomFrame.SummaryZoomCollection.RemoveSummaryZoomSection(firstSection);

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **Find a Summary Zoom Entry by Target Section**

This example opens `input.pptx`, a presentation with several sections and one summary zoom on the first slide. It finds the section whose [Name](https://reference.aspose.com/slides/net/aspose.slides/isection/name/) is “Results” and checks that the name is unique. It then gives that section's preview a red, 4-point border and saves the presentation as `updated.pptx`.

[GetSummarySection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomsectioncollection/getsummarysection/) matches the target by its [SectionId](https://reference.aspose.com/slides/net/aspose.slides/isection/sectionid/) regardless of its position in either collection. A section can exist in the presentation but have no entry in the selected summary zoom. In that case, the method returns `null` and leaves the collection unchanged.

```csharp
using System;
using System.Drawing;
using System.Linq;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("input.pptx");

var sections = presentation.Sections.Where(section => section.Name == "Results").ToArray();
if (sections.Length != 1)
{
    Console.WriteLine($"Expected one section named 'Results'. Found {sections.Length}.");
    return;
}

var frames = presentation.Slides[0].Shapes.OfType<ISummaryZoomFrame>().ToArray();
if (frames.Length != 1)
{
    Console.WriteLine($"Expected one summary zoom on the first slide. Found {frames.Length}.");
    return;
}

var entry = frames[0].SummaryZoomCollection.GetSummarySection(sections[0]);
if (entry == null)
{
    Console.WriteLine("The 'Results' section is missing from this summary zoom.");
    return;
}

entry.LineFormat.FillFormat.FillType = FillType.Solid;
entry.LineFormat.FillFormat.SolidFillColor.Color = Color.Red;
entry.LineFormat.Width = 4;

presentation.Save("updated.pptx", SaveFormat.Pptx);
```

## **Format Summary Zoom Sections**

This example formats the first entry in [ISummaryZoomFrame.SummaryZoomCollection](https://reference.aspose.com/slides/net/aspose.slides/isummaryzoomframe/summaryzoomcollection/), using the zero-based index `0`. It requires a local image for [IZoomObject.ZoomImage](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/zoomimage/), applies a 1.5-point, dash-dot black border, and sets [IZoomObject.TransitionDuration](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/transitionduration/) to 1.5 seconds. Setting [IZoomObject.ReturnToParent](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/returntoparent/) to `false` disables the automatic return to the summary slide for this entry.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var overviewSlide = presentation.Slides[0];

var slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Brown;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 1", slide);

slide = presentation.Slides.AddEmptySlide(overviewSlide.LayoutSlide);
slide.Background.FillFormat.FillType = FillType.Solid;
slide.Background.FillFormat.SolidFillColor.Color = Color.Aqua;
slide.Background.Type = BackgroundType.OwnBackground;

presentation.Sections.AddSection("Section 2", slide);

var summaryZoomFrame = overviewSlide.Shapes.AddSummaryZoomFrame(150, 50, 300, 200);

var summarySection = summaryZoomFrame.SummaryZoomCollection[0];

using var image = Images.FromFile("image.png");
var previewImage = presentation.Images.AddImage(image);

summarySection.ZoomImage = previewImage;
summarySection.ReturnToParent = false;

summarySection.LineFormat.FillFormat.FillType = FillType.Solid;
summarySection.LineFormat.FillFormat.SolidFillColor.Color = Color.Black;
summarySection.LineFormat.DashStyle = LineDashStyle.DashDot;
summarySection.LineFormat.Width = 1.5f;

summarySection.TransitionDuration = 1.5f;

presentation.Save("presentation.pptx", SaveFormat.Pptx);
```

## **FAQ**

**How do I return to the summary slide after presenting a section?**

Set [IZoomObject.ReturnToParent](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/returntoparent/) to `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [IZoomObject.TransitionDuration](https://reference.aspose.com/slides/net/aspose.slides/izoomobject/transitionduration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
