---
title: Create Map Charts in Python
linktitle: Map Charts
type: docs
weight: 150
url: /python-net/map-chart/
keywords:
- map charts
- geographic data
- filled map
- country names
- regional values
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Compare geographic values by country or region in PowerPoint. Use Aspose.Slides for Python via .NET to create map charts in PowerPoint with Python."
---

## **Overview**

A filled map uses shading to show how a value varies by location. To compare order volumes across countries, pair each country name with its order count. PowerPoint uses the names to identify the regions and the values to determine their shading.

The examples show a map with sample data and a map with order counts for Canada, Mexico, and Brazil. Open the saved PPTX in PowerPoint to see the map. Aspose.Slides preserves the chart data but leaves the map area blank when rendering to PDF, SVG, or an image.

## **Create Map Charts**

This example uses [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) to create a map chart with the default geographical data and saves it for viewing in PowerPoint.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.MAP, 20, 20, 500, 300)

    presentation.save("mapChart.pptx", slides.export.SaveFormat.PPTX)
```

![The Map chart](map_chart.png)

{{% alert color="info" title="Note" %}}

The picture above shows the saved presentation opened in PowerPoint. Aspose.Slides writes the map chart and its data correctly, but it does not draw map charts itself: when a slide holding one is rendered to an image or converted to PDF or SVG, the chart area comes out blank. Other shapes on the same slide are unaffected.

{{% /alert %}}

## **Use Custom Map Data**

The map uses country names in column A and order counts in column B. Each count controls the shading of its country. The loop passes each count cell to [add_data_point_for_map_series](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/add_data_point_for_map_series/) in the same order as the country names. Row 1 holds the series name, so the loop starts writing data at row 2.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.MAP, 20, 20, 500, 300)

    data = chart.chart_data
    data.series.clear()
    data.categories.clear()

    workbook = data.chart_data_workbook
    workbook.clear(0)

    labels = ["Canada", "Mexico", "Brazil"]
    values = [120, 85, 150]
    heading = workbook.get_cell(0, 0, 1, "Orders")
    series = data.series.add(heading, charts.ChartType.MAP)
    for i in range(len(labels)):
        category_cell = workbook.get_cell(0, i + 1, 0, labels[i])
        data.categories.add(category_cell)
        value_cell = workbook.get_cell(0, i + 1, 1, values[i])
        series.data_points.add_data_point_for_map_series(value_cell)

    presentation.save("custom-map-chart.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**Why is the map blank in a PDF?**

Aspose.Slides saves the map data in PPTX but does not render the map when exporting slides to PDF, SVG, or images.
