---
title: Manage HTML Export Resources in .NET
linktitle: HTML Export Resources
type: docs
weight: 20
url: /net/html-export-resources/
keywords:
- PowerPoint to HTML
- PPT to HTML
- PPTX to HTML
- HTML export resources
- custom CSS
- embed fonts
- link fonts
- WOFF
- external images
- export media
- .NET
- C#
- Aspose.Slides
description: "Customize CSS, embed or link fonts, and save images and media separately when exporting PowerPoint presentations to HTML with Aspose.Slides for .NET."
---

## **Overview**

By default, HTML export produces a self-contained HTML document with most resources embedded. This is convenient for sharing one file, but it can increase output size. For web publishing, consider external resources, a lower image resolution, and embedding only the fonts your readers may be missing.

The slide container and video examples use different input files, as described below.

- Add custom CSS to the page.
- Embed fonts or save font files separately.
- Choose how external resources and media files are written and referenced.

For basic conversion, slide selection, and image quality settings, see [Convert PowerPoint to HTML and Configure Export Options in .NET](/slides/net/html-export-options/).

## **Add CSS**

For simple styling, pass a CSS string to [HtmlFormatter.CreateDocumentFormatter](https://reference.aspose.com/slides/net/aspose.slides.export/htmlformatter/createdocumentformatter/). This changes the surrounding HTML document while Aspose.Slides continues to render the slide content.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var cssRules = "body { margin: 0; background: #f7f7f7; } .slide { margin: 24px auto; }";
var formatter = HtmlFormatter.CreateDocumentFormatter(cssRules, true);

var htmlOptions = new HtmlOptions
{
    HtmlFormatter = formatter
};

presentation.Save("presentation-styled.html", SaveFormat.Html, htmlOptions);
```

For a custom document header, a linked CSS file, or custom markup around slides and shapes, implement [IHtmlFormattingController](https://reference.aspose.com/slides/net/aspose.slides.export/ihtmlformattingcontroller/) and pass it to [HtmlFormatter.CreateCustomFormatter](https://reference.aspose.com/slides/net/aspose.slides.export/htmlformatter/createcustomformatter/).

### **Reserve Space for Each Slide**

An absolutely positioned SVG takes up no space in the page flow. To keep a caption beneath each slide, open a container in [WriteSlideStart](https://reference.aspose.com/slides/net/aspose.slides.export/ihtmlformattingcontroller/writeslidestart/) and give it the exported slide's width and height. Close the container in [WriteSlideEnd](https://reference.aspose.com/slides/net/aspose.slides.export/ihtmlformattingcontroller/writeslideend/) before writing the caption.

Read both dimensions from [SlideImageSize](https://reference.aspose.com/slides/net/aspose.slides.export/ihtmlgenerator/slideimagesize/). [SlideImageSizeUnit](https://reference.aspose.com/slides/net/aspose.slides.export/ihtmlgenerator/slideimagesizeunit/) identifies their unit as an enumeration value, such as [SvgCoordinateUnit.Inch](https://reference.aspose.com/slides/net/aspose.slides.export/svgcoordinateunit/). [SlideImageSizeUnitCode](https://reference.aspose.com/slides/net/aspose.slides.export/ihtmlgenerator/slideimagesizeunitcode/) supplies the corresponding CSS suffix, such as `in`. Append it to each value. Assuming pixels or substituting the presentation's dimensions in points can give the container the wrong size.

This example exports `two-slides.pptx`, a presentation with two slides, using the default SVG output. Invariant formatting keeps the CSS decimal separator a period regardless of the current culture.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("two-slides.pptx");

var options = new HtmlOptions
{
    HtmlFormatter = HtmlFormatter.CreateCustomFormatter(new SlideContainerController())
};

presentation.Save("slides.html", SaveFormat.Html, options);

class SlideContainerController : IHtmlFormattingController
{
    public void WriteDocumentStart(IHtmlGenerator generator, IPresentation presentation)
    {
        generator.AddHtml("<!doctype html><html><head><title>Slides</title><style>" +
            ".slide { position: relative; } .slide > svg { position: absolute; top: 0; left: 0; }" +
            "</style></head><body>");
    }

    public void WriteSlideStart(IHtmlGenerator generator, ISlide slide)
    {
        var size = generator.SlideImageSize;
        var unit = generator.SlideImageSizeUnitCode;
        var style = FormattableString.Invariant($"width:{size.Width}{unit};height:{size.Height}{unit}");
        generator.AddHtml($"<div class='slide' style='{style}'>");
    }

    public void WriteSlideEnd(IHtmlGenerator generator, ISlide slide)
    {
        generator.AddHtml($"</div><p>Slide {slide.SlideNumber}</p>");
    }

    public void WriteDocumentEnd(IHtmlGenerator generator, IPresentation presentation) => generator.AddHtml("</body></html>");
    public void WriteShapeStart(IHtmlGenerator generator, IShape shape) { }
    public void WriteShapeEnd(IHtmlGenerator generator, IShape shape) { }
}
```

The container reserves space for the slide so the caption and the next slide follow it. The exported SVG keeps its own dimensions. For content that scales with the browser window, see [Create Responsive HTML](/slides/net/html-export-options/#create-responsive-html).

![The same two slides overlap with automatic container height and appear above their captions with the height reported by the generator.](slide-container-height.png)

## **Embed Fonts**

If the target environment may not have the presentation fonts installed, embed fonts in the HTML with [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/net/aspose.slides.export/embedallfontshtmlcontroller/). Embedding improves visual fidelity but increases output size.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

string[] fontNamesToExclude = { "Arial" };
var fontController = new EmbedAllFontsHtmlController(fontNamesToExclude);
var formatter = HtmlFormatter.CreateCustomFormatter(fontController);

var htmlOptions = new HtmlOptions
{
    HtmlFormatter = formatter
};

presentation.Save("presentation-embedded-fonts.html", SaveFormat.Html, htmlOptions);
```

This example excludes Arial. Adjust the list to match the fonts used in your presentation. Exclude fonts only when you are confident that the target browsers or systems already provide them. For brand fonts or less common fonts, embedding is usually safer.

## **Link Font Files Instead of Embedding Them**

To reduce the HTML file size, you can write font data to separate font files and add `@font-face` rules to the HTML. The helper reads the first four bytes of each font to choose the file extension. It keeps the original font data and lets the browser detect the format. The helper extends [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/net/aspose.slides.export/embedallfontshtmlcontroller/) and overrides [WriteFont](https://reference.aspose.com/slides/net/aspose.slides.export/embedallfontshtmlcontroller/writefont/).

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

var outputDirectory = Path.Combine(Environment.CurrentDirectory, "html-output");
var fontsDirectory = Path.Combine(outputDirectory, "fonts");
Directory.CreateDirectory(outputDirectory);

var fontController = new LinkedFontsHtmlController(fontsDirectory, "fonts");
var formatter = HtmlFormatter.CreateCustomFormatter(fontController);

var htmlOptions = new HtmlOptions
{
    HtmlFormatter = formatter
};

var htmlFilePath = Path.Combine(outputDirectory, "presentation.html");
presentation.Save(htmlFilePath, SaveFormat.Html, htmlOptions);
```

Save the following class as `LinkedFontsHtmlController.cs` in the same project as the preceding example. It writes each font to disk and adds a matching CSS rule to the HTML.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

public sealed class LinkedFontsHtmlController : EmbedAllFontsHtmlController
{
    private readonly string _fontOutputDirectory;
    private readonly string _fontUrlPrefix;

    public LinkedFontsHtmlController(
        string fontOutputDirectory,
        string fontUrlPrefix)
        : base(Array.Empty<string>())
    {
        _fontOutputDirectory = fontOutputDirectory;
        _fontUrlPrefix = fontUrlPrefix.TrimEnd('/') + "/";

        Directory.CreateDirectory(_fontOutputDirectory);
    }

    public override void WriteFont(
        IHtmlGenerator generator,
        IFontData originalFont,
        IFontData substitutedFont,
        string fontStyle,
        string fontWeight,
        byte[] fontData)
    {
        var font = substitutedFont ?? originalFont;
        var safeFontName = MakeSafeFileName(font.FontName);
        var safeFontStyle = string.IsNullOrWhiteSpace(fontStyle) ? "normal" : fontStyle;
        var safeFontWeight = string.IsNullOrWhiteSpace(fontWeight) ? "normal" : fontWeight;
        var signature = fontData.Length >= 4 ? BitConverter.ToString(fontData, 0, 4) : "";
        var extension = signature switch
        {
            "00-01-00-00" => ".ttf",
            "4F-54-54-4F" => ".otf",
            "77-4F-46-46" => ".woff",
            "77-4F-46-32" => ".woff2",
            _ => ".bin"
        };
        var fontFileName = $"{safeFontName}-{safeFontStyle}-{safeFontWeight}{extension}";
        var fontFilePath = Path.Combine(_fontOutputDirectory, fontFileName);

        File.WriteAllBytes(fontFilePath, fontData);

        var fontUrl = _fontUrlPrefix + Uri.EscapeDataString(fontFileName);
        var fontFamily = font.FontName.Replace("\\", "\\\\").Replace("'", "\\'");

        generator.AddHtml("<style>");
        generator.AddHtml("@font-face {");
        generator.AddHtml($"font-family: '{fontFamily}';");
        generator.AddHtml($"font-style: {safeFontStyle};");
        generator.AddHtml($"font-weight: {safeFontWeight};");
        generator.AddHtml($"src: url('{fontUrl}');");
        generator.AddHtml("}");
        generator.AddHtml("</style>");
    }

    private static string MakeSafeFileName(string fileName)
    {
        var invalidCharacters = Path.GetInvalidFileNameChars();
        var safeCharacters = fileName.ToCharArray();

        for (var characterIndex = 0; characterIndex < safeCharacters.Length; characterIndex++)
        {
            if (Array.IndexOf(invalidCharacters, safeCharacters[characterIndex]) >= 0)
            {
                safeCharacters[characterIndex] = '_';
            }
        }

        return new string(safeCharacters);
    }
}
```

In this example, font files are saved to `html-output/fonts`, and the HTML references them with URLs such as `fonts/Georgia-normal-normal.ttf` or `fonts/BrandFont-normal-400.woff`. If the HTML file and fonts are deployed to another location, choose `fontUrlPrefix` so that it matches the deployed URL path.

## **Save Resources Externally**

Self-contained HTML is easy to move around, but embedded Base64 resources can make the file large. If your application needs external image files, implement [ILinkEmbedController](https://reference.aspose.com/slides/net/aspose.slides.export/ilinkembedcontroller/) and pass it to the [HtmlOptions](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/htmloptions/) constructor.

When you save resources separately, specify where to write the files and how the browser will find them.

- The file system output path, where your application writes generated images, fonts, audio, or video.
- The URL path the browser uses to load those files from the HTML page.

For a full image-linking implementation, see [Export Presentations to HTML with Externally Linked Images](/slides/net/exporting-presentations-to-html-with-externally-linked-images/).

## **Export Media Files**

[VideoPlayerHtmlController](https://reference.aspose.com/slides/net/aspose.slides.export/videoplayerhtmlcontroller/) exports video and audio files and writes HTML that can play them in a browser. Its constructor takes:

- `path`: the directory where generated media files will be written.
- `fileName`: the HTML file name being generated.
- `baseUri`: the base URI for media resources.

The controller can write a relative file name such as `video0.mp4` in the HTML. Save the HTML page and the media files in the same directory so the browser can resolve these links. If you publish the media in a separate directory such as `html-output/media`, check the generated links and update relative paths to include `media/` where needed.

Place `intro.mp4` in the working directory. This example creates a presentation with a video frame and saves the HTML page and its video as separate files in `html-output`.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

var outputDirectory = Path.Combine(Environment.CurrentDirectory, "html-output");
Directory.CreateDirectory(outputDirectory);

var htmlFileName = "presentation.html";
var mediaBaseUri = new Uri(outputDirectory + Path.DirectorySeparatorChar).AbsoluteUri;

using var presentation = new Presentation();
using var videoStream = new FileStream("intro.mp4", FileMode.Open, FileAccess.Read);

var video = presentation.Videos.AddVideo(videoStream, LoadingStreamBehavior.ReadStreamAndRelease);
var slide = presentation.Slides[0];
slide.Shapes.AddVideoFrame(20, 20, 480, 270, video);

var controller = new VideoPlayerHtmlController(outputDirectory, htmlFileName, mediaBaseUri);
var formatter = HtmlFormatter.CreateCustomFormatter(controller);
var svgOptions = new SVGOptions(controller);
var slideImageFormat = SlideImageFormat.Svg(svgOptions);

var htmlOptions = new HtmlOptions(controller)
{
    HtmlFormatter = formatter,
    SlideImageFormat = slideImageFormat
};

var htmlFilePath = Path.Combine(outputDirectory, htmlFileName);
presentation.Save(htmlFilePath, SaveFormat.Html, htmlOptions);
```

Use output directories that are unique per export job, especially in server applications. Shared output paths can cause files from different conversions to overwrite each other.

## **Performance and Resource Management**

HTML conversion is a rendering operation, so processing time and memory use depend on slide count, image resolution, fonts, effects, charts, and embedded media. Higher [PicturesCompression](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/picturescompression/) DPI values, embedded fonts, SVG output, and retained cropped image areas can improve fidelity but usually increase output size.

For batch conversion:

- Dispose every [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) instance promptly.
- Use separate output directories for separate jobs.
- Avoid embedding common fonts unless fidelity requires it.
- Lower image DPI when the HTML is for preview or thumbnails.
- Keep the source presentation, generated HTML, and external resources together until deployment paths are final.

## **FAQ**

**Why is the generated HTML file large?**

The default export can embed resources directly in the HTML. Embedded fonts, high-DPI images, media, SVG content, and retained cropped image areas also increase size. Use external resources, exclude common fonts from embedding, and lower [PicturesCompression](https://reference.aspose.com/slides/net/aspose.slides.export/htmloptions/picturescompression/) when smaller output is more important than maximum fidelity.

**Why can font sizes look different in the exported HTML?**

PowerPoint measures font sizes in points (72 per inch), while HTML can express them in CSS pixels (96 per inch). Check the units first. For example, 24 CSS pixels equal 18 pt. A small difference such as 17.999819 pt instead of 18 pt can result from rounding during conversion.

**How should I choose baseUri for media export?**

Choose `baseUri` from the browser's point of view and pass it as an absolute URI. For local preview, you can derive it from the output directory with `new Uri(outputDirectory + Path.DirectorySeparatorChar).AbsoluteUri`. For deployment, use the absolute URL of the published media directory. If the generated HTML uses relative file names, make sure they resolve from the published HTML page.
