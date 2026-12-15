---
title: Convert PowerPoint to HTML and Configure Export Options in PHP
linktitle: HTML Conversion and Export Options
type: docs
weight: 10
url: /php-java/html-export-options/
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
- PHP
- Aspose.Slides
description: "Convert PowerPoint presentations or selected slides to HTML in PHP. Configure responsive layouts, SVG, speaker notes, comments, image quality, and cropping."
---

## **Overview**

Aspose.Slides for PHP via Java can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) object and call [save](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#save) with [SaveFormat::Html](https://reference.aspose.com/slides/php-java/aspose.slides/saveformat/). Use [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.

To customize CSS, embed fonts, or save images and media separately, see [Manage HTML Export Resources in PHP](/slides/php-java/html-export-resources/).

## **Convert a Presentation to HTML**

To export a presentation to HTML, load it with [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) and save it with [SaveFormat::Html](https://reference.aspose.com/slides/php-java/aspose.slides/saveformat/).

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $presentation->save("presentation.html", SaveFormat::Html);
} finally {
    $presentation->dispose();
}
```

This example writes one HTML file. Calling [dispose](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#dispose) in the `finally` block releases the presentation’s file handles and rendering resources after export.

## **Use HtmlOptions**

[HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) is the main configuration class for HTML export. Common settings include:

- [setSlidesLayoutOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setSlidesLayoutOptions): adds notes, comments, handouts, or other layout information.
- [setHtmlFormatter](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setHtmlFormatter): changes the HTML document structure or delegates formatting to a controller.
- [setSlideImageFormat](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setSlideImageFormat): changes how slides are represented, for example as SVG.
- [setPicturesCompression](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setPicturesCompression): controls image DPI and output size.
- [setDeletePicturesCroppedAreas](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setDeletePicturesCroppedAreas): keeps or removes cropped image data.
- [setSvgResponsiveLayout](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setSvgResponsiveLayout): makes exported SVG content adapt to its container.
- [setShowHiddenSlides](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setShowHiddenSlides): includes hidden slides when required.

You can combine these settings in a single HTML export.

## **Convert Selected Slides to HTML**

The [Presentation::save](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#save) overload accepts slide numbers starting at 1. The loop adds 1 to each zero-based index and saves each slide to a separate HTML file.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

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

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) instance and pass it to each [save](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#save) call.

## **Create Responsive HTML**

[ResponsiveHtmlController](https://reference.aspose.com/slides/php-java/aspose.slides/responsivehtmlcontroller/) works with [HtmlFormatter](https://reference.aspose.com/slides/php-java/aspose.slides/htmlformatter/) to make the exported page adapt to the width of the browser window.

```php
use aspose\slides\HtmlFormatter;
use aspose\slides\HtmlOptions;
use aspose\slides\Presentation;
use aspose\slides\ResponsiveHtmlController;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $controller = new ResponsiveHtmlController();
    $formatter = HtmlFormatter::createCustomFormatter($controller);

    $htmlOptions = new HtmlOptions();
    $htmlOptions->setHtmlFormatter($formatter);

    $presentation->save("presentation-responsive.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

To make SVG slide content scale with its container, pass `true` to [setSvgResponsiveLayout](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setSvgResponsiveLayout) on [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/).

```php
use aspose\slides\HtmlOptions;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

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

Use [NotesCommentsLayoutingOptions](https://reference.aspose.com/slides/php-java/aspose.slides/notescommentslayoutingoptions/) through [HtmlOptions::setSlidesLayoutOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setSlidesLayoutOptions) to include speaker notes or comments. Notes and comments are hidden by default unless you choose their positions.

The source slide has speaker notes.

![Slide with speaker notes in PowerPoint](slide_with_notes.png)

Calling [setNotesPosition](https://reference.aspose.com/slides/php-java/aspose.slides/notescommentslayoutingoptions/#setNotesPosition) with [BottomFull](https://reference.aspose.com/slides/php-java/aspose.slides/notespositions/) places the full speaker notes below each slide.

```php
use aspose\slides\HtmlOptions;
use aspose\slides\NotesCommentsLayoutingOptions;
use aspose\slides\NotesPositions;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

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

To export comments, call [setCommentsPosition](https://reference.aspose.com/slides/php-java/aspose.slides/notescommentslayoutingoptions/#setCommentsPosition) with [CommentsPositions::Right](https://reference.aspose.com/slides/php-java/aspose.slides/commentspositions/) or [CommentsPositions::Bottom](https://reference.aspose.com/slides/php-java/aspose.slides/commentspositions/). If you need only comments, omit [setNotesPosition](https://reference.aspose.com/slides/php-java/aspose.slides/notescommentslayoutingoptions/#setNotesPosition). If you need both notes and comments, call both methods.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Call [setPicturesCompression](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setPicturesCompression) with a value from [PicturesCompression](https://reference.aspose.com/slides/php-java/aspose.slides/picturescompression/) when you need higher image quality.

```php
use aspose\slides\HtmlOptions;
use aspose\slides\PicturesCompression;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $htmlOptions = new HtmlOptions();
    $htmlOptions->setPicturesCompression(PicturesCompression::Dpi150);

    $presentation->save("presentation-dpi-150.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

HTML export may discard the cropped portions of images. Call [setDeletePicturesCroppedAreas](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setDeletePicturesCroppedAreas) with `false` to retain them if users need to inspect or recover them later. Retaining this data can increase the file size.

```php
use aspose\slides\HtmlOptions;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $htmlOptions = new HtmlOptions();
    $htmlOptions->setDeletePicturesCroppedAreas(false);

    $presentation->save("presentation-with-cropped-areas.html", SaveFormat::Html, $htmlOptions);
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/php-java/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed on one thread. For parallel work, create an independent instance per thread or process.

**Can I include hidden slides?**

Yes. Pass `true` to [setShowHiddenSlides](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/#setShowHiddenSlides) on [HtmlOptions](https://reference.aspose.com/slides/php-java/aspose.slides/htmloptions/) when hidden slides must be exported.
