---
title: Manage HTML Export Resources in C++
linktitle: HTML Export Resources
type: docs
weight: 20
url: /cpp/html-export-resources/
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
- C++
- Aspose.Slides
description: "Customize CSS, embed or link fonts, and save images and media separately when exporting PowerPoint presentations to HTML with Aspose.Slides for C++."
---

## **Overview**

By default, HTML export produces a self-contained HTML document with most resources embedded. This is convenient for sharing one file, but it can increase output size. For web publishing, consider external resources, a lower image resolution, and embedding only the fonts your readers may be missing.

The slide container and video examples use different input files, as described below.

- Add custom CSS to the page.
- Embed fonts or save font files separately.
- Choose how external resources and media files are written and referenced.

For basic conversion, slide selection, and image quality settings, see [Convert PowerPoint to HTML and Configure Export Options in C++](/slides/cpp/html-export-options/).

## **Add CSS**

For simple styling, pass a CSS string to [HtmlFormatter::CreateDocumentFormatter](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmlformatter/createdocumentformatter/). This changes the surrounding HTML document while Aspose.Slides continues to render the slide content.

```cpp
#include <DOM/Presentation.h>
#include <Export/HtmlFormatter.h>
#include <Export/HtmlOptions.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto cssRules = u"body { margin: 0; background: #f7f7f7; } .slide { margin: 24px auto; }";
auto formatter = HtmlFormatter::CreateDocumentFormatter(cssRules, true);

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_HtmlFormatter(formatter);

presentation->Save(u"presentation-styled.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

For a custom document header, a linked CSS file, or custom markup around slides and shapes, implement [IHtmlFormattingController](https://reference.aspose.com/slides/cpp/aspose.slides.export/ihtmlformattingcontroller/) and pass it to [HtmlFormatter::CreateCustomFormatter](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmlformatter/createcustomformatter/).

### **Reserve Space for Each Slide**

An absolutely positioned SVG takes up no space in the page flow. To keep a caption beneath each slide, open a container in [WriteSlideStart](https://reference.aspose.com/slides/cpp/aspose.slides.export/ihtmlformattingcontroller/writeslidestart/) and give it the exported slide's width and height. Close the container in [WriteSlideEnd](https://reference.aspose.com/slides/cpp/aspose.slides.export/ihtmlformattingcontroller/writeslideend/) before writing the caption.

Read both dimensions from [get_SlideImageSize](https://reference.aspose.com/slides/cpp/aspose.slides.export/ihtmlgenerator/get_slideimagesize/). [get_SlideImageSizeUnit](https://reference.aspose.com/slides/cpp/aspose.slides.export/ihtmlgenerator/get_slideimagesizeunit/) identifies their unit as an enumeration value, such as [SvgCoordinateUnit::Inch](https://reference.aspose.com/slides/cpp/aspose.slides.export/svgcoordinateunit/). [get_SlideImageSizeUnitCode](https://reference.aspose.com/slides/cpp/aspose.slides.export/ihtmlgenerator/get_slideimagesizeunitcode/) supplies the corresponding CSS suffix, such as `in`. Append it to each value. Assuming pixels or substituting the presentation's dimensions in points can give the container the wrong size.

This example exports `two-slides.pptx`, a presentation with two slides, using the default SVG output. Invariant formatting keeps the CSS decimal separator a period regardless of the current culture.

```cpp
#include <DOM/IShape.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/HtmlFormatter.h>
#include <Export/HtmlOptions.h>
#include <Export/IHtmlFormattingController.h>
#include <Export/IHtmlGenerator.h>
#include <Export/SaveFormat.h>
#include <drawing/size_f.h>
#include <system/globalization/culture_info.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

class SlideContainerController : public IHtmlFormattingController
{
public:
    void WriteDocumentStart(SharedPtr<IHtmlGenerator> generator, SharedPtr<IPresentation>) override
    {
        generator->AddHtml(u"<!doctype html><html><head><title>Slides</title><style>"
            u".slide { position: relative; } .slide > svg { position: absolute; top: 0; left: 0; }"
            u"</style></head><body>");
    }

    void WriteSlideStart(SharedPtr<IHtmlGenerator> generator, SharedPtr<ISlide>) override
    {
        auto size = generator->get_SlideImageSize();
        auto unit = generator->get_SlideImageSizeUnitCode();
        auto culture = Globalization::CultureInfo::get_InvariantCulture();
        auto style = String::Format(culture, u"width:{0}{2};height:{1}{2}", size.get_Width(), size.get_Height(), unit);
        generator->AddHtml(u"<div class='slide' style='" + style + u"'>");
    }

    void WriteSlideEnd(SharedPtr<IHtmlGenerator> generator, SharedPtr<ISlide> slide) override
    {
        generator->AddHtml(String::Format(u"</div><p>Slide {0}</p>", slide->get_SlideNumber()));
    }

    void WriteDocumentEnd(SharedPtr<IHtmlGenerator> generator, SharedPtr<IPresentation>) override
    {
        generator->AddHtml(u"</body></html>");
    }

    void WriteShapeStart(SharedPtr<IHtmlGenerator>, SharedPtr<IShape>) override { }
    void WriteShapeEnd(SharedPtr<IHtmlGenerator>, SharedPtr<IShape>) override { }
};

auto presentation = MakeObject<Presentation>(u"two-slides.pptx");

auto controller = MakeObject<SlideContainerController>();
auto formatter = HtmlFormatter::CreateCustomFormatter(controller);
auto options = MakeObject<HtmlOptions>();
options->set_HtmlFormatter(formatter);

presentation->Save(u"slides.html", SaveFormat::Html, options);

presentation->Dispose();
```

The container reserves space for the slide so the caption and the next slide follow it. The exported SVG keeps its own dimensions. For content that scales with the browser window, see [Create Responsive HTML](/slides/cpp/html-export-options/#create-responsive-html).

![The same two slides overlap with automatic container height and appear above their captions with the height reported by the generator.](slide-container-height.png)

## **Embed Fonts**

If the target environment may not have the presentation fonts installed, embed fonts in the HTML with [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/cpp/aspose.slides.export/embedallfontshtmlcontroller/). Embedding improves visual fidelity but increases output size.

```cpp
#include <DOM/Presentation.h>
#include <Export/EmbedAllFontsHtmlController.h>
#include <Export/HtmlFormatter.h>
#include <Export/HtmlOptions.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto fontNamesToExclude = System::MakeArray<System::String>({ u"Arial" });
auto fontController = System::MakeObject<EmbedAllFontsHtmlController>(fontNamesToExclude);
auto formatter = HtmlFormatter::CreateCustomFormatter(fontController);

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_HtmlFormatter(formatter);

presentation->Save(u"presentation-embedded-fonts.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

This example excludes Arial. Adjust the list to match the fonts used in your presentation. Exclude fonts only when you are confident that the target browsers or systems already provide them. For brand fonts or less common fonts, embedding is usually safer.

## **Link Font Files Instead of Embedding Them**

To reduce the HTML file size, you can write font data to separate font files and add `@font-face` rules to the HTML. The helper reads the first four bytes of each font to choose the file extension. It keeps the original font data and lets the browser detect the format. The helper extends [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/cpp/aspose.slides.export/embedallfontshtmlcontroller/) and overrides [WriteFont](https://reference.aspose.com/slides/cpp/aspose.slides.export/embedallfontshtmlcontroller/writefont/).

The `LinkedFontsHtmlController` class writes each font to disk and adds a matching CSS rule to the HTML.

```cpp
#include <DOM/IFontData.h>
#include <DOM/Presentation.h>
#include <Export/EmbedAllFontsHtmlController.h>
#include <Export/HtmlFormatter.h>
#include <Export/HtmlOptions.h>
#include <Export/IHtmlGenerator.h>
#include <Export/SaveFormat.h>
#include <system/bit_converter.h>
#include <system/environment.h>
#include <system/io/directory.h>
#include <system/io/file.h>
#include <system/io/path.h>
#include <system/uri.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

class LinkedFontsHtmlController : public EmbedAllFontsHtmlController
{
public:
    LinkedFontsHtmlController(
        String fontOutputDirectory,
        String fontUrlPrefix)
        : EmbedAllFontsHtmlController(MakeArray<String>(0)),
          m_fontOutputDirectory(fontOutputDirectory),
          m_fontUrlPrefix(fontUrlPrefix.TrimEnd(u'/') + u"/")
    {
        Directory::CreateDirectory_(m_fontOutputDirectory);
    }

    void WriteFont(
        SharedPtr<IHtmlGenerator> generator,
        SharedPtr<IFontData> originalFont,
        SharedPtr<IFontData> substitutedFont,
        String fontStyle,
        String fontWeight,
        ArrayPtr<uint8_t> fontData) override
    {
        auto font = substitutedFont == nullptr ? originalFont : substitutedFont;
        auto safeFontName = MakeSafeFileName(font->get_FontName());
        auto safeFontStyle = String::IsNullOrWhiteSpace(fontStyle) ? u"normal" : fontStyle;
        auto safeFontWeight = String::IsNullOrWhiteSpace(fontWeight) ? u"normal" : fontWeight;
        auto extension = GetFontExtension(fontData);
        auto fontFileName = String::Format(u"{0}-{1}-{2}{3}", safeFontName, safeFontStyle, safeFontWeight, extension);
        auto fontFilePath = Path::Combine(m_fontOutputDirectory, fontFileName);

        File::WriteAllBytes(fontFilePath, fontData);

        auto fontUrl = m_fontUrlPrefix + Uri::EscapeDataString(fontFileName);
        auto fontFamily = font->get_FontName().Replace(u"\\", u"\\\\").Replace(u"'", u"\\'");

        generator->AddHtml(u"<style>");
        generator->AddHtml(u"@font-face {");
        generator->AddHtml(String::Format(u"font-family: '{0}';", fontFamily));
        generator->AddHtml(String::Format(u"font-style: {0};", safeFontStyle));
        generator->AddHtml(String::Format(u"font-weight: {0};", safeFontWeight));
        generator->AddHtml(String::Format(u"src: url('{0}');", fontUrl));
        generator->AddHtml(u"}");
        generator->AddHtml(u"</style>");
    }

private:
    String m_fontOutputDirectory;
    String m_fontUrlPrefix;

    static String GetFontExtension(const ArrayPtr<uint8_t>& fontData)
    {
        auto signature = fontData->get_Length() >= 4 ? BitConverter::ToString(fontData, 0, 4) : u"";

        if (signature == u"00-01-00-00") return u".ttf";
        if (signature == u"4F-54-54-4F") return u".otf";
        if (signature == u"77-4F-46-46") return u".woff";
        if (signature == u"77-4F-46-32") return u".woff2";

        return u".bin";
    }

    String MakeSafeFileName(String fileName)
    {
        auto invalidCharacters = Path::GetInvalidFileNameChars();
        auto safeCharacters = fileName.ToCharArray();

        for (auto characterIndex = 0; characterIndex < safeCharacters->get_Length(); characterIndex++)
        {
            if (Array<int16_t>::IndexOf(invalidCharacters, safeCharacters[characterIndex]) >= 0)
            {
                safeCharacters[characterIndex] = u'_';
            }
        }

        return String(safeCharacters);
    }
};

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

auto outputDirectory = Path::Combine(Environment::get_CurrentDirectory(), u"html-output");
auto fontsDirectory = Path::Combine(outputDirectory, u"fonts");
Directory::CreateDirectory_(outputDirectory);

auto fontController = MakeObject<LinkedFontsHtmlController>(fontsDirectory, u"fonts");
auto formatter = HtmlFormatter::CreateCustomFormatter(fontController);

auto htmlOptions = MakeObject<HtmlOptions>();
htmlOptions->set_HtmlFormatter(formatter);

auto htmlFilePath = Path::Combine(outputDirectory, u"presentation.html");
presentation->Save(htmlFilePath, SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

In this example, font files are saved to `html-output/fonts`, and the HTML references them with URLs such as `fonts/Georgia-normal-normal.ttf` or `fonts/BrandFont-normal-400.woff`. If the HTML file and fonts are deployed to another location, choose `fontUrlPrefix` so that it matches the deployed URL path.

## **Save Resources Externally**

Self-contained HTML is easy to move around, but embedded Base64 resources can make the file large. If your application needs external image files, implement [ILinkEmbedController](https://reference.aspose.com/slides/cpp/aspose.slides.export/ilinkembedcontroller/) and pass it to the [HtmlOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/htmloptions/) constructor.

When you save resources separately, specify where to write the files and how the browser will find them.

- The file system output path, where your application writes generated images, fonts, audio, or video.
- The URL path the browser uses to load those files from the HTML page.

For a full image-linking implementation, see [Export Presentations to HTML with Externally Linked Images](/slides/cpp/exporting-presentations-to-html-with-externally-linked-images/).

## **Export Media Files**

[VideoPlayerHtmlController](https://reference.aspose.com/slides/cpp/aspose.slides.export/videoplayerhtmlcontroller/) exports video and audio files and writes HTML that can play them in a browser. Its constructor takes:

- `path`: the directory where generated media files will be written.
- `fileName`: the HTML file name being generated.
- `baseUri`: the base URI for media resources.

The controller can write a relative file name such as `video0.mp4` in the HTML. Save the HTML page and the media files in the same directory so the browser can resolve these links. If you publish the media in a separate directory such as `html-output/media`, check the generated links and update relative paths to include `media/` where needed.

Place `intro.mp4` in the working directory. This example creates a presentation with a video frame and saves the HTML page and its video as separate files in `html-output`.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/IVideoCollection.h>
#include <DOM/Presentation.h>
#include <Export/HtmlFormatter.h>
#include <Export/HtmlOptions.h>
#include <Export/SVGOptions.h>
#include <Export/SaveFormat.h>
#include <Export/SlideImageFormat.h>
#include <Export/VideoPlayerHtmlController.h>
#include <LoadingStreamBehavior.h>
#include <system/environment.h>
#include <system/io/directory.h>
#include <system/io/file_access.h>
#include <system/io/file_mode.h>
#include <system/io/file_stream.h>
#include <system/io/path.h>
#include <system/uri.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto outputDirectory = Path::Combine(Environment::get_CurrentDirectory(), u"html-output");
Directory::CreateDirectory_(outputDirectory);

auto htmlFileName = u"presentation.html";
auto mediaBaseUri = MakeObject<Uri>(outputDirectory + Path::DirectorySeparatorChar)->get_AbsoluteUri();

auto presentation = MakeObject<Presentation>();
auto videoStream = MakeObject<FileStream>(u"intro.mp4", FileMode::Open, FileAccess::Read);

auto video = presentation->get_Videos()->AddVideo(videoStream, LoadingStreamBehavior::ReadStreamAndRelease);
auto slide = presentation->get_Slide(0);
slide->get_Shapes()->AddVideoFrame(20.0f, 20.0f, 480.0f, 270.0f, video);

auto controller = MakeObject<VideoPlayerHtmlController>(outputDirectory, htmlFileName, mediaBaseUri);
auto formatter = HtmlFormatter::CreateCustomFormatter(controller);
auto svgOptions = MakeObject<SVGOptions>(controller);
auto slideImageFormat = SlideImageFormat::Svg(svgOptions);

auto htmlOptions = MakeObject<HtmlOptions>(controller);
htmlOptions->set_HtmlFormatter(formatter);
htmlOptions->set_SlideImageFormat(slideImageFormat);

auto htmlFilePath = Path::Combine(outputDirectory, htmlFileName);
presentation->Save(htmlFilePath, SaveFormat::Html, htmlOptions);

videoStream->Dispose();
presentation->Dispose();
```

Use output directories that are unique per export job, especially in server applications. Shared output paths can cause files from different conversions to overwrite each other.

## **Performance and Resource Management**

HTML conversion is a rendering operation, so processing time and memory use depend on slide count, image resolution, fonts, effects, charts, and embedded media. Higher DPI values passed to [set_PicturesCompression](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_picturescompression/), embedded fonts, SVG output, and retained cropped image areas can improve fidelity but usually increase output size.

For batch conversion:

- Dispose every [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) instance promptly.
- Use separate output directories for separate jobs.
- Avoid embedding common fonts unless fidelity requires it.
- Lower image DPI when the HTML is for preview or thumbnails.
- Keep the source presentation, generated HTML, and external resources together until deployment paths are final.

## **FAQ**

**Why is the generated HTML file large?**

The default export can embed resources directly in the HTML. Embedded fonts, high-DPI images, media, SVG content, and retained cropped image areas also increase size. Use external resources, exclude common fonts from embedding, and pass a lower DPI value to [set_PicturesCompression](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_picturescompression/) when smaller output is more important than maximum fidelity.

**Why can font sizes look different in the exported HTML?**

PowerPoint measures font sizes in points (72 per inch), while HTML can express them in CSS pixels (96 per inch). Check the units first. For example, 24 CSS pixels equal 18 pt. A small difference such as 17.999819 pt instead of 18 pt can result from rounding during conversion.

**How should I choose baseUri for media export?**

Choose `baseUri` from the browser's point of view and pass it as an absolute URI. For local preview, you can derive it from the output directory with `MakeObject<Uri>(outputDirectory + Path::DirectorySeparatorChar)->get_AbsoluteUri()`. For deployment, use the absolute URL of the published media directory. If the generated HTML uses relative file names, make sure they resolve from the published HTML page.
