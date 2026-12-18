---
title: Format Table Rows and Columns on Android
linktitle: Format Rows and Columns
type: docs
weight: 20
url: /androidjava/format-table-rows-and-columns/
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
- Android
- Java
- Aspose.Slides
description: "Format PowerPoint table headers, align text across rows and columns, and apply alternating colors with Aspose.Slides for Android via Java."
---

## **Overview**

Use Aspose.Slides for Android via Java to highlight a header row, format text across a row or column, or alternate fill colors to make a PowerPoint table easier to read. Row and column indices start at zero. When you access a cell through [ITable](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/), specify the column index first and the row index second.

To change row height or add and remove rows and columns, see [Modify Table Rows and Columns on Android](/slides/androidjava/modify-table-rows-and-columns/).

## **Get Table Style Properties**

A table style controls how headers and alternating rows or columns look. [getStylePreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/#getStylePreset--) identifies the preset applied to the table. It does not include formatting overrides on individual cells. For details on copying a preset between tables, see [Get Table Style Properties](/slides/androidjava/manage-table/#get-table-style-properties).

This example creates a table with two columns and three rows, applies [TableStylePreset.DarkStyle1](https://reference.aspose.com/slides/androidjava/com.aspose.slides/tablestylepreset/#DarkStyle1), and turns off header formatting. It prints the integer value corresponding to `DarkStyle1` and saves the presentation for use in the header and text formatting examples below.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    double[] columnWidths = new double[] { 100, 150 };
    double[] rowHeights = new double[] { 60, 60, 60 };

    ITable table = slide.getShapes().addTable(10, 10, columnWidths, rowHeights);
    table.setStylePreset(TableStylePreset.DarkStyle1);

    table.setFirstRow(false);
    table.get_Item(0, 0).getTextFrame().setText("Item");
    table.get_Item(1, 0).getTextFrame().setText("Quantity");
    table.get_Item(0, 1).getTextFrame().setText("Pens");
    table.get_Item(1, 1).getTextFrame().setText("12");
    table.get_Item(0, 2).getTextFrame().setText("Folders");
    table.get_Item(1, 2).getTextFrame().setText("6");

    System.out.println(table.getStylePreset());

    presentation.save("table.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set the First Row as a Header**

Call [ITable.setFirstRow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/#setFirstRow-boolean-) with `true` to apply the table style's header formatting to the first row. The example formats the table created in [Get Table Style Properties](#get-table-style-properties), which is the first shape on the first slide. The selected style determines how the header cells appear.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("table.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    ITable table = (ITable)slide.getShapes().get_Item(0);
    table.setFirstRow(true);

    presentation.save("First_row_header.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set Text Formatting on the Table Row Level**

Use [IBulkTextFormattable.setTextFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibulktextformattable/#setTextFormat-com.aspose.slides.IPortionFormat-) to format text in every cell of a row. The example uses a table with at least two rows as the first shape on the first slide.

In the first row, [BasePortionFormat.setFontHeight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/baseportionformat/#setFontHeight-float-) sets the font size to 25 points. The example right-aligns the paragraphs with [IParagraphFormat.setAlignment](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraphformat/#setAlignment-int-) and uses [IParagraphFormat.setMarginRight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraphformat/#setMarginRight-float-) to set a 20-point right margin. In the second row, [TextFrameFormat.setTextVerticalType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textframeformat/#setTextVerticalType-byte-) makes the text run vertically.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("table.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    ITable table = (ITable)slide.getShapes().get_Item(0);

    PortionFormat portionFormat = new PortionFormat();
    portionFormat.setFontHeight(25);
    table.getRows().get_Item(0).setTextFormat(portionFormat);

    ParagraphFormat paragraphFormat = new ParagraphFormat();
    paragraphFormat.setAlignment(TextAlignment.Right);
    paragraphFormat.setMarginRight(20);
    table.getRows().get_Item(0).setTextFormat(paragraphFormat);

    TextFrameFormat textFrameFormat = new TextFrameFormat();
    textFrameFormat.setTextVerticalType(TextVerticalType.Vertical);
    table.getRows().get_Item(1).setTextFormat(textFrameFormat);

    presentation.save("row_formatting.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set Text Formatting on the Table Column Level**

Use [IBulkTextFormattable.setTextFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibulktextformattable/#setTextFormat-com.aspose.slides.IPortionFormat-) to format text in every cell of a column. The example uses a table with at least two columns as the first shape on the first slide.

In the first column, [BasePortionFormat.setFontHeight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/baseportionformat/#setFontHeight-float-) sets the font size to 25 points. The example right-aligns the paragraphs with [IParagraphFormat.setAlignment](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraphformat/#setAlignment-int-) and uses [IParagraphFormat.setMarginRight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraphformat/#setMarginRight-float-) to set a 20-point right margin. In the second column, [TextFrameFormat.setTextVerticalType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textframeformat/#setTextVerticalType-byte-) makes the text run vertically.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("table.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    ITable table = (ITable)slide.getShapes().get_Item(0);

    PortionFormat portionFormat = new PortionFormat();
    portionFormat.setFontHeight(25);
    table.getColumns().get_Item(0).setTextFormat(portionFormat);

    ParagraphFormat paragraphFormat = new ParagraphFormat();
    paragraphFormat.setAlignment(TextAlignment.Right);
    paragraphFormat.setMarginRight(20);
    table.getColumns().get_Item(0).setTextFormat(paragraphFormat);

    TextFrameFormat textFrameFormat = new TextFrameFormat();
    textFrameFormat.setTextVerticalType(TextVerticalType.Vertical);
    table.getColumns().get_Item(1).setTextFormat(textFrameFormat);

    presentation.save("column_formatting.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Apply Row or Column Banding**

Use [setHorizontalBanding](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/#setHorizontalBanding-boolean-) to alternate row fills or [setVerticalBanding](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/#setVerticalBanding-boolean-) to alternate column fills. The table style supplies the band colors. To keep a particular cell the same color in every configuration, use [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icellformat/#getFillFormat--) to apply a solid fill.

The example saves three versions of the same table. Only the two banding flags change between saves.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    double[] columnWidths = { 100, 100, 100, 100 };
    double[] rowHeights = { 50, 50, 50, 50 };

    ITable table = slide.getShapes().addTable(40, 40, columnWidths, rowHeights);
    table.setStylePreset(TableStylePreset.MediumStyle2Accent1);
    table.setFirstRow(false);
    table.setFirstCol(false);
    table.setLastRow(false);
    table.setLastCol(false);

    for (int row = 0; row < rowHeights.length; row++) {
        for (int column = 0; column < columnWidths.length; column++) {
            table.get_Item(column, row).getTextFrame().setText((row + 1) + "," + (column + 1));
        }
    }

    IFillFormat fill = table.get_Item(1, 1).getCellFormat().getFillFormat();
    fill.setFillType(FillType.Solid);
    fill.getSolidFillColor().setColor(Color.rgb(255, 165, 0));

    table.setHorizontalBanding(true);
    table.setVerticalBanding(false);
    presentation.save("rows.pptx", SaveFormat.Pptx);

    table.setHorizontalBanding(false);
    table.setVerticalBanding(true);
    presentation.save("columns.pptx", SaveFormat.Pptx);

    table.setVerticalBanding(false);
    presentation.save("off.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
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
