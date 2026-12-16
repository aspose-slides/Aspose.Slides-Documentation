---
title: Create Scatter Charts in .NET
linktitle: Scatter Charts
type: docs
weight: 30
url: /net/scatter-chart/
keywords:
- scatter charts
- XY plot
- scatter plot
- X and Y values
- scatter chart markers
- smooth lines
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Plot paired X and Y values with different line styles and markers. Use Aspose.Slides for .NET to create scatter charts in PowerPoint with C#."
---

## **Overview**

A scatter chart plots pairs of numeric values. For example, plot temperature on the X axis and energy use on the Y axis to see how demand varies with temperature. Several readings can share the same X value, and the spacing between points reflects the differences between their X values.

Each series can contain a different number of pairs. The example distinguishes two series with star and circle markers and shows how to connect their points with straight or smooth lines.

## **Create Scatter Charts**

Each series uses a separate pair of worksheet columns. The example passes the X and Y cells for each point to [AddDataPointForScatterSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/adddatapointforscatterseries/). The first series uses straight lines with star markers, while the second uses smooth lines with circle markers; both use a [Size](https://reference.aspose.com/slides/net/aspose.slides.charts/imarker/size/) of 10. The [Symbol](https://reference.aspose.com/slides/net/aspose.slides.charts/imarker/symbol/) property controls the marker shape.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.ScatterWithSmoothLines, 20, 20, 500, 300);

var workbook = chart.ChartData.ChartDataWorkbook;
var worksheetIndex = 0;

chart.ChartData.Series.Clear();

var seriesNameCell = workbook.GetCell(worksheetIndex, 1, 1, "Series 1");
chart.ChartData.Series.Add(seriesNameCell, chart.Type);
seriesNameCell = workbook.GetCell(worksheetIndex, 1, 3, "Series 2");
chart.ChartData.Series.Add(seriesNameCell, chart.Type);

var series = chart.ChartData.Series[0];

var xValueCell = workbook.GetCell(worksheetIndex, 2, 1, 1);
var yValueCell = workbook.GetCell(worksheetIndex, 2, 2, 3);
series.DataPoints.AddDataPointForScatterSeries(xValueCell, yValueCell);

xValueCell = workbook.GetCell(worksheetIndex, 3, 1, 2);
yValueCell = workbook.GetCell(worksheetIndex, 3, 2, 10);
series.DataPoints.AddDataPointForScatterSeries(xValueCell, yValueCell);

series.Type = ChartType.ScatterWithStraightLinesAndMarkers;

series.Marker.Size = 10;
series.Marker.Symbol = MarkerStyleType.Star;

series = chart.ChartData.Series[1];

xValueCell = workbook.GetCell(worksheetIndex, 2, 3, 5);
yValueCell = workbook.GetCell(worksheetIndex, 2, 4, 2);
series.DataPoints.AddDataPointForScatterSeries(xValueCell, yValueCell);

xValueCell = workbook.GetCell(worksheetIndex, 3, 3, 3);
yValueCell = workbook.GetCell(worksheetIndex, 3, 4, 1);
series.DataPoints.AddDataPointForScatterSeries(xValueCell, yValueCell);

xValueCell = workbook.GetCell(worksheetIndex, 4, 3, 2);
yValueCell = workbook.GetCell(worksheetIndex, 4, 4, 2);
series.DataPoints.AddDataPointForScatterSeries(xValueCell, yValueCell);

xValueCell = workbook.GetCell(worksheetIndex, 5, 3, 5);
yValueCell = workbook.GetCell(worksheetIndex, 5, 4, 1);
series.DataPoints.AddDataPointForScatterSeries(xValueCell, yValueCell);

series.Marker.Size = 10;
series.Marker.Symbol = MarkerStyleType.Circle;

presentation.Save("AsposeChart.pptx", SaveFormat.Pptx);
```

![The Scatter chart](scatter_chart.png)

## **FAQ**

**Can the series have different numbers of points?**

Yes. Each point has its own coordinates. The first series in this example has two pairs and the second has four.
