---
title: Format Table Rows and Columns in Python
linktitle: Format Rows and Columns
type: docs
weight: 20
url: /python-net/format-table-rows-and-columns/
keywords:
- table row
- table column
- first row
- table header
- row text formatting
- column text formatting
- table style
- row banding
- column banding
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Format PowerPoint table headers, align text across rows and columns, and apply alternating colors with Aspose.Slides for Python via .NET."
---

## **Overview**

Use Aspose.Slides for Python via .NET to highlight a header row, format text across a row or column, or alternate fill colors to make a PowerPoint table easier to read. Row and column indices start at zero. When you access a cell through [Table.rows](https://reference.aspose.com/slides/python-net/aspose.slides/table/rows/), specify the row index first and the column index second, as in `table.rows[row][column]`.

To change row height or add and remove rows and columns, see [Modify Table Rows and Columns in Python](/slides/python-net/modify-table-rows-and-columns/).

## **Get Table Style Properties**

A table style controls how headers and alternating rows or columns look. [style_preset](https://reference.aspose.com/slides/python-net/aspose.slides/table/style_preset/) identifies the preset applied to the table. It does not include formatting overrides on individual cells. For details on copying a preset between tables, see [Get Table Style Properties](/slides/python-net/manage-table/#get-table-style-properties).

This example creates a table with two columns and three rows, applies [TableStylePreset.DARK_STYLE1](https://reference.aspose.com/slides/python-net/aspose.slides/tablestylepreset/), and turns off header formatting. It prints `DARK_STYLE1` and saves the presentation for use in the header and text formatting examples below.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    column_widths = [100, 150]
    row_heights = [60, 60, 60]

    table = slide.shapes.add_table(10, 10, column_widths, row_heights)
    table.style_preset = slides.TableStylePreset.DARK_STYLE1

    table.first_row = False
    table.rows[0][0].text_frame.text = "Item"
    table.rows[0][1].text_frame.text = "Quantity"
    table.rows[1][0].text_frame.text = "Pens"
    table.rows[1][1].text_frame.text = "12"
    table.rows[2][0].text_frame.text = "Folders"
    table.rows[2][1].text_frame.text = "6"

    print(table.style_preset.name)

    presentation.save("table.pptx", slides.export.SaveFormat.PPTX)
```

## **Set the First Row as a Header**

Set [Table.first_row](https://reference.aspose.com/slides/python-net/aspose.slides/table/first_row/) to `True` to apply the table style's header formatting to the first row. The example formats the table created in [Get Table Style Properties](#get-table-style-properties), which is the first shape on the first slide. The selected style determines how the header cells appear.

```python
import aspose.slides as slides

with slides.Presentation("table.pptx") as presentation:
    slide = presentation.slides[0]

    table = slide.shapes[0]
    table.first_row = True

    presentation.save("First_row_header.pptx", slides.export.SaveFormat.PPTX)
```

## **Set Text Formatting on the Table Row Level**

Use [Row.set_text_format](https://reference.aspose.com/slides/python-net/aspose.slides/row/set_text_format/) to format text in every cell of a row. The example uses a table with at least two rows as the first shape on the first slide.

In the first row, [PortionFormat.font_height](https://reference.aspose.com/slides/python-net/aspose.slides/portionformat/font_height/) sets the font size to 25 points. The example right-aligns the paragraphs with [ParagraphFormat.alignment](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphformat/alignment/) and sets [ParagraphFormat.margin_right](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphformat/margin_right/) to 20 points. In the second row, [TextFrameFormat.text_vertical_type](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/text_vertical_type/) makes the text run vertically.

```python
import aspose.slides as slides

with slides.Presentation("table.pptx") as presentation:
    slide = presentation.slides[0]

    table = slide.shapes[0]

    portion_format = slides.PortionFormat()
    portion_format.font_height = 25
    table.rows[0].set_text_format(portion_format)

    paragraph_format = slides.ParagraphFormat()
    paragraph_format.alignment = slides.TextAlignment.RIGHT
    paragraph_format.margin_right = 20
    table.rows[0].set_text_format(paragraph_format)

    text_frame_format = slides.TextFrameFormat()
    text_frame_format.text_vertical_type = slides.TextVerticalType.VERTICAL
    table.rows[1].set_text_format(text_frame_format)

    presentation.save("row_formatting.pptx", slides.export.SaveFormat.PPTX)
```

## **Set Text Formatting on the Table Column Level**

Use [Column.set_text_format](https://reference.aspose.com/slides/python-net/aspose.slides/column/set_text_format/) to format text in every cell of a column. The example uses a table with at least two columns as the first shape on the first slide.

In the first column, [PortionFormat.font_height](https://reference.aspose.com/slides/python-net/aspose.slides/portionformat/font_height/) sets the font size to 25 points. The example right-aligns the paragraphs with [ParagraphFormat.alignment](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphformat/alignment/) and sets [ParagraphFormat.margin_right](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphformat/margin_right/) to 20 points. In the second column, [TextFrameFormat.text_vertical_type](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/text_vertical_type/) makes the text run vertically.

```python
import aspose.slides as slides

with slides.Presentation("table.pptx") as presentation:
    slide = presentation.slides[0]

    table = slide.shapes[0]

    portion_format = slides.PortionFormat()
    portion_format.font_height = 25
    table.columns[0].set_text_format(portion_format)

    paragraph_format = slides.ParagraphFormat()
    paragraph_format.alignment = slides.TextAlignment.RIGHT
    paragraph_format.margin_right = 20
    table.columns[0].set_text_format(paragraph_format)

    text_frame_format = slides.TextFrameFormat()
    text_frame_format.text_vertical_type = slides.TextVerticalType.VERTICAL
    table.columns[1].set_text_format(text_frame_format)

    presentation.save("column_formatting.pptx", slides.export.SaveFormat.PPTX)
```

## **Apply Row or Column Banding**

Set [horizontal_banding](https://reference.aspose.com/slides/python-net/aspose.slides/table/horizontal_banding/) to alternate row fills or [vertical_banding](https://reference.aspose.com/slides/python-net/aspose.slides/table/vertical_banding/) to alternate column fills. The table style supplies the band colors. To keep a particular cell the same color in every configuration, set its [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/cellformat/fill_format/) to a solid fill.

The example saves three versions of the same table. Only the two banding flags change between saves.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    column_widths = [100] * 4
    row_heights = [50] * 4

    table = slide.shapes.add_table(40, 40, column_widths, row_heights)
    table.style_preset = slides.TableStylePreset.MEDIUM_STYLE_2_ACCENT_1
    table.first_row = False
    table.first_col = False
    table.last_row = False
    table.last_col = False

    for row in range(len(row_heights)):
        for column in range(len(column_widths)):
            table.rows[row][column].text_frame.text = f"{row + 1},{column + 1}"

    fill = table.rows[1][1].cell_format.fill_format
    fill.fill_type = slides.FillType.SOLID
    fill.solid_fill_color.color = "#FFA500"

    table.horizontal_banding = True
    table.vertical_banding = False
    presentation.save("rows.pptx", slides.export.SaveFormat.PPTX)

    table.horizontal_banding = False
    table.vertical_banding = True
    presentation.save("columns.pptx", slides.export.SaveFormat.PPTX)

    table.vertical_banding = False
    presentation.save("off.pptx", slides.export.SaveFormat.PPTX)
```

In PowerPoint, cell `2,2` stays orange in all three versions. Its neighbors alternate in color by row or by column and share a single fill when both flags are off.

| Row banding | Column banding | Both off |
| --- | --- | --- |
| ![Alternating row fills with cell 2,2 in orange.](row-banding.png) | ![Alternating column fills with cell 2,2 in orange.](column-banding.png) | ![Uniform fill except for the orange cell.](banding-off.png) |

## **FAQ**

**Can I apply PowerPoint themes/styles to a table that's already created?**

Yes. The table inherits the slide/layout/master theme, and you can still override fills, borders, and text colors on top of that theme.

**Can I have banded (striped) columns while keeping custom colors on specific cells?**

Yes. Enable banded columns and apply a local fill to the cells you want to highlight. See [Apply Row or Column Banding](#apply-row-or-column-banding).
