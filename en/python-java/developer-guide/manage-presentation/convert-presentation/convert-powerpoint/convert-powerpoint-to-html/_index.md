---
title: Convert PowerPoint Presentations to HTML in Python via Java
linktitle: PowerPoint to HTML
type: docs
weight: 30
url: /python-java/convert-powerpoint-to-html/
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
- Python
- Java
- Aspose.Slides
description: "Convert PowerPoint presentations to HTML in Python via Java. Use Aspose.Slides to export PPT and PPTX files, selected slides, notes, fonts, images, SVG, and media."
---

## **Overview**

Aspose.Slides for Python via Java can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) object and call [save](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#save) with [SaveFormat.Html](https://reference.aspose.com/slides/python-java/aspose.slides/saveformat/#Html). Use [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.
- Embed fonts or save font files separately.
- Choose how external resources and media files are written and referenced.

By default, HTML export produces a self-contained HTML document with most resources embedded. This is convenient for sharing one file, but it can increase output size. For web publishing, consider external resources, a lower image resolution, and embedding only the fonts your readers may be missing.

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

This example writes one HTML file. Calling [dispose](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#dispose) in the `finally` block releases the presentationвЂ™s file handles and rendering resources after export.

## **Configure HTML Export**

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

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) instance and pass it to each [Presentation.save](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#save) call.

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

To make SVG slide content scale with its container, call [HtmlOptions.setSvgResponsiveLayout](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setSvgResponsiveLayout) with `True`.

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

Calling [setNotesPosition](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/#setNotesPosition) with [NotesPositions.BottomFull](https://reference.aspose.com/slides/python-java/aspose.slides/notespositions/#BottomFull) places the full speaker notes below each slide.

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

To export comments, call [NotesCommentsLayoutingOptions.setCommentsPosition](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/#setCommentsPosition), for example with [CommentsPositions.Right](https://reference.aspose.com/slides/python-java/aspose.slides/commentspositions/#Right) or [CommentsPositions.Bottom](https://reference.aspose.com/slides/python-java/aspose.slides/commentspositions/#Bottom). If you need only comments, omit [NotesCommentsLayoutingOptions.setNotesPosition](https://reference.aspose.com/slides/python-java/aspose.slides/notescommentslayoutingoptions/#setNotesPosition). If you need both notes and comments, call both methods.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Pass a value to [HtmlOptions.setPicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setPicturesCompression) from [PicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/picturescompression/) when you need higher image quality.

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

## **Add CSS**

For simple styling, pass a CSS string to [HtmlFormatter.createDocumentFormatter](https://reference.aspose.com/slides/python-java/aspose.slides/htmlformatter/#createDocumentFormatter). This changes the surrounding HTML document while Aspose.Slides continues to render the slide content.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlFormatter, HtmlOptions, Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    css_rules = "body { margin: 0; background: #f7f7f7; } .slide { margin: 24px auto; }"
    formatter = HtmlFormatter.createDocumentFormatter(css_rules, True)

    html_options = HtmlOptions()
    html_options.setHtmlFormatter(formatter)

    presentation.save("presentation-styled.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

For a custom document header, a linked CSS file, or custom markup around slides and shapes, implement `IHtmlFormattingController` using a JPype proxy and pass it to [HtmlFormatter.createCustomFormatter](https://reference.aspose.com/slides/python-java/aspose.slides/htmlformatter/#createCustomFormatter).

### **Reserve Space for Each Slide**

An absolutely positioned SVG takes up no space in the page flow. To keep a caption beneath each slide, open a container in `writeSlideStart` and give it the exported slide's width and height. Close the container in `writeSlideEnd` before writing the caption.

Read both dimensions from `getSlideImageSize`. `getSlideImageSizeUnit` identifies their unit as an enumeration value, such as `SvgCoordinateUnit.Inch`. `getSlideImageSizeUnitCode` supplies the corresponding CSS suffix, such as `in`. Append it to each value. Assuming pixels or substituting the presentation's dimensions in points can give the container the wrong size.

This example exports `two-slides.pptx`, a presentation with two slides, using the default SVG output. Python f-string formatting uses a period as the decimal separator for the CSS dimensions regardless of the current locale.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlFormatter, HtmlOptions, Presentation, SaveFormat


@jpype.JImplements("com.aspose.slides.IHtmlFormattingController")
class SlideContainerController:
    @jpype.JOverride
    def writeDocumentStart(self, generator, presentation):
        generator.addHtml("<!doctype html><html><head><title>Slides</title><style>")
        generator.addHtml(".slide { position: relative; } .slide > svg { position: absolute; top: 0; left: 0; }")
        generator.addHtml("</style></head><body>")

    @jpype.JOverride
    def writeSlideStart(self, generator, slide):
        size = generator.getSlideImageSize()
        unit = generator.getSlideImageSizeUnitCode()
        style = f"width:{size.getWidth()}{unit};height:{size.getHeight()}{unit}"
        generator.addHtml(f"<div class='slide' style='{style}'>")

    @jpype.JOverride
    def writeSlideEnd(self, generator, slide):
        generator.addHtml(f"</div><p>Slide {slide.getSlideNumber()}</p>")

    @jpype.JOverride
    def writeDocumentEnd(self, generator, presentation):
        generator.addHtml("</body></html>")

    @jpype.JOverride
    def writeShapeStart(self, generator, shape):
        pass

    @jpype.JOverride
    def writeShapeEnd(self, generator, shape):
        pass


presentation = Presentation("two-slides.pptx")
try:
    options = HtmlOptions()
    formatter = HtmlFormatter.createCustomFormatter(SlideContainerController())
    options.setHtmlFormatter(formatter)

    presentation.save("slides.html", SaveFormat.Html, options)
finally:
    presentation.dispose()
```

The container reserves space for the slide so the caption and the next slide follow it. The exported SVG keeps its own dimensions. For content that scales with the browser window, see [Create Responsive HTML](#create-responsive-html).

![The same two slides overlap with automatic container height and appear above their captions with the height reported by the generator.](slide-container-height.png)

## **Embed Fonts**

If the target environment may not have the presentation fonts installed, embed fonts in the HTML with [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/python-java/aspose.slides/embedallfontshtmlcontroller/). Embedding improves visual fidelity but increases output size.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import EmbedAllFontsHtmlController, HtmlFormatter, HtmlOptions, Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    font_names_to_exclude = jpype.JArray(jpype.JString)(["Arial"])
    font_controller = EmbedAllFontsHtmlController(font_names_to_exclude)
    formatter = HtmlFormatter.createCustomFormatter(font_controller)

    html_options = HtmlOptions()
    html_options.setHtmlFormatter(formatter)

    presentation.save("presentation-embedded-fonts.html", SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

Exclude fonts only when you are confident that the target browsers or systems already provide them. For brand fonts or less common fonts, embedding is usually safer.

## **Save Resources Externally**

Self-contained HTML is easy to move around, but embedded Base64 resources can make the file large. If your application needs external image files, implement a resource-linking controller through a JPype interface proxy and pass it to the [HtmlOptions](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/) constructor.

When you save resources separately, specify where to write the files and how the browser will find them.

- The file system output path, where your application writes generated images, fonts, audio, or video.
- The URL path the browser uses to load those files from the HTML page.

## **Export Media Files**

[VideoPlayerHtmlController](https://reference.aspose.com/slides/python-java/aspose.slides/videoplayerhtmlcontroller/) exports video and audio files and writes HTML that can play them in a browser. Its constructor takes:

- `path`: the directory where generated media files will be written.
- `fileName`: the HTML file name being generated.
- `baseUri`: the absolute URI prefix used in the HTML links to media files.

The following example exports media already embedded in `presentation.pptx`. The generated HTML references media files by file name only, relative to the HTML document, so `path` must be the directory that also receives the HTML file. `baseUri` has to be an absolute URI: for local preview, build a `file:///` URI from the output directory; for a deployed application, use the absolute URL of the published directory.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import HtmlFormatter, HtmlOptions, Presentation, SVGOptions, SaveFormat, SlideImageFormat, VideoPlayerHtmlController

from pathlib import Path

output_directory = Path("html-output").resolve()
output_directory.mkdir(parents=True, exist_ok=True)
html_file_name = "presentation.html"
media_base_uri = output_directory.as_uri() + "/"

presentation = Presentation("presentation.pptx")
try:
    controller = VideoPlayerHtmlController(str(output_directory), html_file_name, media_base_uri)
    formatter = HtmlFormatter.createCustomFormatter(controller)
    svg_options = SVGOptions(controller)
    slide_image_format = SlideImageFormat.svg(svg_options)

    html_options = HtmlOptions(controller)
    html_options.setHtmlFormatter(formatter)
    html_options.setSlideImageFormat(slide_image_format)

    html_file_path = output_directory / html_file_name
    presentation.save(str(html_file_path), SaveFormat.Html, html_options)
finally:
    presentation.dispose()
```

Use output directories that are unique per export job, especially in server applications. Shared output paths can cause files from different conversions to overwrite each other.

## **Performance and Resource Management**

HTML conversion is a rendering operation, so processing time and memory use depend on slide count, image resolution, fonts, effects, charts, and embedded media. Higher image DPI values passed to [HtmlOptions.setPicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setPicturesCompression), embedded fonts, SVG output, and retained cropped image areas can improve fidelity but usually increase output size.

For batch conversion:

- Dispose of every [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) instance promptly.
- Use separate output directories for separate jobs.
- Avoid embedding common fonts unless fidelity requires it.
- Lower image DPI when the HTML is for preview or thumbnails.
- Keep the source presentation, generated HTML, and external resources together until deployment paths are final.

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/python-java/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed of on one thread. For parallel work, create an independent instance per thread or process.

**Why is the generated HTML file large?**

The default export can embed resources directly in the HTML. Embedded fonts, high-DPI images, media, SVG content, and retained cropped image areas also increase size. Use external resources, exclude common fonts from embedding, and pass a lower DPI value to [HtmlOptions.setPicturesCompression](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setPicturesCompression) when smaller output is more important than maximum fidelity.

**Why can font sizes look different in the exported HTML?**

PowerPoint measures font sizes in points (72 per inch), while HTML can express them in CSS pixels (96 per inch). Check the units first. For example, 24 CSS pixels equal 18 pt. A small difference such as 17.999819 pt instead of 18 pt can result from rounding during conversion.

**How should I choose baseUri for media export?**

Choose `baseUri` from the browser's point of view and pass it as an absolute URI. For local preview, you can derive it from the output directory with `output_directory.as_uri() + "/"`. For deployment, use the absolute URL of the published directory. The file system `path` and browser `baseUri` do not have to be the same string, but they must describe the same location, and that location has to be the directory holding the generated HTML file because media links are written relative to it.

**Can I include hidden slides?**

Yes. Call [HtmlOptions.setShowHiddenSlides](https://reference.aspose.com/slides/python-java/aspose.slides/htmloptions/#setShowHiddenSlides) with `True` when hidden slides must be exported.
