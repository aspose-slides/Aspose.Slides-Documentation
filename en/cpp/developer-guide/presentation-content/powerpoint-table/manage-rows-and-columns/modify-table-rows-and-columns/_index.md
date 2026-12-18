---
title: Modify Table Rows and Columns in C++
linktitle: Modify Rows and Columns
type: docs
weight: 10
url: /cpp/modify-table-rows-and-columns/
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
- C++
- Aspose.Slides
description: "Use Aspose.Slides for C++ to adjust row height, clone rows and columns, and remove unwanted rows and columns from PowerPoint tables."
---

## **Overview**

Use Aspose.Slides for C++ to adjust the height of a PowerPoint table row, copy rows or columns with their contents and formatting, or remove them as your data changes. The [Table](https://reference.aspose.com/slides/cpp/aspose.slides/table/) class implements [ITable](https://reference.aspose.com/slides/cpp/aspose.slides/itable/). Row and column indices start at zero.

For headers, text alignment, and alternating colors, see [Format Table Rows and Columns in C++](/slides/cpp/format-table-rows-and-columns/).

## **Control Row Height**

Use [IRow::set_MinimalHeight](https://reference.aspose.com/slides/cpp/aspose.slides/irow/set_minimalheight/) to set a row's minimum height in points. It is a lower bound, not a fixed height. [IRow::get_Height](https://reference.aspose.com/slides/cpp/aspose.slides/irow/get_height/) returns the actual height. This value cannot be set directly. Access the row through [ITable::get_Rows](https://reference.aspose.com/slides/cpp/aspose.slides/itable/get_rows/).

In the [sample presentation](row-height-input.pptx), the first shape on the first slide is a table. Its first row starts at 70 points. The cells use 18-point Arial text, wrapping, and 6-point top and bottom margins. The longer text in the second column wraps onto multiple lines. The example increases the minimum to 100 points, then decreases it to 20 points, prints the actual height after each change, and saves both results.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>
#include <DOM/Table/IRowCollection.h>
#include <DOM/Table/IRow.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"row-height-input.pptx");
auto table = ExplicitCast<ITable>(presentation->get_Slide(0)->get_Shape(0));
auto row = table->get_Rows()->idx_get(0);

row->set_MinimalHeight(100);
Console::WriteLine(u"Increased: minimum = {0:F1}, actual = {1:F1} pt", row->get_MinimalHeight(), row->get_Height());
presentation->Save(u"row-height-increased.pptx", SaveFormat::Pptx);

row->set_MinimalHeight(20);
Console::WriteLine(u"Decreased: minimum = {0:F1}, actual = {1:F1} pt", row->get_MinimalHeight(), row->get_Height());
presentation->Save(u"row-height-decreased.pptx", SaveFormat::Pptx);
```

With the supplied presentation, increasing the minimum adds space to the row. Decreasing it removes that extra space, but the actual height remains greater than 20 points because the text and cell margins need more room. Reducing the minimum alone cannot force the row below the space required by its content.

Several factors affect the actual height:

- **Text and font size:** longer text, explicit line breaks, or a larger font can require more vertical space.
- **Wrapping and column width:** with wrapping enabled, reducing the column width with [IColumn::set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/icolumn/set_width/) can produce more lines. A wider column can reduce the space required vertically.
- **Cell margins:** [ICell::set_MarginTop](https://reference.aspose.com/slides/cpp/aspose.slides/icell/set_margintop/) and [ICell::set_MarginBottom](https://reference.aspose.com/slides/cpp/aspose.slides/icell/set_marginbottom/) control the margins that add vertical space. [ICell::set_MarginLeft](https://reference.aspose.com/slides/cpp/aspose.slides/icell/set_marginleft/) and [ICell::set_MarginRight](https://reference.aspose.com/slides/cpp/aspose.slides/icell/set_marginright/) control the margins that reduce the width available for text and can cause additional wrapping.

For this table without merged cells, the cell that needs the most vertical space determines the content-driven lower limit for the entire row. To make the row shorter, you may also need to shorten the text, reduce the font size or margins, or widen a column.

The images below show the same table at the same scale. In the reference .NET run shown here, the actual heights were 70, 100, and 55.2 points: the final row remained taller than its 20-point minimum. Exact text measurements can vary with the fonts available in your environment. Download the saved results: [increased minimum](row-height-increased.pptx) and [decreased minimum](row-height-decreased.pptx).

| Original: minimum 70 pt, actual 70 pt | Increased: minimum 100 pt, actual 100 pt | Decreased: minimum 20 pt, actual 55.2 pt |
| --- | --- | --- |
| ![Original table with a 70-point first row.](row-height-before.png) | ![Table after increasing the first row minimum to 100 points.](row-height-increased.png) | ![Table after decreasing the first row minimum to 20 points; wrapped text keeps the row taller than the minimum.](row-height-decreased.png) |

## **Clone a Table Row or Column**

Cloning preserves the contents and formatting of a row or column. Use [IRowCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/irowcollection/addclone/) or [IColumnCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/icolumncollection/addclone/) to append a copy to the table. To place the copy at a specific index, use [IRowCollection::InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/irowcollection/insertclone/) or [IColumnCollection::InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/icolumncollection/insertclone/).

The example adds a table with five rows and three columns to the first slide of an existing presentation. Row heights and column widths are in points. It appends copies of the first row and column and inserts copies of the second row and column at index 3 (the fourth position). The resulting table has seven rows and five columns. The table has no merged cells, so the example passes `false` to disable cloning into adjacent merged rows or columns.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>
#include <DOM/Table/IRowCollection.h>
#include <DOM/Table/IColumnCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Table/ICell.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"Test.pptx");
auto slide = presentation->get_Slide(0);

auto columnWidths = MakeArray<double>({ 50, 50, 50 });
auto rowHeights = MakeArray<double>({ 50, 30, 30, 30, 30 });
auto table = slide->get_Shapes()->AddTable(100, 50, columnWidths, rowHeights);

table->idx_get(0, 0)->get_TextFrame()->set_Text(u"Row 1 Cell 1");
table->idx_get(1, 0)->get_TextFrame()->set_Text(u"Row 1 Cell 2");
table->get_Rows()->AddClone(table->get_Rows()->idx_get(0), false);

table->idx_get(0, 1)->get_TextFrame()->set_Text(u"Row 2 Cell 1");
table->idx_get(1, 1)->get_TextFrame()->set_Text(u"Row 2 Cell 2");
table->get_Rows()->InsertClone(3, table->get_Rows()->idx_get(1), false);

table->get_Columns()->AddClone(table->get_Columns()->idx_get(0), false);
table->get_Columns()->InsertClone(3, table->get_Columns()->idx_get(1), false);

presentation->Save(u"table_out.pptx", SaveFormat::Pptx);
```

## **Remove a Row or Column from a Table**

Use [IRowCollection::RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides/irowcollection/removeat/) to delete a row or [IColumnCollection::RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides/icolumncollection/removeat/) to delete a column. The indices of subsequent rows or columns decrease by one.

The example creates a three-by-three table with dimensions in points. Removing the row and column at index 1 leaves a two-by-two table containing the four original corner cells. The table has no merged cells, so the example passes `false` to disable removal of adjacent merged rows or columns.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>
#include <DOM/Table/IRowCollection.h>
#include <DOM/Table/IColumnCollection.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto columnWidths = MakeArray<double>({ 100, 50, 30 });
auto rowHeights = MakeArray<double>({ 30, 50, 30 });
auto table = slide->get_Shapes()->AddTable(100, 100, columnWidths, rowHeights);

table->get_Rows()->RemoveAt(1, false);
table->get_Columns()->RemoveAt(1, false);

presentation->Save(u"TestTable_out.pptx", SaveFormat::Pptx);
```

## **FAQ**

**Can I sort table rows like in Excel?**

No, Aspose.Slides tables don't have built-in sorting or filters. Sort your data in memory first, then repopulate the table rows in that order.
