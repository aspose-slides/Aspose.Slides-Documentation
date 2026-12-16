---
title: Update PowerPoint Charts in Python
linktitle: Update Charts
type: docs
weight: 170
url: /python-net/update-chart/
keywords:
- update charts
- chart data range
- edit chart data
- embedded chart workbook
- add a chart series
- change chart type
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Edit existing chart data, add a series, and change the worksheet range. Use Aspose.Slides for Python via .NET to update PowerPoint charts with Python."
---

## **Overview**

When a new reporting period starts, you can reuse the chart in an existing PowerPoint slide. The right approach depends on whether the figures have changed or the chart needs to read a different part of its embedded worksheet.

The first example finds a chart by name, edits category labels and values, adds a third series, and changes the chart type. The second uses the original presentation and selects a smaller worksheet range to display just one series.

## **Update Charts**

Use `ExistingChart.pptx` for both examples. You can prepare it with the [clustered column example](/slides/python-net/clustered-column-chart/) by adding `chart.name = "My chart"` before saving and using `ExistingChart.pptx` as the output file name.

This example updates the chart named "My chart" on the first slide of an existing presentation. It requires two column series with three data points each, with category labels in column A and series names in the first row of the first worksheet. The example uses [get_cell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/get_cell/) to change workbook cells, updates series values, adds a third series, and changes the chart to clustered cylinders through [type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/type/).

```python
import aspose.slides as slides
import aspose.slides.charts as charts

chart_name = "My chart"

with slides.Presentation("ExistingChart.pptx") as presentation:
    slide = presentation.slides[0]

    chart = next((shape for shape in slide.shapes if isinstance(shape, charts.Chart) and shape.name == chart_name), None)
    if chart is None:
        print(f"Chart '{chart_name}' was not found.")
    elif len(chart.chart_data.series) != 2 or any(len(series.data_points) != 3 for series in chart.chart_data.series):
        print("Expected two series with three points each.")
    else:
        worksheet_index = 0

        workbook = chart.chart_data.chart_data_workbook

        workbook.get_cell(worksheet_index, 1, 0, "Modified Category 1")
        workbook.get_cell(worksheet_index, 2, 0, "Modified Category 2")

        series = chart.chart_data.series[0]

        workbook.get_cell(worksheet_index, 0, 1, "New_Series 1")
        series.data_points[0].value.data = 90
        series.data_points[1].value.data = 123
        series.data_points[2].value.data = 44

        series = chart.chart_data.series[1]

        workbook.get_cell(worksheet_index, 0, 2, "New_Series 2")
        series.data_points[0].value.data = 23
        series.data_points[1].value.data = 67
        series.data_points[2].value.data = 99

        series_name_cell = workbook.get_cell(worksheet_index, 0, 3, "Series 3")
        series = chart.chart_data.series.add(series_name_cell, chart.type)

        value_cell = workbook.get_cell(worksheet_index, 1, 3, 20)
        series.data_points.add_data_point_for_bar_series(value_cell)
        value_cell = workbook.get_cell(worksheet_index, 2, 3, 50)
        series.data_points.add_data_point_for_bar_series(value_cell)
        value_cell = workbook.get_cell(worksheet_index, 3, 3, 30)
        series.data_points.add_data_point_for_bar_series(value_cell)

        chart.type = charts.ChartType.CLUSTERED_CYLINDER

        presentation.save("AsposeChartModified.pptx", slides.export.SaveFormat.PPTX)
```

## **Set Data Range for a Chart**

To inspect the range already used by an existing chart, see [Retrieve a Chart's Data Range](/slides/python-net/manage-chart-workbook-data/#retrieve-a-charts-data-range).

Change the range to select which rows and columns supply the chart categories and series.

This example uses [set_range](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/set_range/) to set the data source of the chart named "My chart" on the first slide of an existing presentation to `Sheet1!A1:B4`. The chart workbook must contain that worksheet and a populated range with a series heading in the first row, category labels in column A, and three values in column B.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

chart_name = "My chart"

with slides.Presentation("ExistingChart.pptx") as presentation:
    slide = presentation.slides[0]

    chart = next((shape for shape in slide.shapes if isinstance(shape, charts.Chart) and shape.name == chart_name), None)
    if chart is None:
        print(f"Chart '{chart_name}' was not found.")
    else:
        chart.chart_data.set_range("Sheet1!A1:B4")

        presentation.save("SetDataRange.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**How can I update the data displayed in a chart?**

Edit cells in the [ChartDataWorkbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/) or replace the series and categories with your own data. To use a different block of existing cells, change the range.
