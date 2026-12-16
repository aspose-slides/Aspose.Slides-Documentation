---
title: Create Clustered Column Charts in PHP
linktitle: Clustered Column Charts
type: docs
weight: 20
url: /php-java/clustered-column-chart/
keywords:
- clustered column charts
- category labels
- grouped column chart
- multiple data series
- column colors
- data labels
- PowerPoint
- PPTX
- PHP
- Aspose.Slides
description: "Compare two or more series side by side across categories. Use Aspose.Slides for PHP via Java to create clustered column charts in PowerPoint."
---

## **Overview**

A clustered column chart places related values side by side so you can compare them within each category. For example, to compare sales of two products across three quarters, use the quarters as categories and give each product its own series.

In the embedded worksheet, each row holds the values for one category. The example uses a different fill for each series and shows how to label individual columns with the category, series name, or value.

## **Create Clustered Column Charts**

{{% alert color="info" title="Note" %}}

Use the [ChartType](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) class in the [aspose\slides](https://reference.aspose.com/slides/php-java/aspose.slides/) namespace. The values in this class correspond to different chart types.

{{% /alert %}}

This example uses [addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) to create a clustered column chart that compares two series across three categories. The series use red and green fills, and individual labels demonstrate category names, series names, and values. On the first worksheet (index 0), row 1 holds the series names and column A holds the category labels. Each series supplies one value per category.

```php
use aspose\slides\ChartType;
use aspose\slides\FillType;
use aspose\slides\NullableBool;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try
{
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 300);

    $chart->getChartTitle()->addTextFrameForOverriding("Sample Title");
    $chart->getChartTitle()->getTextFrameForOverriding()->getTextFrameFormat()->setCenterText(NullableBool::True);
    $chart->getChartTitle()->setHeight(20);
    $chart->setTitle(true);

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $worksheetIndex = 0;

    $chart->getChartData()->getSeries()->clear();
    $chart->getChartData()->getCategories()->clear();

    $seriesNameCell = $workbook->getCell($worksheetIndex, 0, 1, "Series 1");
    $chart->getChartData()->getSeries()->add($seriesNameCell, $chart->getType());
    $seriesNameCell = $workbook->getCell($worksheetIndex, 0, 2, "Series 2");
    $chart->getChartData()->getSeries()->add($seriesNameCell, $chart->getType());

    $categoryCell = $workbook->getCell($worksheetIndex, 1, 0, "Category 1");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell($worksheetIndex, 2, 0, "Category 2");
    $chart->getChartData()->getCategories()->add($categoryCell);
    $categoryCell = $workbook->getCell($worksheetIndex, 3, 0, "Category 3");
    $chart->getChartData()->getCategories()->add($categoryCell);

    $series = $chart->getChartData()->getSeries()->get_Item(0);

    $valueCell = $workbook->getCell($worksheetIndex, 1, 1, 20);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    $valueCell = $workbook->getCell($worksheetIndex, 2, 1, 50);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    $valueCell = $workbook->getCell($worksheetIndex, 3, 1, 30);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);

    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor(java("java.awt.Color")->RED);

    $series = $chart->getChartData()->getSeries()->get_Item(1);

    $valueCell = $workbook->getCell($worksheetIndex, 1, 2, 30);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    $valueCell = $workbook->getCell($worksheetIndex, 2, 2, 10);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    $valueCell = $workbook->getCell($worksheetIndex, 3, 2, 60);
    $series->getDataPoints()->addDataPointForBarSeries($valueCell);

    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor(new Java("java.awt.Color", 0, 128, 0));

    $label = $series->getDataPoints()->get_Item(0)->getLabel();
    $label->getDataLabelFormat()->setShowCategoryName(true);

    $label = $series->getDataPoints()->get_Item(1)->getLabel();
    $label->getDataLabelFormat()->setShowSeriesName(true);

    $label = $series->getDataPoints()->get_Item(2)->getLabel();
    $label->getDataLabelFormat()->setShowValue(true);
    $label->getDataLabelFormat()->setShowSeriesName(true);
    $label->getDataLabelFormat()->setSeparator("/");

    $presentation->save(__DIR__ . "/AsposeChart.pptx", SaveFormat::Pptx);
}
finally
{
    $presentation->dispose();
}
```

![The Clustered Column chart](clustered_column_chart.png)

## **FAQ**

**What chart types are supported by Aspose.Slides for PHP via Java?**

Aspose.Slides for PHP via Java supports a wide range of chart types, including bar, line, pie, area, scatter, histogram, radar, and many more.

**How do I add a new chart to a slide?**

Create a [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/), select the slide by index, and call [addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) on its shape collection.

**Is it possible to customize the appearance of the chart?**

Yes. You can change colors, fonts, labels, and legends. See [Chart Formatting](/slides/php-java/chart-formatting/) for examples.

**How do I keep the columns aligned?**

Add points in the same category order for every series. For example, the first points in both series belong to Category 1.
