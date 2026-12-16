---
title: Create Histogram Charts in .NET
linktitle: Histogram Charts
type: docs
weight: 120
url: /net/histogram-chart/
keywords:
- histogram charts
- frequency distribution
- histogram bin width
- number of bins
- underflow bin
- overflow bin
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Group numeric observations by bin width or number of bins. Use Aspose.Slides for .NET to create histogram charts in PowerPoint with C#."
---

## **Overview**

A histogram groups numeric observations into intervals called bins. Each column shows how many observations fall in that interval. For example, a histogram of order processing times can show how often an order takes more than 40 minutes.

The two examples group the same 17 processing times in different ways. A fixed bin width and common thresholds make monthly reports easier to compare. A fixed bin count keeps the same level of detail as the range of processing times changes.

## **Create Histogram Charts**

Each row supplies one processing time to the same series. Include repeated values so every observation contributes to the count.

Set the horizontal axis [AggregationType](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/aggregationtype/) to a mode from [AxisAggregationType](https://reference.aspose.com/slides/net/aspose.slides.charts/axisaggregationtype/). [BinWidth](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/binwidth/) applies only to `ByBinWidth`; [NumberOfBins](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/numberofbins/) applies only to `ByNumberOfBins`. Use `Automatic` to let the chart choose the bins.

### **Use a Fixed Bin Width**

This example groups processing times into 10-minute intervals, with separate bins for times at or below 10 minutes and above 40 minutes. Enable these bins with [IsUnderflowBin](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/isunderflowbin/) and [IsOverflowBin](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/isoverflowbin/). When supplying explicit [UnderflowBin](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/underflowbin/) and [OverflowBin](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/overflowbin/) thresholds, set [IsAutomaticUnderflowBin](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/isautomaticunderflowbin/) and [IsAutomaticOverflowBin](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/isautomaticoverflowbin/) to `false`.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Histogram, 20, 20, 680, 200);

chart.HasLegend = false;
chart.HasTitle = false;

chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);

var series = chart.ChartData.Series.Add(ChartType.Histogram);
double[] values = { 5, 10, 10, 11, 15, 20, 20, 21, 25, 30, 30, 31, 35, 40, 40, 41, 50 };
for (var i = 0; i < values.Length; i++)
{
    var valueCell = workbook.GetCell(0, i, 0, values[i]);
    series.DataPoints.AddDataPointForHistogramSeries(valueCell);
}

var axis = chart.Axes.HorizontalAxis;
axis.AggregationType = AxisAggregationType.ByBinWidth;
axis.BinWidth = 10;
axis.IsUnderflowBin = true;
axis.IsAutomaticUnderflowBin = false;
axis.UnderflowBin = 10;
axis.IsOverflowBin = true;
axis.IsAutomaticOverflowBin = false;
axis.OverflowBin = 40;

presentation.Save("Histogram-bin-width.pptx", SaveFormat.Pptx);
```

The presentation displayed in PowerPoint shows bin counts of **3, 4, 4, 4, and 2**. The underflow bin includes `5, 10, 10`, so its threshold is inclusive. The overflow bin includes only `41, 50`, so its threshold is exclusive; both values equal to `40` remain in the preceding interval. The interior bins contain values greater than their lower boundary and less than or equal to their upper boundary.

![Histogram with 10-minute bins and explicit underflow and overflow thresholds](histogram_bin_width.png)

### **Specify the Number of Bins**

Setting [NumberOfBins](https://reference.aspose.com/slides/net/aspose.slides.charts/axis/numberofbins/) to 5 with the [ByNumberOfBins](https://reference.aspose.com/slides/net/aspose.slides.charts/axisaggregationtype/) aggregation mode divides the same observations into five bins. This example leaves underflow and overflow bins disabled. The chart determines the width from the data range, so boundaries can change between reports.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Histogram, 20, 20, 680, 200);

chart.HasLegend = false;
chart.HasTitle = false;

chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);

var series = chart.ChartData.Series.Add(ChartType.Histogram);
double[] values = { 5, 10, 10, 11, 15, 20, 20, 21, 25, 30, 30, 31, 35, 40, 40, 41, 50 };
for (var i = 0; i < values.Length; i++)
{
    var valueCell = workbook.GetCell(0, i, 0, values[i]);
    series.DataPoints.AddDataPointForHistogramSeries(valueCell);
}

var axis = chart.Axes.HorizontalAxis;
axis.AggregationType = AxisAggregationType.ByNumberOfBins;
axis.NumberOfBins = 5;

presentation.Save("Histogram-bin-count.pptx", SaveFormat.Pptx);
```

The five bins have counts of **4, 4, 4, 4, and 1**. Compare this distribution with the fixed-width result above: the input values are identical, but the boundaries differ.

![Histogram with five bins calculated from the same data](histogram_bin_count.png)

## **FAQ**

**Which setting keeps intervals comparable across reports?**

Use the same width and thresholds. With a fixed bin count, a change in the data range can shift the boundaries.
