---
title: Create Box and Whisker Charts in Python
linktitle: Box and Whisker Charts
type: docs
weight: 90
url: /python-java/box-and-whisker-chart/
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
- Java
- Aspose.Slides
description: "Summarize observations with quartiles, means, and outliers. Use Aspose.Slides for Python via Java to create box and whisker charts in PowerPoint."
---

## **Overview**

Two teams can have the same median response time even if one team's results vary much more. A box and whisker chart makes that difference visible. The box spans the middle half of the observations, and the line inside it marks the median.

Supply individual measurements and give observations in the same group a common label. The Python example uses six measurements to show how the quartile calculation, mean markers, and individual points affect what you see.

## **Create Box and Whisker Charts**

The worksheet pairs each group label in column A with a raw measurement in column B. All six measurements share the label "Sample", so they form one box. To compare distributions, use a different label for each group and include multiple observations per group. The [setQuartileMethod](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setQuartileMethod) method selects the exclusive quartile calculation. The example also enables mean lines, mean markers, inner points, and outlier points.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, QuartileMethodType, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.BoxAndWhisker, 20, 20, 500, 300)

    chart.setTitle(False)
    chart.getChartData().getCategories().clear()
    chart.getChartData().getSeries().clear()

    workbook = chart.getChartData().getChartDataWorkbook()
    workbook.clear(0)

    category_cell = workbook.getCell(0, "A1", "Sample")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(0, "A2", "Sample")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(0, "A3", "Sample")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(0, "A4", "Sample")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(0, "A5", "Sample")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(0, "A6", "Sample")
    chart.getChartData().getCategories().add(category_cell)

    series = chart.getChartData().getSeries().add(ChartType.BoxAndWhisker)

    series.setQuartileMethod(QuartileMethodType.Exclusive)
    series.setShowMeanLine(True)
    series.setShowMeanMarkers(True)
    series.setShowInnerPoints(True)
    series.setShowOutlierPoints(True)

    value_cell = workbook.getCell(0, "B1", 15)
    series.getDataPoints().addDataPointForBoxAndWhiskerSeries(value_cell)
    value_cell = workbook.getCell(0, "B2", 41)
    series.getDataPoints().addDataPointForBoxAndWhiskerSeries(value_cell)
    value_cell = workbook.getCell(0, "B3", 16)
    series.getDataPoints().addDataPointForBoxAndWhiskerSeries(value_cell)
    value_cell = workbook.getCell(0, "B4", 10)
    series.getDataPoints().addDataPointForBoxAndWhiskerSeries(value_cell)
    value_cell = workbook.getCell(0, "B5", 23)
    series.getDataPoints().addDataPointForBoxAndWhiskerSeries(value_cell)
    value_cell = workbook.getCell(0, "B6", 16)
    series.getDataPoints().addDataPointForBoxAndWhiskerSeries(value_cell)

    presentation.save("BoxAndWhisker.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Box and whisker chart showing six observations in one group with a median of 16](box-and-whisker.png)

## **FAQ**

**Should I supply the quartiles as data points?**

Supply individual observations. The selected quartile method determines how the chart summarizes them.
