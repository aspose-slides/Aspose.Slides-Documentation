---
title: Create Sunburst Charts in .NET
linktitle: Sunburst Charts
type: docs
weight: 110
url: /net/sunburst-chart/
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
- .NET
- C#
- Aspose.Slides
description: "Create sunburst charts in PowerPoint with Aspose.Slides for .NET. Build concentric rings from hierarchical data and customize segment colors and labels in C#."
---

## **Overview**

A sunburst chart shows a hierarchy as concentric rings. Follow a segment from the center outward to see how a division's revenue breaks down by product group and then by product. The angle of each segment represents its share of the total.

Supply one value per product and keep products from the same group together. The examples show how to color a whole division on the inner ring and label a single product on the outer ring.

## **Create Sunburst Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a sunburst chart with eight leaves grouped into four stems and two branches. The [SetGroupingItem](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartcategorylevelsmanager/setgroupingitem/) method assigns stems at grouping level 1 and branches at level 2. Category labels identify the segments, and the values determine their relative sizes.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Sunburst, 20, 20, 500, 300);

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

var series = chart.ChartData.Series.Add(ChartType.Sunburst);
series.Labels.DefaultDataLabelFormat.ShowCategoryName = true;
var valueCell = workbook.GetCell(0, "D1", 4);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D2", 5);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D3", 3);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D4", 6);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D5", 9);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D6", 9);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D7", 4);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);
valueCell = workbook.GetCell(0, "D8", 3);
series.DataPoints.AddDataPointForSunburstSeries(valueCell);

presentation.Save("Sunburst.pptx", SaveFormat.Pptx);
```

![The Sunburst chart](sunburst_chart.png)

## **Format Sunburst Data Points**

Read the sample chart from the center outward. The Consumer branch groups Computers and Mobile. The Business branch groups Services and Software. Each product on the outer ring contributes its revenue to the two rings inside it. For example, Laptops (12) and Desktops (8) give Computers a total of 20. Supply only leaf values so that the chart can calculate each parent total.

### **Select a Level**

Each [IChartDataPoint](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/) represents one leaf. Its [DataPointLevels](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/datapointlevels/) collection starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Ring segment |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Outer ring |
| 1 | Stem | Computers | Middle ring |
| 2 | Branch | Consumer | Inner ring |

### **Apply Colors and Labels**

The worksheet pairs each product in column C with its revenue in column D, starting below the series heading. The loop compares each row with the previous one to detect the start of a branch or stem. It uses [DataPointLevels](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/datapointlevels/) on the first point in each group to give Consumer a blue segment with a white label and Software a green segment. The Tablets label shows both the product name and its dollar value on the outer ring.

The label for each ring segment belongs to its [IChartDataPointLevel](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointlevel/). [ParentLabelLayout](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentlabellayout/) applies to treemaps and has no effect on ring labels. The example saves the editable chart to `sunburst-hierarchy.pptx`.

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

var chart = slide.Shapes.AddChart(ChartType.Sunburst, 40, 40, 640, 440);
chart.HasTitle = false;
chart.HasLegend = false;
chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(worksheetIndex);

var rows = new (string Branch, string Stem, string Product, int Revenue)[]
{
    ("Consumer", "Computers", "Laptops", 12),
    ("Consumer", "Computers", "Desktops", 8),
    ("Consumer", "Mobile", "Phones", 15),
    ("Consumer", "Mobile", "Tablets", 6),
    ("Business", "Services", "Consulting", 10),
    ("Business", "Services", "Support", 7),
    ("Business", "Software", "Licenses", 11),
    ("Business", "Software", "Subscriptions", 14)
};

var seriesNameCell = workbook.GetCell(worksheetIndex, 0, 3, "Revenue");
var series = chart.ChartData.Series.Add(seriesNameCell, ChartType.Sunburst);
series.Labels.DefaultDataLabelFormat.ShowCategoryName = true;

for (var i = 0; i < rows.Length; i++)
{
    var row = rows[i];
    var categoryCell = workbook.GetCell(worksheetIndex, i + 1, 2, row.Product);
    var category = chart.ChartData.Categories.Add(categoryCell);
    var newBranch = i == 0 || row.Branch != rows[i - 1].Branch;
    var newStem = newBranch || row.Stem != rows[i - 1].Stem;
    if (newStem)
    {
        category.GroupingLevels.SetGroupingItem(stemLevelIndex, row.Stem);
    }
    if (newBranch)
    {
        category.GroupingLevels.SetGroupingItem(branchLevelIndex, row.Branch);
    }

    var valueCell = workbook.GetCell(worksheetIndex, i + 1, 3, row.Revenue);
    var point = series.DataPoints.AddDataPointForSunburstSeries(valueCell);
    if (newBranch && row.Branch == "Consumer")
    {
        var branch = point.DataPointLevels[branchLevelIndex];
        var blue = Color.FromArgb(31, 78, 121);
        SetSolidFill(branch.Format.Fill, blue);
        var label = branch.Label.DataLabelFormat;
        label.ShowCategoryName = true;
        label.ShowSeriesName = false;
        SetSolidFill(label.TextFormat.PortionFormat.FillFormat, Color.White);
    }
    if (newStem && row.Stem == "Software")
    {
        var green = Color.FromArgb(112, 173, 71);
        SetSolidFill(point.DataPointLevels[stemLevelIndex].Format.Fill, green);
    }
    if (row.Product == "Tablets")
    {
        var label = point.DataPointLevels[leafLevelIndex].Label.DataLabelFormat;
        label.ShowCategoryName = true;
        label.ShowValue = true;
        label.Separator = "\n";
        label.NumberFormat = "$0";
    }
}

presentation.Save("sunburst-hierarchy.pptx", SaveFormat.Pptx);

static void SetSolidFill(IFillFormat fillFormat, Color color)
{
    fillFormat.FillType = FillType.Solid;
    fillFormat.SolidFillColor.Color = color;
}
```

![Sunburst with Consumer on the inner ring, Software on the middle ring, and Tablets on the outer ring](sunburst-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines segment positions and starting angles from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Colors, Labels, and Export**

A fixed RGB fill keeps the same color when the presentation theme changes. Leave a level unformatted or choose a scheme color to follow the theme. Check the contrast of the label against its segment after changing a fill.

Use [IDataLabelFormat](https://reference.aspose.com/slides/net/aspose.slides.charts/idatalabelformat/) to choose which fields to show. Narrow outer segments may have space for only a short name. Try a larger chart or fewer label fields if PowerPoint hides or truncates the text.

Save as PPTX to keep the chart editable. When exporting to PDF or an image, check the result at the final size with the required fonts installed. Font substitution can change which labels fit.

## **FAQ**

**Which labels belong on the inner ring?**

The outermost parent groups (Branch1 and Branch2 here) appear at the center. Stems and leaves occupy the next two rings.

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [IChartDataPointLevel](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [IDataLabelFormat](https://reference.aspose.com/slides/net/aspose.slides.charts/idatalabelformat/) object. Then check whether the segment has enough space. Chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact segment angles. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format treemap data points](/slides/net/treemap-chart/#format-treemap-data-points)
- [Export presentation charts](/slides/net/export-chart/)
- [Customize and apply presentation themes](/slides/net/customize-and-apply-presentation-themes/)
