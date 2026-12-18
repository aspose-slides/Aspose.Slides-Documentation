---
title: Import and Export PowerPoint Paragraphs in Python
linktitle: Import and Export
type: docs
weight: 50
url: /python-net/paragraph-import-export/
keywords:
- import HTML
- export HTML
- paragraph to HTML
- UTF-8
- HTML clipboard fragment
- paragraph to image
- PNG
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Import HTML into PowerPoint paragraphs, export formatted text as UTF-8 HTML or clipboard fragments, and render paragraphs as PNG images with Aspose.Slides for Python via .NET."
---

## **Overview**

Use HTML to bring text into a presentation or export existing paragraphs for use outside it. This article also shows how to render individual paragraphs as images, including paragraphs in table cells.

## **Import HTML Text into Paragraphs**

Use [ParagraphCollection.add_from_html](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphcollection/add_from_html/) to convert HTML markup into paragraphs and portions in a text frame.

Save a UTF-8 file named `file.html` in the working directory. For example, use `<p>Status: <b>Ready</b></p><p>Next steps</p>` to create two paragraphs with “Ready” in bold.

This Python example reads HTML from a file and passes the markup to [ParagraphCollection.add_from_html](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphcollection/add_from_html/). It clears the text frame's default paragraph so that the frame contains only the imported content. The rectangular shape leaves a 10-point margin on each side of the slide:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape_width = presentation.slide_size.size.width - 20
    shape_height = presentation.slide_size.size.height - 20
    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, shape_width, shape_height)
    shape.fill_format.fill_type = slides.FillType.NO_FILL
    shape.text_frame.paragraphs.clear()

    with open("file.html", "r", encoding="utf-8") as html_stream:
        html = html_stream.read()

    shape.text_frame.paragraphs.add_from_html(html)
    presentation.save("html_text.pptx", slides.export.SaveFormat.PPTX)
```

## **Export Paragraph Text to HTML**

Use [ParagraphCollection.export_to_html](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphcollection/export_to_html/) to export a selected range of paragraphs as HTML. When reusing presentation text on a website, you may want to preserve local emphasis without carrying over the presentation's font, size, or text box styles. Set [TextToHtmlConversionOptions.text_inheritance_limit](https://reference.aspose.com/slides/python-net/aspose.slides.export/texttohtmlconversionoptions/text_inheritance_limit/) to control how far the exporter follows formatting inheritance.

Download [the sample presentation](text-inheritance.pptx) and place it in the application's working directory. Its first slide contains one text shape with the text "Inherited text; explicit red 18pt". The input deliberately uses several formatting levels:

- The presentation's default text style supplies Calibri and a size of 28 pt.
- The text frame's first-level text style supplies blue text and italics.
- The paragraph explicitly sets bold text.
- The second portion, "explicit red 18pt", explicitly sets red text and a size of 18 pt.

The following complete example exports the same paragraphs three times. It passes [TextToHtmlConversionOptions](https://reference.aspose.com/slides/python-net/aspose.slides.export/texttohtmlconversionoptions/) to the export method and writes each result as a separate UTF-8 HTML file:

```python
import aspose.slides as slides

with slides.Presentation("text-inheritance.pptx") as presentation:
    slide = presentation.slides[0]
    text_shape = slide.shapes[0] if slide.shapes.count else None

    if isinstance(text_shape, slides.AutoShape) and text_shape.text_frame is not None and text_shape.text_frame.paragraphs.count > 0:
        paragraphs = text_shape.text_frame.paragraphs
        modes = {
            "All": slides.export.TextInheritanceLimit.ALL,
            "TextBox": slides.export.TextInheritanceLimit.TEXT_BOX,
            "ParagraphOnly": slides.export.TextInheritanceLimit.PARAGRAPH_ONLY,
        }

        for name, mode in modes.items():
            options = slides.export.TextToHtmlConversionOptions()
            options.text_inheritance_limit = mode

            html = paragraphs.export_to_html(0, paragraphs.count, options)
            with open(f"{name}.html", "w", encoding="utf-8") as html_stream:
                html_stream.write(html)
    else:
        print("The first shape must contain text.")
```

The generated HTML contains the following CSS for the first portion, "Inherited text; ". The table lists the relevant declarations; other generated properties are omitted for clarity.

| Output | Relevant CSS for the first portion | Appearance |
| --- | --- | --- |
| `All.html` | `font-family:'Calibri'; font-size:28pt; color:#0000ff; font-style:italic; font-weight:bold` | Blue, bold, italic text at 28 pt in Calibri, if that font is available. |
| `TextBox.html` | `color:#0000ff; font-style:italic; font-weight:bold` | Blue, bold, italic text; the surrounding page or browser supplies the font family and size. |
| `ParagraphOnly.html` | `font-weight:bold` | Bold text; the surrounding page or browser supplies the font family, size, color, and italic style. |

The second portion retains `color:#ff0000`, `font-size:18pt`, and `font-weight:bold` in all three outputs. It also retains italics with `ALL` and `TEXT_BOX`, but not with `PARAGRAPH_ONLY`. Restricting inheritance therefore does not remove formatting explicitly assigned to a paragraph or portion.

Open the files in the same browser to compare them. In the two restricted modes, omitted CSS properties are resolved by the destination page's styles or browser defaults, so the resulting appearance depends on where the HTML is used.

## **Save Exported Paragraphs as UTF-8 HTML**

[TextToHtmlConversionOptions.encoding_name](https://reference.aspose.com/slides/python-net/aspose.slides.export/texttohtmlconversionoptions/encoding_name/) sets the charset declared in the HTML string returned by [ParagraphCollection.export_to_html](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphcollection/export_to_html/). When you save that string, the `encoding` argument to Python’s `open` determines the actual bytes. Use the same encoding for both so the browser can decode multilingual text correctly. The example limits inheritance to the paragraph so the exported text does not inherit the shape’s text color.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, 400, 100)
    shape.text_frame.text = "Café | Ωω | 日本語 | 😀"

    options = slides.export.TextToHtmlConversionOptions()
    options.text_inheritance_limit = slides.export.TextInheritanceLimit.PARAGRAPH_ONLY
    options.encoding_name = "utf-8"
    options.add_clipboard_fragment_header = False

    paragraphs = shape.text_frame.paragraphs
    html = paragraphs.export_to_html(0, paragraphs.count, options)
    with open("paragraphs.html", "w", encoding="utf-8") as html_stream:
        html_stream.write(html)
```

The saved file declares `charset=utf-8` and contains UTF-8 bytes. Opening `paragraphs.html` in a browser preserves the text “Café | Ωω | 日本語 | 😀”.

## **Generate an HTML Clipboard Fragment**

Set [TextToHtmlConversionOptions.add_clipboard_fragment_header](https://reference.aspose.com/slides/python-net/aspose.slides.export/texttohtmlconversionoptions/add_clipboard_fragment_header/) to `False` for ordinary HTML or `True` to include a clipboard header. Both calls return a string. The header gives the UTF-8 byte offsets of the surrounding HTML (`StartHTML` and `EndHTML`) and the content to paste (`StartFragment` and `EndFragment`).

This example exports two formatted paragraphs as ordinary HTML (`html`) and as an HTML clipboard fragment (`clipboard_html`). Writing the fragment to the system clipboard is a separate application step. A clipboard API that accepts raw HTML clipboard bytes requires UTF-8 without a BOM.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, 400, 100)
    paragraphs = shape.text_frame.paragraphs
    paragraphs.clear()
    paragraphs.add_from_html("<p>Status: <b>Ready</b></p><p><i>Next steps</i></p>")

    options = slides.export.TextToHtmlConversionOptions()
    options.add_clipboard_fragment_header = False
    html = paragraphs.export_to_html(0, paragraphs.count, options)

    options.add_clipboard_fragment_header = True
    clipboard_html = paragraphs.export_to_html(0, paragraphs.count, options)
```

## **Render a Paragraph as an Image**

[Paragraph.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/paragraph/get_image/) renders an individual paragraph directly and returns an [IImage](https://reference.aspose.com/slides/python-net/aspose.slides/iimage/). Save the result to a file or stream with [IImage.save](https://reference.aspose.com/slides/python-net/aspose.slides/iimage/save/). You do not need to render the containing shape or crop a bitmap manually.

[Paragraph.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/paragraph/get_image/) can return `None` if the paragraph cannot be found in its parent collection, has no valid rendering bounds, or cannot be rendered. Check the result before saving it and dispose of the returned image after use.

### **Render a Paragraph at the Default Scale**

Download [sample.pptx](sample.pptx) to your working directory. It contains one slide whose first shape is a text box containing three paragraphs.

![The text box with three paragraphs](paragraph_to_image_input.png)

The following example selects the second paragraph at index 1 and calls [Paragraph.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/paragraph/get_image/) without scale parameters. It checks that the shape contains the required paragraph and that rendering returns an image before calling [IImage.save](https://reference.aspose.com/slides/python-net/aspose.slides/iimage/save/) to save it in PNG format. The `with` statement disposes of the image after use.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    shape = shapes[0] if shapes.count else None

    if isinstance(shape, slides.AutoShape) and shape.text_frame is not None and shape.text_frame.paragraphs.count > 1:
        paragraph = shape.text_frame.paragraphs[1]
        paragraph_image = paragraph.get_image()

        if paragraph_image is not None:
            with paragraph_image:
                paragraph_image.save("paragraph.png", slides.ImageFormat.PNG)
        else:
            print("The paragraph could not be rendered.")
    else:
        print("The expected text shape or paragraph was not found.")
```

The result:

![The paragraph image](paragraph_to_image_output.png)

### **Render a Paragraph in a Table Cell with Scaling**

Use the [Paragraph.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/paragraph/get_image/) overload that accepts `scale_x` and `scale_y` parameters to set the horizontal and vertical scale factors. The following example creates a table, renders the paragraph in its first cell at twice its default width and height, and saves the result as a PNG image.

```python
import aspose.slides as slides

scale_x = 2
scale_y = 2

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    table = slide.shapes.add_table(50, 50, [300], [80])
    paragraph = table.rows[0][0].text_frame.paragraphs[0]
    paragraph.text = "Text in a table cell"

    paragraph_image = paragraph.get_image(scale_x, scale_y)
    if paragraph_image is not None:
        with paragraph_image:
            paragraph_image.save("table_paragraph.png", slides.ImageFormat.PNG)
    else:
        print("The paragraph could not be rendered.")
```

A scale factor of `1` keeps that axis at its default pixel size. For example, `2` for both factors produces an image whose width and height are approximately twice the default dimensions, resulting in four times as many pixels. Larger factors generally produce sharper text for zooming or high-resolution output, but they also increase memory use and file size. Factors below `1` produce smaller images with less detail. Use equal factors to preserve the paragraph's aspect ratio; different horizontal and vertical factors stretch the output independently.

Rendering a whole shape with [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) remains useful when the output must include the shape's fill, border, or other visual context. For a paragraph-only image, use [Paragraph.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/paragraph/get_image/).

## **FAQ**

**How do I keep local formatting when exporting text to a website?**

Use the [paragraph-only inheritance setting](#export-paragraph-text-to-html) to keep formatting assigned to paragraphs and portions while letting the website supply other styles.

**Why does the exported HTML start with byte offsets?**

The [clipboard header](#generate-an-html-clipboard-fragment) identifies the fragment to paste. Disable the header when saving a standalone HTML file.

**Can I export just the text from a table cell as an image?**

Yes. [Render the paragraph in the cell](#render-a-paragraph-in-a-table-cell-with-scaling) to omit the table borders and background.
