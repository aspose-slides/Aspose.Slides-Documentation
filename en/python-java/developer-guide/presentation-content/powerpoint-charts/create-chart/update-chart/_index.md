---
title: Update PowerPoint Charts in Python
linktitle: Update Charts
type: docs
weight: 170
url: /python-java/update-chart/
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
- Java
- Aspose.Slides
description: "Edit existing chart data, add a series, and change the worksheet range. Use Aspose.Slides for Python via Java to update PowerPoint charts."
---

## **Overview**

When a new reporting period starts, you can reuse the chart in an existing PowerPoint slide. The right approach depends on whether the figures have changed or the chart needs to read a different part of its embedded worksheet.

The first example finds a chart by name, edits category labels and values, adds a third series, and changes the chart type. The second uses the original presentation and selects a smaller worksheet range to display just one series.

## **Update Charts**

Use `ExistingChart.pptx` for both examples. You can prepare it with the [clustered column example](/slides/python-java/clustered-column-chart/) by adding `chart.setName("My chart")` before saving and using `ExistingChart.pptx` as the output file name.

This example updates the chart named "My chart" on the first slide of an existing presentation. It requires two column series with three data points each, with category labels in column A and series names in the first row of the first worksheet. The example uses [getCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCell) to change workbook cells, updates series values, adds a third series, and changes the chart to clustered cylinders through [setType](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setType).

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Chart, ChartType, Presentation, SaveFormat

def update_chart():
    chart_name = "My chart"

    presentation = Presentation("ExistingChart.pptx")
    try:
        if presentation.getSlides().size() == 0:
            print("The presentation contains no slides.")
            return

        slide = presentation.getSlides().get_Item(0)

        chart = None
        for shape in slide.getShapes():
            if isinstance(shape, Chart) and chart_name == shape.getName():
                chart = shape
                break

        if chart is None:
            print("Chart '" + chart_name + "' was not found.")
            return

        chart_series = chart.getChartData().getSeries()
        if chart_series.size() != 2 or chart_series.get_Item(0).getDataPoints().size() != 3 or chart_series.get_Item(1).getDataPoints().size() != 3:
            print("Expected two series with three points each.")
            return

        worksheet_index = 0

        workbook = chart.getChartData().getChartDataWorkbook()

        workbook.getCell(worksheet_index, 1, 0, "Modified Category 1")
        workbook.getCell(worksheet_index, 2, 0, "Modified Category 2")

        series = chart_series.get_Item(0)

        workbook.getCell(worksheet_index, 0, 1, "New_Series 1")
        series.getDataPoints().get_Item(0).getValue().setData(90)
        series.getDataPoints().get_Item(1).getValue().setData(123)
        series.getDataPoints().get_Item(2).getValue().setData(44)

        series = chart_series.get_Item(1)

        workbook.getCell(worksheet_index, 0, 2, "New_Series 2")
        series.getDataPoints().get_Item(0).getValue().setData(23)
        series.getDataPoints().get_Item(1).getValue().setData(67)
        series.getDataPoints().get_Item(2).getValue().setData(99)

        series_name_cell = workbook.getCell(worksheet_index, 0, 3, "Series 3")
        series = chart_series.add(series_name_cell, chart.getType())

        value_cell = workbook.getCell(worksheet_index, 1, 3, 20)
        series.getDataPoints().addDataPointForBarSeries(value_cell)
        value_cell = workbook.getCell(worksheet_index, 2, 3, 50)
        series.getDataPoints().addDataPointForBarSeries(value_cell)
        value_cell = workbook.getCell(worksheet_index, 3, 3, 30)
        series.getDataPoints().addDataPointForBarSeries(value_cell)

        chart.setType(ChartType.ClusteredCylinder)

        presentation.save("AsposeChartModified.pptx", SaveFormat.Pptx)
    finally:
        presentation.dispose()



update_chart()
```

## **Set Data Range for a Chart**

To inspect the range already used by an existing chart, see [Retrieve a Chart's Data Range](/slides/python-java/manage-chart-workbook-data/#retrieve-a-charts-data-range).

Change the range to select which rows and columns supply the chart categories and series.

This example uses [setRange](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#setRange) to set the data source of the chart named "My chart" on the first slide of an existing presentation to `Sheet1!A1:B4`. The chart workbook must contain that worksheet and a populated range with a series heading in the first row, category labels in column A, and three values in column B.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Chart, Presentation, SaveFormat

def update_chart():
    chart_name = "My chart"

    presentation = Presentation("ExistingChart.pptx")
    try:
        if presentation.getSlides().size() == 0:
            print("The presentation contains no slides.")
            return

        slide = presentation.getSlides().get_Item(0)

        chart = None
        for shape in slide.getShapes():
            if isinstance(shape, Chart) and chart_name == shape.getName():
                chart = shape
                break

        if chart is None:
            print("Chart '" + chart_name + "' was not found.")
            return

        chart.getChartData().setRange("Sheet1!A1:B4")

        presentation.save("SetDataRange.pptx", SaveFormat.Pptx)
    finally:
        presentation.dispose()



update_chart()
```

## **FAQ**

**How can I update the data displayed in a chart?**

Edit cells in the [ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/) or replace the series and categories with your own data. To use a different block of existing cells, change the range.
