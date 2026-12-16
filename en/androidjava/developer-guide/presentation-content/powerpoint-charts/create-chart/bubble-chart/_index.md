---
title: Create and Customize Bubble Charts on Android
linktitle: Bubble Chart
type: docs
weight: 162
url: /androidjava/bubble-chart/
keywords:
- bubble chart
- bubble size
- bubble area
- bubble diameter
- bubble scale
- PowerPoint
- presentation
- Android
- Java
- Aspose.Slides
description: "Create PowerPoint bubble charts with Aspose.Slides for Android via Java. Set X, Y, and size values, scale the bubbles, and compare area and diameter sizing."
---

## **Overview**

A bubble chart shows three numbers for each observation. The X and Y values position the center of the bubble, and the third value determines its size. For example, you can plot advertising spend against revenue and use bubble size to show the number of orders.

Use the scale setting to make all bubbles larger or smaller. Choose area or width to control how the size of one bubble compares with another.

## **Bubble Chart Size Scaling**

Call [IChartSeriesGroup.setBubbleSizeScale](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setBubbleSizeScale-int-) with a percentage from 0 to 300. A scale of 100 keeps the default size. Reduce the scale if bubbles overlap, or increase it if small bubbles are difficult to see.

This example creates a bubble chart with sample data on the first slide. It calls [setBubbleSizeScale](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setBubbleSizeScale-int-) with 150 for the first series group (index 0) and saves the presentation as `Result.pptx`. The X, Y, and size values stay the same.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try
{
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Bubble, 100, 100, 400, 300);
    chart.getChartData().getSeriesGroups().get_Item(0).setBubbleSizeScale(150);

    presentation.save("Result.pptx", SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

## **Represent Data as Bubble Chart Sizes**

Call [IChartSeriesGroup.setBubbleSizeRepresentation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setBubbleSizeRepresentation-int-) with one of the two values in [BubbleSizeRepresentationType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/bubblesizerepresentationtype/). The illustration compares the same three points with size values of 1, 4, and 9.

- **Area** makes each circle's area proportional to its value. The diameters are in the ratio 1:2:3.
- **Width** makes each circle's diameter proportional to its value. The diameters are in the ratio 1:4:9.

<!-- visual-explanation:bubble-chart:start -->
[![Two plots use identical X and Y coordinates and size values 1, 4 and 9. In Area mode their circle areas follow 1 to 4 to 9. In Width mode their diameters follow that ratio.](visual-bubble-chart-bf890435c020.svg)](visual-bubble-chart-bf890435c020.svg)
<!-- visual-explanation:bubble-chart:end -->

### **Set X, Y, and Size Values**

The following example uses the coordinates and size values from the illustration. It saves a chart in width mode. To reproduce the area comparison, change `Width` to `Area` in the method call before saving.

The first worksheet (index 0) holds the series heading in row 1. Each subsequent row contains the X coordinate in column A, the Y coordinate in B, and the bubble size in C. The example passes these cells to [addDataPointForBubbleSeries](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#addDataPointForBubbleSeries-com.aspose.slides.IChartDataCell-com.aspose.slides.IChartDataCell-com.aspose.slides.IChartDataCell-) in that order and sets the size representation through [getParentSeriesGroup](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getParentSeriesGroup--).

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try
{
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Bubble, 50, 50, 600, 400);
    chart.getChartData().getSeries().clear();
    chart.getChartData().getCategories().clear();

    IChartDataWorkbook workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);
    workbook.getCell(0, "A1", "X");
    IChartDataCell seriesName = workbook.getCell(0, "B1", "Y");
    workbook.getCell(0, "C1", "Size");
    IChartSeries series = chart.getChartData().getSeries().add(seriesName, ChartType.Bubble);

    int[][] points = { { 2, 3, 1 }, { 5, 5, 4 }, { 8, 7, 9 } };
    for (int i = 0; i < points.length; i++)
    {
        int[] point = points[i];
        IChartDataCell xCell = workbook.getCell(0, i + 1, 0, point[0]);
        IChartDataCell yCell = workbook.getCell(0, i + 1, 1, point[1]);
        IChartDataCell sizeCell = workbook.getCell(0, i + 1, 2, point[2]);
        series.getDataPoints().addDataPointForBubbleSeries(xCell, yCell, sizeCell);
    }

    series.getParentSeriesGroup().setBubbleSizeRepresentation(BubbleSizeRepresentationType.Width);

    presentation.save("Presentation_BubbleSizeRepresentation.pptx", SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

## **FAQ**

**Can I change the bubble scale for just one series?**

The settings apply to every series in the group. [IChartSeries.getBubbleSizeScale](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getBubbleSizeScale--) and [IChartSeries.getBubbleSizeRepresentation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getBubbleSizeRepresentation--) are read-only views of the group settings.

**Does a 3D bubble chart require another coordinate?**

No. The [BubbleWith3D](https://reference.aspose.com/slides/androidjava/com.aspose.slides/charttype/#BubbleWith3D) chart type adds a 3D effect to the bubbles. Each point still uses X, Y, and size.

**How many series and points can I use?**

Check the limits of the target PowerPoint version and test rendering speed with your data. If many bubbles overlap, reduce the scale or split the series across charts.

**How can I keep bubbles clear when exporting to PDF or images?**

Aspose.Slides renders the chart with its size settings. Check the result at the intended display or print size. For raster images, choose a resolution that keeps the smallest bubbles and axis labels legible.
