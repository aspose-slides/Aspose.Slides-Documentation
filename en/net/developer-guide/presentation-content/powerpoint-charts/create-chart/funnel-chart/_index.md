---
title: Create Funnel Charts in .NET
linktitle: Funnel Charts
type: docs
weight: 100
url: /net/funnel-chart/
keywords:
- funnel charts
- sales funnel
- pipeline stages
- stage values
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Compare counts at successive stages of a process. Use Aspose.Slides for .NET to create funnel charts in PowerPoint with C#."
---

## **Overview**

A funnel chart shows how many items reach each stage of a process. In a sales pipeline, a sharp drop between proposals and signed orders tells you where to investigate lost sales.

Use one category per stage and a single series of counts. Keep the stages in process order so adjacent widths show how the count changes from one stage to the next. The example adds a six-stage funnel to the first slide of an existing presentation.

## **Create Funnel Charts**

This example uses [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) to add a funnel chart to the first slide of an existing presentation. It replaces the default data with six categories and values ranging from 50 to 500, then saves the updated presentation. The input file `test.pptx` must contain at least one slide. Each row pairs a stage label in column A with its count in column B.

```csharp
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation("test.pptx");
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.Funnel, 50, 50, 500, 400);

chart.ChartData.Categories.Clear();
chart.ChartData.Series.Clear();

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);

var categoryCell = workbook.GetCell(0, "A1", "Category 1");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A2", "Category 2");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A3", "Category 3");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A4", "Category 4");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A5", "Category 5");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(0, "A6", "Category 6");
chart.ChartData.Categories.Add(categoryCell);

var series = chart.ChartData.Series.Add(ChartType.Funnel);

var valueCell = workbook.GetCell(0, "B1", 50);
series.DataPoints.AddDataPointForFunnelSeries(valueCell);
valueCell = workbook.GetCell(0, "B2", 100);
series.DataPoints.AddDataPointForFunnelSeries(valueCell);
valueCell = workbook.GetCell(0, "B3", 200);
series.DataPoints.AddDataPointForFunnelSeries(valueCell);
valueCell = workbook.GetCell(0, "B4", 300);
series.DataPoints.AddDataPointForFunnelSeries(valueCell);
valueCell = workbook.GetCell(0, "B5", 400);
series.DataPoints.AddDataPointForFunnelSeries(valueCell);
valueCell = workbook.GetCell(0, "B6", 500);
series.DataPoints.AddDataPointForFunnelSeries(valueCell);

presentation.Save("Funnel.pptx", SaveFormat.Pptx);
```

![The Funnel chart](funnel_chart.png)

## **FAQ**

**How do I show a sales pipeline?**

Replace the numbered categories with stages such as leads, proposals, and orders. Pair each stage with its count and keep the stages in process order.
