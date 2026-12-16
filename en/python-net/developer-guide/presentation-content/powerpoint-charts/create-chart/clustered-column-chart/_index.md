---
title: Create Clustered Column Charts in Python
linktitle: Clustered Column Charts
type: docs
weight: 20
url: /python-net/clustered-column-chart/
keywords:
- clustered column charts
- category labels
- grouped column chart
- multiple data series
- column colors
- data labels
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Compare two or more series side by side across categories. Use Aspose.Slides for Python via .NET to create clustered column charts in PowerPoint with Python."
---

## **Overview**

A clustered column chart places related values side by side so you can compare them within each category. For example, to compare sales of two products across three quarters, use the quarters as categories and give each product its own series.

In the embedded worksheet, each row holds the values for one category. The example uses a different fill for each series and shows how to label individual columns with the category, series name, or value.

## **Create Clustered Column Charts**

{{% alert color="info" title="Note" %}}

Use the [ChartType](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/) enumeration under the [aspose.slides.charts](https://reference.aspose.com/slides/python-net/aspose.slides.charts/) module. The values in this enumeration correspond to different chart types.

{{% /alert %}}

This example uses [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) to create a clustered column chart that compares two series across three categories. The series use red and green fills, and individual labels demonstrate category names, series names, and values. On the first worksheet (index 0), row 1 holds the series names and column A holds the category labels. Each series supplies one value per category.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 300)

    chart.chart_title.add_text_frame_for_overriding("Sample Title")
    chart.chart_title.text_frame_for_overriding.text_frame_format.center_text = slides.NullableBool.TRUE
    chart.chart_title.height = 20
    chart.has_title = True

    workbook = chart.chart_data.chart_data_workbook
    worksheet_index = 0

    chart.chart_data.series.clear()
    chart.chart_data.categories.clear()

    series_name_cell = workbook.get_cell(worksheet_index, 0, 1, "Series 1")
    chart.chart_data.series.add(series_name_cell, chart.type)
    series_name_cell = workbook.get_cell(worksheet_index, 0, 2, "Series 2")
    chart.chart_data.series.add(series_name_cell, chart.type)

    category_cell = workbook.get_cell(worksheet_index, 1, 0, "Category 1")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(worksheet_index, 2, 0, "Category 2")
    chart.chart_data.categories.add(category_cell)
    category_cell = workbook.get_cell(worksheet_index, 3, 0, "Category 3")
    chart.chart_data.categories.add(category_cell)

    series = chart.chart_data.series[0]

    value_cell = workbook.get_cell(worksheet_index, 1, 1, 20)
    series.data_points.add_data_point_for_bar_series(value_cell)
    value_cell = workbook.get_cell(worksheet_index, 2, 1, 50)
    series.data_points.add_data_point_for_bar_series(value_cell)
    value_cell = workbook.get_cell(worksheet_index, 3, 1, 30)
    series.data_points.add_data_point_for_bar_series(value_cell)

    series.format.fill.fill_type = slides.FillType.SOLID
    series.format.fill.solid_fill_color.color = "Red"

    series = chart.chart_data.series[1]

    value_cell = workbook.get_cell(worksheet_index, 1, 2, 30)
    series.data_points.add_data_point_for_bar_series(value_cell)
    value_cell = workbook.get_cell(worksheet_index, 2, 2, 10)
    series.data_points.add_data_point_for_bar_series(value_cell)
    value_cell = workbook.get_cell(worksheet_index, 3, 2, 60)
    series.data_points.add_data_point_for_bar_series(value_cell)

    series.format.fill.fill_type = slides.FillType.SOLID
    series.format.fill.solid_fill_color.color = "Green"

    label = series.data_points[0].label
    label.data_label_format.show_category_name = True

    label = series.data_points[1].label
    label.data_label_format.show_series_name = True

    label = series.data_points[2].label
    label.data_label_format.show_value = True
    label.data_label_format.show_series_name = True
    label.data_label_format.separator = "/"

    presentation.save("AsposeChart.pptx", slides.export.SaveFormat.PPTX)
```

![The Clustered Column chart](clustered_column_chart.png)

## **FAQ**

**What chart types are supported by Aspose.Slides for Python via .NET?**

Aspose.Slides for Python via .NET supports a wide range of chart types, including bar, line, pie, area, scatter, histogram, radar, and many more.

**How do I add a new chart to a slide?**

Create a [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/), select the slide by index, and call [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) on its shape collection.

**Is it possible to customize the appearance of the chart?**

Yes. You can change colors, fonts, labels, and legends. See [Chart Formatting](/slides/python-net/chart-formatting/) for examples.

**How do I keep the columns aligned?**

Add points in the same category order for every series. For example, the first points in both series belong to Category 1.
