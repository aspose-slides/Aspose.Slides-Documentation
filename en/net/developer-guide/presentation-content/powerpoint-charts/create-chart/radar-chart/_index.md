---
title: Create Radar Charts in .NET
linktitle: Radar Charts
type: docs
weight: 130
url: /net/radar-chart/
keywords:
- radar charts
- spider chart
- radar chart categories
- compare multiple metrics
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Compare profiles across metrics on radial axes. Use Aspose.Slides for .NET to create radar charts in PowerPoint with C#."
---

## **Overview**

A radar chart gives each metric a spoke and connects the scores for one series to form a profile. For example, a team can score highly on accuracy but have a lower score for reliability. The higher score appears farther from the center.

The custom example uses four scores on a scale from 0 to 10. To compare teams, add a series for each team and keep the metrics in the same order so that corresponding scores share a spoke.

## **Create Radar Charts**

This example uses [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) to create a radar chart with the default series and categories, then saves the presentation as PPTX.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddChart(ChartType.Radar, 20, 20, 500, 300);

presentation.Save("Radar-chart.pptx", SaveFormat.Pptx);
```

![The Radar chart](radar_chart.png)

## **Use Custom Radar Data**

The four scores use a common scale from 0 to 10. Each category becomes one spoke. The loop passes each score cell to [AddDataPointForRadarSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/adddatapointforradarseries/) in metric order. Use the same order for each additional profile. Row 1 holds the series name, so the loop starts writing data at row 2.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Radar, 20, 20, 500, 300);

var data = chart.ChartData;
data.Series.Clear();
data.Categories.Clear();

var workbook = data.ChartDataWorkbook;
workbook.Clear(0);

var labels = new[] { "Speed", "Accuracy", "Reliability", "Support" };
var values = new[] { 8, 9, 6, 7 };
var heading = workbook.GetCell(0, 0, 1, "Team A");
var series = data.Series.Add(heading, ChartType.Radar);
for (var i = 0; i < labels.Length; i++)
{
    var categoryCell = workbook.GetCell(0, i + 1, 0, labels[i]);
    data.Categories.Add(categoryCell);
    var valueCell = workbook.GetCell(0, i + 1, 1, values[i]);
    series.DataPoints.AddDataPointForRadarSeries(valueCell);
}

presentation.Save("custom-radar-chart.pptx", SaveFormat.Pptx);
```

## **FAQ**

**Why does the order of metrics matter?**

Each metric occupies a spoke. Reordering the spokes changes which points are connected and can change the shape of the profile.
