---
title: Customize PowerPoint Slide Masters in .NET
linktitle: Customize Slide Masters
type: docs
weight: 10
url: /net/customize-slide-masters/
keywords:
- slide master
- master slide
- master graphics
- slide master background
- placeholder
- slide layout
- slide master logo
- PowerPoint
- .NET
- C#
- Aspose.Slides
description: "Customize PowerPoint slide masters in C# with Aspose.Slides for .NET. Add logos, hide inherited graphics, format placeholders, and change backgrounds."
---

## **Overview**

A **slide master** defines the design shared by a group of slides. Add a logo or change the background on the master to update the slides that inherit that design. To copy a design between presentations or remove unused masters, see [Manage Slide Master Collections](/slides/net/manage-slide-master-collections/).

1. A **slide master** defines shared shapes, text styles, and background settings. Its [theme](/slides/net/presentation-theme/) supplies colors, fonts, and effects.
1. A **layout slide** belongs to one master and defines the arrangement of placeholders.
1. A **normal slide** uses one layout and supplies the content.

![The hierarchy of master slides, layout slides, and normal slides](slide-master_2.jpg)

In Aspose.Slides, a slide master is represented by the [IMasterSlide](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/) interface. All master slides in a presentation are available through the [Presentation.Masters](https://reference.aspose.com/slides/net/aspose.slides/presentation/masters/) collection, which implements [IMasterSlideCollection](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/).

{{% alert color="info" title="Inheritance" %}}

When the same property is defined at more than one level, the more specific level wins. For example, if a master slide and a layout slide both define a background, slides based on that layout use the layout background. For more information about layout slides, see [Apply or Change Slide Layouts](/slides/net/slide-layout/).

{{% /alert %}}

## **Access Slide Masters**

In PowerPoint, you can open the Slide Master view from **View** > **Slide Master**.

![The Slide Master command on the PowerPoint View tab](slide-master_3.jpg)

To open a saved presentation in this view automatically, see [Save Presentations with a Predefined View Type](/slides/net/save-presentation/#save-presentations-with-a-predefined-view-type).

The examples that open `presentation.pptx` assume it contains at least one slide and one master. This example prints the number of masters and the number of layouts on the first master.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("presentation.pptx");

var firstMasterSlide = presentation.Masters[0];
var masterSlideCount = presentation.Masters.Count;
var firstMasterLayoutSlideCount = firstMasterSlide.LayoutSlides.Count;

Console.WriteLine("Master slides: " + masterSlideCount);
Console.WriteLine("Layouts in the first master: " + firstMasterLayoutSlideCount);
```

In a presentation with several masters, the first slide may use a different master. Follow the first slide's layout to its master and print the master's name.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("presentation.pptx");

var slide = presentation.Slides[0];
var layoutSlide = slide.LayoutSlide;
var masterSlide = layoutSlide.MasterSlide;
var masterSlideName = masterSlide.Name;

Console.WriteLine(masterSlideName);
```

## **What a Slide Master Contains**

A master slide is a slide-like object. It implements [IBaseSlide](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/), so it exposes many of the same slide properties used by normal and layout slides. Master-specific members are listed on the [IMasterSlide](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/) API page.

Commonly used master slide members include:

| Member | Purpose |
| --- | --- |
| [Background](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/background/) | Sets the master-level slide background. |
| [Shapes](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/shapes/) | Stores shapes placed on the master, such as logos, picture frames, and shared text. |
| [LayoutSlides](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/layoutslides/) | Stores the layout slides that belong to the master. |
| [ThemeManager](https://reference.aspose.com/slides/net/aspose.slides.theme/imasterthemeable/thememanager/) | Provides access to the master theme APIs. |
| [HeaderFooterManager](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/headerfootermanager/) | Controls headers, footers, dates, and slide numbers for the master and its child layouts. |
| [GetDependingSlides](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/getdependingslides/) | Returns normal slides that depend on the master through their layouts. |

## **Add an Image to a Slide Master**

When you add an image to a master slide, it appears on slides that use layouts from that master. This is useful for logos, watermarks, decorative bands, and other repeated visual elements.

Place `logo.png` alongside `presentation.pptx` in the working directory. This example adds the logo to the first master in an 80-by-80-point frame, 20 points from the top and left edges.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var masterSlide = presentation.Masters[0];
var logoBytes = File.ReadAllBytes("logo.png");
var logoImage = presentation.Images.AddImage(logoBytes);

masterSlide.Shapes.AddPictureFrame(ShapeType.Rectangle, 20, 20, 80, 80, logoImage);

presentation.Save("presentation-with-logo.pptx", SaveFormat.Pptx);
```

For more information about picture frames, see [Picture Frame](/slides/net/picture-frame/).

## **Control the Visibility of Master Graphics**

Use [IBaseSlide.ShowMasterShapes](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/showmastershapes/) to hide inherited master graphics, such as logos or decorative shapes, without deleting them from the master. Set [Slide.ShowMasterShapes](https://reference.aspose.com/slides/net/aspose.slides/slide/showmastershapes/) to `false` on the slide that should omit those graphics and keep it `true` on slides that should display them.

The following self-contained example creates a blue decorative band on a master and two slides that use the same blank layout. The band is visible on the first slide and hidden on the second. No input presentation or image is required.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var masterSlide = presentation.Masters[0];
var layoutSlide = masterSlide.LayoutSlides.GetByType(SlideLayoutType.Blank);
layoutSlide.ShowMasterShapes = true;

var slideHeight = presentation.SlideSize.Size.Height;
var band = masterSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, 60, slideHeight);
band.FillFormat.FillType = FillType.Solid;
band.FillFormat.SolidFillColor.Color = Color.SteelBlue;
band.LineFormat.FillFormat.FillType = FillType.NoFill;

var visibleSlide = presentation.Slides[0];
visibleSlide.LayoutSlide = layoutSlide;
visibleSlide.Shapes.Clear();

var hiddenSlide = presentation.Slides.AddEmptySlide(layoutSlide);

visibleSlide.ShowMasterShapes = true;
hiddenSlide.ShowMasterShapes = false;

presentation.Save("master-graphics.pptx", SaveFormat.Pptx);
```

The example uses the **Blank** layout supplied with a new presentation and removes the initial slide's own placeholders.

### **Choose the Scope of the Setting**

A normal slide uses its master through [ISlide.LayoutSlide](https://reference.aspose.com/slides/net/aspose.slides/islide/layoutslide/) and [ILayoutSlide.MasterSlide](https://reference.aspose.com/slides/net/aspose.slides/ilayoutslide/masterslide/). Setting the property on an individual slide affects only that slide. Setting [LayoutSlide.ShowMasterShapes](https://reference.aspose.com/slides/net/aspose.slides/layoutslide/showmastershapes/) to `false` hides master graphics for slides that use that shared layout, even if their own setting is `true`. To hide graphics on just one slide, change the slide property and leave the shared layout unchanged.

The setting is not supported as a visibility control on the master slide itself. On a master it always returns `false`, and assigning `true` raises `NotSupportedException`. Apply it to a normal slide or a layout instead.

### **Distinguish Graphics from the Background**

| Operation | Effect |
| --- | --- |
| Hide master graphics | Controls the visibility of inherited master shapes without deleting them or changing the slide's own shapes. |
| Change the slide background fill | Changes the background color, gradient, or image. Master graphics are separate shapes and can remain visible over that background. See [Presentation Background](/slides/net/presentation-background/). |
| Delete a shape from the master | Removes the shared source shape, so it is no longer available to any slide using that master. |

## **Work with Placeholders**

Placeholders are normally defined on layout slides. The master slide provides the shared style and theme that those layouts inherit, while each layout decides which placeholders are available and where they are placed.

In PowerPoint, placeholder commands are available in Slide Master view.

![The Insert Placeholder command in PowerPoint Slide Master view](slide-master_5.png)

This example finds or creates a blank layout on the first master, adds a text placeholder to the layout, and appends a slide that uses it. Other slides using the same layout also share the layout change.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var masterSlide = presentation.Masters[0];
var blankLayoutSlide = masterSlide.LayoutSlides.GetByType(SlideLayoutType.Blank);
blankLayoutSlide ??= masterSlide.LayoutSlides.Add(SlideLayoutType.Blank, "Blank");
blankLayoutSlide.PlaceholderManager.AddTextPlaceholder(60, 120, 600, 80);

presentation.Slides.AddEmptySlide(blankLayoutSlide);
presentation.Save("presentation-with-placeholder.pptx", SaveFormat.Pptx);
```

You can also format placeholder shapes that already exist on a master slide. The following example applies a red-to-purple gradient to the first master's title placeholder if one exists.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var masterSlide = presentation.Masters[0];
var titlePlaceholder = FindPlaceholder(masterSlide, PlaceholderType.Title);

if (titlePlaceholder != null)
{
    var redGradientColor = Color.FromArgb(255, 0, 0);
    var purpleGradientColor = Color.FromArgb(128, 0, 128);

    titlePlaceholder.FillFormat.FillType = FillType.Gradient;
    titlePlaceholder.FillFormat.GradientFormat.GradientShape = GradientShape.Linear;
    titlePlaceholder.FillFormat.GradientFormat.GradientStops.Add(0, redGradientColor);
    titlePlaceholder.FillFormat.GradientFormat.GradientStops.Add(255, purpleGradientColor);
}
else
{
    Console.WriteLine("The first master has no title placeholder.");
}

presentation.Save("presentation-title-style.pptx", SaveFormat.Pptx);

static IAutoShape? FindPlaceholder(IMasterSlide masterSlide, PlaceholderType placeholderType)
{
    foreach (var shape in masterSlide.Shapes)
    {
        if (shape is IAutoShape { Placeholder: not null } autoShape && autoShape.Placeholder.Type == placeholderType)
        {
            return autoShape;
        }
    }

    return null;
}
```

![Formatted title placeholder inherited by normal slides](slide-master_8.png)

For more placeholder and text formatting options, see [Set Prompt Text in Placeholder](/slides/net/manage-placeholder/) and [Character Formatting](/slides/net/character-formatting/).

## **Change a Slide Master Background**

A master background is inherited by layouts and slides that do not override it. The following example sets a solid background color for the first master slide:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var masterSlide = presentation.Masters[0];

masterSlide.Background.Type = BackgroundType.OwnBackground;
masterSlide.Background.FillFormat.FillType = FillType.Solid;
masterSlide.Background.FillFormat.SolidFillColor.Color = Color.ForestGreen;

presentation.Save("presentation-master-background.pptx", SaveFormat.Pptx);
```

For related topics, see [Presentation Background](/slides/net/presentation-background/) and [How Slides Inherit a Theme](/slides/net/inspect-presentation-themes/#how-slides-inherit-a-theme).

## **FAQ**

**What is the difference between a slide master and a layout slide?**

A slide master defines shared design settings such as theme, background, common shapes, and text styles. A layout slide belongs to a master slide and defines a specific arrangement of placeholders. A normal slide uses a layout slide, so it inherits from both the layout and the master.

**Should I add placeholders to a master slide or a layout slide?**

In most cases, add placeholders to layout slides. Put shared visual elements and shared formatting on the master slide, then put content placeholders on the layouts that normal slides will use.
