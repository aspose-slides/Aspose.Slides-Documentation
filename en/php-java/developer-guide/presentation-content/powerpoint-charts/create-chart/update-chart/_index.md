---
title: Update PowerPoint Charts in PHP
linktitle: Update Charts
type: docs
weight: 170
url: /php-java/update-chart/
keywords:
- update charts
- chart data range
- edit chart data
- embedded chart workbook
- add a chart series
- change chart type
- PowerPoint
- PPTX
- PHP
- Aspose.Slides
description: "Edit existing chart data, add a series, and change the worksheet range. Use Aspose.Slides for PHP via Java to update PowerPoint charts."
---

## **Overview**

When a new reporting period starts, you can reuse the chart in an existing PowerPoint slide. The right approach depends on whether the figures have changed or the chart needs to read a different part of its embedded worksheet.

The first example finds a chart by name, edits category labels and values, adds a third series, and changes the chart type. The second uses the original presentation and selects a smaller worksheet range to display just one series.

## **Update Charts**

Use `ExistingChart.pptx` for both examples. You can prepare it with the [clustered column example](/slides/php-java/clustered-column-chart/) by adding `$chart->setName("My chart");` before saving and using `ExistingChart.pptx` as the output file name.

This example updates the chart named "My chart" on the first slide of an existing presentation. It requires two column series with three data points each, with category labels in column A and series names in the first row of the first worksheet. The example uses [getCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCell) to change workbook cells, updates series values, adds a third series, and changes the chart to clustered cylinders through [setType](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setType).

```php
use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$chartName = "My chart";

$presentation = new Presentation(__DIR__ . "/ExistingChart.pptx");
try
{
    if (java_values($presentation->getSlides()->size()) == 0)
    {
        echo "The presentation contains no slides.", PHP_EOL;
        return;
    }

    $slide = $presentation->getSlides()->get_Item(0);

    $chart = null;
    $chartClass = new JavaClass("com.aspose.slides.IChart");
    for ($i = 0; $i < java_values($slide->getShapes()->size()); $i++)
    {
        $shape = $slide->getShapes()->get_Item($i);
        if (java_instanceof($shape, $chartClass) && $chartName === java_values($shape->getName()))
        {
            $chart = $shape;
            break;
        }
    }

    if ($chart === null)
    {
        echo "Chart '" . $chartName . "' was not found.", PHP_EOL;
        return;
    }

    $chartSeries = $chart->getChartData()->getSeries();
    if (java_values($chartSeries->size()) != 2 || java_values($chartSeries->get_Item(0)->getDataPoints()->size()) != 3 || java_values($chartSeries->get_Item(1)->getDataPoints()->size()) != 3)
    {
        echo "Expected two series with three points each.", PHP_EOL;
        return;
    }

    $worksheetIndex = 0;

    $workbook = $chart->getChartData()->getChartDataWorkbook();

    $workbook->getCell($worksheetIndex, 1, 0, "Modified Category 1");
    $workbook->getCell($worksheetIndex, 2, 0, "Modified Category 2");

    $series = $chartSeries->get_Item(0);

    $workbook->getCell($worksheetIndex, 0, 1, "New_Series 1");
    $series->getDataPoints()->get_Item(0)->getValue()->setData(90);
    $series->getDataPoints()->get_Item(1)->getValue()->setData(123);
    $series->getDataPoints()->get_Item(2)->getValue()->setData(44);

    $series = $chartSeries->get_Item(1);

    $workbook->getCell($worksheetIndex, 0, 2, "New_Series 2");
    $series->getDataPoints()->get_Item(0)->getValue()->setData(23);
    $series->getDataPoints()->get_Item(1)->getValue()->setData(67);
    $series->getDataPoints()->get_Item(2)->getValue()->setData(99);

    $seriesNameCell = $workbook->getCell($worksheetIndex, 0, 3, "Series 3");
    $series = $chartSeries->add($seriesNameCell, $chart->getType());

    $valueCell = $workbook->getCell($worksheetIndex, 1, 3, 20);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    $valueCell = $workbook->getCell($worksheetIndex, 2, 3, 50);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    $valueCell = $workbook->getCell($worksheetIndex, 3, 3, 30);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);

    $chart->setType(ChartType::ClusteredCylinder);

    $presentation->save(__DIR__ . "/AsposeChartModified.pptx", SaveFormat::Pptx);
}
finally
{
    $presentation->dispose();
}
```

## **Set Data Range for a Chart**

To inspect the range already used by an existing chart, see [Retrieve a Chart's Data Range](/slides/php-java/manage-chart-workbook-data/#retrieve-a-charts-data-range).

Change the range to select which rows and columns supply the chart categories and series.

This example uses [setRange](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#setRange) to set the data source of the chart named "My chart" on the first slide of an existing presentation to `Sheet1!A1:B4`. The chart workbook must contain that worksheet and a populated range with a series heading in the first row, category labels in column A, and three values in column B.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$chartName = "My chart";

$presentation = new Presentation(__DIR__ . "/ExistingChart.pptx");
try
{
    if (java_values($presentation->getSlides()->size()) == 0)
    {
        echo "The presentation contains no slides.", PHP_EOL;
        return;
    }

    $slide = $presentation->getSlides()->get_Item(0);

    $chart = null;
    $chartClass = new JavaClass("com.aspose.slides.IChart");
    for ($i = 0; $i < java_values($slide->getShapes()->size()); $i++)
    {
        $shape = $slide->getShapes()->get_Item($i);
        if (java_instanceof($shape, $chartClass) && $chartName === java_values($shape->getName()))
        {
            $chart = $shape;
            break;
        }
    }

    if ($chart === null)
    {
        echo "Chart '" . $chartName . "' was not found.", PHP_EOL;
        return;
    }

    $chart->getChartData()->setRange("Sheet1!A1:B4");

    $presentation->save(__DIR__ . "/SetDataRange.pptx", SaveFormat::Pptx);
}
finally
{
    $presentation->dispose();
}
```

## **FAQ**

**How can I update the data displayed in a chart?**

Edit cells in the [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) or replace the series and categories with your own data. To use a different block of existing cells, change the range.
