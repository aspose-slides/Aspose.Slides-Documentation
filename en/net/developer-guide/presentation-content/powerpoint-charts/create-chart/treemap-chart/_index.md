---
title: Create Treemap Charts in .NET
linktitle: Treemap Charts
type: docs
weight: 60
url: /net/treemap-chart/
aliases:
- /net/data-points-of-treemap-and-sunburst-chart/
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
- .NET
- C#
- Aspose.Slides
description: "Create treemap charts in PowerPoint with Aspose.Slides for .NET. Group leaves into nested rectangles, color branches, and format parent and value labels in C#."
---

## **Overview**

A treemap uses nested rectangles to show which items account for the largest share of a total. In a revenue report, the area of each product rectangle represents its sales. The rectangle around a product group shows the combined sales of its products.

Supply values for the individual products and group them by product line and division. The examples show how to label the nested rectangles and change the color of an entire branch through its first data point.

## **Create Treemap Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a treemap with eight leaves grouped into four stems and two branches. The [SetGroupingItem](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartcategorylevelsmanager/setgroupingitem/) method assigns stems at grouping level 1 and branches at level 2. Values determine the relative rectangle sizes, while category labels and overlapping parent labels identify the hierarchy.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Treemap, 20, 20, 500, 300);

chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);

var categoryCell = workbook.GetCell(0, "C1", "Leaf1");
var leaf = chart.ChartData.Categories.Add(categoryCell);
leaf.GroupingLevels.SetGroupingItem(1, "Stem1");
leaf.GroupingLevels.SetGroupingItem(2, "Branch1");

categoryCell = workbook.GetCell(0, "C2", "Leaf2");
chart.ChartData.Categories.Add(categoryCell);

categoryCell = workbook.GetCell(0, "C3", "Leaf3");
leaf = chart.ChartData.Categories.Add(categoryCell);
leaf.GroupingLevels.SetGroupingItem(1, "Stem2");

categoryCell = workbook.GetCell(0, "C4", "Leaf4");
chart.ChartData.Categories.Add(categoryCell);

categoryCell = workbook.GetCell(0, "C5", "Leaf5");
leaf = chart.ChartData.Categories.Add(categoryCell);
leaf.GroupingLevels.SetGroupingItem(1, "Stem3");
leaf.GroupingLevels.SetGroupingItem(2, "Branch2");

categoryCell = workbook.GetCell(0, "C6", "Leaf6");
chart.ChartData.Categories.Add(categoryCell);

categoryCell = workbook.GetCell(0, "C7", "Leaf7");
leaf = chart.ChartData.Categories.Add(categoryCell);
leaf.GroupingLevels.SetGroupingItem(1, "Stem4");

categoryCell = workbook.GetCell(0, "C8", "Leaf8");
chart.ChartData.Categories.Add(categoryCell);

var series = chart.ChartData.Series.Add(ChartType.Treemap);
series.Labels.DefaultDataLabelFormat.ShowCategoryName = true;
var valueCell = workbook.GetCell(0, "D1", 4);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D2", 5);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D3", 3);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D4", 6);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D5", 9);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D6", 9);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D7", 4);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);
valueCell = workbook.GetCell(0, "D8", 3);
series.DataPoints.AddDataPointForTreemapSeries(valueCell);

series.ParentLabelLayout = ParentLabelLayoutType.Overlapping;

presentation.Save("Treemap.pptx", SaveFormat.Pptx);
```

![The Treemap chart](treemap_chart.png)

## **Format Treemap Data Points**

For the same hierarchy displayed as rings, see [Format Sunburst Data Points](/slides/net/sunburst-chart/#format-sunburst-data-points).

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

Each [IChartDataPoint](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/) represents one leaf. Its [DataPointLevels](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/datapointlevels/) collection starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Rectangle |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Value rectangle |
| 1 | Stem | Computers | Parent rectangle or header |
| 2 | Branch | Consumer | Top-level rectangle or header |

Use the first point in a group to format its shared parent. Keep a reference to that point when you create it. For an existing chart, check the category order before selecting a point.

### **Apply Colors and Labels**

The series heading occupies the first row. Each subsequent row pairs a product name in column C with its revenue in column D. The example uses [DataPointLevels](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/datapointlevels/) to show the name and dollar value of Tablets on separate lines at level 0. It colors the Software group green through Licenses at level 1 and the Consumer branch dark blue through Laptops at level 2. The white branch label stands out against the blue fill.

The [ParentLabelLayout](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentlabellayout/) setting places parent labels over the rectangles. The example saves the editable chart to `treemap-hierarchy.pptx`.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();

var slide = presentation.Slides[0];
const int worksheetIndex = 0;
const int leafLevelIndex = 0;
const int stemLevelIndex = 1;
const int branchLevelIndex = 2;

var chart = slide.Shapes.AddChart(ChartType.Treemap, 40, 40, 640, 440);
chart.HasTitle = false;
chart.HasLegend = false;
chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(worksheetIndex);

// A group label applies to subsequent leaves until the next group starts.
var laptopsCategory = AddCategory(1, "Laptops");
laptopsCategory.GroupingLevels.SetGroupingItem(stemLevelIndex, "Computers");
laptopsCategory.GroupingLevels.SetGroupingItem(branchLevelIndex, "Consumer");

AddCategory(2, "Desktops");

var phonesCategory = AddCategory(3, "Phones");
phonesCategory.GroupingLevels.SetGroupingItem(stemLevelIndex, "Mobile");

AddCategory(4, "Tablets");

var consultingCategory = AddCategory(5, "Consulting");
consultingCategory.GroupingLevels.SetGroupingItem(stemLevelIndex, "Services");
consultingCategory.GroupingLevels.SetGroupingItem(branchLevelIndex, "Business");

AddCategory(6, "Support");

var licensesCategory = AddCategory(7, "Licenses");
licensesCategory.GroupingLevels.SetGroupingItem(stemLevelIndex, "Software");

AddCategory(8, "Subscriptions");

var seriesNameCell = workbook.GetCell(worksheetIndex, 0, 3, "Revenue");
var series = chart.ChartData.Series.Add(seriesNameCell, ChartType.Treemap);
series.Labels.DefaultDataLabelFormat.ShowCategoryName = true;

var laptopsDataPoint = AddDataPoint(1, 12);
AddDataPoint(2, 8);
AddDataPoint(3, 15);
var tabletsDataPoint = AddDataPoint(4, 6);
AddDataPoint(5, 10);
AddDataPoint(6, 7);
var licensesDataPoint = AddDataPoint(7, 11);
AddDataPoint(8, 14);

var tabletsLabelFormat = tabletsDataPoint.DataPointLevels[leafLevelIndex].Label.DataLabelFormat;
tabletsLabelFormat.ShowCategoryName = true;
tabletsLabelFormat.ShowValue = true;
tabletsLabelFormat.Separator = "\n";
tabletsLabelFormat.NumberFormat = "$0";

var consumerBranchLevel = laptopsDataPoint.DataPointLevels[branchLevelIndex];
var consumerBranchFill = consumerBranchLevel.Format.Fill;
var consumerBranchColor = Color.FromArgb(31, 78, 121);
SetSolidFill(consumerBranchFill, consumerBranchColor);

var consumerLabelFormat = consumerBranchLevel.Label.DataLabelFormat;
consumerLabelFormat.ShowCategoryName = true;
consumerLabelFormat.ShowSeriesName = false;
var consumerLabelTextFill = consumerLabelFormat.TextFormat.PortionFormat.FillFormat;
SetSolidFill(consumerLabelTextFill, Color.White);

var softwareStemLevel = licensesDataPoint.DataPointLevels[stemLevelIndex];
var softwareStemFill = softwareStemLevel.Format.Fill;
var softwareStemColor = Color.FromArgb(112, 173, 71);
SetSolidFill(softwareStemFill, softwareStemColor);

series.ParentLabelLayout = ParentLabelLayoutType.Overlapping;

presentation.Save("treemap-hierarchy.pptx", SaveFormat.Pptx);

IChartCategory AddCategory(int rowIndex, string leafName)
{
    var categoryCell = workbook.GetCell(worksheetIndex, rowIndex, 2, leafName);
    return chart.ChartData.Categories.Add(categoryCell);
}

IChartDataPoint AddDataPoint(int rowIndex, double value)
{
    var valueCell = workbook.GetCell(worksheetIndex, rowIndex, 3, value);

    return series.DataPoints.AddDataPointForTreemapSeries(valueCell);
}

static void SetSolidFill(IFillFormat fillFormat, Color color)
{
    fillFormat.FillType = FillType.Solid;
    fillFormat.SolidFillColor.Color = color;
}
```

![Treemap with a blue Consumer branch, a green Software group, and a value label for Tablets](treemap-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines rectangle positions from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Theme and Fixed Colors**

Unformatted chart levels inherit colors from the presentation theme. The example uses explicit RGB fills for predictable output. If the chart should follow theme changes, use scheme colors instead of fixed RGB values and avoid overriding every level. Also check label contrast after changing a branch or stem fill.

### **Labels and Available Space**

PowerPoint may hide or truncate labels when a segment is too small. Increasing the chart size, shortening category names, or showing fewer label fields usually produces a clearer result. A label can combine the category name, series name, and value through [IDataLabelFormat](https://reference.aspose.com/slides/net/aspose.slides.charts/idatalabelformat/), but enabling every field often makes hierarchical charts difficult to read.

### **Export and Rendering**

Saving to PPTX keeps the chart editable. When Aspose.Slides renders the presentation to PDF or an image, the supported fills and label settings are rendered with the chart. Font substitution and small differences in available layout space can change line wrapping or label visibility, so install the required fonts and verify important export targets.

## **FAQ**

**How do I show the same hierarchy as rings?**

Keep the grouping levels and weights and create a [sunburst chart](/slides/net/sunburst-chart/).

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [IChartDataPointLevel](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [IDataLabelFormat](https://reference.aspose.com/slides/net/aspose.slides.charts/idatalabelformat/) object. Then check whether the segment has enough space. Parent-label layout, chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact rectangle positions. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format sunburst data points](/slides/net/sunburst-chart/#format-sunburst-data-points)
- [Export presentation charts](/slides/net/export-chart/)
- [Customize and apply presentation themes](/slides/net/customize-and-apply-presentation-themes/)
