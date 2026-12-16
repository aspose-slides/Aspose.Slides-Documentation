---
title: Create and Customize Bubble Charts in Python
linktitle: Bubble Chart
type: docs
weight: 162
url: /python-net/bubble-chart/
keywords:
- bubble chart
- bubble size
- bubble area
- bubble diameter
- bubble scale
- PowerPoint
- presentation
- Python
- Aspose.Slides
description: "Create PowerPoint bubble charts in Python with Aspose.Slides for Python via .NET. Set X, Y, and size values, scale the bubbles, and compare area and diameter sizing."
---

## **Overview**

A bubble chart shows three numbers for each observation. The X and Y values position the center of the bubble, and the third value determines its size. For example, you can plot advertising spend against revenue and use bubble size to show the number of orders.

Use the scale setting to make all bubbles larger or smaller. Choose area or width to control how the size of one bubble compares with another.

## **Bubble Chart Size Scaling**

Set [ChartSeriesGroup.bubble_size_scale](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/bubble_size_scale/) to a percentage from 0 to 300. A scale of 100 keeps the default size. Reduce the scale if bubbles overlap, or increase it if small bubbles are difficult to see.

This example creates a bubble chart with sample data on the first slide. It sets [bubble_size_scale](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/bubble_size_scale/) to 150 for the first series group (index 0) and saves the presentation as `Result.pptx`. The X, Y, and size values stay the same.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.BUBBLE, 100, 100, 400, 300)
    chart.chart_data.series_groups[0].bubble_size_scale = 150

    presentation.save("Result.pptx", slides.export.SaveFormat.PPTX)
```

## **Represent Data as Bubble Chart Sizes**

Set [ChartSeriesGroup.bubble_size_representation](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/bubble_size_representation/) to one of the two values in [BubbleSizeRepresentationType](https://reference.aspose.com/slides/python-net/aspose.slides.charts/bubblesizerepresentationtype/). The illustration compares the same three points with size values of 1, 4, and 9.

- **Area** makes each circle's area proportional to its value. The diameters are in the ratio 1:2:3.
- **Width** makes each circle's diameter proportional to its value. The diameters are in the ratio 1:4:9.

<!-- visual-explanation:bubble-chart:start -->
[![Two plots use identical X and Y coordinates and size values 1, 4 and 9. In Area mode their circle areas follow 1 to 4 to 9. In Width mode their diameters follow that ratio.](visual-bubble-chart-bf890435c020.svg)](visual-bubble-chart-bf890435c020.svg)
<!-- visual-explanation:bubble-chart:end -->

### **Set X, Y, and Size Values**

The following example uses the coordinates and size values from the illustration. It saves a chart in width mode. To reproduce the area comparison, change `WIDTH` to `AREA` in the assignment before saving.

The first worksheet (index 0) holds the series heading in row 1. Each subsequent row contains the X coordinate in column A, the Y coordinate in B, and the bubble size in C. The example passes these cells to [add_data_point_for_bubble_series](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/add_data_point_for_bubble_series/) in that order and sets the size representation through [parent_series_group](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_series_group/).

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.BUBBLE, 50, 50, 600, 400)
    chart.chart_data.series.clear()
    chart.chart_data.categories.clear()

    workbook = chart.chart_data.chart_data_workbook
    workbook.clear(0)
    workbook.get_cell(0, "A1", "X")
    series_name = workbook.get_cell(0, "B1", "Y")
    workbook.get_cell(0, "C1", "Size")
    series = chart.chart_data.series.add(series_name, charts.ChartType.BUBBLE)

    points = [(2, 3, 1), (5, 5, 4), (8, 7, 9)]
    for i, (x, y, size) in enumerate(points):
        x_cell = workbook.get_cell(0, i + 1, 0, x)
        y_cell = workbook.get_cell(0, i + 1, 1, y)
        size_cell = workbook.get_cell(0, i + 1, 2, size)
        series.data_points.add_data_point_for_bubble_series(x_cell, y_cell, size_cell)

    series.parent_series_group.bubble_size_representation = charts.BubbleSizeRepresentationType.WIDTH

    presentation.save("Presentation_BubbleSizeRepresentation.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**Can I change the bubble scale for just one series?**

The settings apply to every series in the group. [ChartSeries.bubble_size_scale](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/bubble_size_scale/) and [ChartSeries.bubble_size_representation](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/bubble_size_representation/) are read-only views of the group settings.

**Does a 3D bubble chart require another coordinate?**

No. The [BUBBLE_WITH_3D](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/) chart type adds a 3D effect to the bubbles. Each point still uses X, Y, and size.

**How many series and points can I use?**

Check the limits of the target PowerPoint version and test rendering speed with your data. If many bubbles overlap, reduce the scale or split the series across charts.

**How can I keep bubbles clear when exporting to PDF or images?**

Aspose.Slides renders the chart with its size settings. Check the result at the intended display or print size. For raster images, choose a resolution that keeps the smallest bubbles and axis labels legible.
