---
title: Create and Customize Doughnut Charts in Python
linktitle: Doughnut Chart
type: docs
weight: 163
url: /python-net/doughnut-chart/
keywords:
- doughnut chart
- center gap
- donut chart
- doughnut hole size
- multi-ring doughnut chart
- PowerPoint
- presentation
- Python
- Aspose.Slides
description: "Create PowerPoint doughnut charts in Python with Aspose.Slides for Python via .NET. Set the center hole size and compare category shares across multiple rings."
---

## **Overview**

A doughnut chart shows how each category contributes to a total. Each series forms a ring with its own total. For example, two rings can show how each department's share of a budget changed from one year to the next, even if the overall budget grew.

The center hole determines how much space the rings have. The first example shows a single thin ring. The second uses a smaller hole and keeps each department's color consistent across two rings so you can follow its share from year to year.

## **Specify the Center Gap in a Doughnut Chart**

The [doughnut_hole_size](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/doughnut_hole_size/) property sets the size of the center hole as a percentage of the plot area size. It accepts values from 10 to 90. A larger hole leaves less room for the rings.

On the first slide of a new [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/), [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) creates a [DOUGHNUT](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/) chart with sample data. The example sets the hole size on the first series group (index 0) to 90%, the largest supported value. Open `DoughnutHoleSize_out.pptx` to see the thin ring around the center.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.DOUGHNUT, 50, 50, 400, 400)
    chart.chart_data.series_groups[0].doughnut_hole_size = 90

    presentation.save("DoughnutHoleSize_out.pptx", slides.export.SaveFormat.PPTX)
```

## **Create a Doughnut Chart with Two Rings**

The following example compares budget allocations for two years. Each column of amounts forms a separate ring. PowerPoint calculates slice proportions within each ring, so you can supply the original amounts even when the yearly totals differ.

| Department | 2024 | 2025 |
| --- | ---: | ---: |
| Engineering | 60 | 90 |
| Sales | 40 | 30 |
| Support | 20 | 30 |

The example replaces the sample data with department names in column A and year headings in B1 and C1. Each year has its own series. The loop passes the amount cells to [add_data_point_for_doughnut_series](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/add_data_point_for_doughnut_series/) in department order.

With [is_color_varied](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/is_color_varied/) enabled, each department has the same color on both rings. A 50% hole leaves room for the two series. Engineering accounts for 50% of the first ring (60 of 120) and 60% of the second (90 of 150).

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.DOUGHNUT, 50, 50, 600, 400)
    chart.has_title = False

    data = chart.chart_data
    data.series.clear()
    data.categories.clear()

    workbook = data.chart_data_workbook
    workbook.clear(0)

    departments = ["Engineering", "Sales", "Support"]
    years = ["2024", "2025"]
    amounts = [[60, 90], [40, 30], [20, 30]]

    for row in range(len(departments)):
        category_cell = workbook.get_cell(0, row + 1, 0, departments[row])
        data.categories.add(category_cell)

    for column in range(len(years)):
        heading_cell = workbook.get_cell(0, 0, column + 1, years[column])
        series = data.series.add(heading_cell, charts.ChartType.DOUGHNUT)
        for row in range(len(departments)):
            value_cell = workbook.get_cell(0, row + 1, column + 1, amounts[row][column])
            series.data_points.add_data_point_for_doughnut_series(value_cell)

    data.series_groups[0].is_color_varied = True
    data.series_groups[0].doughnut_hole_size = 50

    presentation.save("BudgetByYear.pptx", slides.export.SaveFormat.PPTX)
```

![Budget by department with 2024 on the inner ring and 2025 on the outer ring. The blue Engineering slice grows from 50% to 60%.](budget-by-year.png)

## **FAQ**

**How do I control the order of the rings?**

Add the series in the order you want them to appear, starting with the innermost ring. In the budget example, 2024 is the inner ring and 2025 is the outer ring.

**Can I set a different hole size for each ring?**

The series group shares one hole size. [ChartSeries.doughnut_hole_size](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/doughnut_hole_size/) reports the group setting and is read-only.

**Can I separate the slices of a doughnut chart?**

Yes. Use the [EXPLODED_DOUGHNUT](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/) chart type to separate all slices. To move just one slice away from the center, set its [explosion](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/explosion/) property.

**How do I export the chart as a PNG or SVG image?**

Call [get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) on the chart and save the resulting image as PNG. For SVG, use [write_as_svg](https://reference.aspose.com/slides/python-net/aspose.slides/shape/write_as_svg/).
