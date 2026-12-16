---
title: Create and Customize Doughnut Charts in JavaScript
linktitle: Doughnut Chart
type: docs
weight: 163
url: /nodejs-java/doughnut-chart/
keywords:
- doughnut chart
- center gap
- donut chart
- doughnut hole size
- multi-ring doughnut chart
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Create PowerPoint doughnut charts with Aspose.Slides for Node.js via Java. Set the center hole size and compare category shares across multiple rings."
---

## **Overview**

A doughnut chart shows how each category contributes to a total. Each series forms a ring with its own total. For example, two rings can show how each department's share of a budget changed from one year to the next, even if the overall budget grew.

The center hole determines how much space the rings have. The first example shows a single thin ring. The second uses a smaller hole and keeps each department's color consistent across two rings so you can follow its share from year to year.

## **Specify the Center Gap in a Doughnut Chart**

The [setDoughnutHoleSize](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/#setDoughnutHoleSize) method sets the size of the center hole as a percentage of the plot area size. It accepts values from 10 to 90. A larger hole leaves less room for the rings.

On the first slide of a new [Presentation](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/), [addChart](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addChart) creates a [Doughnut](https://reference.aspose.com/slides/nodejs-java/aspose.slides/charttype/#Doughnut) chart with sample data. The example sets the hole size on the first series group (index 0) to 90%, the largest supported value. Open `DoughnutHoleSize_out.pptx` to see the thin ring around the center.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Doughnut, 50, 50, 400, 400);
    chart.getChartData().getSeriesGroups().get_Item(0).setDoughnutHoleSize(java.newByte(90));

    presentation.save("DoughnutHoleSize_out.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

## **Create a Doughnut Chart with Two Rings**

The following example compares budget allocations for two years. Each column of amounts forms a separate ring. PowerPoint calculates slice proportions within each ring, so you can supply the original amounts even when the yearly totals differ.

| Department | 2024 | 2025 |
| --- | ---: | ---: |
| Engineering | 60 | 90 |
| Sales | 40 | 30 |
| Support | 20 | 30 |

The example replaces the sample data with department names in column A and year headings in B1 and C1. Each year has its own series. The loop passes the amount cells to [addDataPointForDoughnutSeries](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#addDataPointForDoughnutSeries) in department order.

With [setColorVaried](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/#setColorVaried) enabled, each department has the same color on both rings. A 50% hole leaves room for the two series. Engineering accounts for 50% of the first ring (60 of 120) and 60% of the second (90 of 150).

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.Doughnut, 50, 50, 600, 400);
    chart.setTitle(false);

    const data = chart.getChartData();
    data.getSeries().clear();
    data.getCategories().clear();

    const workbook = data.getChartDataWorkbook();
    workbook.clear(0);

    const departments = ["Engineering", "Sales", "Support"];
    const years = ["2024", "2025"];
    const amounts = [[60, 90], [40, 30], [20, 30]];

    for (let row = 0; row < departments.length; row++)
    {
        const categoryCell = workbook.getCell(0, row + 1, 0, departments[row]);
        data.getCategories().add(categoryCell);
    }

    for (let column = 0; column < years.length; column++)
    {
        const headingCell = workbook.getCell(0, 0, column + 1, years[column]);
        const series = data.getSeries().add(headingCell, aspose.slides.ChartType.Doughnut);
        for (let row = 0; row < departments.length; row++)
        {
            const valueCell = workbook.getCell(0, row + 1, column + 1, amounts[row][column]);
            series.getDataPoints().addDataPointForDoughnutSeries(valueCell);
        }
    }

    data.getSeriesGroups().get_Item(0).setColorVaried(true);
    data.getSeriesGroups().get_Item(0).setDoughnutHoleSize(java.newByte(50));

    presentation.save("BudgetByYear.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![Budget by department with 2024 on the inner ring and 2025 on the outer ring. The blue Engineering slice grows from 50% to 60%.](budget-by-year.png)

## **FAQ**

**How do I control the order of the rings?**

Add the series in the order you want them to appear, starting with the innermost ring. In the budget example, 2024 is the inner ring and 2025 is the outer ring.

**Can I set a different hole size for each ring?**

The series group shares one hole size. [ChartSeries.getDoughnutHoleSize](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getDoughnutHoleSize) reports the group setting and is read-only.

**Can I separate the slices of a doughnut chart?**

Yes. Use the [ExplodedDoughnut](https://reference.aspose.com/slides/nodejs-java/aspose.slides/charttype/#ExplodedDoughnut) chart type to separate all slices. To move just one slice away from the center, call its [setExplosion](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#setExplosion) method.

**How do I export the chart as a PNG or SVG image?**

Call [getImage](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getImage) on the chart and save the resulting image as PNG. For SVG, use [writeAsSvgToStream](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#writeAsSvgToStream).
