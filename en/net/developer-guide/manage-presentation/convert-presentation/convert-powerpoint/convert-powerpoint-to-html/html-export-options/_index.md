---
title: Convert PowerPoint to HTML and Configure Export Options in .NET
linktitle: HTML Conversion and Export Options
type: docs
weight: 10
url: /net/html-export-options/
keywords:
- PowerPoint to HTML
- PPT to HTML
- PPTX to HTML
- HTML export options
- selected slides
- responsive HTML
- SVG
- speaker notes
- comments
- image quality
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Convert PowerPoint presentations or selected slides to HTML in .NET. Configure responsive layouts, SVG, speaker notes, comments, image quality, and cropping."
---

## **Overview**

Aspose.Slides for .NET can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) object and call [Save](https://reference.aspose.com/slides/net/aspose.slides/presentation/save/) with [SaveFormat.Html](https://reference.aspose.com/slides/net/aspose.slides.export/saveformat/). Use [HtmlOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.

To customize CSS, embed fonts, or save images and media separately, see [Manage HTML Export Resources in .NET](/slides/net/html-export-resources/).

## **Convert a Presentation to HTML**

To export a presentation to HTML, load it with [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) and save it with [SaveFormat.Html](https://reference.aspose.com/slides/net/aspose.slides.export/saveformat/).

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

presentation.Save("presentation.html", SaveFormat.Html);
```

This example writes one HTML file. The `using` declaration releases the presentation’s file handles and rendering resources when the object goes out of scope.

## **Use HtmlOptions**

[HtmlOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/) is the main configuration class for HTML export. Common settings include:

- [SlidesLayoutOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/slideslayoutoptions/): adds notes, comments, handouts, or other layout information.
- [HtmlFormatter](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/htmlformatter/): changes the HTML document structure or delegates formatting to a controller.
- [SlideImageFormat](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/slideimageformat/): changes how slides are represented, for example as SVG.
- [PicturesCompression](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/picturescompression/): controls image DPI and output size.
- [DeletePicturesCroppedAreas](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/deletepicturescroppedareas/): keeps or removes cropped image data.
- [SvgResponsiveLayout](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/svgresponsivelayout/): makes exported SVG content adapt to its container.
- [ShowHiddenSlides](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/showhiddenslides/): includes hidden slides when required.

You can combine these settings in a single HTML export.

## **Convert Selected Slides to HTML**

The [Presentation.Save](https://reference.aspose.com/slides/net/aspose.slides/presentation/save/) overload accepts slide numbers starting at 1. The loop adds 1 to each zero-based index and saves each slide to a separate HTML file.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var slideCount = presentation.Slides.Count;

for (var slideIndex = 0; slideIndex < slideCount; slideIndex++)
{
    var slideNumber = slideIndex + 1;
    var slideNumbers = new[] { slideNumber };
    var htmlFileName = $"slide-{slideNumber}.html";

    presentation.Save(htmlFileName, slideNumbers, SaveFormat.Html);
}
```

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/) instance and pass it to each [Save](https://reference.aspose.com/slides/net/aspose.slides/presentation/save/) call.

## **Create Responsive HTML**

[ResponsiveHtmlController](https://reference.aspose.com/slides/net/aspose.slides.export/responsivehtmlcontroller/) works with [HtmlFormatter](https://reference.aspose.com/slides/net/aspose.slides.export/htmlformatter/) to make the exported page adapt to the width of the browser window.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var controller = new ResponsiveHtmlController();
var formatter = HtmlFormatter.CreateCustomFormatter(controller);

var htmlOptions = new HtmlOptions
{
    HtmlFormatter = formatter
};

presentation.Save("presentation-responsive.html", SaveFormat.Html, htmlOptions);
```

To make SVG slide content scale with its container, set [SvgResponsiveLayout](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/svgresponsivelayout/) on [HtmlOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/).

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var htmlOptions = new HtmlOptions
{
    SvgResponsiveLayout = true
};

presentation.Save("presentation-svg-responsive.html", SaveFormat.Html, htmlOptions);
```

## **Include Speaker Notes and Comments**

Use [NotesCommentsLayoutingOptions](https://reference.aspose.com/slides/net/aspose.slides.export/notescommentslayoutingoptions/) through [HtmlOptions.SlidesLayoutOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/slideslayoutoptions/) to include speaker notes or comments. Notes and comments are hidden by default unless you choose their positions.

The source slide has speaker notes.

![Slide with speaker notes in PowerPoint](slide_with_notes.png)

Setting [NotesPosition](https://reference.aspose.com/slides/net/aspose.slides.export/notescommentslayoutingoptions/notesposition/) to [BottomFull](https://reference.aspose.com/slides/net/aspose.slides.export/notespositions/) places the full speaker notes below each slide.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var layoutOptions = new NotesCommentsLayoutingOptions
{
    NotesPosition = NotesPositions.BottomFull
};

var htmlOptions = new HtmlOptions
{
    SlidesLayoutOptions = layoutOptions
};

presentation.Save("presentation-with-notes.html", SaveFormat.Html, htmlOptions);
```

The notes appear beneath the slide in the exported HTML.

![HTML output with the slide and speaker notes](HTML_with_notes.png)

To export comments, set [CommentsPosition](https://reference.aspose.com/slides/net/aspose.slides.export/notescommentslayoutingoptions/commentsposition/), for example to [CommentsPositions.Right](https://reference.aspose.com/slides/net/aspose.slides.export/commentspositions/) or [CommentsPositions.Bottom](https://reference.aspose.com/slides/net/aspose.slides.export/commentspositions/). If you need only comments, omit [NotesPosition](https://reference.aspose.com/slides/net/aspose.slides.export/notescommentslayoutingoptions/notesposition/). If you need both notes and comments, set both properties.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Set [PicturesCompression](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/picturescompression/) to a value from [PicturesCompression](https://reference.aspose.com/slides/net/aspose.slides.export/picturescompression/) when you need higher image quality.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var htmlOptions = new HtmlOptions
{
    PicturesCompression = PicturesCompression.Dpi150
};

presentation.Save("presentation-dpi-150.html", SaveFormat.Html, htmlOptions);
```

HTML export may discard the cropped portions of images. Set [DeletePicturesCroppedAreas](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/deletepicturescroppedareas/) to `false` to retain them if users need to inspect or recover them later. Retaining this data can increase the file size.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var htmlOptions = new HtmlOptions
{
    DeletePicturesCroppedAreas = false
};

presentation.Save("presentation-with-cropped-areas.html", SaveFormat.Html, htmlOptions);
```

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/net/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed on one thread. For parallel work, create an independent instance per thread or process.

**Can I include hidden slides?**

Yes. Set `ShowHiddenSlides = true` on [HtmlOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/) when hidden slides must be exported.
