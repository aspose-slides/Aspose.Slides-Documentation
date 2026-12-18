---
title: Modify Table Rows and Columns on Android
linktitle: Modify Rows and Columns
type: docs
weight: 10
url: /androidjava/modify-table-rows-and-columns/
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
- Android
- Java
- Aspose.Slides
description: "Use Aspose.Slides for Android via Java to adjust row height, clone rows and columns, and remove unwanted rows and columns from PowerPoint tables."
---

## **Overview**

Use Aspose.Slides for Android via Java to adjust the height of a PowerPoint table row, copy rows or columns with their contents and formatting, or remove them as your data changes. The [Table](https://reference.aspose.com/slides/androidjava/com.aspose.slides/table/) class implements [ITable](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/). Row and column indices start at zero.

For headers, text alignment, and alternating colors, see [Format Table Rows and Columns on Android](/slides/androidjava/format-table-rows-and-columns/).

## **Control Row Height**

Use [IRow.setMinimalHeight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irow/#setMinimalHeight-double-) to set a row's minimum height in points. It is a lower bound, not a fixed height. [IRow.getHeight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irow/#getHeight--) returns the actual height, which is read-only. Access the row through [ITable.getRows](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itable/#getRows--).

In the [sample presentation](row-height-input.pptx), the first shape on the first slide is a table. Its first row starts at 70 points. The cells use 18-point Arial text, wrapping, and 6-point top and bottom margins. The longer text in the second column wraps onto multiple lines. The example increases the minimum to 100 points, then decreases it to 20 points, prints the actual height after each change, and saves both results.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("row-height-input.pptx");
try {
    ITable table = (ITable)presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    IRow row = table.getRows().get_Item(0);

    row.setMinimalHeight(100);
    System.out.printf("Increased: minimum = %.1f, actual = %.1f pt%n", row.getMinimalHeight(), row.getHeight());
    presentation.save("row-height-increased.pptx", SaveFormat.Pptx);

    row.setMinimalHeight(20);
    System.out.printf("Decreased: minimum = %.1f, actual = %.1f pt%n", row.getMinimalHeight(), row.getHeight());
    presentation.save("row-height-decreased.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

With the supplied presentation, increasing the minimum adds space to the row. Decreasing it removes that extra space, but the actual height remains greater than 20 points because the text and cell margins need more room. Reducing the minimum alone cannot force the row below the space required by its content.

Several factors affect the actual height:

- **Text and font size:** longer text, explicit line breaks, or a larger font can require more vertical space.
- **Wrapping and column width:** with wrapping enabled, reducing the column width with [IColumn.setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolumn/#setWidth-double-) can produce more lines. A wider column can reduce the space required vertically.
- **Cell margins:** [ICell.setMarginTop](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icell/#setMarginTop-double-) and [ICell.setMarginBottom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icell/#setMarginBottom-double-) add vertical space. [ICell.setMarginLeft](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icell/#setMarginLeft-double-) and [ICell.setMarginRight](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icell/#setMarginRight-double-) reduce the width available for text and can cause additional wrapping.

For this table without merged cells, the cell that needs the most vertical space determines the content-driven lower limit for the entire row. To make the row shorter, you may also need to shorten the text, reduce the font size or margins, or widen a column.

The images below show the same table at the same scale. In this run, the actual heights were 70, 100, and 55.2 points: the final row remained taller than its 20-point minimum. Exact text measurements can vary with the fonts available in your environment. Download the saved results: [increased minimum](row-height-increased.pptx) and [decreased minimum](row-height-decreased.pptx).

| Original: minimum 70 pt, actual 70 pt | Increased: minimum 100 pt, actual 100 pt | Decreased: minimum 20 pt, actual 55.2 pt |
| --- | --- | --- |
| ![Original table with a 70-point first row.](row-height-before.png) | ![Table after increasing the first row minimum to 100 points.](row-height-increased.png) | ![Table after decreasing the first row minimum to 20 points; wrapped text keeps the row taller than the minimum.](row-height-decreased.png) |

## **Clone a Table Row or Column**

Cloning preserves the contents and formatting of a row or column. Use [IRowCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irowcollection/#addClone-com.aspose.slides.IRow-boolean-) or [IColumnCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolumncollection/#addClone-com.aspose.slides.IColumn-boolean-) to append a copy to the table. To place the copy at a specific index, use [IRowCollection.insertClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irowcollection/#insertClone-int-com.aspose.slides.IRow-boolean-) or [IColumnCollection.insertClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolumncollection/#insertClone-int-com.aspose.slides.IColumn-boolean-).

The example adds a table with five rows and three columns to the first slide of an existing presentation (`Test.pptx`). Row heights and column widths are in points. It appends copies of the first row and column and inserts copies of the second row and column at index 3 (the fourth position). The resulting table has seven rows and five columns. The table has no merged cells, so the example passes `false` to disable cloning into adjacent merged rows or columns.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("Test.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    double[] columnWidths = new double[] { 50, 50, 50 };
    double[] rowHeights = new double[] { 50, 30, 30, 30, 30 };
    ITable table = slide.getShapes().addTable(100, 50, columnWidths, rowHeights);

    table.get_Item(0, 0).getTextFrame().setText("Row 1 Cell 1");
    table.get_Item(1, 0).getTextFrame().setText("Row 1 Cell 2");
    table.getRows().addClone(table.getRows().get_Item(0), false);

    table.get_Item(0, 1).getTextFrame().setText("Row 2 Cell 1");
    table.get_Item(1, 1).getTextFrame().setText("Row 2 Cell 2");
    table.getRows().insertClone(3, table.getRows().get_Item(1), false);

    table.getColumns().addClone(table.getColumns().get_Item(0), false);
    table.getColumns().insertClone(3, table.getColumns().get_Item(1), false);

    presentation.save("table_out.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Remove a Row or Column from a Table**

Use [IRowCollection.removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irowcollection/#removeAt-int-boolean-) to delete a row or [IColumnCollection.removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolumncollection/#removeAt-int-boolean-) to delete a column. The indices of subsequent rows or columns decrease by one.

The example creates a three-by-three table with dimensions in points. Removing the row and column at index 1 leaves a two-by-two table containing the four original corner cells. The table has no merged cells, so the example passes `false` to disable removal of adjacent merged rows or columns.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    double[] columnWidths = new double[] { 100, 50, 30 };
    double[] rowHeights = new double[] { 30, 50, 30 };
    ITable table = slide.getShapes().addTable(100, 100, columnWidths, rowHeights);

    table.getRows().removeAt(1, false);
    table.getColumns().removeAt(1, false);

    presentation.save("TestTable_out.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Can I sort table rows like in Excel?**

No, Aspose.Slides tables don't have built-in sorting or filters. Sort your data in memory first, then repopulate the table rows in that order.
