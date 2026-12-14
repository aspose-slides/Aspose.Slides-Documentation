---
title: Add Rectangles to Presentations in .NET
linktitle: Rectangle
type: docs
weight: 80
url: /net/rectangle/
keywords:
- add rectangle
- create rectangle
- rectangle shape
- simple rectangle
- formatted rectangle
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Boost your PowerPoint presentations by adding rectangles with Aspose.Slides for .NET—easily design and modify shapes programmatically."
---

## **Overview**

This article shows how to add rectangle shapes to PowerPoint slides by using Aspose.Slides. It covers creating a simple rectangle, creating a formatted rectangle, and saving the updated presentation as a PPTX file.

You will also see how to apply basic rectangle formatting, such as a solid fill color, line color, and line width. In addition, the article’s FAQ points to related rectangle tasks, including rounded corners, picture fills, visual effects, hyperlinks, shape locks, export options, and effective properties.

## **Create a Simple Rectangle**
Like previous topics, this one is also about adding a shape and this time the shape we will discuss about is Rectangle. In this topic, we have described that how developers can add simple or formatted rectangles to their slides using Aspose.Slides for .NET . To add a simple rectangle to a selected slide of the presentation, please follow the steps below:

1. Create an instance of [Presentation ](https://reference.aspose.com/slides/net/aspose.slides/presentation)class.
1. Obtain the reference of a slide by using its Index.
1. Add an IAutoShape of Rectangle type using AddAutoShape method exposed by IShapes object.
1. Write the modified presentation as a PPTX file.

In the example given below, we have added a simple rectangle to the first slide of the presentation.

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

// Instantiate Prseetation class that represents the PPTX
using (Presentation pres = new Presentation())
{

    // Get the first slide
    ISlide sld = pres.Slides[0];

    // Add autoshape of rectangle type
    sld.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 150, 150, 50);

    //Write the PPTX file to disk
    pres.Save("RectShp1_out.pptx", SaveFormat.Pptx);
}
```


## **Create a Formatted Rectangle**
To add a formatted rectangle to a slide, please follow the steps below:

1. Create an instance of [Presentation ](https://reference.aspose.com/slides/net/aspose.slides/presentation)class.
1. Obtain the reference of a slide by using its Index.
1. Add an IAutoShape of Rectangle type using AddAutoShape method exposed by IShapes object.
1. Set the Fill Type of the Rectangle to Solid.
1. Set the Color of the Rectangle using SolidFillColor.Color property as exposed by FillFormat object associated with the IShape object.
1. Set the Color of the lines of the Rectangle.
1. Set the Width of the lines of the Rectangle.
1. Write the modified presentation as PPTX file.
   The above steps are implemented in the example given below.

```c#
using System.Drawing;
using Aspose.Slides;

// Instantiate Prseetation class that represents the PPTX
using (Presentation pres = new Presentation())
{

    // Get the first slide
    ISlide sld = pres.Slides[0];

    // Add autoshape of rectangle type
    IShape shp = sld.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 150, 150, 50);

    // Apply some formatting to rectangle shape
    shp.FillFormat.FillType = FillType.Solid;
    shp.FillFormat.SolidFillColor.Color = Color.Chocolate;

    // Apply some formatting to the line of rectangle
    shp.LineFormat.FillFormat.FillType = FillType.Solid;
    shp.LineFormat.FillFormat.SolidFillColor.Color = Color.Black;
    shp.LineFormat.Width = 5;

    //Write the PPTX file to disk
    pres.Save("RectShp2_out.pptx", Aspose.Slides.Export.SaveFormat.Pptx);
}
```

## **FAQ**

### How do I add a rectangle with rounded corners?

Use the rounded-corner [shape type](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) and adjust the corner radius in the shape’s properties; rounding can also be applied per corner via geometry adjustments.

### How do I fill a rectangle with an image (texture)?

Select the picture [fill type](https://reference.aspose.com/slides/net/aspose.slides/filltype/), provide the image source, and configure [stretching/tiling modes](https://reference.aspose.com/slides/net/aspose.slides/picturefillmode/).

### Can a rectangle have shadow and glow?

Yes. [Outer/inner shadow, glow, and soft edges](/slides/net/shape-effect/) are available with adjustable parameters.

### Can I turn a rectangle into a button with a hyperlink?

Yes. [Assign a hyperlink](/slides/net/create-and-format-hyperlinks/) to the shape click (jump to a slide, file, web address, or e-mail).

### How can I protect a rectangle from moving and changes?

[Use shape locks](/slides/net/applying-protection-to-presentation/): you can forbid moving, resizing, selection, or text editing to preserve the layout.

### Can I convert a rectangle to a raster image or SVG?

Yes. You can [render the shape](http://reference.aspose.com/slides/net/aspose.slides/shape/getimage/) to an image with a specified size/scale or [export it as SVG](https://reference.aspose.com/slides/net/aspose.slides/shape/writeassvg/) for vector use.

### How do I quickly get the actual (effective) properties of a rectangle considering theme and inheritance?

[Use the shape’s effective properties](/slides/net/shape-effective-properties/): the API returns computed values that account for theme styles, layout, and local settings, simplifying formatting analysis.
