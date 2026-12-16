---
title: Create Radar Charts in Python
linktitle: Radar Charts
type: docs
weight: 130
url: /python-net/radar-chart/
keywords:
- radar charts
- spider chart
- radar chart categories
- compare multiple metrics
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Compare profiles across metrics on radial axes. Use Aspose.Slides for Python via .NET to create radar charts in PowerPoint with Python."
---

## **Overview**

A radar chart gives each metric a spoke and connects the scores for one series to form a profile. For example, a team can score highly on accuracy but have a lower score for reliability. The higher score appears farther from the center.

The custom example uses four scores on a scale from 0 to 10. To compare teams, add a series for each team and keep the metrics in the same order so that corresponding scores share a spoke.

## **Create Radar Charts**

This example uses [add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/) to create a radar chart with the default series and categories, then saves the presentation as PPTX.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_chart(charts.ChartType.RADAR, 20, 20, 500, 300)

    presentation.save("Radar-chart.pptx", slides.export.SaveFormat.PPTX)
```

![The Radar chart](radar_chart.png)

## **Use Custom Radar Data**

The four scores use a common scale from 0 to 10. Each category becomes one spoke. The loop passes each score cell to [add_data_point_for_radar_series](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/add_data_point_for_radar_series/) in metric order. Use the same order for each additional profile. Row 1 holds the series name, so the loop starts writing data at row 2.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.RADAR, 20, 20, 500, 300)

    data = chart.chart_data
    data.series.clear()
    data.categories.clear()

    workbook = data.chart_data_workbook
    workbook.clear(0)

    labels = ["Speed", "Accuracy", "Reliability", "Support"]
    values = [8, 9, 6, 7]
    heading = workbook.get_cell(0, 0, 1, "Team A")
    series = data.series.add(heading, charts.ChartType.RADAR)
    for i in range(len(labels)):
        category_cell = workbook.get_cell(0, i + 1, 0, labels[i])
        data.categories.add(category_cell)
        value_cell = workbook.get_cell(0, i + 1, 1, values[i])
        series.data_points.add_data_point_for_radar_series(value_cell)

    presentation.save("custom-radar-chart.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**Why does the order of metrics matter?**

Each metric occupies a spoke. Reordering the spokes changes which points are connected and can change the shape of the profile.
