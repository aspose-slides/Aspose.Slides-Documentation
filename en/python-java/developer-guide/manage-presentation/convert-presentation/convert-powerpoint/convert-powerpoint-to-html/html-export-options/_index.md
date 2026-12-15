---
title: Convert PowerPoint to HTML and Configure Export Options in Python via Java
linktitle: HTML Conversion and Export Options
type: docs
weight: 10
url: /python-java/html-export-options/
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
- Python
- Java
- Aspose.Slides
description: "Convert PowerPoint presentations or selected slides to HTML in Python via Java. Configure responsive layouts, SVG, speaker notes, comments, image quality, and cropping."
---

## **Overview**

Aspose.Slides for Python via Java can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) object and call [save](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#save) with [SaveFormat.Html](https://reference.aspose.com/slides/python-java/aspose.slides/saveformat/#Html). Use [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.

To customize CSS, embed fonts, or save images and media separately, see [Manage HTML Export Resources in Python via Java](/slides/python-java/html-export-resources/).

## **Convert a Presentation to HTML**

To export a presentation to HTML, load it with [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) and save it with [SaveFormat.Html](https://reference.aspose.com/slides/python-java/aspose.slides/saveformat/#Html).

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    presentation.save("presentation.html", SaveFormat.Html)
finally:
    presentation.dispose()
```

Each example loads `presentation.pptx` from the current working directory. Install Aspose.Slides for Python via Java and a compatible Java runtime before running it. The JVM is started once per Python process.

This example writes one HTML file. Calling [dispose](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#dispose) in the `finally` block releases the presentation’s file handles and rendering resources after export.

## **Use HtmlOptions**

[HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) is the main configuration class for HTML export. Common settings include:

- [setSlidesLayoutOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setSlidesLayoutOptions): adds notes, comments, handouts, or other layout information.
- [setHtmlFormatter](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setHtmlFormatter): changes the HTML document structure or delegates formatting to a controller.
- [setSlideImageFormat](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setSlideImageFormat): changes how slides are represented, for example as SVG.
- [setPicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setPicturesCompression): controls image DPI and output size.
- [setDeletePicturesCroppedAreas](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setDeletePicturesCroppedAreas): keeps or removes cropped image data.
- [setSvgResponsiveLayout](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setSvgResponsiveLayout): makes exported SVG content adapt to its container.
- [setShowHiddenSlides](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setShowHiddenSlides): includes hidden slides when required.

You can combine these settings in a single HTML export.

## **Convert Selected Slides to HTML**

The [Presentation.save](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#save) overload accepts slide numbers starting at 1. The loop adds 1 to each zero-based index and saves each slide to a separate HTML file.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    slide_count = presentation.getSlides().size()

    for slide_index in range(slide_count):
        slide_number = slide_index + 1
        slide_numbers = jpype.JArray(jpype.JInt)([slide_number])
        html_file_name = f"slide-{slide_number}.html"

        presentation.save(html_file_name, slide_numbers, SaveFormat.Html)
finally:
    presentation.dispose()
```

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) instance and pass it to each [save](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#save) call.

## **Create Responsive HTML**

[ResponsiveHtmlController](https://reference.aspose.com/slides/python-java/aspose.slides/responsivehtmlcontroller/) works with [HtmlFormatter](https://reference.aspose.com/slides/python-java/aspose.slides/htmlformatter/) to make the exported page adapt to the width of the browser window.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlFormatter, HtmlOptions, Presentation, ResponsiveHtmlController, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    controller = ResponsiveHtmlController()
    formatter = HtmlFormatter.createCustomFormatter(controller)

    html_options = HtmlOptions()
    html_options.setHtmlFormatter(formatter)

    presentation.save("presentation-responsive.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

To make SVG slide content scale with its container, pass `True` to [setSvgResponsiveLayout](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setSvgResponsiveLayout) on [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/).

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlOptions, Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    html_options = HtmlOptions()
    html_options.setSvgResponsiveLayout(True)

    presentation.save("presentation-svg-responsive.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

## **Include Speaker Notes and Comments**

Use [NotesCommentsLayoutingOptions](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/) through [HtmlOptions.setSlidesLayoutOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setSlidesLayoutOptions) to include speaker notes or comments. Notes and comments are hidden by default unless you choose their positions.

The source slide has speaker notes.

![Slide with speaker notes in PowerPoint](slide_with_notes.png)

Calling [setNotesPosition](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/#setNotesPosition) with [BottomFull](https://reference.aspose.com/slides/python-java/aspose.slides/notespositions/#BottomFull) places the full speaker notes below each slide.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlOptions, NotesCommentsLayoutingOptions, NotesPositions, Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    layout_options = NotesCommentsLayoutingOptions()
    layout_options.setNotesPosition(NotesPositions.BottomFull)

    html_options = HtmlOptions()
    html_options.setSlidesLayoutOptions(layout_options)

    presentation.save("presentation-with-notes.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

The notes appear beneath the slide in the exported HTML.

![HTML output with the slide and speaker notes](HTML_with_notes.png)

To export comments, call [setCommentsPosition](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/#setCommentsPosition) with [CommentsPositions.Right](https://reference.aspose.com/slides/python-java/aspose.slides/commentspositions/#Right) or [CommentsPositions.Bottom](https://reference.aspose.com/slides/python-java/aspose.slides/commentspositions/#Bottom). If you need only comments, omit [setNotesPosition](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/#setNotesPosition). If you need both notes and comments, call both methods.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Call [setPicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setPicturesCompression) with a value from [PicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/picturescompression/) when you need higher image quality.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlOptions, PicturesCompression, Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    html_options = HtmlOptions()
    html_options.setPicturesCompression(PicturesCompression.Dpi150)

    presentation.save("presentation-dpi-150.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

HTML export may discard the cropped portions of images. Call [setDeletePicturesCroppedAreas](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setDeletePicturesCroppedAreas) with `False` to retain them if users need to inspect or recover them later. Retaining this data can increase the file size.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlOptions, Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    html_options = HtmlOptions()
    html_options.setDeletePicturesCroppedAreas(False)

    presentation.save("presentation-with-cropped-areas.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/python-java/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed of on one thread. For parallel work, create an independent instance per thread or process.

**Can I include hidden slides?**

Yes. Pass `True` to [setShowHiddenSlides](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setShowHiddenSlides) on [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) when hidden slides must be exported.
