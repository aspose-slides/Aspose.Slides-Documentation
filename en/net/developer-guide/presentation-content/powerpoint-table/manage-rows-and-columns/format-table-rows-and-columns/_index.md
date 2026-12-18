---
title: Format Table Rows and Columns in .NET
linktitle: Format Rows and Columns
type: docs
weight: 20
url: /net/format-table-rows-and-columns/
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
- .NET
- C#
- Aspose.Slides
description: "Format PowerPoint table headers, align text across rows and columns, and apply alternating colors with Aspose.Slides for .NET in C#."
---

## **Overview**

Use Aspose.Slides for .NET to highlight a header row, format text across a row or column, or alternate fill colors to make a PowerPoint table easier to read. Row and column indices start at zero. When you access a cell through [ITable](https://reference.aspose.com/slides/net/aspose.slides/itable/), specify the column index first and the row index second.

To change row height or add and remove rows and columns, see [Modify Table Rows and Columns in .NET](/slides/net/modify-table-rows-and-columns/).

## **Get Table Style Properties**

A table style controls how headers and alternating rows or columns look. [StylePreset](https://reference.aspose.com/slides/net/aspose.slides/itable/stylepreset/) identifies the preset applied to the table. It does not include formatting overrides on individual cells. For details on copying a preset between tables, see [Get Table Style Properties](/slides/net/manage-table/#get-table-style-properties).

This example creates a table with two columns and three rows, applies [TableStylePreset.DarkStyle1](https://reference.aspose.com/slides/net/aspose.slides/tablestylepreset/), and turns off header formatting. It prints `DarkStyle1` and saves the presentation for use in the header and text formatting examples below.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var columnWidths = new double[] { 100, 150 };
var rowHeights = new double[] { 60, 60, 60 };

var table = slide.Shapes.AddTable(10, 10, columnWidths, rowHeights);
table.StylePreset = TableStylePreset.DarkStyle1;

table.FirstRow = false;
table[0, 0].TextFrame.Text = "Item";
table[1, 0].TextFrame.Text = "Quantity";
table[0, 1].TextFrame.Text = "Pens";
table[1, 1].TextFrame.Text = "12";
table[0, 2].TextFrame.Text = "Folders";
table[1, 2].TextFrame.Text = "6";

Console.WriteLine(table.StylePreset);

presentation.Save("table.pptx", SaveFormat.Pptx);
```

## **Set the First Row as a Header**

Set [ITable.FirstRow](https://reference.aspose.com/slides/net/aspose.slides/itable/firstrow/) to `true` to apply the table style's header formatting to the first row. The example formats the table created in [Get Table Style Properties](#get-table-style-properties), which is the first shape on the first slide. The selected style determines how the header cells appear.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("table.pptx");
var slide = presentation.Slides[0];

var table = (ITable)slide.Shapes[0];
table.FirstRow = true;

presentation.Save("First_row_header.pptx", SaveFormat.Pptx);
```

## **Set Text Formatting on the Table Row Level**

Use [IBulkTextFormattable.SetTextFormat](https://reference.aspose.com/slides/net/aspose.slides/ibulktextformattable/settextformat/) to format text in every cell of a row. The example uses a table with at least two rows as the first shape on the first slide.

In the first row, [BasePortionFormat.FontHeight](https://reference.aspose.com/slides/net/aspose.slides/baseportionformat/fontheight/) sets the font size to 25 points. The example right-aligns the paragraphs with [IParagraphFormat.Alignment](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/alignment/) and sets [IParagraphFormat.MarginRight](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/marginright/) to 20 points. In the second row, [TextFrameFormat.TextVerticalType](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/textverticaltype/) makes the text run vertically.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("table.pptx");
var slide = presentation.Slides[0];

var table = (ITable)slide.Shapes[0];

var portionFormat = new PortionFormat { FontHeight = 25 };
table.Rows[0].SetTextFormat(portionFormat);

var paragraphFormat = new ParagraphFormat { Alignment = TextAlignment.Right, MarginRight = 20 };
table.Rows[0].SetTextFormat(paragraphFormat);

var textFrameFormat = new TextFrameFormat { TextVerticalType = TextVerticalType.Vertical };
table.Rows[1].SetTextFormat(textFrameFormat);

presentation.Save("row_formatting.pptx", SaveFormat.Pptx);
```

## **Set Text Formatting on the Table Column Level**

Use [IBulkTextFormattable.SetTextFormat](https://reference.aspose.com/slides/net/aspose.slides/ibulktextformattable/settextformat/) to format text in every cell of a column. The example uses a table with at least two columns as the first shape on the first slide.

In the first column, [BasePortionFormat.FontHeight](https://reference.aspose.com/slides/net/aspose.slides/baseportionformat/fontheight/) sets the font size to 25 points. The example right-aligns the paragraphs with [IParagraphFormat.Alignment](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/alignment/) and sets [IParagraphFormat.MarginRight](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/marginright/) to 20 points. In the second column, [TextFrameFormat.TextVerticalType](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/textverticaltype/) makes the text run vertically.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("table.pptx");
var slide = presentation.Slides[0];

var table = (ITable)slide.Shapes[0];

var portionFormat = new PortionFormat { FontHeight = 25 };
table.Columns[0].SetTextFormat(portionFormat);

var paragraphFormat = new ParagraphFormat { Alignment = TextAlignment.Right, MarginRight = 20 };
table.Columns[0].SetTextFormat(paragraphFormat);

var textFrameFormat = new TextFrameFormat { TextVerticalType = TextVerticalType.Vertical };
table.Columns[1].SetTextFormat(textFrameFormat);

presentation.Save("column_formatting.pptx", SaveFormat.Pptx);
```

## **Apply Row or Column Banding**

Set [HorizontalBanding](https://reference.aspose.com/slides/net/aspose.slides/itable/horizontalbanding/) to alternate row fills or [VerticalBanding](https://reference.aspose.com/slides/net/aspose.slides/itable/verticalbanding/) to alternate column fills. The table style supplies the band colors. To keep a particular cell the same color in every configuration, set its [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/icellformat/fillformat/) to a solid fill.

The example saves three versions of the same table. Only the two banding flags change between saves.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var widths = new double[] { 100, 100, 100, 100 };
var heights = new double[] { 50, 50, 50, 50 };

var table = slide.Shapes.AddTable(40, 40, widths, heights);
table.StylePreset = TableStylePreset.MediumStyle2Accent1;
table.FirstRow = false;
table.FirstCol = false;
table.LastRow = false;
table.LastCol = false;

for (int row = 0; row < heights.Length; row++)
{
    for (int column = 0; column < widths.Length; column++)
    {
        table[column, row].TextFrame.Text = $"{row + 1},{column + 1}";
    }
}

var fill = table[1, 1].CellFormat.FillFormat;
fill.FillType = FillType.Solid;
fill.SolidFillColor.Color = Color.Orange;

table.HorizontalBanding = true;
table.VerticalBanding = false;
presentation.Save("rows.pptx", SaveFormat.Pptx);

table.HorizontalBanding = false;
table.VerticalBanding = true;
presentation.Save("columns.pptx", SaveFormat.Pptx);

table.VerticalBanding = false;
presentation.Save("off.pptx", SaveFormat.Pptx);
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
