---
title: Manage HTML Export Resources in Python
linktitle: HTML Export Resources
type: docs
weight: 20
url: /python-net/html-export-resources/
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
- Python
- Aspose.Slides
description: "Customize CSS, embed or link fonts, and save images and media separately when exporting PowerPoint presentations to HTML with Aspose.Slides for Python via .NET."
---

## **Overview**

By default, HTML export produces a self-contained HTML document with most resources embedded. This is convenient for sharing one file, but it can increase output size. For web publishing, consider external resources, a lower image resolution, and embedding only the fonts your readers may be missing.

This guide covers the following tasks.

- Add custom CSS to the page.
- Embed fonts or save font files separately.
- Choose how external resources and media files are written and referenced.

For basic conversion, slide selection, and image quality settings, see [Convert PowerPoint to HTML and Configure Export Options in Python](/slides/python-net/html-export-options/).

## **Add CSS**

For simple styling, pass a CSS string to [HtmlFormatter.create_document_formatter](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmlformatter/create_document_formatter/). This changes the surrounding HTML document while Aspose.Slides continues to render the slide content.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    css_rules = "body { margin: 0; background: #f7f7f7; } .slide { margin: 24px auto; }"
    formatter = slides.export.HtmlFormatter.create_document_formatter(css_rules, True)

    html_options = slides.export.HtmlOptions()
    html_options.html_formatter = formatter

    presentation.save("presentation-styled.html", slides.export.SaveFormat.HTML, html_options)
```

For a custom document header, a linked CSS file, or custom markup around slides and shapes, edit the generated HTML after export.

### **Reserve Space for Each Slide**

An absolutely positioned SVG takes up no space in the page flow. To keep a caption beneath each slide, give the slide container the exported SVG's width and height. Place the caption after the closing tag of the container.

Read both dimensions from the opening `<svg>` tag. Keep the CSS unit suffix, such as `in`, on each value. Assuming pixels or substituting the presentation's dimensions in points can give the container the wrong size.

The container reserves space for the slide so the caption and the next slide follow it. The exported SVG keeps its own dimensions. For content that scales with the browser window, see [Create Responsive HTML](/slides/python-net/html-export-options/#create-responsive-html).

![The same two slides overlap with automatic container height and appear above their captions with the height reported by the generator.](slide-container-height.png)

## **Embed Fonts**

If the target environment may not have the presentation fonts installed, embed fonts in the HTML with [EmbedAllFontsHtmlController](https://reference.aspose.com/slides/python-net/aspose.slides.export/embedallfontshtmlcontroller/). Embedding improves visual fidelity but increases output size.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    font_names_to_exclude = ["Arial"]
    font_controller = slides.export.EmbedAllFontsHtmlController(font_names_to_exclude)
    formatter = slides.export.HtmlFormatter.create_custom_formatter(font_controller)

    html_options = slides.export.HtmlOptions()
    html_options.html_formatter = formatter

    presentation.save("presentation-embedded-fonts.html", slides.export.SaveFormat.HTML, html_options)
```

This example excludes Arial. Adjust the list to match the fonts used in your presentation. Exclude fonts only when you are confident that the target browsers or systems already provide them. For brand fonts or less common fonts, embedding is usually safer.

## **Link Font Files Instead of Embedding Them**

To reduce the HTML file size, you can write font data to separate WOFF files and add `@font-face` rules to the HTML. This requires a controller that customizes how font data is written during export. In Python via .NET, implement that controller in a small .NET helper assembly, load it in Python, and pass the helper object to [HtmlFormatter](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmlformatter/) with `create_custom_formatter`.

When you externalize fonts, choose two paths deliberately:

- The file system output directory where generated WOFF files will be written.
- The URL path that will appear in the HTML document and that the browser will use to load those font files.

Keep the HTML file and generated font files together until deployment paths are final. If the files are deployed to another location, make the URL prefix match the deployed URL path.

## **Save Resources Externally**

Self-contained HTML is easy to move around, but embedded Base64 resources can make the file large. If your application needs external image files, extract the embedded images after export and replace their data URLs with links to the saved files.

When you save resources separately, specify where to write the files and how the browser will find them.

- The file system output path, where your application writes generated images, fonts, audio, or video.
- The URL path the browser uses to load those files from the HTML page.

For a full image-linking implementation, see [Export Presentations to HTML with Externally Linked Images](/slides/python-net/exporting-presentations-to-html-with-externally-linked-images/).

## **Export Media Files**

[VideoPlayerHtmlController](https://reference.aspose.com/slides/python-net/aspose.slides.export/videoplayerhtmlcontroller/) exports video and audio files and writes HTML that can play them in a browser. Its constructor takes three arguments.

- `path`: the directory where generated media files will be written.
- `file_name`: the HTML file name being generated.
- `base_uri`: the base URI for media resources.

The controller can write a relative file name such as `video0.mp4` in the HTML. Save the HTML page and the media files in the same directory so the browser can resolve these links. If you publish the media in a separate directory such as `html-output/media`, check the generated links and update relative paths to include `media/` where needed.

Place `intro.mp4` in the working directory. This example creates a presentation with a video frame and saves the HTML page and its video as separate files in `html-output`.

```python
import os
from pathlib import Path

import aspose.slides as slides

output_directory = os.path.join(os.getcwd(), "html-output")
os.makedirs(output_directory, exist_ok=True)

html_file_name = "presentation.html"
media_base_uri = Path(output_directory).as_uri() + "/"

with slides.Presentation() as presentation:
    with open("intro.mp4", "rb") as video_stream:
        video = presentation.videos.add_video(
            video_stream,
            slides.LoadingStreamBehavior.READ_STREAM_AND_RELEASE)

    slide = presentation.slides[0]
    slide.shapes.add_video_frame(20, 20, 480, 270, video)

    controller = slides.export.VideoPlayerHtmlController(
        output_directory,
        html_file_name,
        media_base_uri)

    formatter = slides.export.HtmlFormatter.create_custom_formatter(controller)
    svg_options = slides.export.SVGOptions(controller)
    slide_image_format = slides.export.SlideImageFormat.svg(svg_options)

    html_options = slides.export.HtmlOptions(controller)
    html_options.html_formatter = formatter
    html_options.slide_image_format = slide_image_format

    html_file_path = os.path.join(output_directory, html_file_name)
    presentation.save(html_file_path, slides.export.SaveFormat.HTML, html_options)
```

Use output directories that are unique per export job, especially in server applications. Shared output paths can cause files from different conversions to overwrite each other.

## **Performance and Resource Management**

HTML conversion is a rendering operation, so processing time and memory use depend on slide count, image resolution, fonts, effects, charts, and embedded media. Higher [pictures_compression](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/pictures_compression/) DPI values, embedded fonts, SVG output, and retained cropped image areas can improve fidelity but usually increase output size.

For batch conversion, follow these guidelines.

- Dispose every [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) instance promptly.
- Use separate output directories for separate jobs.
- Avoid embedding common fonts unless fidelity requires it.
- Lower image DPI when the HTML is for preview or thumbnails.
- Keep the source presentation, generated HTML, and external resources together until deployment paths are final.

## **FAQ**

**Why is the generated HTML file large?**

The default export can embed resources directly in the HTML. Embedded fonts, high-DPI images, media, SVG content, and retained cropped image areas also increase size. Use external resources, exclude common fonts from embedding, and lower [pictures_compression](https://reference.aspose.com/slides/python-net/aspose.slides.export/htmloptions/pictures_compression/) when smaller output is more important than maximum fidelity.

**Why can font sizes look different in the exported HTML?**

PowerPoint measures font sizes in points (72 per inch), while HTML can express them in CSS pixels (96 per inch). Check the units first. For example, 24 CSS pixels equal 18 pt. A small difference such as 17.999819 pt instead of 18 pt can result from rounding during conversion.

**How should I choose base_uri for media export?**

Choose `base_uri` from the browser's point of view and pass it as an absolute URI. For local preview, you can derive it from the output directory with `Path(output_directory).as_uri() + "/"`. For deployment, use the absolute URL of the published media directory. If the generated HTML uses relative file names, make sure they resolve from the published HTML page.
