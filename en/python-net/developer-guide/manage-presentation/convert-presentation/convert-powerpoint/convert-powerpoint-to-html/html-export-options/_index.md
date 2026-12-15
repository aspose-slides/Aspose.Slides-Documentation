---
title: Convert PowerPoint to HTML and Configure Export Options in Python
linktitle: HTML Conversion and Export Options
type: docs
weight: 10
url: /python-net/html-export-options/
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
- Aspose.Slides
description: "Convert PowerPoint presentations or selected slides to HTML in Python. Configure responsive layouts, SVG, speaker notes, comments, image quality, and cropping."
---

## **Overview**

Aspose.Slides for Python via .NET can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) object and call [save](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/save/) with [SaveFormat.HTML](https://reference.aspose.com/slides/python-net/aspose.slides.export/saveformat/). Use [HtmlOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.

To customize CSS, embed fonts, or save images and media separately, see [Manage HTML Export Resources in Python](/slides/python-net/html-export-resources/).

## **Convert a Presentation to HTML**

To export a presentation to HTML, load it with [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) and save it with [SaveFormat.HTML](https://reference.aspose.com/slides/python-net/aspose.slides.export/saveformat/).

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    presentation.save("presentation.html", slides.export.SaveFormat.HTML)
```

This example writes one HTML file. The `with` statement releases the presentation’s file handles and rendering resources when the block ends.

## **Use HtmlOptions**

[HtmlOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/) is the main configuration class for HTML export. You can combine the following settings in a single HTML export.

- [slides_layout_options](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/slides_layout_options/): adds notes, comments, handouts, or other layout information.
- [html_formatter](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/html_formatter/): changes the HTML document structure or delegates formatting to a controller.
- [slide_image_format](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/slide_image_format/): changes how slides are represented, for example as SVG.
- [pictures_compression](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/pictures_compression/): controls image DPI and output size.
- [delete_pictures_cropped_areas](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/delete_pictures_cropped_areas/): keeps or removes cropped image data.
- [svg_responsive_layout](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/svg_responsive_layout/): makes exported SVG content adapt to its container.
- [show_hidden_slides](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/show_hidden_slides/): includes hidden slides when required.

## **Convert Selected Slides to HTML**

The [Presentation.save](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/save/) overload accepts slide numbers starting at 1. The loop adds 1 to each zero-based index and saves each slide to a separate HTML file.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    slide_count = len(presentation.slides)

    for slide_index in range(slide_count):
        slide_number = slide_index + 1
        slide_numbers = [slide_number]
        html_file_name = "slide-{}.html".format(slide_number)

        presentation.save(html_file_name, slide_numbers, slides.export.SaveFormat.HTML)
```

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/) instance and pass it to each [save](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/save/) call.

## **Create Responsive HTML**

[ResponsiveHtmlController](https://reference.aspose.com/slides/python-net/aspose.slides.export/responsivehtmlcontroller/) works with [HtmlFormatter](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmlformatter/) to make the exported page adapt to the width of the browser window.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    controller = slides.export.ResponsiveHtmlController()
    formatter = slides.export.HtmlFormatter.create_custom_formatter(controller)

    html_options = slides.export.HtmlOptions()
    html_options.html_formatter = formatter

    presentation.save("presentation-responsive.html", slides.export.SaveFormat.HTML, html_options)
```

To make SVG slide content scale with its container, set [svg_responsive_layout](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/svg_responsive_layout/) on [HtmlOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/).

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    html_options = slides.export.HtmlOptions()
    html_options.svg_responsive_layout = True

    presentation.save("presentation-svg-responsive.html", slides.export.SaveFormat.HTML, html_options)
```

## **Include Speaker Notes and Comments**

Use [NotesCommentsLayoutingOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/notescommentslayoutingoptions/) through [HtmlOptions.slides_layout_options](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/slides_layout_options/) to include speaker notes or comments. Notes and comments are hidden by default unless you choose their positions.

The source slide has speaker notes.

![Slide with speaker notes in PowerPoint](slide_with_notes.png)

Setting [notes_position](https://reference.aspose.com/slides/python-net/aspose.slides.export/notescommentslayoutingoptions/notes_position/) to [NotesPositions.BOTTOM_FULL](https://reference.aspose.com/slides/python-net/aspose.slides.export/notespositions/) places the full speaker notes below each slide.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    layout_options = slides.export.NotesCommentsLayoutingOptions()
    layout_options.notes_position = slides.export.NotesPositions.BOTTOM_FULL

    html_options = slides.export.HtmlOptions()
    html_options.slides_layout_options = layout_options

    presentation.save("presentation-with-notes.html", slides.export.SaveFormat.HTML, html_options)
```

The notes appear beneath the slide in the exported HTML.

![HTML output with the slide and speaker notes](HTML_with_notes.png)

To export comments, set [comments_position](https://reference.aspose.com/slides/python-net/aspose.slides.export/notescommentslayoutingoptions/comments_position/), for example to [CommentsPositions.RIGHT](https://reference.aspose.com/slides/python-net/aspose.slides.export/commentspositions/) or [CommentsPositions.BOTTOM](https://reference.aspose.com/slides/python-net/aspose.slides.export/commentspositions/). If you need only comments, omit [notes_position](https://reference.aspose.com/slides/python-net/aspose.slides.export/notescommentslayoutingoptions/notes_position/). If you need both notes and comments, set both properties.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Set [pictures_compression](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/pictures_compression/) to a value from [PicturesCompression](https://reference.aspose.com/slides/python-net/aspose.slides.export/picturescompression/) when you need higher image quality.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    html_options = slides.export.HtmlOptions()
    html_options.pictures_compression = slides.export.PicturesCompression.DPI150

    presentation.save("presentation-dpi-150.html", slides.export.SaveFormat.HTML, html_options)
```

HTML export may discard the cropped portions of images. Set [delete_pictures_cropped_areas](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/delete_pictures_cropped_areas/) to `False` to retain them if users need to inspect or recover them later. Retaining this data can increase the file size.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    html_options = slides.export.HtmlOptions()
    html_options.delete_pictures_cropped_areas = False

    presentation.save("presentation-with-cropped-areas.html", slides.export.SaveFormat.HTML, html_options)
```

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/python-net/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed on one thread. For parallel work, create an independent instance per thread or process.

**Can I include hidden slides?**

Yes. Set `show_hidden_slides = True` on [HtmlOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/) when hidden slides must be exported.
