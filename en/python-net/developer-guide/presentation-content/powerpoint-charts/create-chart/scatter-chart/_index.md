---
title: Create Scatter Charts in Python
linktitle: Scatter Charts
type: docs
weight: 30
url: /python-net/scatter-chart/
keywords:
- scatter charts
- XY plot
- scatter plot
- X and Y values
- scatter chart markers
- smooth lines
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Plot paired X and Y values with different line styles and markers. Use Aspose.Slides for Python via .NET to create scatter charts in PowerPoint with Python."
---

## **Overview**

A scatter chart plots pairs of numeric values. For example, plot temperature on the X axis and energy use on the Y axis to see how demand varies with temperature. Several readings can share the same X value, and the spacing between points reflects the differences between their X values.

Each series can contain a different number of pairs. The example distinguishes two series with star and circle markers and shows how to connect their points with straight or smooth lines.

## **Create Scatter Charts**

Each series uses a separate pair of worksheet columns. The example passes the X and Y cells for each point to [add_data_point_for_scatter_series](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/add_data_point_for_scatter_series/). The first series uses straight lines with star markers, while the second uses smooth lines with circle markers; both use a [size](https://reference.aspose.com/slides/python-net/aspose.slides.charts/marker/size/) of 10. The [symbol](https://reference.aspose.com/slides/python-net/aspose.slides.charts/marker/symbol/) property controls the marker shape.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.SCATTER_WITH_SMOOTH_LINES, 20, 20, 500, 300)

    workbook = chart.chart_data.chart_data_workbook
    worksheet_index = 0

    chart.chart_data.series.clear()

    series_name_cell = workbook.get_cell(worksheet_index, 1, 1, "Series 1")
    chart.chart_data.series.add(series_name_cell, chart.type)
    series_name_cell = workbook.get_cell(worksheet_index, 1, 3, "Series 2")
    chart.chart_data.series.add(series_name_cell, chart.type)

    series = chart.chart_data.series[0]

    x_value_cell = workbook.get_cell(worksheet_index, 2, 1, 1)
    y_value_cell = workbook.get_cell(worksheet_index, 2, 2, 3)
    series.data_points.add_data_point_for_scatter_series(x_value_cell, y_value_cell)

    x_value_cell = workbook.get_cell(worksheet_index, 3, 1, 2)
    y_value_cell = workbook.get_cell(worksheet_index, 3, 2, 10)
    series.data_points.add_data_point_for_scatter_series(x_value_cell, y_value_cell)

    series.type = charts.ChartType.SCATTER_WITH_STRAIGHT_LINES_AND_MARKERS

    series.marker.size = 10
    series.marker.symbol = charts.MarkerStyleType.STAR

    series = chart.chart_data.series[1]

    x_value_cell = workbook.get_cell(worksheet_index, 2, 3, 5)
    y_value_cell = workbook.get_cell(worksheet_index, 2, 4, 2)
    series.data_points.add_data_point_for_scatter_series(x_value_cell, y_value_cell)

    x_value_cell = workbook.get_cell(worksheet_index, 3, 3, 3)
    y_value_cell = workbook.get_cell(worksheet_index, 3, 4, 1)
    series.data_points.add_data_point_for_scatter_series(x_value_cell, y_value_cell)

    x_value_cell = workbook.get_cell(worksheet_index, 4, 3, 2)
    y_value_cell = workbook.get_cell(worksheet_index, 4, 4, 2)
    series.data_points.add_data_point_for_scatter_series(x_value_cell, y_value_cell)

    x_value_cell = workbook.get_cell(worksheet_index, 5, 3, 5)
    y_value_cell = workbook.get_cell(worksheet_index, 5, 4, 1)
    series.data_points.add_data_point_for_scatter_series(x_value_cell, y_value_cell)

    series.marker.size = 10
    series.marker.symbol = charts.MarkerStyleType.CIRCLE

    presentation.save("AsposeChart.pptx", slides.export.SaveFormat.PPTX)
```

![The Scatter chart](scatter_chart.png)

## **FAQ**

**Can the series have different numbers of points?**

Yes. Each point has its own coordinates. The first series in this example has two pairs and the second has four.
