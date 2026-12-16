---
title: Create Scatter Charts in Python
linktitle: Scatter Charts
type: docs
weight: 30
url: /python-java/scatter-chart/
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
- Java
- Aspose.Slides
description: "Plot paired X and Y values with different line styles and markers. Use Aspose.Slides for Python via Java to create scatter charts in PowerPoint."
---

## **Overview**

A scatter chart plots pairs of numeric values. For example, plot temperature on the X axis and energy use on the Y axis to see how demand varies with temperature. Several readings can share the same X value, and the spacing between points reflects the differences between their X values.

Each series can contain a different number of pairs. The example distinguishes two series with star and circle markers and shows how to connect their points with straight or smooth lines.

## **Create Scatter Charts**

Each series uses a separate pair of worksheet columns. The example passes the X and Y cells for each point to [addDataPointForScatterSeries](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#addDataPointForScatterSeries). The first series uses straight lines with star markers, while the second uses smooth lines with circle markers; both call [setSize](https://reference.aspose.com/slides/python-java/aspose.slides/marker/#setSize) with 10. The [setSymbol](https://reference.aspose.com/slides/python-java/aspose.slides/marker/#setSymbol) method controls the marker shape.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, MarkerStyleType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.ScatterWithSmoothLines, 20, 20, 500, 300)

    workbook = chart.getChartData().getChartDataWorkbook()
    worksheet_index = 0

    chart.getChartData().getSeries().clear()

    series_name_cell = workbook.getCell(worksheet_index, 1, 1, "Series 1")
    chart.getChartData().getSeries().add(series_name_cell, chart.getType())
    series_name_cell = workbook.getCell(worksheet_index, 1, 3, "Series 2")
    chart.getChartData().getSeries().add(series_name_cell, chart.getType())

    series = chart.getChartData().getSeries().get_Item(0)

    x_value_cell = workbook.getCell(worksheet_index, 2, 1, 1)
    y_value_cell = workbook.getCell(worksheet_index, 2, 2, 3)
    series.getDataPoints().addDataPointForScatterSeries(x_value_cell, y_value_cell)

    x_value_cell = workbook.getCell(worksheet_index, 3, 1, 2)
    y_value_cell = workbook.getCell(worksheet_index, 3, 2, 10)
    series.getDataPoints().addDataPointForScatterSeries(x_value_cell, y_value_cell)

    series.setType(ChartType.ScatterWithStraightLinesAndMarkers)

    series.getMarker().setSize(10)
    series.getMarker().setSymbol(MarkerStyleType.Star)

    series = chart.getChartData().getSeries().get_Item(1)

    x_value_cell = workbook.getCell(worksheet_index, 2, 3, 5)
    y_value_cell = workbook.getCell(worksheet_index, 2, 4, 2)
    series.getDataPoints().addDataPointForScatterSeries(x_value_cell, y_value_cell)

    x_value_cell = workbook.getCell(worksheet_index, 3, 3, 3)
    y_value_cell = workbook.getCell(worksheet_index, 3, 4, 1)
    series.getDataPoints().addDataPointForScatterSeries(x_value_cell, y_value_cell)

    x_value_cell = workbook.getCell(worksheet_index, 4, 3, 2)
    y_value_cell = workbook.getCell(worksheet_index, 4, 4, 2)
    series.getDataPoints().addDataPointForScatterSeries(x_value_cell, y_value_cell)

    x_value_cell = workbook.getCell(worksheet_index, 5, 3, 5)
    y_value_cell = workbook.getCell(worksheet_index, 5, 4, 1)
    series.getDataPoints().addDataPointForScatterSeries(x_value_cell, y_value_cell)

    series.getMarker().setSize(10)
    series.getMarker().setSymbol(MarkerStyleType.Circle)

    presentation.save("AsposeChart.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![The Scatter chart](scatter_chart.png)

## **FAQ**

**Can the series have different numbers of points?**

Yes. Each point has its own coordinates. The first series in this example has two pairs and the second has four.
