---
title: Create Treemap Charts in C++
linktitle: Treemap Charts
type: docs
weight: 60
url: /cpp/treemap-chart/
aliases:
- /cpp/data-points-of-treemap-and-sunburst-chart/
keywords:
- treemap charts
- hierarchical data
- data point
- data label
- branch color
- tree map
- nested rectangles
- parent label layout
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Create treemap charts in PowerPoint with Aspose.Slides for C++. Group leaves into nested rectangles, color branches, and format parent and value labels."
---

## **Overview**

A treemap uses nested rectangles to show which items account for the largest share of a total. In a revenue report, the area of each product rectangle represents its sales. The rectangle around a product group shows the combined sales of its products.

Supply values for the individual products and group them by product line and division. The examples show how to label the nested rectangles and change the color of an entire branch through its first data point.

## **Create Treemap Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a treemap with eight leaves grouped into four stems and two branches. The [SetGroupingItem](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartcategorylevelsmanager/setgroupingitem/) method assigns stems at grouping level 1 and branches at level 2. Values determine the relative rectangle sizes, while category labels and overlapping parent labels identify the hierarchy.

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
#include <DOM/Chart/ParentLabelLayoutType.h>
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

auto chart = slide->get_Shapes()->AddChart(ChartType::Treemap, 20, 20, 500, 300);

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

auto series = chart->get_ChartData()->get_Series()->Add(ChartType::Treemap);
series->get_Labels()->get_DefaultDataLabelFormat()->set_ShowCategoryName(true);
auto valueCell = workbook->GetCell(0, u"D1", ObjectExt::Box(4));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D2", ObjectExt::Box(5));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D3", ObjectExt::Box(3));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D4", ObjectExt::Box(6));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D5", ObjectExt::Box(9));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D6", ObjectExt::Box(9));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D7", ObjectExt::Box(4));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
valueCell = workbook->GetCell(0, u"D8", ObjectExt::Box(3));
series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);

series->set_ParentLabelLayout(ParentLabelLayoutType::Overlapping);

presentation->Save(u"Treemap.pptx", SaveFormat::Pptx);
```

![The Treemap chart](treemap_chart.png)

## **Format Treemap Data Points**

For the same hierarchy displayed as rings, see [Format Sunburst Data Points](/slides/cpp/sunburst-chart/#format-sunburst-data-points).

The next example groups revenue by branch, product group (stem), and product (leaf). Each row supplies one leaf and one numeric value. Keep related rows together and start a new group on its first leaf. Parent totals come from the leaves, so adding a separate value for a parent would count its revenue twice.

| Branch | Stem | Leaf | Revenue |
| --- | --- | --- | ---: |
| Consumer | Computers | Laptops | 12 |
| Consumer | Computers | Desktops | 8 |
| Consumer | Mobile | Phones | 15 |
| Consumer | Mobile | Tablets | 6 |
| Business | Services | Consulting | 10 |
| Business | Services | Support | 7 |
| Business | Software | Licenses | 11 |
| Business | Software | Subscriptions | 14 |

### **Select a Level**

Each [IChartDataPoint](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/) represents one leaf. The collection returned by [get_DataPointLevels](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/get_datapointlevels/) starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Rectangle |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Value rectangle |
| 1 | Stem | Computers | Parent rectangle or header |
| 2 | Branch | Consumer | Top-level rectangle or header |

Use the first point in a group to format its shared parent. Keep a reference to that point when you create it. For an existing chart, check the category order before selecting a point.

### **Apply Colors and Labels**

The series heading occupies the first row. Each subsequent row pairs a product name in column C with its revenue in column D. The example uses [get_DataPointLevels](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/get_datapointlevels/) to show the name and dollar value of Tablets on separate lines at level 0. It colors the Software group green through Licenses at level 1 and the Consumer branch dark blue through Laptops at level 2. The white branch label stands out against the blue fill.

The [set_ParentLabelLayout](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseries/set_parentlabellayout/) setting places parent labels over the rectangles. The example saves the editable chart to `treemap-hierarchy.pptx`.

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
#include <DOM/Chart/ParentLabelLayoutType.h>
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

auto chart = slide->get_Shapes()->AddChart(ChartType::Treemap, 40, 40, 640, 440);
chart->set_HasTitle(false);
chart->set_HasLegend(false);
chart->get_ChartData()->get_Categories()->Clear();
chart->get_ChartData()->get_Series()->Clear();

auto workbook = chart->get_ChartData()->get_ChartDataWorkbook();
workbook->Clear(worksheetIndex);

auto addCategory = [&](int rowIndex, const String& leafName)
{
    auto leafNameValue = ObjectExt::Box<String>(leafName);
    auto categoryCell = workbook->GetCell(worksheetIndex, rowIndex, 2, leafNameValue);
    return chart->get_ChartData()->get_Categories()->Add(categoryCell);
};

auto setGroupingItem = [](SharedPtr<IChartCategory> category, int levelIndex, const String& groupName)
{
    auto groupNameValue = ObjectExt::Box<String>(groupName);
    category->get_GroupingLevels()->SetGroupingItem(levelIndex, groupNameValue);
};

// Add the leaf categories. A grouping item is set only when a new group begins;
// the following categories remain in that group until another item is set.
auto laptopsCategory = addCategory(1, u"Laptops");
setGroupingItem(laptopsCategory, stemLevelIndex, u"Computers");
setGroupingItem(laptopsCategory, branchLevelIndex, u"Consumer");

addCategory(2, u"Desktops");

auto phonesCategory = addCategory(3, u"Phones");
setGroupingItem(phonesCategory, stemLevelIndex, u"Mobile");

addCategory(4, u"Tablets");

auto consultingCategory = addCategory(5, u"Consulting");
setGroupingItem(consultingCategory, stemLevelIndex, u"Services");
setGroupingItem(consultingCategory, branchLevelIndex, u"Business");

addCategory(6, u"Support");

auto licensesCategory = addCategory(7, u"Licenses");
setGroupingItem(licensesCategory, stemLevelIndex, u"Software");

addCategory(8, u"Subscriptions");

auto seriesNameValue = ObjectExt::Box<String>(u"Revenue");
auto seriesNameCell = workbook->GetCell(worksheetIndex, 0, 3, seriesNameValue);
auto series = chart->get_ChartData()->get_Series()->Add(seriesNameCell, ChartType::Treemap);
series->get_Labels()->get_DefaultDataLabelFormat()->set_ShowCategoryName(true);

auto addDataPoint = [&](int rowIndex, double value)
{
    auto valueObject = ObjectExt::Box<double>(value);
    auto valueCell = workbook->GetCell(worksheetIndex, rowIndex, 3, valueObject);

    return series->get_DataPoints()->AddDataPointForTreemapSeries(valueCell);
};

auto laptopsDataPoint = addDataPoint(1, 12);
addDataPoint(2, 8);
addDataPoint(3, 15);
auto tabletsDataPoint = addDataPoint(4, 6);
addDataPoint(5, 10);
addDataPoint(6, 7);
auto licensesDataPoint = addDataPoint(7, 11);
addDataPoint(8, 14);

auto setSolidFill = [](SharedPtr<IFillFormat> fillFormat, Color color)
{
    fillFormat->set_FillType(FillType::Solid);
    fillFormat->get_SolidFillColor()->set_Color(color);
};

// Show the category and value on the Tablets leaf.
auto tabletsLeafLevel = tabletsDataPoint->get_DataPointLevels()->idx_get(leafLevelIndex);
auto tabletsLabelFormat = tabletsLeafLevel->get_Label()->get_DataLabelFormat();
tabletsLabelFormat->set_ShowCategoryName(true);
tabletsLabelFormat->set_ShowValue(true);
tabletsLabelFormat->set_Separator(u"\n");
tabletsLabelFormat->set_NumberFormat(u"$0");

// Format the Consumer branch through the first leaf in that branch.
auto consumerBranchLevel = laptopsDataPoint->get_DataPointLevels()->idx_get(branchLevelIndex);
auto consumerBranchFill = consumerBranchLevel->get_Format()->get_Fill();
auto consumerBranchColor = Color::FromArgb(31, 78, 121);
setSolidFill(consumerBranchFill, consumerBranchColor);

auto consumerLabelFormat = consumerBranchLevel->get_Label()->get_DataLabelFormat();
consumerLabelFormat->set_ShowCategoryName(true);
consumerLabelFormat->set_ShowSeriesName(false);
auto consumerLabelTextFill = consumerLabelFormat->get_TextFormat()->get_PortionFormat()->get_FillFormat();
setSolidFill(consumerLabelTextFill, Color::get_White());

// Format the Software stem through the first leaf in that stem.
auto softwareStemLevel = licensesDataPoint->get_DataPointLevels()->idx_get(stemLevelIndex);
auto softwareStemFill = softwareStemLevel->get_Format()->get_Fill();
auto softwareStemColor = Color::FromArgb(112, 173, 71);
setSolidFill(softwareStemFill, softwareStemColor);

series->set_ParentLabelLayout(ParentLabelLayoutType::Overlapping);

presentation->Save(u"treemap-hierarchy.pptx", SaveFormat::Pptx);
```

![Treemap with a blue Consumer branch, a green Software group, and a value label for Tablets](treemap-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines rectangle positions from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Theme and Fixed Colors**

Unformatted chart levels inherit colors from the presentation theme. The example uses explicit RGB fills for predictable output. If the chart should follow theme changes, use scheme colors instead of fixed RGB values and avoid overriding every level. Also check label contrast after changing a branch or stem fill.

### **Labels and Available Space**

PowerPoint may hide or truncate labels when a segment is too small. Increasing the chart size, shortening category names, or showing fewer label fields usually produces a clearer result. A label can combine the category name, series name, and value through [IDataLabelFormat](https://reference.aspose.com/slides/cpp/aspose.slides.charts/idatalabelformat/), but enabling every field often makes hierarchical charts difficult to read.

### **Export and Rendering**

Saving to PPTX keeps the chart editable. When Aspose.Slides renders the presentation to PDF or an image, the supported fills and label settings are rendered with the chart. Font substitution and small differences in available layout space can change line wrapping or label visibility, so install the required fonts and verify important export targets.

## **FAQ**

**How do I show the same hierarchy as rings?**

Keep the grouping levels and weights and create a [sunburst chart](/slides/cpp/sunburst-chart/).

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [IChartDataPointLevel](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [IDataLabelFormat](https://reference.aspose.com/slides/cpp/aspose.slides.charts/idatalabelformat/) object. Then check whether the segment has enough space. Parent-label layout, chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact rectangle positions. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format sunburst data points](/slides/cpp/sunburst-chart/#format-sunburst-data-points)
- [Export presentation charts](/slides/cpp/export-chart/)
- [Customize and apply presentation themes](/slides/cpp/customize-and-apply-presentation-themes/)
