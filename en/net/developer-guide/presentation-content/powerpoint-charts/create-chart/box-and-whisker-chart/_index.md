---
title: Create Box and Whisker Charts in .NET
linktitle: Box and Whisker Charts
type: docs
weight: 90
url: /net/box-and-whisker-chart/
keywords:
- box and whisker charts
- quartiles
- box plot
- quartile calculation
- mean markers
- outlier points
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Summarize observations with quartiles, means, and outliers. Use Aspose.Slides for .NET to create box and whisker charts in PowerPoint with C#."
---

## **Overview**

Two teams can have the same median response time even if one team's results vary much more. A box and whisker chart makes that difference visible. The box spans the middle half of the observations, and the line inside it marks the median.

Supply individual measurements and give observations in the same group a common label. The C# example uses six measurements to show how the quartile calculation, mean markers, and individual points affect what you see.

## **Create Box and Whisker Charts**

The worksheet pairs each group label in column A with a raw measurement in column B. All six measurements share the label "Sample", so they form one box. To compare distributions, use a different label for each group and include multiple observations per group. The [QuartileMethod](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/quartilemethod/) property selects the exclusive quartile calculation. The example also enables mean lines, mean markers, inner points, and outlier points.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.BoxAndWhisker, 20, 20, 500, 300);

chart.HasTitle = false;
chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);

var categoryCell = workbook.GetCell(0, "A1", "Sample");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A2", "Sample");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A3", "Sample");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A4", "Sample");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A5", "Sample");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A6", "Sample");
chart.ChartData.Categories.Add(categoryCell);

var series = chart.ChartData.Series.Add(ChartType.BoxAndWhisker);

series.QuartileMethod = QuartileMethodType.Exclusive;
series.ShowMeanLine = true;
series.ShowMeanMarkers = true;
series.ShowInnerPoints = true;
series.ShowOutlierPoints = true;

var valueCell = workbook.GetCell(0, "B1", 15);
series.DataPoints.AddDataPointForBoxAndWhiskerSeries(valueCell);
valueCell = workbook.GetCell(0, "B2", 41);
series.DataPoints.AddDataPointForBoxAndWhiskerSeries(valueCell);
valueCell = workbook.GetCell(0, "B3", 16);
series.DataPoints.AddDataPointForBoxAndWhiskerSeries(valueCell);
valueCell = workbook.GetCell(0, "B4", 10);
series.DataPoints.AddDataPointForBoxAndWhiskerSeries(valueCell);
valueCell = workbook.GetCell(0, "B5", 23);
series.DataPoints.AddDataPointForBoxAndWhiskerSeries(valueCell);
valueCell = workbook.GetCell(0, "B6", 16);
series.DataPoints.AddDataPointForBoxAndWhiskerSeries(valueCell);

presentation.Save("BoxAndWhisker.pptx", SaveFormat.Pptx);
```

![Box and whisker chart showing six observations in one group with a median of 16](box-and-whisker.png)

## **FAQ**

**Should I supply the quartiles as data points?**

Supply individual observations. The selected quartile method determines how the chart summarizes them.
