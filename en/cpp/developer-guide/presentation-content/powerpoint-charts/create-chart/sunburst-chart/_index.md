---
title: Create Sunburst Charts in C++
linktitle: Sunburst Charts
type: docs
weight: 110
url: /cpp/sunburst-chart/
keywords:
- sunburst charts
- hierarchical categories
- data point
- data label
- branch color
- concentric rings
- ring segment colors
- leaf labels
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Create sunburst charts in PowerPoint with Aspose.Slides for C++. Build concentric rings from hierarchical data and customize segment colors and labels."
---

## **Overview**

A sunburst chart shows a hierarchy as concentric rings. Follow a segment from the center outward to see how a division's revenue breaks down by product group and then by product. The angle of each segment represents its share of the total.

Supply one value per product and keep products from the same group together. The examples show how to color a whole division on the inner ring and label a single product on the outer ring.

## **Create Sunburst Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a sunburst chart with eight leaves grouped into four stems and two branches. The [SetGroupingItem](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartcategorylevelsmanager/setgroupingitem/) method assigns stems at grouping level 1 and branches at level 2. Category labels identify the segments, and the values determine their relative sizes.

```cpp
#include <system/shared_ptr.h>
#include <system/object_ext.h>
#include <system/string.h>
#include <DOM/Chart/ChartType.h>
#include <DOM/Chart/IChartCategory.h>
#include <DOM/Chart/IChartCategoryCollection.h>
#include <DOM/Chart/IChartCategoryLevelsManager.h>
#include <DOM/Chart/IChartData.h>
#include <DOM/Chart/IChartDataCell.h>
#include <DOM/Chart/IChartDataPoint.h>
#include <DOM/Chart/IChartDataPointCollection.h>
#include <DOM/Chart/IChartDataWorkbook.h>
#include <DOM/Chart/IChartSeries.h>
#include <DOM/Chart/IChartSeriesCollection.h>
#include <DOM/Chart/IDataLabel.h>
#include <DOM/Chart/IDataLabelCollection.h>
#include <DOM/Chart/IDataLabelFormat.h>
#include <DOM/Chart/IFormat.h>
#include <DOM/IChart.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto chart = slide->get_Shapes()->AddChart(ChartType::Sunburst, 20, 20, 500, 300);

chart->get_ChartData()->get_Categories()->Clear();
chart->get_ChartData()->get_Series()->Clear();

auto workbook = chart->get_ChartData()->get_ChartDataWorkbook();
workbook->Clear(0);

// Branch 1
auto categoryCell = workbook->GetCell(0, u"C1", ObjectExt::Box(String(u"Leaf1")));
auto leaf = chart->get_ChartData()->get_Categories()->Add(categoryCell);
leaf->get_GroupingLevels()->SetGroupingItem(1, ObjectExt::Box(String(u"Stem1")));
leaf->get_GroupingLevels()->SetGroupingItem(2, ObjectExt::Box(String(u"Branch1")));

categoryCell = workbook->GetCell(0, u"C2", ObjectExt::Box(String(u"Leaf2")));
chart->get_ChartData()->get_Categories()->Add(categoryCell);

categoryCell = workbook->GetCell(0, u"C3", ObjectExt::Box(String(u"Leaf3")));
leaf = chart->get_ChartData()->get_Categories()->Add(categoryCell);
leaf->get_GroupingLevels()->SetGroupingItem(1, ObjectExt::Box(String(u"Stem2")));

categoryCell = workbook->GetCell(0, u"C4", ObjectExt::Box(String(u"Leaf4")));
chart->get_ChartData()->get_Categories()->Add(categoryCell);

// Branch 2
categoryCell = workbook->GetCell(0, u"C5", ObjectExt::Box(String(u"Leaf5")));
leaf = chart->get_ChartData()->get_Categories()->Add(categoryCell);
leaf->get_GroupingLevels()->SetGroupingItem(1, ObjectExt::Box(String(u"Stem3")));
leaf->get_GroupingLevels()->SetGroupingItem(2, ObjectExt::Box(String(u"Branch2")));

categoryCell = workbook->GetCell(0, u"C6", ObjectExt::Box(String(u"Leaf6")));
chart->get_ChartData()->get_Categories()->Add(categoryCell);

categoryCell = workbook->GetCell(0, u"C7", ObjectExt::Box(String(u"Leaf7")));
leaf = chart->get_ChartData()->get_Categories()->Add(categoryCell);
leaf->get_GroupingLevels()->SetGroupingItem(1, ObjectExt::Box(String(u"Stem4")));

categoryCell = workbook->GetCell(0, u"C8", ObjectExt::Box(String(u"Leaf8")));
chart->get_ChartData()->get_Categories()->Add(categoryCell);

auto series = chart->get_ChartData()->get_Series()->Add(ChartType::Sunburst);
series->get_Labels()->get_DefaultDataLabelFormat()->set_ShowCategoryName(true);
auto valueCell = workbook->GetCell(0, u"D1", ObjectExt::Box(4));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D2", ObjectExt::Box(5));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D3", ObjectExt::Box(3));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D4", ObjectExt::Box(6));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D5", ObjectExt::Box(9));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D6", ObjectExt::Box(9));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D7", ObjectExt::Box(4));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
valueCell = workbook->GetCell(0, u"D8", ObjectExt::Box(3));
series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);

presentation->Save(u"Sunburst.pptx", SaveFormat::Pptx);
```

![The Sunburst chart](sunburst_chart.png)

## **Format Sunburst Data Points**

Read the sample chart from the center outward. The Consumer branch groups Computers and Mobile. The Business branch groups Services and Software. Each product on the outer ring contributes its revenue to the two rings inside it. For example, Laptops (12) and Desktops (8) give Computers a total of 20. Supply only leaf values so that the chart can calculate each parent total.

### **Select a Level**

Each [IChartDataPoint](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/) represents one leaf. The collection returned by [get_DataPointLevels](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/get_datapointlevels/) starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Ring segment |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Outer ring |
| 1 | Stem | Computers | Middle ring |
| 2 | Branch | Consumer | Inner ring |

### **Apply Colors and Labels**

The worksheet pairs each product in column C with its revenue in column D, starting below the series heading. The loop compares each row with the previous one to detect the start of a branch or stem. It uses [get_DataPointLevels](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/get_datapointlevels/) on the first point in each group to give Consumer a blue segment with a white label and Software a green segment. The Tablets label shows both the product name and its dollar value on the outer ring.

The label for each ring segment belongs to its [IChartDataPointLevel](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointlevel/). [set_ParentLabelLayout](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseries/set_parentlabellayout/) applies to treemaps and has no effect on ring labels. The example saves the editable chart to `sunburst-hierarchy.pptx`.

```cpp
#include <DOM/Chart/ChartType.h>
#include <DOM/Chart/IChartCategory.h>
#include <DOM/Chart/IChartCategoryCollection.h>
#include <DOM/Chart/IChartCategoryLevelsManager.h>
#include <DOM/Chart/IChartData.h>
#include <DOM/Chart/IChartDataCell.h>
#include <DOM/Chart/IChartDataPoint.h>
#include <DOM/Chart/IChartDataPointCollection.h>
#include <DOM/Chart/IChartDataPointLevel.h>
#include <DOM/Chart/IChartDataPointLevelsManager.h>
#include <DOM/Chart/IChartDataWorkbook.h>
#include <DOM/Chart/IChartPortionFormat.h>
#include <DOM/Chart/IChartSeries.h>
#include <DOM/Chart/IChartSeriesCollection.h>
#include <DOM/Chart/IChartTextFormat.h>
#include <DOM/Chart/IDataLabel.h>
#include <DOM/Chart/IDataLabelCollection.h>
#include <DOM/Chart/IDataLabelFormat.h>
#include <DOM/Chart/IFormat.h>
#include <DOM/FillType.h>
#include <DOM/IChart.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/object_ext.h>
#include <system/shared_ptr.h>
#include <system/string.h>
#include <vector>

using namespace System;
using namespace System::Drawing;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);
const int worksheetIndex = 0;
const int leafLevelIndex = 0;
const int stemLevelIndex = 1;
const int branchLevelIndex = 2;

auto chart = slide->get_Shapes()->AddChart(ChartType::Sunburst, 40, 40, 640, 440);
chart->set_HasTitle(false);
chart->set_HasLegend(false);
chart->get_ChartData()->get_Categories()->Clear();
chart->get_ChartData()->get_Series()->Clear();

auto workbook = chart->get_ChartData()->get_ChartDataWorkbook();
workbook->Clear(worksheetIndex);

auto setSolidFill = [](SharedPtr<IFillFormat> fillFormat, Color color)
{
    fillFormat->set_FillType(FillType::Solid);
    fillFormat->get_SolidFillColor()->set_Color(color);
};

struct RevenueRow
{
    String branch;
    String stem;
    String product;
    int revenue;
};

auto rows = std::vector<RevenueRow>{
    { u"Consumer", u"Computers", u"Laptops", 12 },
    { u"Consumer", u"Computers", u"Desktops", 8 },
    { u"Consumer", u"Mobile", u"Phones", 15 },
    { u"Consumer", u"Mobile", u"Tablets", 6 },
    { u"Business", u"Services", u"Consulting", 10 },
    { u"Business", u"Services", u"Support", 7 },
    { u"Business", u"Software", u"Licenses", 11 },
    { u"Business", u"Software", u"Subscriptions", 14 }
};

auto seriesNameCell = workbook->GetCell(worksheetIndex, 0, 3, ObjectExt::Box(String(u"Revenue")));
auto series = chart->get_ChartData()->get_Series()->Add(seriesNameCell, ChartType::Sunburst);
series->get_Labels()->get_DefaultDataLabelFormat()->set_ShowCategoryName(true);

for (auto i = 0; i < static_cast<int>(rows.size()); ++i)
{
    const auto& row = rows[i];
    auto categoryCell = workbook->GetCell(worksheetIndex, i + 1, 2, ObjectExt::Box(row.product));
    auto category = chart->get_ChartData()->get_Categories()->Add(categoryCell);
    auto newBranch = i == 0 || row.branch != rows[i - 1].branch;
    auto newStem = newBranch || row.stem != rows[i - 1].stem;
    if (newStem)
    {
        category->get_GroupingLevels()->SetGroupingItem(stemLevelIndex, ObjectExt::Box(row.stem));
    }
    if (newBranch)
    {
        category->get_GroupingLevels()->SetGroupingItem(branchLevelIndex, ObjectExt::Box(row.branch));
    }

    auto valueCell = workbook->GetCell(worksheetIndex, i + 1, 3, ObjectExt::Box(row.revenue));
    auto point = series->get_DataPoints()->AddDataPointForSunburstSeries(valueCell);
    if (newBranch && row.branch == u"Consumer")
    {
        auto branch = point->get_DataPointLevels()->idx_get(branchLevelIndex);
        auto blue = Color::FromArgb(31, 78, 121);
        setSolidFill(branch->get_Format()->get_Fill(), blue);
        auto label = branch->get_Label()->get_DataLabelFormat();
        label->set_ShowCategoryName(true);
        label->set_ShowSeriesName(false);
        setSolidFill(label->get_TextFormat()->get_PortionFormat()->get_FillFormat(), Color::get_White());
    }
    if (newStem && row.stem == u"Software")
    {
        auto green = Color::FromArgb(112, 173, 71);
        setSolidFill(point->get_DataPointLevels()->idx_get(stemLevelIndex)->get_Format()->get_Fill(), green);
    }
    if (row.product == u"Tablets")
    {
        auto label = point->get_DataPointLevels()->idx_get(leafLevelIndex)->get_Label()->get_DataLabelFormat();
        label->set_ShowCategoryName(true);
        label->set_ShowValue(true);
        label->set_Separator(u"\n");
        label->set_NumberFormat(u"$0");
    }
}

presentation->Save(u"sunburst-hierarchy.pptx", SaveFormat::Pptx);
```

![Sunburst with Consumer on the inner ring, Software on the middle ring, and Tablets on the outer ring](sunburst-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines segment positions and starting angles from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Colors, Labels, and Export**

A fixed RGB fill keeps the same color when the presentation theme changes. Leave a level unformatted or choose a scheme color to follow the theme. Check the contrast of the label against its segment after changing a fill.

Use [IDataLabelFormat](https://reference.aspose.com/slides/cpp/aspose.slides.charts/idatalabelformat/) to choose which fields to show. Narrow outer segments may have space for only a short name. Try a larger chart or fewer label fields if PowerPoint hides or truncates the text.

Save as PPTX to keep the chart editable. When exporting to PDF or an image, check the result at the final size with the required fonts installed. Font substitution can change which labels fit.

## **FAQ**

**Which labels belong on the inner ring?**

The outermost parent groups (Branch1 and Branch2 here) appear at the center. Stems and leaves occupy the next two rings.

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [IChartDataPointLevel](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [IDataLabelFormat](https://reference.aspose.com/slides/cpp/aspose.slides.charts/idatalabelformat/) object. Then check whether the segment has enough space. Chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact segment angles. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format treemap data points](/slides/cpp/treemap-chart/#format-treemap-data-points)
- [Export presentation charts](/slides/cpp/export-chart/)
- [Customize and apply presentation themes](/slides/cpp/customize-and-apply-presentation-themes/)
