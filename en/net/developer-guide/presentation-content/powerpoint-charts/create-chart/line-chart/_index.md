---
title: Create Line Charts in .NET
linktitle: Line Charts
type: docs
weight: 50
url: /net/line-chart/
keywords:
- line charts
- line markers
- line graph
- dashed lines
- default markers
- missing data points
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Track changes over time with lines, dashed strokes, and automatic markers. Use Aspose.Slides for .NET to create line charts in PowerPoint with C#."
---

## **Overview**

A line chart connects values in category order. Use it to track a measurement over time or compare trends across several series. For example, monthly sales for two products need one shared sequence of months and one series per product.

The examples show how to distinguish series with dashed lines and automatic markers. They also show how to keep a category on the axis when one series has no measurement for it.

## **Create Line Charts**

This example uses [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) to create a line chart with the default series and categories. For a time series, arrange the periods in chronological order and add one point per period for each measurement, as in the [marker example](#use-default-markers-in-charts).

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var lineChart = slide.Shapes.AddChart(ChartType.Line, 20, 20, 500, 300);

presentation.Save("lineChart.pptx", SaveFormat.Pptx);
```

## **Use Dashed Lines**

By default, points on a line chart are joined by straight continuous lines. If you want the points to be joined by dashes instead, set [DashStyle](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/dashstyle/) to a value from [LineDashStyle](https://reference.aspose.com/slides/net/aspose.slides/linedashstyle/):

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var lineChart = slide.Shapes.AddChart(ChartType.Line, 20, 20, 500, 300);

foreach (var series in lineChart.ChartData.Series)
{
    series.Format.Line.DashStyle = LineDashStyle.Dash;
}

presentation.Save("dashed-line.pptx", SaveFormat.Pptx);
```

![The Line chart](line_chart.png)

## **Use Default Markers in Charts**

When you use default markers in charts, each chart series gets a different default marker symbol automatically.

This example uses [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) to create a chart with two line series and a legend. The [Marker](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/marker/) settings retain the automatically assigned marker symbols. The first series includes a negative value and a missing value, represented by `null`, while the second has a value for every category.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.LineWithMarkers, 10, 10, 400, 400);

chart.ChartData.Series.Clear();
chart.ChartData.Categories.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;

var seriesNameCell = workbook.GetCell(0, 0, 1, "Series 1");
var series = chart.ChartData.Series.Add(seriesNameCell, chart.Type);

var categoryCell = workbook.GetCell(0, 1, 0, "C1");
chart.ChartData.Categories.Add(categoryCell);
var valueCell = workbook.GetCell(0, 1, 1, 24);
series.DataPoints.AddDataPointForLineSeries(valueCell);

categoryCell = workbook.GetCell(0, 2, 0, "C2");
chart.ChartData.Categories.Add(categoryCell);
valueCell = workbook.GetCell(0, 2, 1, 23);
series.DataPoints.AddDataPointForLineSeries(valueCell);

categoryCell = workbook.GetCell(0, 3, 0, "C3");
chart.ChartData.Categories.Add(categoryCell);
valueCell = workbook.GetCell(0, 3, 1, -10);
series.DataPoints.AddDataPointForLineSeries(valueCell);

categoryCell = workbook.GetCell(0, 4, 0, "C4");
chart.ChartData.Categories.Add(categoryCell);
valueCell = workbook.GetCell(0, 4, 1, null);
series.DataPoints.AddDataPointForLineSeries(valueCell);

seriesNameCell = workbook.GetCell(0, 0, 2, "Series 2");
var secondSeries = chart.ChartData.Series.Add(seriesNameCell, chart.Type);

valueCell = workbook.GetCell(0, 1, 2, 30);
secondSeries.DataPoints.AddDataPointForLineSeries(valueCell);
valueCell = workbook.GetCell(0, 2, 2, 10);
secondSeries.DataPoints.AddDataPointForLineSeries(valueCell);
valueCell = workbook.GetCell(0, 3, 2, 60);
secondSeries.DataPoints.AddDataPointForLineSeries(valueCell);
valueCell = workbook.GetCell(0, 4, 2, 40);
secondSeries.DataPoints.AddDataPointForLineSeries(valueCell);

chart.HasLegend = true;
chart.Legend.Overlay = false;

presentation.Save("DefaultMarkersInChart.pptx", SaveFormat.Pptx);
```

For custom symbols, see [Chart Data Markers](/slides/net/chart-data-marker/).

## **FAQ**

**How can I leave a gap in the source data?**

Keep the category and supply a blank value for its point. The first series in the marker example has no measurement for C4.
