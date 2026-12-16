---
title: Create Map Charts in JavaScript
linktitle: Map Charts
type: docs
weight: 150
url: /nodejs-java/map-chart/
keywords:
- map charts
- geographic data
- filled map
- country names
- regional values
- PowerPoint
- PPTX
- Node.js
- JavaScript
- Aspose.Slides
description: "Compare geographic values by country or region in PowerPoint. Use Aspose.Slides for Node.js via Java to create map charts in PowerPoint."
---

## **Overview**

A filled map uses shading to show how a value varies by location. To compare order volumes across countries, pair each country name with its order count. PowerPoint uses the names to identify the regions and the values to determine their shading.

The examples show a map with sample data and a map with order counts for Canada, Mexico, and Brazil. Open the saved PPTX in PowerPoint to see the map. Aspose.Slides preserves the chart data but leaves the map area blank when rendering to PDF, SVG, or an image.

## **Create Map Charts**

This example uses [addChart](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addChart) to create a map chart with the default geographical data and saves it for viewing in PowerPoint.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Map, 20, 20, 500, 300);

    presentation.save("mapChart.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![The Map chart](map_chart.png)

{{% alert color="info" title="Note" %}}

The picture above shows the saved presentation opened in PowerPoint. Aspose.Slides writes the map chart and its data correctly, but it does not draw map charts itself: when a slide holding one is rendered to an image or converted to PDF or SVG, the chart area comes out blank. Other shapes on the same slide are unaffected.

{{% /alert %}}

## **Use Custom Map Data**

The map uses country names in column A and order counts in column B. Each count controls the shading of its country. The loop passes each count cell to [addDataPointForMapSeries](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#addDataPointForMapSeries) in the same order as the country names. Row 1 holds the series name, so the loop starts writing data at row 2.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Map, 20, 20, 500, 300);

    const data = chart.getChartData();
    data.getSeries().clear();
    data.getCategories().clear();

    const workbook = data.getChartDataWorkbook();
    workbook.clear(0);

    const labels = ["Canada", "Mexico", "Brazil"];
    const values = [120, 85, 150];
    const heading = workbook.getCell(0, 0, 1, "Orders");
    const series = data.getSeries().add(heading, aspose.slides.ChartType.Map);
    for (let i = 0; i < labels.length; i++)
    {
        const categoryCell = workbook.getCell(0, i + 1, 0, labels[i]);
        data.getCategories().add(categoryCell);
        const valueCell = workbook.getCell(0, i + 1, 1, values[i]);
        series.getDataPoints().addDataPointForMapSeries(valueCell);
    }

    presentation.save("custom-map-chart.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

## **FAQ**

**Why is the map blank in a PDF?**

Aspose.Slides saves the map data in PPTX but does not render the map when exporting slides to PDF, SVG, or images.
