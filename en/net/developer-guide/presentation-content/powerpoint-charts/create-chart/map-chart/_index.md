---
title: Create Map Charts in .NET
linktitle: Map Charts
type: docs
weight: 150
url: /net/map-chart/
keywords:
- map charts
- geographic data
- filled map
- country names
- regional values
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Compare geographic values by country or region in PowerPoint. Use Aspose.Slides for .NET to create map charts in PowerPoint with C#."
---

## **Overview**

A filled map uses shading to show how a value varies by location. To compare order volumes across countries, pair each country name with its order count. PowerPoint uses the names to identify the regions and the values to determine their shading.

The examples show a map with sample data and a map with order counts for Canada, Mexico, and Brazil. Open the saved PPTX in PowerPoint to see the map. Aspose.Slides preserves the chart data but leaves the map area blank when rendering to PDF, SVG, or an image.

## **Create Map Charts**

This example uses [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) to create a map chart with the default geographical data and saves it for viewing in PowerPoint.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Map, 20, 20, 500, 300);

presentation.Save("mapChart.pptx", SaveFormat.Pptx);
```

![The Map chart](map_chart.png)

{{% alert color="info" title="Note" %}}

The picture above shows the saved presentation opened in PowerPoint. Aspose.Slides writes the map chart and its data correctly, but it does not draw map charts itself: when a slide holding one is rendered to an image or converted to PDF or SVG, the chart area comes out blank. Other shapes on the same slide are unaffected.

{{% /alert %}}

## **Use Custom Map Data**

The map uses country names in column A and order counts in column B. Each count controls the shading of its country. The loop passes each count cell to [AddDataPointForMapSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/adddatapointformapseries/) in the same order as the country names. Row 1 holds the series name, so the loop starts writing data at row 2.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Map, 20, 20, 500, 300);

var data = chart.ChartData;
data.Series.Clear();
data.Categories.Clear();

var workbook = data.ChartDataWorkbook;
workbook.Clear(0);

var labels = new[] { "Canada", "Mexico", "Brazil" };
var values = new[] { 120, 85, 150 };
var heading = workbook.GetCell(0, 0, 1, "Orders");
var series = data.Series.Add(heading, ChartType.Map);
for (var i = 0; i < labels.Length; i++)
{
    var categoryCell = workbook.GetCell(0, i + 1, 0, labels[i]);
    data.Categories.Add(categoryCell);
    var valueCell = workbook.GetCell(0, i + 1, 1, values[i]);
    series.DataPoints.AddDataPointForMapSeries(valueCell);
}

presentation.Save("custom-map-chart.pptx", SaveFormat.Pptx);
```

## **FAQ**

**Why is the map blank in a PDF?**

Aspose.Slides saves the map data in PPTX but does not render the map when exporting slides to PDF, SVG, or images.
