---
title: Convert PowerPoint Presentations to HTML in PHP
linktitle: PowerPoint to HTML
type: docs
weight: 30
url: /php-java/convert-powerpoint-to-html/
keywords:
- convert PowerPoint
- convert presentation
- convert slide
- convert PPT
- convert PPTX
- PowerPoint to HTML
- presentation to HTML
- slide to HTML
- PPT to HTML
- PPTX to HTML
- save PowerPoint as HTML
- save presentation as HTML
- save slide as HTML
- save PPT as HTML
- save PPTX as HTML
- export PPT to HTML
- export PPTX to HTML
- PHP
- Aspose.Slides
description: "Convert PowerPoint presentations to HTML in PHP. Use Aspose.Slides to export PPT and PPTX files, selected slides, notes, fonts, images, SVG, and media."
---

## **Overview**

Aspose.Slides for PHP via Java can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) object and call [save](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#save) with [SaveFormat::Html](https://reference.aspose.com/slides/php-java/aspose.slides/saveformat/). Use [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.
- Embed fonts or save font files separately.
- Choose how external resources and media files are written and referenced.

By default, HTML export produces a self-contained HTML document with most resources embedded. This is convenient for sharing one file, but it can increase output size. For web publishing, consider external resources, a lower image resolution, and embedding only the fonts your readers may be missing.

## **Convert a Presentation to HTML**

To export a presentation to HTML, load it with [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) and save it with [SaveFormat::Html](https://reference.aspose.com/slides/php-java/aspose.slides/saveformat/).

```php
$presentation = new Presentation("presentation.pptx");
try {
    $presentation->save("presentation.html", SaveFormat::Html);
} finally {
    $presentation->dispose();
}
```

This example writes one HTML file. Calling `dispose` in the `finally` block releases the presentation’s file handles and rendering resources after export.

## **Use HtmlOptions**

[HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) is the main configuration class for HTML export. Common settings include:

- `SlidesLayoutOptions`: adds notes, comments, handouts, or other layout information.
- `HtmlFormatter`: changes the HTML document structure or delegates formatting to a controller.
- `SlideImageFormat`: changes how slides are represented, for example as SVG.
- `PicturesCompression`: controls image DPI and output size.
- `DeletePicturesCroppedAreas`: keeps or removes cropped image data.
- `SvgResponsiveLayout`: makes exported SVG content adapt to its container.
- `ShowHiddenSlides`: includes hidden slides when required.

You can combine these settings in a single HTML export.

## **Convert Selected Slides to HTML**

The [Presentation::save](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#save) overload accepts slide numbers starting at 1. The loop adds 1 to each zero-based index and saves each slide to a separate HTML file.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $slideCount = java_values($presentation->getSlides()->size());

    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slideNumber = $slideIndex + 1;
        $slideNumbers = array($slideNumber);
        $htmlFileName = "slide-" . $slideNumber . ".html";

        $presentation->save($htmlFileName, $slideNumbers, SaveFormat::Html);
    }
} finally {
    $presentation->dispose();
}
```

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) instance and pass it to each `save` call.

## **Create Responsive HTML**

[ResponsiveHtmlController](https://reference.aspose.com/slides/php-java/aspose.slides/responsivehtmlcontroller/) works with [HtmlFormatter](https://reference.aspose.com/slides/php-java/aspose.slides/htmlformatter/) to make the exported page adapt to the width of the browser window.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $controller = new ResponsiveHtmlController();
    $formatter = java("com.aspose.slides.HtmlFormatter")->createCustomFormatter($controller);

    $htmlOptions = new HtmlOptions();
    $htmlOptions->setHtmlFormatter($formatter);

    $presentation->save("presentation-responsive.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

To make SVG slide content scale with its container, call `setSvgResponsiveLayout(true)` on [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/).

```php
$presentation = new Presentation("presentation.pptx");
try {
    $htmlOptions = new HtmlOptions();
    $htmlOptions->setSvgResponsiveLayout(true);

    $presentation->save("presentation-svg-responsive.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

## **Include Speaker Notes and Comments**

Use [NotesCommentsLayoutingOptions](https://reference.aspose.com/slides/php-java/aspose.slides/notescommentslayoutingoptions/) through `HtmlOptions.SlidesLayoutOptions` to include speaker notes or comments. Notes and comments are hidden by default unless you choose their positions.

The source slide has speaker notes.

![Slide with speaker notes in PowerPoint](slide_with_notes.png)

Calling `setNotesPosition` with `NotesPositions::BottomFull` places the full speaker notes below each slide.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $layoutOptions = new NotesCommentsLayoutingOptions();
    $layoutOptions->setNotesPosition(NotesPositions::BottomFull);

    $htmlOptions = new HtmlOptions();
    $htmlOptions->setSlidesLayoutOptions($layoutOptions);

    $presentation->save("presentation-with-notes.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

The notes appear beneath the slide in the exported HTML.

![HTML output with the slide and speaker notes](HTML_with_notes.png)

To export comments, set `CommentsPosition`, for example to `CommentsPositions.Right` or `CommentsPositions.Bottom`. If you need only comments, omit `NotesPosition`. If you need both notes and comments, set both properties.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Set `PicturesCompression` to a value from [PicturesCompression](https://reference.aspose.com/slides/php-java/aspose.slides/picturescompression/) when you need higher image quality.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $htmlOptions = new HtmlOptions();
    $htmlOptions->setPicturesCompression(PicturesCompression::Dpi150);

    $presentation->save("presentation-dpi-150.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

HTML export may discard the cropped portions of images. Call `setDeletePicturesCroppedAreas(false)` to retain them if users need to inspect or recover them later. Retaining this data can increase the file size.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $htmlOptions = new HtmlOptions();
    $htmlOptions->setDeletePicturesCroppedAreas(false);

    $presentation->save("presentation-with-cropped-areas.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

## **Add CSS**

For simple styling, pass a CSS string to [HtmlFormatter](https://reference.aspose.com/slides/php-java/aspose.slides/htmlformatter/) through `createDocumentFormatter`. This changes the surrounding HTML document while Aspose.Slides continues to render the slide content.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $cssRules = "body { margin: 0; background: #f7f7f7; } .slide { margin: 24px auto; }";
    $showSlideTitle = true;
    $formatter = java("com.aspose.slides.HtmlFormatter")->createDocumentFormatter($cssRules, $showSlideTitle);

    $htmlOptions = new HtmlOptions();
    $htmlOptions->setHtmlFormatter($formatter);

    $presentation->save("presentation-styled.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

For a custom document header, a linked CSS file, or custom markup around slides and shapes, use `java_closure` to implement the Java interface [IHtmlFormattingController](https://reference.aspose.com/slides/java/com.aspose.slides/ihtmlformattingcontroller/) and pass it to [HtmlFormatter::createCustomFormatter](https://reference.aspose.com/slides/java/com.aspose.slides/htmlformatter/#createCustomFormatter-com.aspose.slides.IHtmlFormattingController-).

### **Reserve Space for Each Slide**

An absolutely positioned SVG takes up no space in the page flow. To keep a caption beneath each slide, open a container in [writeSlideStart](https://reference.aspose.com/slides/java/com.aspose.slides/ihtmlformattingcontroller/#writeSlideStart-com.aspose.slides.IHtmlGenerator-com.aspose.slides.ISlide-) and give it the exported slide's width and height. Close the container in [writeSlideEnd](https://reference.aspose.com/slides/java/com.aspose.slides/ihtmlformattingcontroller/#writeSlideEnd-com.aspose.slides.IHtmlGenerator-com.aspose.slides.ISlide-) before writing the caption.

Read both dimensions from [getSlideImageSize](https://reference.aspose.com/slides/java/com.aspose.slides/ihtmlgenerator/#getSlideImageSize--). [getSlideImageSizeUnit](https://reference.aspose.com/slides/java/com.aspose.slides/ihtmlgenerator/#getSlideImageSizeUnit--) identifies their unit as an enumeration value, such as `SvgCoordinateUnit.Inch`. [getSlideImageSizeUnitCode](https://reference.aspose.com/slides/java/com.aspose.slides/ihtmlgenerator/#getSlideImageSizeUnitCode--) supplies the corresponding CSS suffix, such as `in`. Append it to each value. Assuming pixels or substituting the presentation's dimensions in points can give the container the wrong size.

This example exports `two-slides.pptx`, a presentation with two slides, using the default SVG output. The PHP `sprintf` format specifier `%.8F` uses a period as the decimal separator for the CSS dimensions regardless of the current locale.

```php
use aspose\slides\HtmlOptions;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

class SlideContainerController {
    public function writeDocumentStart($generator, $presentation) {
        $generator->addHtml("<!doctype html><html><head><title>Slides</title><style>" .
            ".slide { position: relative; } .slide > svg { position: absolute; top: 0; left: 0; }" .
            "</style></head><body>");
    }

    public function writeSlideStart($generator, $slide) {
        $size = $generator->getSlideImageSize();
        $unit = java_values($generator->getSlideImageSizeUnitCode());
        $width = java_values($size->getWidth());
        $height = java_values($size->getHeight());
        $style = sprintf("width:%.8F%s;height:%.8F%s", $width, $unit, $height, $unit);
        $generator->addHtml("<div class='slide' style='" . $style . "'>");
    }

    public function writeSlideEnd($generator, $slide) {
        $slideNumber = java_values($slide->getSlideNumber());
        $generator->addHtml("</div><p>Slide " . $slideNumber . "</p>");
    }

    public function writeDocumentEnd($generator, $presentation) {
        $generator->addHtml("</body></html>");
    }

    public function writeShapeStart($generator, $shape) { }

    public function writeShapeEnd($generator, $shape) { }
}

$presentation = new Presentation("two-slides.pptx");
try {
    $controller = java_closure(new SlideContainerController(), null, java("com.aspose.slides.IHtmlFormattingController"));
    $formatter = java("com.aspose.slides.HtmlFormatter")->createCustomFormatter($controller);
    $options = new HtmlOptions();
    $options->setHtmlFormatter($formatter);

    $presentation->save("slides.html", SaveFormat::Html, $options);
} finally {
    $presentation->dispose();
}
```

The container reserves space for the slide so the caption and the next slide follow it. The exported SVG keeps its own dimensions. For content that scales with the browser window, see [Create Responsive HTML](#create-responsive-html).

![The same two slides overlap with automatic container height and appear above their captions with the height reported by the generator.](slide-container-height.png)

## **Embed Fonts**

If the target environment may not have the presentation fonts installed, embed fonts in the HTML with [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/php-java/aspose.slides/embedallfontshtmlcontroller/). Embedding improves visual fidelity but increases output size.

```php
$presentation = new Presentation("presentation.pptx");
try {
    $arrayClass = new JavaClass("java.lang.reflect.Array");
    $stringClass = new JavaClass("java.lang.String");

    $fontNamesToExclude = $arrayClass->newInstance($stringClass, 1);
    $arrayClass->set($fontNamesToExclude, 0, new Java("java.lang.String", "Calibri"));

    $fontController = new EmbedAllFontsHtmlController(java_values($fontNamesToExclude));
    $formatter = java("com.aspose.slides.HtmlFormatter")->createCustomFormatter($fontController);

    $htmlOptions = new HtmlOptions();
    $htmlOptions->setHtmlFormatter($formatter);

    $presentation->save("presentation-embedded-fonts.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

Exclude fonts only when you are confident that the target browsers or systems already provide them. For brand fonts or less common fonts, embedding is usually safer.

## **Link Font Files Instead of Embedding Them**

To reduce the HTML file size, you can write font data to separate WOFF files and add `@font-face` rules to the HTML. In PHP via Java, this scenario is usually implemented with a small Java helper class that extends [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/php-java/aspose.slides/embedallfontshtmlcontroller/), writes font bytes to an output directory, and injects `@font-face` rules into the generated HTML. Compile that helper, add it to the PHP Java Bridge classpath, and then instantiate it from PHP with `new Java(...)`.

When you build such a helper, choose two paths deliberately:

- The file system output path, where generated font files are written.
- The URL path, which is what the browser uses from the HTML document to load those font files.

## **Save Resources Externally**

Self-contained HTML is easy to move around, but embedded Base64 resources can make the file large. If your application needs external image files, provide a custom link/embed controller to the [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) constructor.

When you save resources separately, specify where to write the files and how the browser will find them.

- The file system output path, where your application writes generated images, fonts, audio, or video.
- The URL path the browser uses to load those files from the HTML page.

Keep these paths consistent with your deployment layout so the generated HTML can load its external resources after it is moved to a web server or another directory.

## **Export Media Files**

[VideoPlayerHtmlController](https://reference.aspose.com/slides/php-java/aspose.slides/videoplayerhtmlcontroller/) exports video and audio files and writes HTML that can play them in a browser. Its constructor takes:

- `path`: the output directory used by the generated HTML and media files.
- `fileName`: the HTML file name being generated.
- `baseUri`: the absolute URI prefix used in the HTML links to media files.

If the HTML file is `html-output/presentation.html`, `path` should point to `html-output`, and `baseUri` should point to the same directory from the browser's point of view. For local preview, you can build a `file:///` URI from the output directory. For a deployed application, use the absolute URL of the published output directory.

```php
$outputDirectory = getcwd() . DIRECTORY_SEPARATOR . "html-output";

if (!is_dir($outputDirectory)) {
    mkdir($outputDirectory, 0777, true);
}

$htmlFileName = "presentation.html";
$outputDirectoryPath = realpath($outputDirectory);
$outputDirectoryPath = str_replace("\\", "/", $outputDirectoryPath);
$outputBaseUri = "file:///" . ltrim($outputDirectoryPath, "/") . "/";

$presentation = new Presentation();
$videoStream = null;
try {
    $videoFilePath = getcwd() . DIRECTORY_SEPARATOR . "intro.mp4";
    $videoStream = new Java("java.io.FileInputStream", $videoFilePath);
    $video = $presentation->getVideos()->addVideo($videoStream, LoadingStreamBehavior::ReadStreamAndRelease);
    $slide = $presentation->getSlides()->get_Item(0);
    $slide->getShapes()->addVideoFrame(20, 20, 480, 270, $video);

    $controller = new VideoPlayerHtmlController($outputDirectory, $htmlFileName, $outputBaseUri);
    $formatter = java("com.aspose.slides.HtmlFormatter")->createCustomFormatter($controller);
    $svgOptions = new SVGOptions($controller);
    $slideImageFormat = SlideImageFormat::svg($svgOptions);

    $htmlOptions = new HtmlOptions($controller);
    $htmlOptions->setHtmlFormatter($formatter);
    $htmlOptions->setSlideImageFormat($slideImageFormat);

    $htmlFilePath = $outputDirectory . DIRECTORY_SEPARATOR . $htmlFileName;
    $presentation->save($htmlFilePath, SaveFormat::Html, $htmlOptions);
} finally {
    if ($videoStream !== null) {
        $videoStream->close();
    }

    $presentation->dispose();
}
```

Use output directories that are unique per export job, especially in server applications. Shared output paths can cause files from different conversions to overwrite each other.

## **Performance and Resource Management**

HTML conversion is a rendering operation, so processing time and memory use depend on slide count, image resolution, fonts, effects, charts, and embedded media. Higher `PicturesCompression` DPI values, embedded fonts, SVG output, and retained cropped image areas can improve fidelity but usually increase output size.

For batch conversion:

- Dispose every [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) instance promptly.
- Use separate output directories for separate jobs.
- Avoid embedding common fonts unless fidelity requires it.
- Lower image DPI when the HTML is for preview or thumbnails.
- Keep the source presentation, generated HTML, and external resources together until deployment paths are final.

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/php-java/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed on one thread. For parallel work, create an independent instance per thread or process.

**Why is the generated HTML file large?**

The default export can embed resources directly in the HTML. Embedded fonts, high-DPI images, media, SVG content, and retained cropped image areas also increase size. Use external resources, exclude common fonts from embedding, and lower `PicturesCompression` when smaller output is more important than maximum fidelity.

**Why can font sizes look different in the exported HTML?**

PowerPoint measures font sizes in points (72 per inch), while HTML can express them in CSS pixels (96 per inch). Check the units first. For example, 24 CSS pixels equal 18 pt. A small difference such as 17.999819 pt instead of 18 pt can result from rounding during conversion.

**How should I choose baseUri for media export?**

Choose `baseUri` from the browser's point of view and pass it as an absolute URI. For local preview, you can derive it from the output directory with a Java file URI. For deployment, use the absolute URL of the published directory. The file system `path` and browser `baseUri` do not have to be the same string, but they must describe the same location, and that location has to be the directory holding the generated HTML file because media links are written relative to it.

**Can I include hidden slides?**

Yes. Call `setShowHiddenSlides(true)` on [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) when hidden slides must be exported.
