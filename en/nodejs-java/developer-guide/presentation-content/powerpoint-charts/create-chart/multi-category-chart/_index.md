---
title: Create Multi-Category Charts in JavaScript
linktitle: Multi-Category Charts
type: docs
weight: 140
url: /nodejs-java/multi-category-chart/
keywords:
- multi-category charts
- grouped axis labels
- multi-level category labels
- category axis
- group categories
- remove grouping labels
- PowerPoint
- PPTX
- Node.js
- JavaScript
- Aspose.Slides
description: "Group category labels on multiple levels along one axis. Use Aspose.Slides for Node.js via Java to create multi-category charts in PowerPoint."
---

## **Overview**

A multi-category chart groups adjacent axis labels under a shared heading. For example, a sales chart can show a column for each month and a quarter label spanning each group of three months.

Only the months need sales values. The quarter labels belong to a separate level on the category axis. The examples show how to start a group on its first category and how removing a quarter label changes the grouping while preserving the monthly values.

## **Create Multi-Category Charts**

This example creates a clustered column chart with eight categories arranged in four pairs. The [setGroupingItem](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartcategorylevelsmanager/#setGroupingItem) method gives each pair a shared label at grouping level 1, producing a category axis with both individual and group labels.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try
{
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 300);

    chart.getChartData().getSeries().clear();
    chart.getChartData().getCategories().clear();

    const workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);

    const worksheetIndex = 0;

    let categoryCell = workbook.getCell(0, "c2", "A");
    let category = chart.getChartData().getCategories().add(categoryCell);
    category.getGroupingLevels().setGroupingItem(1, "Group1");
    categoryCell = workbook.getCell(0, "c3", "B");
    category = chart.getChartData().getCategories().add(categoryCell);

    categoryCell = workbook.getCell(0, "c4", "C");
    category = chart.getChartData().getCategories().add(categoryCell);
    category.getGroupingLevels().setGroupingItem(1, "Group2");
    categoryCell = workbook.getCell(0, "c5", "D");
    category = chart.getChartData().getCategories().add(categoryCell);

    categoryCell = workbook.getCell(0, "c6", "E");
    category = chart.getChartData().getCategories().add(categoryCell);
    category.getGroupingLevels().setGroupingItem(1, "Group3");
    categoryCell = workbook.getCell(0, "c7", "F");
    category = chart.getChartData().getCategories().add(categoryCell);

    categoryCell = workbook.getCell(0, "c8", "G");
    category = chart.getChartData().getCategories().add(categoryCell);
    category.getGroupingLevels().setGroupingItem(1, "Group4");
    categoryCell = workbook.getCell(0, "c9", "H");
    category = chart.getChartData().getCategories().add(categoryCell);

    const seriesNameCell = workbook.getCell(0, "D1", "Series 1");
    const series = chart.getChartData().getSeries().add(seriesNameCell, aspose.slides.ChartType.ClusteredColumn);

    let valueCell = workbook.getCell(worksheetIndex, "D2", 10);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D3", 20);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D4", 30);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D5", 40);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D6", 50);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D7", 60);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D8", 70);
    series.getDataPoints().addDataPointForBarSeries(valueCell);
    valueCell = workbook.getCell(worksheetIndex, "D9", 80);
    series.getDataPoints().addDataPointForBarSeries(valueCell);

    presentation.save("AsposeChart.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![Multi-category chart with four groups](multi_category_chart.png)

### **Remove a Quarter Label**

Download [quarters.pptx](quarters.pptx) and place it in the working directory. Its chart shows nine months and a single sales series with values from 10 through 18. The category axis has three quarter labels: Q1 spans Jan–Mar, Q2 spans Apr–Jun, and Q3 spans Jul–Sep.

April is the fourth category and the one on which Q2 was explicitly set. Call [deleteGroupingItem](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartcategorylevelsmanager/#deleteGroupingItem) on the collection returned by April's [getGroupingLevels](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartcategory/#getGroupingLevels) method. The level is relative to April: level 1 is its quarter, and level 0 is the month itself. The method cannot remove the leaf category at level 0. Clear cell A5 on the first worksheet as well. Otherwise, the workbook retains Q2 and the label can reappear when the presentation is reopened.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation("quarters.pptx");
try
{
    const chart = presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    const april = chart.getChartData().getCategories().get_Item(3);
    april.getGroupingLevels().deleteGroupingItem(1);
    chart.getChartData().getChartDataWorkbook().getCell(0, "A5").setValue(null);

    presentation.save("quarters-updated.pptx", aspose.slides.SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}

const reopened = new aspose.slides.Presentation("quarters-updated.pptx");
try
{
    const updatedChart = reopened.getSlides().get_Item(0).getShapes().get_Item(0);
    const data = updatedChart.getChartData();

    const months = [];
    for (let i = 0; i < data.getCategories().size(); i++)
    {
        const month = data.getCategories().get_Item(i);
        months.push(month.getAsCell().getValue());
    }

    const sales = [];
    for (let i = 0; i < data.getSeries().get_Item(0).getDataPoints().size(); i++)
    {
        const point = data.getSeries().get_Item(0).getDataPoints().get_Item(i);
        sales.push(point.getValue().getData());
    }

    console.log(months.join(", "));
    console.log(sales.join(", "));
}
finally
{
    reopened.dispose();
}
```

The reopened chart prints the original months (`Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep`) and sales values (`10, 11, 12, 13, 14, 15, 16, 17, 18`) in the same order. Open `quarters-updated.pptx` in PowerPoint to compare the axis labels. The Q2 label and the group boundary before April disappear, so Q1 spans January through June. Q3 still begins in July.

![Quarter labels before and after removal. On the left, Q2 spans April through June. On the right, Q1 spans January through June.](quarter-label-comparison.png)

## **FAQ**

**Do I need a separate point for a group label?**

No. A group label spans the individual categories beneath it. The eight categories here need eight values.
