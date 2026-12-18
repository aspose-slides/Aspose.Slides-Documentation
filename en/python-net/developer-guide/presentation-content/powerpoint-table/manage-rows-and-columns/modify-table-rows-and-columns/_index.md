---
title: Modify Table Rows and Columns in Python
linktitle: Modify Rows and Columns
type: docs
weight: 10
url: /python-net/modify-table-rows-and-columns/
keywords:
- table row
- table column
- row height
- minimum row height
- clone row
- clone column
- copy row
- copy column
- remove row
- remove column
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Use Aspose.Slides for Python via .NET to adjust row height, clone rows and columns, and remove unwanted rows and columns from PowerPoint tables."
---

## **Overview**

Use Aspose.Slides for Python via .NET to adjust the height of a PowerPoint table row, copy rows or columns with their contents and formatting, or remove them as your data changes. Use the [Table](https://reference.aspose.com/slides/python-net/aspose.slides/table/) class to access rows and columns. Row and column indices start at zero.

For headers, text alignment, and alternating colors, see [Format Table Rows and Columns in Python](/slides/python-net/format-table-rows-and-columns/).

## **Control Row Height**

Use [Row.minimal_height](https://reference.aspose.com/slides/python-net/aspose.slides/row/minimal_height/) to set a row's minimum height in points. It is a lower bound, not a fixed height. [Row.height](https://reference.aspose.com/slides/python-net/aspose.slides/row/height/) returns the actual height and is read-only. Access the row through [Table.rows](https://reference.aspose.com/slides/python-net/aspose.slides/table/rows/).

In the [sample presentation](row-height-input.pptx), the first shape on the first slide is a table. Its first row starts at 70 points. The cells use 18-point Arial text, wrapping, and 6-point top and bottom margins. The longer text in the second column wraps onto multiple lines. The example increases the minimum to 100 points, then decreases it to 20 points, prints the actual height after each change, and saves both results.

```python
import aspose.slides as slides

with slides.Presentation("row-height-input.pptx") as presentation:
    table = presentation.slides[0].shapes[0]
    row = table.rows[0]

    row.minimal_height = 100
    print(f"Increased: minimum = {row.minimal_height:.1f}, actual = {row.height:.1f} pt")
    presentation.save("row-height-increased.pptx", slides.export.SaveFormat.PPTX)

    row.minimal_height = 20
    print(f"Decreased: minimum = {row.minimal_height:.1f}, actual = {row.height:.1f} pt")
    presentation.save("row-height-decreased.pptx", slides.export.SaveFormat.PPTX)
```

With the supplied presentation, increasing the minimum adds space to the row. Decreasing it removes that extra space, but the actual height remains greater than 20 points because the text and cell margins need more room. Reducing the minimum alone cannot force the row below the space required by its content.

Several factors affect the actual height:

- **Text and font size:** longer text, explicit line breaks, or a larger font can require more vertical space.
- **Wrapping and column width:** with wrapping enabled, a narrower [Column.width](https://reference.aspose.com/slides/python-net/aspose.slides/column/width/) can produce more lines. A wider column can reduce the space required vertically.
- **Cell margins:** [Cell.margin_top](https://reference.aspose.com/slides/python-net/aspose.slides/cell/margin_top/) and [Cell.margin_bottom](https://reference.aspose.com/slides/python-net/aspose.slides/cell/margin_bottom/) add vertical space. [Cell.margin_left](https://reference.aspose.com/slides/python-net/aspose.slides/cell/margin_left/) and [Cell.margin_right](https://reference.aspose.com/slides/python-net/aspose.slides/cell/margin_right/) reduce the width available for text and can cause additional wrapping.

For this table without merged cells, the cell that needs the most vertical space determines the content-driven lower limit for the entire row. To make the row shorter, you may also need to shorten the text, reduce the font size or margins, or widen a column.

The images below show the same table at the same scale. In this run, the actual heights were 70, 100, and 55.2 points: the final row remained taller than its 20-point minimum. Exact text measurements can vary with the fonts available in your environment. Download the saved results: [increased minimum](row-height-increased.pptx) and [decreased minimum](row-height-decreased.pptx).

| Original: minimum 70 pt, actual 70 pt | Increased: minimum 100 pt, actual 100 pt | Decreased: minimum 20 pt, actual 55.2 pt |
| --- | --- | --- |
| ![Original table with a 70-point first row.](row-height-before.png) | ![Table after increasing the first row minimum to 100 points.](row-height-increased.png) | ![Table after decreasing the first row minimum to 20 points; wrapped text keeps the row taller than the minimum.](row-height-decreased.png) |

## **Clone a Table Row or Column**

Cloning preserves the contents and formatting of a row or column. Use [RowCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/rowcollection/add_clone/) or [ColumnCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/columncollection/add_clone/) to append a copy to the table. To place the copy at a specific index, use [RowCollection.insert_clone](https://reference.aspose.com/slides/python-net/aspose.slides/rowcollection/insert_clone/) or [ColumnCollection.insert_clone](https://reference.aspose.com/slides/python-net/aspose.slides/columncollection/insert_clone/).

The example adds a table with five rows and three columns to the first slide of an existing presentation (`Test.pptx`). Row heights and column widths are in points. It appends copies of the first row and column and inserts copies of the second row and column at index 3 (the fourth position). The resulting table has seven rows and five columns. The table has no merged cells, so the example passes `False` to disable cloning into adjacent merged rows or columns.

```python
import aspose.slides as slides

with slides.Presentation("Test.pptx") as presentation:
    slide = presentation.slides[0]

    column_widths = [50, 50, 50]
    row_heights = [50, 30, 30, 30, 30]
    table = slide.shapes.add_table(100, 50, column_widths, row_heights)

    table.rows[0][0].text_frame.text = "Row 1 Cell 1"
    table.rows[0][1].text_frame.text = "Row 1 Cell 2"
    table.rows.add_clone(table.rows[0], False)

    table.rows[1][0].text_frame.text = "Row 2 Cell 1"
    table.rows[1][1].text_frame.text = "Row 2 Cell 2"
    table.rows.insert_clone(3, table.rows[1], False)

    table.columns.add_clone(table.columns[0], False)
    table.columns.insert_clone(3, table.columns[1], False)

    presentation.save("table_out.pptx", slides.export.SaveFormat.PPTX)
```

## **Remove a Row or Column from a Table**

Use [RowCollection.remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/rowcollection/remove_at/) to delete a row or [ColumnCollection.remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/columncollection/remove_at/) to delete a column. The indices of subsequent rows or columns decrease by one.

The example creates a three-by-three table with dimensions in points. Removing the row and column at index 1 leaves a two-by-two table containing the four original corner cells. The table has no merged cells, so the example passes `False` to disable removal of adjacent merged rows or columns.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    column_widths = [100, 50, 30]
    row_heights = [30, 50, 30]
    table = slide.shapes.add_table(100, 100, column_widths, row_heights)

    table.rows.remove_at(1, False)
    table.columns.remove_at(1, False)

    presentation.save("TestTable_out.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**Can I sort table rows like in Excel?**

No, Aspose.Slides tables don't have built-in sorting or filters. Sort your data in memory first, then repopulate the table rows in that order.
