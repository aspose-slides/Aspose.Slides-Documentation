---
title: Create Funnel Charts in PHP
linktitle: Funnel Charts
type: docs
weight: 100
url: /php-java/funnel-chart/
keywords:
- funnel charts
- sales funnel
- pipeline stages
- stage values
- PowerPoint
- PPTX
- PHP
- Aspose.Slides
description: "Compare counts at successive stages of a process. Use Aspose.Slides for PHP via Java to create funnel charts in PowerPoint."
---

## **Overview**

A funnel chart shows how many items reach each stage of a process. In a sales pipeline, a sharp drop between proposals and signed orders tells you where to investigate lost sales.

Use one category per stage and a single series of counts. Keep the stages in process order so adjacent widths show how the count changes from one stage to the next. The example adds a six-stage funnel to the first slide of an existing presentation.

## **Create Funnel Charts**

This example uses [addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) to add a funnel chart to the first slide of an existing presentation. It replaces the default data with six categories and values ranging from 50 to 500, then saves the updated presentation. The input file `test.pptx` must be in the same directory as the PHP script and contain at least one slide. Each row pairs a stage label in column A with its count in column B.

```php
use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation(__DIR__ . "/test.pptx");
try
{
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::Funnel, 50, 50, 500, 400);

    $chart->getChartData()->getCategories()->clear();
    $chart->getChartData()->getSeries()->clear();

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $workbook->clear(0);

    $categoryCell = $workbook->getCell(0, "A1", "Category 1");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell(0, "A2", "Category 2");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell(0, "A3", "Category 3");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell(0, "A4", "Category 4");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell(0, "A5", "Category 5");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell(0, "A6", "Category 6");
    $chart->getChartData()->getCategories()->add($categoryCell);

    $series = $chart->getChartData()->getSeries()->add(ChartType::Funnel);

    $valueCell = $workbook->getCell(0, "B1", 50);
    $series->getDataPoints()->addDataPointForFunnelSeries($valueCell);
    $valueCell = $workbook->getCell(0, "B2", 100);
    $series->getDataPoints()->addDataPointForFunnelSeries($valueCell);
    $valueCell = $workbook->getCell(0, "B3", 200);
    $series->getDataPoints()->addDataPointForFunnelSeries($valueCell);
    $valueCell = $workbook->getCell(0, "B4", 300);
    $series->getDataPoints()->addDataPointForFunnelSeries($valueCell);
    $valueCell = $workbook->getCell(0, "B5", 400);
    $series->getDataPoints()->addDataPointForFunnelSeries($valueCell);
    $valueCell = $workbook->getCell(0, "B6", 500);
    $series->getDataPoints()->addDataPointForFunnelSeries($valueCell);

    $presentation->save("Funnel.pptx", SaveFormat::Pptx);
}
finally
{
    $presentation->dispose();
}
```

![The Funnel chart](funnel_chart.png)

## **FAQ**

**How do I show a sales pipeline?**

Replace the numbered categories with stages such as leads, proposals, and orders. Pair each stage with its count and keep the stages in process order.
