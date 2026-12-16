---
title: Create Box and Whisker Charts in Python
linktitle: Box and Whisker Charts
type: docs
weight: 90
url: /python-net/box-and-whisker-chart/
keywords:
- box and whisker charts
- quartiles
- box plot
- quartile calculation
- mean markers
- outlier points
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Summarize observations with quartiles, means, and outliers. Use Aspose.Slides for Python via .NET to create box and whisker charts in PowerPoint with Python."
---

## **Overview**

Two teams can have the same median response time even if one team's results vary much more. A box and whisker chart makes that difference visible. The box spans the middle half of the observations, and the line inside it marks the median.

Supply individual measurements and give observations in the same group a common label. The Python example uses six measurements to show how the quartile calculation, mean markers, and individual points affect what you see.

## **Create Box and Whisker Charts**

The worksheet pairs each group label in column A with a raw measurement in column B. All six measurements share the label "Sample", so they form one box. To compare distributions, use a different label for each group and include multiple observations per group. The [quartile_method](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/quartile_method/) property selects the exclusive quartile calculation. The example also enables mean lines, mean markers, inner points, and outlier points.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.BOX_AND_WHISKER, 20, 20, 500, 300)

    chart.has_title = False
    chart.chart_data.categories.clear()
    chart.chart_data.series.clear()

    workbook = chart.chart_data.chart_data_workbook
    workbook.clear(0)

    category_cell = workbook.get_cell(0, "A1", "Sample")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(0, "A2", "Sample")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(0, "A3", "Sample")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(0, "A4", "Sample")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(0, "A5", "Sample")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(0, "A6", "Sample")
    chart.chart_data.categories.add(category_cell)

    series = chart.chart_data.series.add(charts.ChartType.BOX_AND_WHISKER)

    series.quartile_method = charts.QuartileMethodType.EXCLUSIVE
    series.show_mean_line = True
    series.show_mean_markers = True
    series.show_inner_points = True
    series.show_outlier_points = True

    value_cell = workbook.get_cell(0, "B1", 15)
    series.data_points.add_data_point_for_box_and_whisker_series(value_cell)
    value_cell = workbook.get_cell(0, "B2", 41)
    series.data_points.add_data_point_for_box_and_whisker_series(value_cell)
    value_cell = workbook.get_cell(0, "B3", 16)
    series.data_points.add_data_point_for_box_and_whisker_series(value_cell)
    value_cell = workbook.get_cell(0, "B4", 10)
    series.data_points.add_data_point_for_box_and_whisker_series(value_cell)
    value_cell = workbook.get_cell(0, "B5", 23)
    series.data_points.add_data_point_for_box_and_whisker_series(value_cell)
    value_cell = workbook.get_cell(0, "B6", 16)
    series.data_points.add_data_point_for_box_and_whisker_series(value_cell)

    presentation.save("BoxAndWhisker.pptx", slides.export.SaveFormat.PPTX)
```

![Box and whisker chart showing six observations in one group with a median of 16](box-and-whisker.png)

## **FAQ**

**Should I supply the quartiles as data points?**

Supply individual observations. The selected quartile method determines how the chart summarizes them.
