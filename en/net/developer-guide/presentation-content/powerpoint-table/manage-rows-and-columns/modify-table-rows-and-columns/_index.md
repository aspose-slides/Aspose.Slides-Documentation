---
title: Modify Table Rows and Columns in .NET
linktitle: Modify Rows and Columns
type: docs
weight: 10
url: /net/modify-table-rows-and-columns/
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
- .NET
- C#
- Aspose.Slides
description: "Use Aspose.Slides for .NET to adjust row height, clone rows and columns, and remove unwanted rows and columns from PowerPoint tables in C#."
---

## **Overview**

Use Aspose.Slides for .NET to adjust the height of a PowerPoint table row, copy rows or columns with their contents and formatting, or remove them as your data changes. The [Table](https://reference.aspose.com/slides/net/aspose.slides/table/) class implements [ITable](https://reference.aspose.com/slides/net/aspose.slides/itable/). Row and column indices start at zero.

For headers, text alignment, and alternating colors, see [Format Table Rows and Columns in .NET](/slides/net/format-table-rows-and-columns/).

## **Control Row Height**

Use [IRow.MinimalHeight](https://reference.aspose.com/slides/net/aspose.slides/irow/minimalheight/) to set a row's minimum height in points. It is a lower bound, not a fixed height. [IRow.Height](https://reference.aspose.com/slides/net/aspose.slides/irow/height/) returns the actual height and is read-only. Access the row through [ITable.Rows](https://reference.aspose.com/slides/net/aspose.slides/itable/rows/).

In the [sample presentation](row-height-input.pptx), the first shape on the first slide is a table. Its first row starts at 70 points. The cells use 18-point Arial text, wrapping, and 6-point top and bottom margins. The longer text in the second column wraps onto multiple lines. The example increases the minimum to 100 points, then decreases it to 20 points, prints the actual height after each change, and saves both results.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("row-height-input.pptx");
var table = (ITable)presentation.Slides[0].Shapes[0];
var row = table.Rows[0];

row.MinimalHeight = 100;
Console.WriteLine($"Increased: minimum = {row.MinimalHeight:F1}, actual = {row.Height:F1} pt");
presentation.Save("row-height-increased.pptx", SaveFormat.Pptx);

row.MinimalHeight = 20;
Console.WriteLine($"Decreased: minimum = {row.MinimalHeight:F1}, actual = {row.Height:F1} pt");
presentation.Save("row-height-decreased.pptx", SaveFormat.Pptx);
```

With the supplied presentation, increasing the minimum adds space to the row. Decreasing it removes that extra space, but the actual height remains greater than 20 points because the text and cell margins need more room. Reducing the minimum alone cannot force the row below the space required by its content.

Several factors affect the actual height:

- **Text and font size:** longer text, explicit line breaks, or a larger font can require more vertical space.
- **Wrapping and column width:** with wrapping enabled, a narrower [IColumn.Width](https://reference.aspose.com/slides/net/aspose.slides/icolumn/width/) can produce more lines. A wider column can reduce the space required vertically.
- **Cell margins:** [ICell.MarginTop](https://reference.aspose.com/slides/net/aspose.slides/icell/margintop/) and [ICell.MarginBottom](https://reference.aspose.com/slides/net/aspose.slides/icell/marginbottom/) add vertical space. [ICell.MarginLeft](https://reference.aspose.com/slides/net/aspose.slides/icell/marginleft/) and [ICell.MarginRight](https://reference.aspose.com/slides/net/aspose.slides/icell/marginright/) reduce the width available for text and can cause additional wrapping.

For this table without merged cells, the cell that needs the most vertical space determines the content-driven lower limit for the entire row. To make the row shorter, you may also need to shorten the text, reduce the font size or margins, or widen a column.

The images below show the same table at the same scale. In this run, the actual heights were 70, 100, and 55.2 points: the final row remained taller than its 20-point minimum. Exact text measurements can vary with the fonts available in your environment. Download the saved results: [increased minimum](row-height-increased.pptx) and [decreased minimum](row-height-decreased.pptx).

| Original: minimum 70 pt, actual 70 pt | Increased: minimum 100 pt, actual 100 pt | Decreased: minimum 20 pt, actual 55.2 pt |
| --- | --- | --- |
| ![Original table with a 70-point first row.](row-height-before.png) | ![Table after increasing the first row minimum to 100 points.](row-height-increased.png) | ![Table after decreasing the first row minimum to 20 points; wrapped text keeps the row taller than the minimum.](row-height-decreased.png) |

## **Clone a Table Row or Column**

Cloning preserves the contents and formatting of a row or column. Use [IRowCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/irowcollection/addclone/) or [IColumnCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/icolumncollection/addclone/) to append a copy to the table. To place the copy at a specific index, use [IRowCollection.InsertClone](https://reference.aspose.com/slides/net/aspose.slides/irowcollection/insertclone/) or [IColumnCollection.InsertClone](https://reference.aspose.com/slides/net/aspose.slides/icolumncollection/insertclone/).

The example adds a table with five rows and three columns to the first slide of an existing presentation. Row heights and column widths are in points. It appends copies of the first row and column and inserts copies of the second row and column at index 3 (the fourth position). The resulting table has seven rows and five columns. The table has no merged cells, so the example passes `false` to disable cloning into adjacent merged rows or columns.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("Test.pptx");
var slide = presentation.Slides[0];

var columnWidths = new double[] { 50, 50, 50 };
var rowHeights = new double[] { 50, 30, 30, 30, 30 };
var table = slide.Shapes.AddTable(100, 50, columnWidths, rowHeights);

table[0, 0].TextFrame.Text = "Row 1 Cell 1";
table[1, 0].TextFrame.Text = "Row 1 Cell 2";
table.Rows.AddClone(table.Rows[0], false);

table[0, 1].TextFrame.Text = "Row 2 Cell 1";
table[1, 1].TextFrame.Text = "Row 2 Cell 2";
table.Rows.InsertClone(3, table.Rows[1], false);

table.Columns.AddClone(table.Columns[0], false);
table.Columns.InsertClone(3, table.Columns[1], false);

presentation.Save("table_out.pptx", SaveFormat.Pptx);
```

## **Remove a Row or Column from a Table**

Use [IRowCollection.RemoveAt](https://reference.aspose.com/slides/net/aspose.slides/irowcollection/removeat/) to delete a row or [IColumnCollection.RemoveAt](https://reference.aspose.com/slides/net/aspose.slides/icolumncollection/removeat/) to delete a column. The indices of subsequent rows or columns decrease by one.

The example creates a three-by-three table with dimensions in points. Removing the row and column at index 1 leaves a two-by-two table containing the four original corner cells. The table has no merged cells, so the example passes `false` to disable removal of adjacent merged rows or columns.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var columnWidths = new double[] { 100, 50, 30 };
var rowHeights = new double[] { 30, 50, 30 };
var table = slide.Shapes.AddTable(100, 100, columnWidths, rowHeights);

table.Rows.RemoveAt(1, false);
table.Columns.RemoveAt(1, false);

presentation.Save("TestTable_out.pptx", SaveFormat.Pptx);
```

## **FAQ**

**Can I sort table rows like in Excel?**

No, Aspose.Slides tables don't have built-in sorting or filters. Sort your data in memory first, then repopulate the table rows in that order.
