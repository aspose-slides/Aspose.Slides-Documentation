---
title: Create and Customize Bubble Charts in .NET
linktitle: Bubble Chart
type: docs
weight: 162
url: /net/bubble-chart/
keywords:
- bubble chart
- bubble size
- bubble area
- bubble diameter
- bubble scale
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Create PowerPoint bubble charts in C# with Aspose.Slides for .NET. Set X, Y, and size values, scale the bubbles, and compare area and diameter sizing."
---

## **Overview**

A bubble chart shows three numbers for each observation. The X and Y values position the center of the bubble, and the third value determines its size. For example, you can plot advertising spend against revenue and use bubble size to show the number of orders.

Use the scale setting to make all bubbles larger or smaller. Choose area or width to control how the size of one bubble compares with another.

## **Bubble Chart Size Scaling**

Set [IChartSeriesGroup.BubbleSizeScale](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/bubblesizescale/) to a percentage from 0 to 300. A scale of 100 keeps the default size. Reduce the scale if bubbles overlap, or increase it if small bubbles are difficult to see.

This example creates a bubble chart with sample data on the first slide. It sets [BubbleSizeScale](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/bubblesizescale/) to 150 for the first series group (index 0) and saves the presentation as `Result.pptx`. The X, Y, and size values stay the same.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Bubble, 100, 100, 400, 300);
chart.ChartData.SeriesGroups[0].BubbleSizeScale = 150;

presentation.Save("Result.pptx", SaveFormat.Pptx);
```

## **Represent Data as Bubble Chart Sizes**

Set [IChartSeriesGroup.BubbleSizeRepresentation](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/bubblesizerepresentation/) to one of the two values in [BubbleSizeRepresentationType](https://reference.aspose.com/slides/net/aspose.slides.charts/bubblesizerepresentationtype/). The illustration compares the same three points with size values of 1, 4, and 9.

- **Area** makes each circle's area proportional to its value. The diameters are in the ratio 1:2:3.
- **Width** makes each circle's diameter proportional to its value. The diameters are in the ratio 1:4:9.

<!-- visual-explanation:bubble-chart:start -->
[![Two plots use identical X and Y coordinates and size values 1, 4 and 9. In Area mode their circle areas follow 1 to 4 to 9. In Width mode their diameters follow that ratio.](visual-bubble-chart-bf890435c020.svg)](visual-bubble-chart-bf890435c020.svg)
<!-- visual-explanation:bubble-chart:end -->

### **Set X, Y, and Size Values**

The following example uses the coordinates and size values from the illustration. It saves a chart in width mode. To reproduce the area comparison, change `Width` to `Area` in the assignment before saving.

The first worksheet (index 0) holds the series heading in row 1. Each subsequent row contains the X coordinate in column A, the Y coordinate in B, and the bubble size in C. The example passes these cells to [AddDataPointForBubbleSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/adddatapointforbubbleseries/) in that order and sets the size representation through [ParentSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentseriesgroup/).

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Bubble, 50, 50, 600, 400);
chart.ChartData.Series.Clear();
chart.ChartData.Categories.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);
workbook.GetCell(0, "A1", "X");
var seriesName = workbook.GetCell(0, "B1", "Y");
workbook.GetCell(0, "C1", "Size");
var series = chart.ChartData.Series.Add(seriesName, ChartType.Bubble);

var points = new (int X, int Y, int Size)[] { (2, 3, 1), (5, 5, 4), (8, 7, 9) };
for (var i = 0; i < points.Length; i++)
{
    var point = points[i];
    var xCell = workbook.GetCell(0, i + 1, 0, point.X);
    var yCell = workbook.GetCell(0, i + 1, 1, point.Y);
    var sizeCell = workbook.GetCell(0, i + 1, 2, point.Size);
    series.DataPoints.AddDataPointForBubbleSeries(xCell, yCell, sizeCell);
}

series.ParentSeriesGroup.BubbleSizeRepresentation = BubbleSizeRepresentationType.Width;

presentation.Save("Presentation_BubbleSizeRepresentation.pptx", SaveFormat.Pptx);
```

## **FAQ**

**Can I change the bubble scale for just one series?**

The settings apply to every series in the group. [IChartSeries.BubbleSizeScale](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/bubblesizescale/) and [IChartSeries.BubbleSizeRepresentation](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/bubblesizerepresentation/) are read-only views of the group settings.

**Does a 3D bubble chart require another coordinate?**

No. The [BubbleWith3D](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) chart type adds a 3D effect to the bubbles. Each point still uses X, Y, and size.

**How many series and points can I use?**

Check the limits of the target PowerPoint version and test rendering speed with your data. If many bubbles overlap, reduce the scale or split the series across charts.

**How can I keep bubbles clear when exporting to PDF or images?**

Aspose.Slides renders the chart with its size settings. Check the result at the intended display or print size. For raster images, choose a resolution that keeps the smallest bubbles and axis labels legible.
