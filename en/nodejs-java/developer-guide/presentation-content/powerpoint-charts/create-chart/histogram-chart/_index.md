---
title: Create Histogram Charts in JavaScript
linktitle: Histogram Charts
type: docs
weight: 120
url: /nodejs-java/histogram-chart/
keywords:
- histogram charts
- frequency distribution
- histogram bin width
- number of bins
- underflow bin
- overflow bin
- PowerPoint
- PPTX
- Node.js
- JavaScript
- Aspose.Slides
description: "Group numeric observations by bin width or number of bins. Use Aspose.Slides for Node.js via Java to create histogram charts in PowerPoint."
---

## **Overview**

A histogram groups numeric observations into intervals called bins. Each column shows how many observations fall in that interval. For example, a histogram of order processing times can show how often an order takes more than 40 minutes.

The two examples group the same 17 processing times in different ways. A fixed bin width and common thresholds make monthly reports easier to compare. A fixed bin count keeps the same level of detail as the range of processing times changes.

## **Create Histogram Charts**

Each row supplies one processing time to the same series. Include repeated values so every observation contributes to the count.

Call [setAggregationType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setAggregationType) on the horizontal axis with a mode from [AxisAggregationType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axisaggregationtype/). [setBinWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setBinWidth) applies only to `ByBinWidth`; [setNumberOfBins](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setNumberOfBins) applies only to `ByNumberOfBins`. Use `Automatic` to let the chart choose the bins.

### **Use a Fixed Bin Width**

This example groups processing times into 10-minute intervals, with separate bins for times at or below 10 minutes and above 40 minutes. Enable these bins with the boolean overloads of [setUnderflowBin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setUnderflowBin) and [setOverflowBin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setOverflowBin). When supplying explicit thresholds with the numeric overloads of [setUnderflowBin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setUnderflowBin) and [setOverflowBin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setOverflowBin), call [setAutomaticUnderflowBin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setAutomaticUnderflowBin) and [setAutomaticOverflowBin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setAutomaticOverflowBin) with `false`.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Histogram, 20, 20, 680, 200);

    chart.setLegend(false);
    chart.setTitle(false);

    chart.getChartData().getCategories().clear();
    chart.getChartData().getSeries().clear();

    const workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);

    const series = chart.getChartData().getSeries().add(aspose.slides.ChartType.Histogram);
    const values = [5, 10, 10, 11, 15, 20, 20, 21, 25, 30, 30, 31, 35, 40, 40, 41, 50];
    for (let i = 0; i < values.length; i++)
    {
        const valueCell = workbook.getCell(0, i, 0, values[i]);
        series.getDataPoints().addDataPointForHistogramSeries(valueCell);
    }

    const axis = chart.getAxes().getHorizontalAxis();
    axis.setAggregationType(aspose.slides.AxisAggregationType.ByBinWidth);
    axis.setBinWidth(10);
    axis.setUnderflowBin(true);
    axis.setAutomaticUnderflowBin(false);
    axis.setUnderflowBin(10);
    axis.setOverflowBin(true);
    axis.setAutomaticOverflowBin(false);
    axis.setOverflowBin(40);

    presentation.save("Histogram-bin-width.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

The presentation displayed in PowerPoint shows bin counts of **3, 4, 4, 4, and 2**. The underflow bin includes `5, 10, 10`, so its threshold is inclusive. The overflow bin includes only `41, 50`, so its threshold is exclusive; both values equal to `40` remain in the preceding interval. The interior bins contain values greater than their lower boundary and less than or equal to their upper boundary.

![Histogram with 10-minute bins and explicit underflow and overflow thresholds](histogram_bin_width.png)

### **Specify the Number of Bins**

Calling [setNumberOfBins](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axis/#setNumberOfBins) with 5 in the [ByNumberOfBins](https://reference.aspose.com/slides/nodejs-java/aspose.slides/axisaggregationtype/#ByNumberOfBins) aggregation mode divides the same observations into five bins. This example leaves underflow and overflow bins disabled. The chart determines the width from the data range, so boundaries can change between reports.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Histogram, 20, 20, 680, 200);

    chart.setLegend(false);
    chart.setTitle(false);

    chart.getChartData().getCategories().clear();
    chart.getChartData().getSeries().clear();

    const workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);

    const series = chart.getChartData().getSeries().add(aspose.slides.ChartType.Histogram);
    const values = [5, 10, 10, 11, 15, 20, 20, 21, 25, 30, 30, 31, 35, 40, 40, 41, 50];
    for (let i = 0; i < values.length; i++)
    {
        const valueCell = workbook.getCell(0, i, 0, values[i]);
        series.getDataPoints().addDataPointForHistogramSeries(valueCell);
    }

    const axis = chart.getAxes().getHorizontalAxis();
    axis.setAggregationType(aspose.slides.AxisAggregationType.ByNumberOfBins);
    axis.setNumberOfBins(5);

    presentation.save("Histogram-bin-count.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

The five bins have counts of **4, 4, 4, 4, and 1**. Compare this distribution with the fixed-width result above: the input values are identical, but the boundaries differ.

![Histogram with five bins calculated from the same data](histogram_bin_count.png)

## **FAQ**

**Which setting keeps intervals comparable across reports?**

Use the same width and thresholds. With a fixed bin count, a change in the data range can shift the boundaries.
