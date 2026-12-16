---
title: Create and Customize Doughnut Charts in .NET
linktitle: Doughnut Chart
type: docs
weight: 163
url: /net/doughnut-chart/
keywords:
- doughnut chart
- center gap
- donut chart
- doughnut hole size
- multi-ring doughnut chart
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Create PowerPoint doughnut charts in C# with Aspose.Slides for .NET. Set the center hole size and compare category shares across multiple rings."
---

## **Overview**

A doughnut chart shows how each category contributes to a total. Each series forms a ring with its own total. For example, two rings can show how each department's share of a budget changed from one year to the next, even if the overall budget grew.

The center hole determines how much space the rings have. The first example shows a single thin ring. The second uses a smaller hole and keeps each department's color consistent across two rings so you can follow its share from year to year.

## **Specify the Center Gap in a Doughnut Chart**

The [DoughnutHoleSize](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/doughnutholesize/) property sets the size of the center hole as a percentage of the plot area size. It accepts values from 10 to 90. A larger hole leaves less room for the rings.

On the first slide of a new [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/), [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) creates a [Doughnut](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) chart with sample data. The example sets the hole size on the first series group (index 0) to 90%, the largest supported value. Open `DoughnutHoleSize_out.pptx` to see the thin ring around the center.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Doughnut, 50, 50, 400, 400);
chart.ChartData.SeriesGroups[0].DoughnutHoleSize = 90;

presentation.Save("DoughnutHoleSize_out.pptx", SaveFormat.Pptx);
```

## **Create a Doughnut Chart with Two Rings**

The following example compares budget allocations for two years. Each column of amounts forms a separate ring. PowerPoint calculates slice proportions within each ring, so you can supply the original amounts even when the yearly totals differ.

| Department | 2024 | 2025 |
| --- | ---: | ---: |
| Engineering | 60 | 90 |
| Sales | 40 | 30 |
| Support | 20 | 30 |

The example replaces the sample data with department names in column A and year headings in B1 and C1. Each year has its own series. The loop passes the amount cells to [AddDataPointForDoughnutSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/adddatapointfordoughnutseries/) in department order.

With [IsColorVaried](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/iscolorvaried/) enabled, each department has the same color on both rings. A 50% hole leaves room for the two series. Engineering accounts for 50% of the first ring (60 of 120) and 60% of the second (90 of 150).

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Doughnut, 50, 50, 600, 400);
chart.HasTitle = false;

var data = chart.ChartData;
data.Series.Clear();
data.Categories.Clear();

var workbook = data.ChartDataWorkbook;
workbook.Clear(0);

var departments = new[] { "Engineering", "Sales", "Support" };
var years = new[] { "2024", "2025" };
var amounts = new int[,] { { 60, 90 }, { 40, 30 }, { 20, 30 } };

for (var row = 0; row < departments.Length; row++)
{
    var categoryCell = workbook.GetCell(0, row + 1, 0, departments[row]);
    data.Categories.Add(categoryCell);
}

for (var column = 0; column < years.Length; column++)
{
    var headingCell = workbook.GetCell(0, 0, column + 1, years[column]);
    var series = data.Series.Add(headingCell, ChartType.Doughnut);
    for (var row = 0; row < departments.Length; row++)
    {
        var valueCell = workbook.GetCell(0, row + 1, column + 1, amounts[row, column]);
        series.DataPoints.AddDataPointForDoughnutSeries(valueCell);
    }
}

data.SeriesGroups[0].IsColorVaried = true;
data.SeriesGroups[0].IsColorVaried = true;
data.SeriesGroups[0].DoughnutHoleSize = 50;

presentation.Save("BudgetByYear.pptx", SaveFormat.Pptx);
```

![Budget by department with 2024 on the inner ring and 2025 on the outer ring. The blue Engineering slice grows from 50% to 60%.](budget-by-year.png)

## **FAQ**

**How do I control the order of the rings?**

Add the series in the order you want them to appear, starting with the innermost ring. In the budget example, 2024 is the inner ring and 2025 is the outer ring.

**Can I set a different hole size for each ring?**

The series group shares one hole size. [IChartSeries.DoughnutHoleSize](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/doughnutholesize/) reports the group setting and is read-only.

**Can I separate the slices of a doughnut chart?**

Yes. Use the [ExplodedDoughnut](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) chart type to separate all slices. To move just one slice away from the center, set its [Explosion](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/explosion/) property.

**How do I export the chart as a PNG or SVG image?**

Call [GetImage](https://reference.aspose.com/slides/net/aspose.slides/shape/getimage/) on the chart and save the resulting image as PNG. For SVG, use [WriteAsSvg](https://reference.aspose.com/slides/net/aspose.slides/shape/writeassvg/).
