---
title: Manage HTML Export Resources on Android
linktitle: HTML Export Resources
type: docs
weight: 20
url: /androidjava/html-export-resources/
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
- Android
- Java
- Aspose.Slides
description: "Customize CSS, embed or link fonts, and save images and media separately when exporting PowerPoint presentations to HTML with Aspose.Slides for Android via Java."
---

## **Overview**

By default, HTML export produces a self-contained HTML document with most resources embedded. This is convenient for sharing one file, but it can increase output size. For web publishing, consider external resources, a lower image resolution, and embedding only the fonts your readers may be missing.

The slide container and video examples use different input files, as described below.

- Add custom CSS to the page.
- Embed fonts or save font files separately.
- Choose how external resources and media files are written and referenced.

For basic conversion, slide selection, and image quality settings, see [Convert PowerPoint to HTML and Configure Export Options on Android](/slides/androidjava/html-export-options/).

## **Add CSS**

For simple styling, pass a CSS string to [HtmlFormatter.createDocumentFormatter](https://reference.aspose.com/slides/androidjava/com.aspose.slides/htmlformatter/#createDocumentFormatter-java.lang.String-boolean-). This changes the surrounding HTML document while Aspose.Slides continues to render the slide content.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    String cssRules = "body { margin: 0; background: #f7f7f7; } .slide { margin: 24px auto; }";
    HtmlFormatter formatter = HtmlFormatter.createDocumentFormatter(cssRules, true);

    HtmlOptions htmlOptions = new HtmlOptions();
    htmlOptions.setHtmlFormatter(formatter);

    presentation.save("presentation-styled.html", SaveFormat.Html, htmlOptions);
} finally {
    presentation.dispose();
}
```

For a custom document header, a linked CSS file, or custom markup around slides and shapes, implement [IHtmlFormattingController](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ihtmlformattingcontroller/) and pass it to [HtmlFormatter.createCustomFormatter](https://reference.aspose.com/slides/androidjava/com.aspose.slides/htmlformatter/#createCustomFormatter-com.aspose.slides.IHtmlFormattingController-).

### **Reserve Space for Each Slide**

An absolutely positioned SVG takes up no space in the page flow. To keep a caption beneath each slide, open a container in [writeSlideStart](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ihtmlformattingcontroller/#writeSlideStart-com.aspose.slides.IHtmlGenerator-com.aspose.slides.ISlide-) and give it the exported slide's width and height. Close the container in [writeSlideEnd](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ihtmlformattingcontroller/#writeSlideEnd-com.aspose.slides.IHtmlGenerator-com.aspose.slides.ISlide-) before writing the caption.

Read both dimensions from [getSlideImageSize](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ihtmlgenerator/#getSlideImageSize--). [getSlideImageSizeUnit](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ihtmlgenerator/#getSlideImageSizeUnit--) identifies their unit as an enumeration value, such as [SvgCoordinateUnit.Inch](https://reference.aspose.com/slides/androidjava/com.aspose.slides/svgcoordinateunit/#Inch). [getSlideImageSizeUnitCode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ihtmlgenerator/#getSlideImageSizeUnitCode--) supplies the corresponding CSS suffix, such as `in`. Append it to each value. Assuming pixels or substituting the presentation's dimensions in points can give the container the wrong size.

This example exports `two-slides.pptx`, a presentation with two slides, using the default SVG output. Java string concatenation uses a period as the decimal separator for the CSS dimensions regardless of the current locale.

```java
import com.aspose.slides.*;
import com.aspose.slides.android.SizeF;

class SlideContainerController implements IHtmlFormattingController {
    @Override
    public void writeDocumentStart(IHtmlGenerator generator, IPresentation presentation) {
        String css = ".slide { position: relative; } .slide > svg { position: absolute; top: 0; left: 0; }";
        generator.addHtml("<!doctype html><html><head><title>Slides</title><style>" + css + "</style></head><body>");
    }

    @Override
    public void writeSlideStart(IHtmlGenerator generator, ISlide slide) {
        SizeF size = generator.getSlideImageSize();
        String unit = generator.getSlideImageSizeUnitCode();
        String style = "width:" + size.getWidth() + unit + ";height:" + size.getHeight() + unit;
        generator.addHtml("<div class='slide' style='" + style + "'>");
    }

    @Override
    public void writeSlideEnd(IHtmlGenerator generator, ISlide slide) {
        generator.addHtml("</div><p>Slide " + slide.getSlideNumber() + "</p>");
    }

    @Override
    public void writeDocumentEnd(IHtmlGenerator generator, IPresentation presentation) {
        generator.addHtml("</body></html>");
    }

    @Override
    public void writeShapeStart(IHtmlGenerator generator, IShape shape) { }

    @Override
    public void writeShapeEnd(IHtmlGenerator generator, IShape shape) { }
}

Presentation presentation = new Presentation("two-slides.pptx");
try {
    HtmlFormatter formatter = HtmlFormatter.createCustomFormatter(new SlideContainerController());

    HtmlOptions options = new HtmlOptions();
    options.setHtmlFormatter(formatter);

    presentation.save("slides.html", SaveFormat.Html, options);
} finally {
    presentation.dispose();
}
```

The container reserves space for the slide so the caption and the next slide follow it. The exported SVG keeps its own dimensions. For content that scales with the browser window, see [Create Responsive HTML](/slides/androidjava/html-export-options/#create-responsive-html).

![The same two slides overlap with automatic container height and appear above their captions with the height reported by the generator.](slide-container-height.png)

## **Embed Fonts**

If the target environment may not have the presentation fonts installed, embed fonts in the HTML with [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/androidjava/com.aspose.slides/embedallfontshtmlcontroller/). Embedding improves visual fidelity but increases output size.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    String[] fontNamesToExclude = { "Arial" };
    EmbedAllFontsHtmlController fontController = new EmbedAllFontsHtmlController(fontNamesToExclude);
    HtmlFormatter formatter = HtmlFormatter.createCustomFormatter(fontController);

    HtmlOptions htmlOptions = new HtmlOptions();
    htmlOptions.setHtmlFormatter(formatter);

    presentation.save("presentation-embedded-fonts.html", SaveFormat.Html, htmlOptions);
} finally {
    presentation.dispose();
}
```

This example excludes Arial. Adjust the list to match the fonts used in your presentation. Exclude fonts only when you are confident that the target browsers or systems already provide them. For brand fonts or less common fonts, embedding is usually safer.

## **Link Font Files Instead of Embedding Them**

To reduce the HTML file size, you can write font data to separate font files and add `@font-face` rules to the HTML. The local `LinkedFontsHtmlController` class writes each font to disk and adds a matching CSS rule to the HTML. It reads the first four bytes of each font to choose the file extension. It keeps the original font data and lets the browser detect the format. The helper extends [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/androidjava/com.aspose.slides/embedallfontshtmlcontroller/) and overrides [writeFont](https://reference.aspose.com/slides/androidjava/com.aspose.slides/embedallfontshtmlcontroller/#writeFont-com.aspose.slides.IHtmlGenerator-com.aspose.slides.IFontData-com.aspose.slides.IFontData-java.lang.String-java.lang.String-byte---).

```java
import com.aspose.slides.*;
import java.io.IOException;
import java.net.URLEncoder;
import java.nio.ByteBuffer;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

class LinkedFontsHtmlController extends EmbedAllFontsHtmlController {
    private final Path fontOutputDirectory;
    private final String fontUrlPrefix;

    LinkedFontsHtmlController(
            Path fontOutputDirectory,
            String fontUrlPrefix) throws IOException {
        super(new String[0]);
        this.fontOutputDirectory = fontOutputDirectory;
        this.fontUrlPrefix = fontUrlPrefix.endsWith("/") ? fontUrlPrefix : fontUrlPrefix + "/";

        Files.createDirectories(fontOutputDirectory);
    }

    @Override
    public void writeFont(
            IHtmlGenerator generator,
            IFontData originalFont,
            IFontData substitutedFont,
            String fontStyle,
            String fontWeight,
            byte[] fontData) {
        try {
            IFontData font = substitutedFont == null ? originalFont : substitutedFont;
            String safeFontName = makeSafeFileName(font.getFontName());
            String safeFontStyle = fontStyle == null || fontStyle.trim().isEmpty() ? "normal" : fontStyle;
            String safeFontWeight = fontWeight == null || fontWeight.trim().isEmpty() ? "normal" : fontWeight;
            String extension = getFontExtension(fontData);
            String fontFileName = safeFontName + "-" + safeFontStyle + "-" + safeFontWeight + extension;
            Path fontFilePath = fontOutputDirectory.resolve(fontFileName);

            Files.write(fontFilePath, fontData);

            String encodedFontFileName = URLEncoder.encode(fontFileName, "UTF-8");
            String fontUrl = fontUrlPrefix + encodedFontFileName.replace("+", "%20");
            String escapedBackslashes = font.getFontName().replace("\\", "\\\\");
            String fontFamily = escapedBackslashes.replace("'", "\\'");

            generator.addHtml("<style>");
            generator.addHtml("@font-face {");
            generator.addHtml("font-family: '" + fontFamily + "';");
            generator.addHtml("font-style: " + safeFontStyle + ";");
            generator.addHtml("font-weight: " + safeFontWeight + ";");
            generator.addHtml("src: url('" + fontUrl + "');");
            generator.addHtml("}");
            generator.addHtml("</style>");
        } catch (IOException exception) {
            System.err.println("Unable to write an exported font: " + exception.getMessage());
        }
    }

    private String getFontExtension(byte[] fontData) {
        if (fontData.length < 4) {
            return ".bin";
        }

        int signature = ByteBuffer.wrap(fontData).getInt();
        switch (signature) {
            case 0x00010000: return ".ttf";
            case 0x4F54544F: return ".otf";
            case 0x774F4646: return ".woff";
            case 0x774F4632: return ".woff2";
            default: return ".bin";
        }
    }

    private String makeSafeFileName(String fileName) {
        String invalidCharacters = "\\/:*?\"<>|";
        char[] safeCharacters = fileName.toCharArray();

        for (int characterIndex = 0; characterIndex < safeCharacters.length; characterIndex++) {
            if (invalidCharacters.indexOf(safeCharacters[characterIndex]) >= 0) {
                safeCharacters[characterIndex] = '_';
            }
        }

        return new String(safeCharacters);
    }
}

Path outputDirectory = Paths.get(System.getProperty("user.dir"), "html-output");
Path fontsDirectory = outputDirectory.resolve("fonts");
Files.createDirectories(outputDirectory);

Presentation presentation = new Presentation("presentation.pptx");
try {
    LinkedFontsHtmlController fontController = new LinkedFontsHtmlController(fontsDirectory, "fonts");
    HtmlFormatter formatter = HtmlFormatter.createCustomFormatter(fontController);

    HtmlOptions htmlOptions = new HtmlOptions();
    htmlOptions.setHtmlFormatter(formatter);

    Path htmlFilePath = outputDirectory.resolve("presentation.html");
    presentation.save(htmlFilePath.toString(), SaveFormat.Html, htmlOptions);
} finally {
    presentation.dispose();
}
```

In this example, font files are saved to `html-output/fonts`, and the HTML references them with URLs such as `fonts/Georgia-normal-normal.ttf` or `fonts/BrandFont-normal-400.woff`. If the HTML file and fonts are deployed to another location, choose `fontUrlPrefix` so that it matches the deployed URL path.

## **Save Resources Externally**

Self-contained HTML is easy to move around, but embedded Base64 resources can make the file large. If your application needs external image files, implement [ILinkEmbedController](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinkembedcontroller/) and pass it to the [HtmlOptions](https://reference.aspose.com/slides/androidjava/com.aspose.slides/htmloptions/#HtmlOptions-com.aspose.slides.ILinkEmbedController-) constructor.

When you save resources separately, specify where to write the files and how the browser will find them.

- The file system output path, where your application writes generated images, fonts, audio, or video.
- The URL path the browser uses to load those files from the HTML page.

For a full image-linking implementation, see [Export Presentations to HTML with Externally Linked Images](/slides/androidjava/exporting-presentations-to-html-with-externally-linked-images/).

## **Export Media Files**

[VideoPlayerHtmlController](https://reference.aspose.com/slides/androidjava/com.aspose.slides/videoplayerhtmlcontroller/) exports video and audio files and writes HTML that can play them in a browser. Its constructor takes:

- `path`: the directory where generated media files will be written.
- `fileName`: the HTML file name being generated.
- `baseUri`: the base URI for media resources.

The controller can write a relative file name such as `video0.mp4` in the HTML. Save the HTML page and the media files in the same directory so the browser can resolve these links. If you publish the media in a separate directory such as `html-output/media`, check the generated links and update relative paths to include `media/` where needed.

Place `intro.mp4` in the working directory. This example creates a presentation with a video frame and saves the HTML page and its video as separate files in `html-output`.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

Path outputDirectory = Paths.get(System.getProperty("user.dir"), "html-output");
Files.createDirectories(outputDirectory);

String htmlFileName = "presentation.html";
String mediaBaseUri = outputDirectory.toUri().toString();

Presentation presentation = new Presentation();
try {
    Path videoFilePath = Paths.get("intro.mp4");
    byte[] videoData = Files.readAllBytes(videoFilePath);

    IVideo video = presentation.getVideos().addVideo(videoData);
    ISlide slide = presentation.getSlides().get_Item(0);
    slide.getShapes().addVideoFrame(20, 20, 480, 270, video);

    String mediaDirectoryPath = outputDirectory.toString();
    VideoPlayerHtmlController controller = new VideoPlayerHtmlController(mediaDirectoryPath, htmlFileName, mediaBaseUri);
    HtmlFormatter formatter = HtmlFormatter.createCustomFormatter(controller);
    SVGOptions svgOptions = new SVGOptions(controller);
    SlideImageFormat slideImageFormat = SlideImageFormat.svg(svgOptions);

    HtmlOptions htmlOptions = new HtmlOptions(controller);
    htmlOptions.setHtmlFormatter(formatter);
    htmlOptions.setSlideImageFormat(slideImageFormat);

    Path htmlFilePath = outputDirectory.resolve(htmlFileName);
    presentation.save(htmlFilePath.toString(), SaveFormat.Html, htmlOptions);
} finally {
    presentation.dispose();
}
```

Use output directories that are unique per export job, especially in server applications. Shared output paths can cause files from different conversions to overwrite each other.

## **Performance and Resource Management**

HTML conversion is a rendering operation, so processing time and memory use depend on slide count, image resolution, fonts, effects, charts, and embedded media. Higher DPI values for [PicturesCompression](https://reference.aspose.com/slides/androidjava/com.aspose.slides/picturescompression/), embedded fonts, SVG output, and retained cropped image areas can improve fidelity but usually increase output size.

For batch conversion:

- Dispose every [Presentation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/) instance promptly.
- Use separate output directories for separate jobs.
- Avoid embedding common fonts unless fidelity requires it.
- Lower image DPI when the HTML is for preview or thumbnails.
- Keep the source presentation, generated HTML, and external resources together until deployment paths are final.

## **FAQ**

**Why is the generated HTML file large?**

The default export can embed resources directly in the HTML. Embedded fonts, high-DPI images, media, SVG content, and retained cropped image areas also increase size. Use external resources, exclude common fonts from embedding, and choose a lower DPI value with [setPicturesCompression](https://reference.aspose.com/slides/androidjava/com.aspose.slides/htmloptions/#setPicturesCompression-int-) when smaller output is more important than maximum fidelity.

**Why can font sizes look different in the exported HTML?**

PowerPoint measures font sizes in points (72 per inch), while HTML can express them in CSS pixels (96 per inch). Check the units first. For example, 24 CSS pixels equal 18 pt. A small difference such as 17.999819 pt instead of 18 pt can result from rounding during conversion.

**How should I choose baseUri for media export?**

Choose `baseUri` from the browser's point of view and pass it as an absolute URI. For local preview, you can derive it from the output directory with `outputDirectory.toUri().toString()`. For deployment, use the absolute URL of the published media directory. If the generated HTML uses relative file names, make sure they resolve from the published HTML page.
