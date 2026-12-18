---
title: Format Table Rows and Columns in C++
linktitle: Format Rows and Columns
type: docs
weight: 20
url: /cpp/format-table-rows-and-columns/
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
- C++
- Aspose.Slides
description: "Format PowerPoint table headers, align text across rows and columns, and apply alternating colors with Aspose.Slides for C++."
---

## **Overview**

Use Aspose.Slides for C++ to highlight a header row, format text across a row or column, or alternate fill colors to make a PowerPoint table easier to read. Row and column indices start at zero. When you access a cell through [ITable](https://reference.aspose.com/slides/cpp/aspose.slides/itable/), specify the column index first and the row index second.

To change row height or add and remove rows and columns, see [Modify Table Rows and Columns in C++](/slides/cpp/modify-table-rows-and-columns/).

## **Get Table Style Properties**

A table style controls how headers and alternating rows or columns look. [ITable::get_StylePreset](https://reference.aspose.com/slides/cpp/aspose.slides/itable/get_stylepreset/) identifies the preset applied to the table. It does not include formatting overrides on individual cells. For details on copying a preset between tables, see [Get Table Style Properties](/slides/cpp/manage-table/#get-table-style-properties).

This example creates a table with two columns and three rows, applies [TableStylePreset::DarkStyle1](https://reference.aspose.com/slides/cpp/aspose.slides/tablestylepreset/), and turns off header formatting. It prints `DarkStyle1` and saves the presentation for use in the header and text formatting examples below.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>
#include <DOM/Table/ICell.h>
#include <DOM/ITextFrame.h>
#include <system/array.h>
#include <system/console.h>
#include <DOM/TableStylePreset.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto columnWidths = MakeArray<double>({ 100, 150 });
auto rowHeights = MakeArray<double>({ 60, 60, 60 });

auto table = slide->get_Shapes()->AddTable(10, 10, columnWidths, rowHeights);
table->set_StylePreset(TableStylePreset::DarkStyle1);

table->set_FirstRow(false);
table->idx_get(0, 0)->get_TextFrame()->set_Text(u"Item");
table->idx_get(1, 0)->get_TextFrame()->set_Text(u"Quantity");
table->idx_get(0, 1)->get_TextFrame()->set_Text(u"Pens");
table->idx_get(1, 1)->get_TextFrame()->set_Text(u"12");
table->idx_get(0, 2)->get_TextFrame()->set_Text(u"Folders");
table->idx_get(1, 2)->get_TextFrame()->set_Text(u"6");

Console::WriteLine(u"{0}", table->get_StylePreset());

presentation->Save(u"table.pptx", SaveFormat::Pptx);
```

## **Set the First Row as a Header**

Call [ITable::set_FirstRow](https://reference.aspose.com/slides/cpp/aspose.slides/itable/set_firstrow/) with `true` to apply the table style's header formatting to the first row. The example formats the table created in [Get Table Style Properties](#get-table-style-properties), which is the first shape on the first slide. The selected style determines how the header cells appear.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"table.pptx");
auto slide = presentation->get_Slide(0);

auto table = ExplicitCast<ITable>(slide->get_Shape(0));
table->set_FirstRow(true);

presentation->Save(u"First_row_header.pptx", SaveFormat::Pptx);
```

## **Set Text Formatting on the Table Row Level**

Use [IBulkTextFormattable::SetTextFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ibulktextformattable/settextformat/) to format text in every cell of a row. The example uses a table with at least two rows as the first shape on the first slide.

In the first row, [BasePortionFormat::set_FontHeight](https://reference.aspose.com/slides/cpp/aspose.slides/baseportionformat/set_fontheight/) sets the font size to 25 points. The example right-aligns the paragraphs with [IParagraphFormat::set_Alignment](https://reference.aspose.com/slides/cpp/aspose.slides/iparagraphformat/set_alignment/) and calls [IParagraphFormat::set_MarginRight](https://reference.aspose.com/slides/cpp/aspose.slides/iparagraphformat/set_marginright/) with a value of 20 points. In the second row, [TextFrameFormat::set_TextVerticalType](https://reference.aspose.com/slides/cpp/aspose.slides/textframeformat/set_textverticaltype/) makes the text run vertically.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>
#include <DOM/Table/IRowCollection.h>
#include <DOM/PortionFormat.h>
#include <DOM/ParagraphFormat.h>
#include <DOM/TextAlignment.h>
#include <DOM/TextFrameFormat.h>
#include <DOM/TextVerticalType.h>
#include <DOM/Table/IRow.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"table.pptx");
auto slide = presentation->get_Slide(0);

auto table = ExplicitCast<ITable>(slide->get_Shape(0));

auto portionFormat = MakeObject<PortionFormat>();
portionFormat->set_FontHeight(25);
table->get_Rows()->idx_get(0)->SetTextFormat(portionFormat);

auto paragraphFormat = MakeObject<ParagraphFormat>();
paragraphFormat->set_Alignment(TextAlignment::Right);
paragraphFormat->set_MarginRight(20);
table->get_Rows()->idx_get(0)->SetTextFormat(paragraphFormat);

auto textFrameFormat = MakeObject<TextFrameFormat>();
textFrameFormat->set_TextVerticalType(TextVerticalType::Vertical);
table->get_Rows()->idx_get(1)->SetTextFormat(textFrameFormat);

presentation->Save(u"row_formatting.pptx", SaveFormat::Pptx);
```

## **Set Text Formatting on the Table Column Level**

Use [IBulkTextFormattable::SetTextFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ibulktextformattable/settextformat/) to format text in every cell of a column. The example uses a table with at least two columns as the first shape on the first slide.

In the first column, [BasePortionFormat::set_FontHeight](https://reference.aspose.com/slides/cpp/aspose.slides/baseportionformat/set_fontheight/) sets the font size to 25 points. The example right-aligns the paragraphs with [IParagraphFormat::set_Alignment](https://reference.aspose.com/slides/cpp/aspose.slides/iparagraphformat/set_alignment/) and calls [IParagraphFormat::set_MarginRight](https://reference.aspose.com/slides/cpp/aspose.slides/iparagraphformat/set_marginright/) with a value of 20 points. In the second column, [TextFrameFormat::set_TextVerticalType](https://reference.aspose.com/slides/cpp/aspose.slides/textframeformat/set_textverticaltype/) makes the text run vertically.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <Export/SaveFormat.h>
#include <DOM/Table/IColumnCollection.h>
#include <DOM/PortionFormat.h>
#include <DOM/ParagraphFormat.h>
#include <DOM/TextAlignment.h>
#include <DOM/TextFrameFormat.h>
#include <DOM/TextVerticalType.h>
#include <DOM/Table/IColumn.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"table.pptx");
auto slide = presentation->get_Slide(0);

auto table = ExplicitCast<ITable>(slide->get_Shape(0));

auto portionFormat = MakeObject<PortionFormat>();
portionFormat->set_FontHeight(25);
table->get_Columns()->idx_get(0)->SetTextFormat(portionFormat);

auto paragraphFormat = MakeObject<ParagraphFormat>();
paragraphFormat->set_Alignment(TextAlignment::Right);
paragraphFormat->set_MarginRight(20);
table->get_Columns()->idx_get(0)->SetTextFormat(paragraphFormat);

auto textFrameFormat = MakeObject<TextFrameFormat>();
textFrameFormat->set_TextVerticalType(TextVerticalType::Vertical);
table->get_Columns()->idx_get(1)->SetTextFormat(textFrameFormat);

presentation->Save(u"column_formatting.pptx", SaveFormat::Pptx);
```

## **Apply Row or Column Banding**

Use [ITable::set_HorizontalBanding](https://reference.aspose.com/slides/cpp/aspose.slides/itable/set_horizontalbanding/) to alternate row fills or [ITable::set_VerticalBanding](https://reference.aspose.com/slides/cpp/aspose.slides/itable/set_verticalbanding/) to alternate column fills. The table style supplies the band colors. To keep a particular cell the same color in every configuration, use [ICellFormat::get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides/icellformat/get_fillformat/) to apply a solid fill.

The example saves three versions of the same table. Only the two banding flags change between saves.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/Table/ITable.h>
#include <DOM/Table/ICell.h>
#include <DOM/Table/ICellFormat.h>
#include <DOM/ITextFrame.h>
#include <DOM/IFillFormat.h>
#include <DOM/IColorFormat.h>
#include <DOM/FillType.h>
#include <DOM/TableStylePreset.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto widths = MakeArray<double>({ 100, 100, 100, 100 });
auto heights = MakeArray<double>({ 50, 50, 50, 50 });

auto table = slide->get_Shapes()->AddTable(40, 40, widths, heights);
table->set_StylePreset(TableStylePreset::MediumStyle2Accent1);
table->set_FirstRow(false);
table->set_FirstCol(false);
table->set_LastRow(false);
table->set_LastCol(false);

for (auto row = 0; row < heights->get_Length(); ++row)
{
    for (auto column = 0; column < widths->get_Length(); ++column)
    {
        auto label = String::Format(u"{0},{1}", row + 1, column + 1);
        table->idx_get(column, row)->get_TextFrame()->set_Text(label);
    }
}

auto fill = table->idx_get(1, 1)->get_CellFormat()->get_FillFormat();
fill->set_FillType(FillType::Solid);
fill->get_SolidFillColor()->set_Color(Color::get_Orange());

table->set_HorizontalBanding(true);
table->set_VerticalBanding(false);
presentation->Save(u"rows.pptx", SaveFormat::Pptx);

table->set_HorizontalBanding(false);
table->set_VerticalBanding(true);
presentation->Save(u"columns.pptx", SaveFormat::Pptx);

table->set_VerticalBanding(false);
presentation->Save(u"off.pptx", SaveFormat::Pptx);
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
