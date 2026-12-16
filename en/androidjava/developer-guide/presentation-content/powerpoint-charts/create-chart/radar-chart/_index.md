---
title: Create Radar Charts on Android
linktitle: Radar Charts
type: docs
weight: 130
url: /androidjava/radar-chart/
keywords:
- radar charts
- spider chart
- radar chart categories
- compare multiple metrics
- PowerPoint
- PPTX
- Android
- Java
- Aspose.Slides
description: "Compare profiles across metrics on radial axes. Use Aspose.Slides for Android via Java to create radar charts in PowerPoint."
---

## **Overview**

A radar chart gives each metric a spoke and connects the scores for one series to form a profile. For example, a team can score highly on accuracy but have a lower score for reliability. The higher score appears farther from the center.

The custom example uses four scores on a scale from 0 to 10. To compare teams, add a series for each team and keep the metrics in the same order so that corresponding scores share a spoke.

## **Create Radar Charts**

This example uses [addChart](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addChart-int-float-float-float-float-) to create a radar chart with the default series and categories, then saves the presentation as PPTX.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try
{
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addChart(ChartType.Radar, 20, 20, 500, 300);

    presentation.save("Radar-chart.pptx", SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![The Radar chart](radar_chart.png)

## **Use Custom Radar Data**

The four scores use a common scale from 0 to 10. Each category becomes one spoke. The loop passes each score cell to [addDataPointForRadarSeries](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#addDataPointForRadarSeries-com.aspose.slides.IChartDataCell-) in metric order. Use the same order for each additional profile. Row 1 holds the series name, so the loop starts writing data at row 2.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try
{
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Radar, 20, 20, 500, 300);

    IChartData data = chart.getChartData();
    data.getSeries().clear();
    data.getCategories().clear();

    IChartDataWorkbook workbook = data.getChartDataWorkbook();
    workbook.clear(0);

    String[] labels = { "Speed", "Accuracy", "Reliability", "Support" };
    int[] values = { 8, 9, 6, 7 };
    IChartDataCell heading = workbook.getCell(0, 0, 1, "Team A");
    IChartSeries series = data.getSeries().add(heading, ChartType.Radar);
    for (int i = 0; i < labels.length; i++)
    {
        IChartDataCell categoryCell = workbook.getCell(0, i + 1, 0, labels[i]);
        data.getCategories().add(categoryCell);
        IChartDataCell valueCell = workbook.getCell(0, i + 1, 1, values[i]);
        series.getDataPoints().addDataPointForRadarSeries(valueCell);
    }

    presentation.save("custom-radar-chart.pptx", SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

## **FAQ**

**Why does the order of metrics matter?**

Each metric occupies a spoke. Reordering the spokes changes which points are connected and can change the shape of the profile.
