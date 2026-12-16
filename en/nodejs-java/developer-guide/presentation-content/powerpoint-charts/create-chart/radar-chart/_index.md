---
title: Create Radar Charts in JavaScript
linktitle: Radar Charts
type: docs
weight: 130
url: /nodejs-java/radar-chart/
keywords:
- radar charts
- spider chart
- radar chart categories
- compare multiple metrics
- PowerPoint
- PPTX
- Node.js
- JavaScript
- Aspose.Slides
description: "Compare profiles across metrics on radial axes. Use Aspose.Slides for Node.js via Java to create radar charts in PowerPoint."
---

## **Overview**

A radar chart gives each metric a spoke and connects the scores for one series to form a profile. For example, a team can score highly on accuracy but have a lower score for reliability. The higher score appears farther from the center.

The custom example uses four scores on a scale from 0 to 10. To compare teams, add a series for each team and keep the metrics in the same order so that corresponding scores share a spoke.

## **Create Radar Charts**

This example uses [addChart](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addChart) to create a radar chart with the default series and categories, then saves the presentation as PPTX.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addChart(aspose.slides.ChartType.Radar, 20, 20, 500, 300);

    presentation.save("Radar-chart.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![The Radar chart](radar_chart.png)

## **Use Custom Radar Data**

The four scores use a common scale from 0 to 10. Each category becomes one spoke. The loop passes each score cell to [addDataPointForRadarSeries](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#addDataPointForRadarSeries) in metric order. Use the same order for each additional profile. Row 1 holds the series name, so the loop starts writing data at row 2.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Radar, 20, 20, 500, 300);

    const data = chart.getChartData();
    data.getSeries().clear();
    data.getCategories().clear();

    const workbook = data.getChartDataWorkbook();
    workbook.clear(0);

    const labels = ["Speed", "Accuracy", "Reliability", "Support"];
    const values = [8, 9, 6, 7];
    const heading = workbook.getCell(0, 0, 1, "Team A");
    const series = data.getSeries().add(heading, aspose.slides.ChartType.Radar);
    for (let i = 0; i < labels.length; i++)
    {
        const categoryCell = workbook.getCell(0, i + 1, 0, labels[i]);
        data.getCategories().add(categoryCell);
        const valueCell = workbook.getCell(0, i + 1, 1, values[i]);
        series.getDataPoints().addDataPointForRadarSeries(valueCell);
    }

    presentation.save("custom-radar-chart.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

## **FAQ**

**Why does the order of metrics matter?**

Each metric occupies a spoke. Reordering the spokes changes which points are connected and can change the shape of the profile.
