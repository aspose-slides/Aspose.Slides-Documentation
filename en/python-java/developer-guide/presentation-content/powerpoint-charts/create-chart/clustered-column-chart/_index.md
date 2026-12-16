---
title: Create Clustered Column Charts in Python
linktitle: Clustered Column Charts
type: docs
weight: 20
url: /python-java/clustered-column-chart/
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
- Java
- Aspose.Slides
description: "Compare two or more series side by side across categories. Use Aspose.Slides for Python via Java to create clustered column charts in PowerPoint."
---

## **Overview**

A clustered column chart places related values side by side so you can compare them within each category. For example, to compare sales of two products across three quarters, use the quarters as categories and give each product its own series.

In the embedded worksheet, each row holds the values for one category. The example uses a different fill for each series and shows how to label individual columns with the category, series name, or value.

## **Create Clustered Column Charts**

{{% alert color="info" title="Note" %}}

Use the [ChartType](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/) class in the [asposeslides.api](https://reference.aspose.com/slides/python-java/aspose.slides/) package. The values in this class correspond to different chart types.

{{% /alert %}}

This example uses [addChart](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addChart) to create a clustered column chart that compares two series across three categories. The series use red and green fills, and individual labels demonstrate category names, series names, and values. On the first worksheet (index 0), row 1 holds the series names and column A holds the category labels. Each series supplies one value per category.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, FillType, NullableBool, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 300)

    chart.getChartTitle().addTextFrameForOverriding("Sample Title")
    chart.getChartTitle().getTextFrameForOverriding().getTextFrameFormat().setCenterText(NullableBool.True_)
    chart.getChartTitle().setHeight(20)
    chart.setTitle(True)

    workbook = chart.getChartData().getChartDataWorkbook()
    worksheet_index = 0

    chart.getChartData().getSeries().clear()
    chart.getChartData().getCategories().clear()

    series_name_cell = workbook.getCell(worksheet_index, 0, 1, "Series 1")
    chart.getChartData().getSeries().add(series_name_cell, chart.getType())
    series_name_cell = workbook.getCell(worksheet_index, 0, 2, "Series 2")
    chart.getChartData().getSeries().add(series_name_cell, chart.getType())

    category_cell = workbook.getCell(worksheet_index, 1, 0, "Category 1")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(worksheet_index, 2, 0, "Category 2")
    chart.getChartData().getCategories().add(category_cell)
    category_cell = workbook.getCell(worksheet_index, 3, 0, "Category 3")
    chart.getChartData().getCategories().add(category_cell)

    series = chart.getChartData().getSeries().get_Item(0)

    value_cell = workbook.getCell(worksheet_index, 1, 1, 20)
    series.getDataPoints().addDataPointForBarSeries(value_cell)
    value_cell = workbook.getCell(worksheet_index, 2, 1, 50)
    series.getDataPoints().addDataPointForBarSeries(value_cell)
    value_cell = workbook.getCell(worksheet_index, 3, 1, 30)
    series.getDataPoints().addDataPointForBarSeries(value_cell)

    series.getFormat().getFill().setFillType(FillType.Solid)
    series.getFormat().getFill().getSolidFillColor().setColor(Color.RED)

    series = chart.getChartData().getSeries().get_Item(1)

    value_cell = workbook.getCell(worksheet_index, 1, 2, 30)
    series.getDataPoints().addDataPointForBarSeries(value_cell)
    value_cell = workbook.getCell(worksheet_index, 2, 2, 10)
    series.getDataPoints().addDataPointForBarSeries(value_cell)
    value_cell = workbook.getCell(worksheet_index, 3, 2, 60)
    series.getDataPoints().addDataPointForBarSeries(value_cell)

    series.getFormat().getFill().setFillType(FillType.Solid)
    series.getFormat().getFill().getSolidFillColor().setColor(Color(0, 128, 0))

    label = series.getDataPoints().get_Item(0).getLabel()
    label.getDataLabelFormat().setShowCategoryName(True)

    label = series.getDataPoints().get_Item(1).getLabel()
    label.getDataLabelFormat().setShowSeriesName(True)

    label = series.getDataPoints().get_Item(2).getLabel()
    label.getDataLabelFormat().setShowValue(True)
    label.getDataLabelFormat().setShowSeriesName(True)
    label.getDataLabelFormat().setSeparator("/")

    presentation.save("AsposeChart.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![The Clustered Column chart](clustered_column_chart.png)

## **FAQ**

**What chart types are supported by Aspose.Slides for Python via Java?**

Aspose.Slides for Python via Java supports a wide range of chart types, including bar, line, pie, area, scatter, histogram, radar, and many more.

**How do I add a new chart to a slide?**

Create a [Presentation](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/), select the slide by index, and call [addChart](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addChart) on its shape collection.

**Is it possible to customize the appearance of the chart?**

Yes. You can change colors, fonts, labels, and legends. See [Chart Formatting](/slides/python-java/chart-formatting/) for examples.

**How do I keep the columns aligned?**

Add points in the same category order for every series. For example, the first points in both series belong to Category 1.
