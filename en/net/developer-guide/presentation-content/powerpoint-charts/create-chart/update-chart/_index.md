---
title: Update PowerPoint Charts in .NET
linktitle: Update Charts
type: docs
weight: 170
url: /net/update-chart/
keywords:
- update charts
- chart data range
- edit chart data
- embedded chart workbook
- add a chart series
- change chart type
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Edit existing chart data, add a series, and change the worksheet range. Use Aspose.Slides for .NET to update PowerPoint charts with C#."
---

## **Overview**

When a new reporting period starts, you can reuse the chart in an existing PowerPoint slide. The right approach depends on whether the figures have changed or the chart needs to read a different part of its embedded worksheet.

The first example finds a chart by name, edits category labels and values, adds a third series, and changes the chart type. The second uses the original presentation and selects a smaller worksheet range to display just one series.

## **Update Charts**

Use `ExistingChart.pptx` for both examples. You can prepare it with the [clustered column example](/slides/net/clustered-column-chart/) by adding `chart.Name = "My chart";` before saving and using `ExistingChart.pptx` as the output file name.

This example updates the chart named "My chart" on the first slide of an existing presentation. It requires two column series with three data points each, with category labels in column A and series names in the first row of the first worksheet. The example uses [GetCell](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/getcell/) to change workbook cells, updates series values, adds a third series, and changes the chart to clustered cylinders through [Type](https://reference.aspose.com/slides/net/aspose.slides.charts/ichart/type/).

```csharp
using System;
using System.Linq;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const string chartName = "My chart";

using var presentation = new Presentation("ExistingChart.pptx");
var slide = presentation.Slides[0];

var chart = slide.Shapes.OfType<IChart>().FirstOrDefault(item => item.Name == chartName);
if (chart == null)
{
    Console.WriteLine($"Chart '{chartName}' was not found.");
    return;
}

if (chart.ChartData.Series.Count != 2 || chart.ChartData.Series.Any(seriesItem => seriesItem.DataPoints.Count != 3))
{
    Console.WriteLine("Expected two series with three points each.");
    return;
}

var worksheetIndex = 0;

var workbook = chart.ChartData.ChartDataWorkbook;

workbook.GetCell(worksheetIndex, 1, 0, "Modified Category 1");
workbook.GetCell(worksheetIndex, 2, 0, "Modified Category 2");

var series = chart.ChartData.Series[0];

workbook.GetCell(worksheetIndex, 0, 1, "New_Series 1");
series.DataPoints[0].Value.Data = 90;
series.DataPoints[1].Value.Data = 123;
series.DataPoints[2].Value.Data = 44;

series = chart.ChartData.Series[1];

workbook.GetCell(worksheetIndex, 0, 2, "New_Series 2");
series.DataPoints[0].Value.Data = 23;
series.DataPoints[1].Value.Data = 67;
series.DataPoints[2].Value.Data = 99;

var seriesNameCell = workbook.GetCell(worksheetIndex, 0, 3, "Series 3");
series = chart.ChartData.Series.Add(seriesNameCell, chart.Type);

var valueCell = workbook.GetCell(worksheetIndex, 1, 3, 20);
series.DataPoints.AddDataPointForBarSeries(valueCell);
valueCell = workbook.GetCell(worksheetIndex, 2, 3, 50);
series.DataPoints.AddDataPointForBarSeries(valueCell);
valueCell = workbook.GetCell(worksheetIndex, 3, 3, 30);
series.DataPoints.AddDataPointForBarSeries(valueCell);

chart.Type = ChartType.ClusteredCylinder;

presentation.Save("AsposeChartModified.pptx", SaveFormat.Pptx);
```

## **Set Data Range for a Chart**

To inspect the range already used by an existing chart, see [Retrieve a Chart's Data Range](/slides/net/manage-chart-workbook-data/#retrieve-a-charts-data-range).

Change the range to select which rows and columns supply the chart categories and series.

This example uses [SetRange](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdata/setrange/) to set the data source of the chart named "My chart" on the first slide of an existing presentation to `Sheet1!A1:B4`. The chart workbook must contain that worksheet and a populated range with a series heading in the first row, category labels in column A, and three values in column B.

```csharp
using System;
using System.Linq;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const string chartName = "My chart";

using var presentation = new Presentation("ExistingChart.pptx");
var slide = presentation.Slides[0];

var chart = slide.Shapes.OfType<IChart>().FirstOrDefault(item => item.Name == chartName);
if (chart == null)
{
    Console.WriteLine($"Chart '{chartName}' was not found.");
    return;
}

chart.ChartData.SetRange("Sheet1!A1:B4");

presentation.Save("SetDataRange.pptx", SaveFormat.Pptx);
```

## **FAQ**

**How can I update the data displayed in a chart?**

Edit cells in the [IChartDataWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/) or replace the series and categories with your own data. To use a different block of existing cells, change the range.
