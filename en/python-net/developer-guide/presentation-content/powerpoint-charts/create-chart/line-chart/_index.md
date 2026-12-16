---
title: Create Line Charts in Python
linktitle: Line Charts
type: docs
weight: 50
url: /python-net/line-chart/
keywords:
- line charts
- line markers
- line graph
- dashed lines
- default markers
- missing data points
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Track changes over time with lines, dashed strokes, and automatic markers. Use Aspose.Slides for Python via .NET to create line charts in PowerPoint with Python."
---

## **Overview**

A line chart connects values in category order. Use it to track a measurement over time or compare trends across several series. For example, monthly sales for two products need one shared sequence of months and one series per product.

The examples show how to distinguish series with dashed lines and automatic markers. They also show how to keep a category on the axis when one series has no measurement for it.

## **Create Line Charts**

This example uses [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) to create a line chart with the default series and categories. For a time series, arrange the periods in chronological order and add one point per period for each measurement, as in the [marker example](#use-default-markers-in-charts).

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    line_chart = slide.shapes.add_chart(charts.ChartType.LINE, 20, 20, 500, 300)

    presentation.save("lineChart.pptx", slides.export.SaveFormat.PPTX)
```

## **Use Dashed Lines**

By default, points on a line chart are joined by straight continuous lines. If you want the points to be joined by dashes instead, set [dash_style](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/dash_style/) to a value from [LineDashStyle](https://reference.aspose.com/slides/python-net/aspose.slides/linedashstyle/):

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    line_chart = slide.shapes.add_chart(charts.ChartType.LINE, 20, 20, 500, 300)

    for series in line_chart.chart_data.series:
        series.format.line.dash_style = slides.LineDashStyle.DASH

    presentation.save("dashed-line.pptx", slides.export.SaveFormat.PPTX)
```

![The Line chart](line_chart.png)

## **Use Default Markers in Charts**

When you use default markers in charts, each chart series gets a different default marker symbol automatically.

This example uses [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) to create a chart with two line series and a legend. The [marker](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/marker/) settings retain the automatically assigned marker symbols. The first series includes a negative value and a missing value, represented by `None`, while the second has a value for every category.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.LINE_WITH_MARKERS, 10, 10, 400, 400)

    chart.chart_data.series.clear()
    chart.chart_data.categories.clear()

    workbook = chart.chart_data.chart_data_workbook

    series_name_cell = workbook.get_cell(0, 0, 1, "Series 1")
    series = chart.chart_data.series.add(series_name_cell, chart.type)

    category_cell = workbook.get_cell(0, 1, 0, "C1")
    chart.chart_data.categories.add(category_cell)
    value_cell = workbook.get_cell(0, 1, 1, 24)
    series.data_points.add_data_point_for_line_series(value_cell)

    category_cell = workbook.get_cell(0, 2, 0, "C2")
    chart.chart_data.categories.add(category_cell)
    value_cell = workbook.get_cell(0, 2, 1, 23)
    series.data_points.add_data_point_for_line_series(value_cell)

    category_cell = workbook.get_cell(0, 3, 0, "C3")
    chart.chart_data.categories.add(category_cell)
    value_cell = workbook.get_cell(0, 3, 1, -10)
    series.data_points.add_data_point_for_line_series(value_cell)

    category_cell = workbook.get_cell(0, 4, 0, "C4")
    chart.chart_data.categories.add(category_cell)
    value_cell = workbook.get_cell(0, 4, 1, None)
    series.data_points.add_data_point_for_line_series(value_cell)

    series_name_cell = workbook.get_cell(0, 0, 2, "Series 2")
    second_series = chart.chart_data.series.add(series_name_cell, chart.type)

    value_cell = workbook.get_cell(0, 1, 2, 30)
    second_series.data_points.add_data_point_for_line_series(value_cell)
    value_cell = workbook.get_cell(0, 2, 2, 10)
    second_series.data_points.add_data_point_for_line_series(value_cell)
    value_cell = workbook.get_cell(0, 3, 2, 60)
    second_series.data_points.add_data_point_for_line_series(value_cell)
    value_cell = workbook.get_cell(0, 4, 2, 40)
    second_series.data_points.add_data_point_for_line_series(value_cell)

    chart.has_legend = True
    chart.legend.overlay = False

    presentation.save("DefaultMarkersInChart.pptx", slides.export.SaveFormat.PPTX)
```

For custom symbols, see [Chart Data Markers](/slides/python-net/chart-data-marker/).

## **FAQ**

**How can I leave a gap in the source data?**

Keep the category and supply a blank value for its point. The first series in the marker example has no measurement for C4.
