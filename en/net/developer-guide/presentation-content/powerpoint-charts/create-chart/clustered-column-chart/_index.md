---
title: Create Clustered Column Charts in .NET
linktitle: Clustered Column Charts
type: docs
weight: 20
url: /net/clustered-column-chart/
keywords:
- clustered column charts
- category labels
- grouped column chart
- multiple data series
- column colors
- data labels
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Compare two or more series side by side across categories. Use Aspose.Slides for .NET to create clustered column charts in PowerPoint with C#."
---

## **Overview**

A clustered column chart places related values side by side so you can compare them within each category. For example, to compare sales of two products across three quarters, use the quarters as categories and give each product its own series.

In the embedded worksheet, each row holds the values for one category. The example uses a different fill for each series and shows how to label individual columns with the category, series name, or value.

## **Create Clustered Column Charts**

{{% alert color="info" title="Note" %}}

Use the [ChartType](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) enumeration under the [Aspose.Slides.Charts](https://reference.aspose.com/slides/net/aspose.slides.charts/) namespace. The values in this enumeration correspond to different chart types.

{{% /alert %}}

This example uses [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) to create a clustered column chart that compares two series across three categories. The series use red and green fills, and individual labels demonstrate category names, series names, and values. On the first worksheet (index 0), row 1 holds the series names and column A holds the category labels. Each series supplies one value per category.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 300);

chart.ChartTitle.AddTextFrameForOverriding("Sample Title");
chart.ChartTitle.TextFrameForOverriding.TextFrameFormat.CenterText = NullableBool.True;
chart.ChartTitle.Height = 20;
chart.HasTitle = true;

var workbook = chart.ChartData.ChartDataWorkbook;
var worksheetIndex = 0;

chart.ChartData.Series.Clear();
chart.ChartData.Categories.Clear();

var seriesNameCell = workbook.GetCell(worksheetIndex, 0, 1, "Series 1");
chart.ChartData.Series.Add(seriesNameCell, chart.Type);
seriesNameCell = workbook.GetCell(worksheetIndex, 0, 2, "Series 2");
chart.ChartData.Series.Add(seriesNameCell, chart.Type);

var categoryCell = workbook.GetCell(worksheetIndex, 1, 0, "Category 1");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(worksheetIndex, 2, 0, "Category 2");
chart.ChartData.Categories.Add(categoryCell);
categoryCell = workbook.GetCell(worksheetIndex, 3, 0, "Category 3");
chart.ChartData.Categories.Add(categoryCell);

var series = chart.ChartData.Series[0];

var valueCell = workbook.GetCell(worksheetIndex, 1, 1, 20);
series.DataPoints.AddDataPointForBarSeries(valueCell);
valueCell = workbook.GetCell(worksheetIndex, 2, 1, 50);
series.DataPoints.AddDataPointForBarSeries(valueCell);
valueCell = workbook.GetCell(worksheetIndex, 3, 1, 30);
series.DataPoints.AddDataPointForBarSeries(valueCell);

series.Format.Fill.FillType = FillType.Solid;
series.Format.Fill.SolidFillColor.Color = Color.Red;

series = chart.ChartData.Series[1];

valueCell = workbook.GetCell(worksheetIndex, 1, 2, 30);
series.DataPoints.AddDataPointForBarSeries(valueCell);
valueCell = workbook.GetCell(worksheetIndex, 2, 2, 10);
series.DataPoints.AddDataPointForBarSeries(valueCell);
valueCell = workbook.GetCell(worksheetIndex, 3, 2, 60);
series.DataPoints.AddDataPointForBarSeries(valueCell);

series.Format.Fill.FillType = FillType.Solid;
series.Format.Fill.SolidFillColor.Color = Color.Green;

var label = series.DataPoints[0].Label;
label.DataLabelFormat.ShowCategoryName = true;

label = series.DataPoints[1].Label;
label.DataLabelFormat.ShowSeriesName = true;

label = series.DataPoints[2].Label;
label.DataLabelFormat.ShowValue = true;
label.DataLabelFormat.ShowSeriesName = true;
label.DataLabelFormat.Separator = "/";

presentation.Save("AsposeChart.pptx", SaveFormat.Pptx);
```

![The Clustered Column chart](clustered_column_chart.png)

## **FAQ**

**What chart types are supported by Aspose.Slides for .NET?**

Aspose.Slides for .NET supports a wide range of chart types, including bar, line, pie, area, scatter, histogram, radar, and many more.

**How do I add a new chart to a slide?**

Create a [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/), select the slide by index, and call [AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) on its shape collection.

**Is it possible to customize the appearance of the chart?**

Yes. You can change colors, fonts, labels, and legends. See [Chart Formatting](/slides/net/chart-formatting/) for examples.

**How do I keep the columns aligned?**

Add points in the same category order for every series. For example, the first points in both series belong to Category 1.
