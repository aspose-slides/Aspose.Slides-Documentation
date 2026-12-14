---
title: Read and Recover Cached Chart Data in PHP
linktitle: Cached Chart Data
type: docs
weight: 30
url: /php-java/cached-chart-data/
keywords:
- chart cache
- cached values
- recover workbook
- missing external workbook
- XLSB
- bubble size
- PowerPoint
- presentation
- PHP
- Aspose.Slides
description: "Read cached chart values in PHP without opening Excel files, detect unsupported embedded workbooks, and recover chart data when a linked workbook is missing."
---

## **Overview**

A presentation can store a snapshot of the values plotted in a chart. If the linked workbook is missing, read the cached values to inspect the last saved data. If you need editable cells, enable workbook recovery before opening the presentation. To get the latest source values, [refresh the chart from an accessible workbook](/slides/php-java/external-chart-workbooks/#refresh-chart-data-from-source-workbooks).

## **Detect Unsupported Embedded Workbook Formats**

Aspose.Slides does not support the Excel binary workbook (.xlsb) format that can be embedded in some charts. You can use the [getEmbeddedWorkbookType](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getEmbeddedWorkbookType) method on [ChartData](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/) together with the [WorkbookType](https://reference.aspose.com/slides/php-java/aspose.slides/workbooktype/) enumeration to detect unsupported formats and skip those charts. This example inspects the shapes on the first slide of an existing presentation, skips non-chart shapes, and prints a diagnostic message for each chart with an embedded .xlsb workbook.

```php
use aspose\slides\Presentation;
use aspose\slides\ChartDataSourceType;
use aspose\slides\WorkbookType;

$presentation = new Presentation("sample.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shapeCount = java_values($slide->getShapes()->size());
    for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
        $shape = $slide->getShapes()->get_Item($shapeIndex);
        if (!java_instanceof($shape, new JavaClass("com.aspose.slides.IChart"))) {
            continue;
        }

        $chart = $shape;
        $chartData = $chart->getChartData();
        $isInternalWorkbook = java_values($chartData->getDataSourceType()) == ChartDataSourceType::InternalWorkbook;
        $isBinaryMacro = java_values($chartData->getEmbeddedWorkbookType()) == WorkbookType::WorkbookBinaryMacro;

        if ($isInternalWorkbook && $isBinaryMacro) {
            echo "Skipping a chart with an unsupported .xlsb workbook.", PHP_EOL;
            continue;
        }

        // Read or modify supported chart workbook data here.
    }
} finally {
    $presentation->dispose();
}
```

This check identifies an unsupported embedded file. The recovery example below addresses a missing external workbook and does not convert an embedded `.xlsb` file.

## **Read Cached Chart Values without a Workbook**

Cached value accessors read the values stored with the chart without opening its workbook. They are useful when the linked file is unavailable and you only need the chart's last stored data. This is different from reconstructing a workbook using the recovery option below.

| Object | Cached accessor |
| --- | --- |
| Ordinary series data point | [getCachedValue](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdatapoint/#getCachedValue--) |
| Scatter or bubble data point | [getCachedXValue](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdatapoint/#getCachedXValue--), [getCachedYValue](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdatapoint/#getCachedYValue--) |
| Bubble data point | [getCachedBubbleSize](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdatapoint/#getCachedBubbleSize--) |
| Chart category | [getCachedValue](https://reference.aspose.com/slides/java/com.aspose.slides/ichartcategory/#getCachedValue--) |

Each accessor returns [CachedChartValue](https://reference.aspose.com/slides/java/com.aspose.slides/icachedchartvalue/). [getData](https://reference.aspose.com/slides/java/com.aspose.slides/icachedchartvalue/#getData--) exposes the stored object; [toString](https://reference.aspose.com/slides/java/com.aspose.slides/cachedchartvalue/#toString--) provides text; [toDouble](https://reference.aspose.com/slides/java/com.aspose.slides/icachedchartvalue/#toDouble--) returns `NaN` for an absent or nonnumeric value. A cache can be missing or stale, including on a newly created chart that has not been saved. Do not assume that every field exists or contains a number.

This example reads all those fields from `cached-chart.pptx`, a saved presentation containing charts. A missing external workbook is acceptable because the code does not access [getChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getChartDataWorkbook) or live workbook cells.

```php
use aspose\slides\Presentation;

function printCache($name, $value) {
    if (java_is_null($value) || java_is_null($value->getData())) {
        echo $name, ": no cached value", PHP_EOL;
        return;
    }

    $number = java_values($value->toDouble());
    if ($number === null || is_nan($number)) {
        echo $name, ": ", $value->toString(), " (not numeric)", PHP_EOL;
    } else {
        echo $name, ": ", $number, PHP_EOL;
    }
}

$presentation = new Presentation("cached-chart.pptx");
try {
    $slideCount = java_values($presentation->getSlides()->size());
    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            if (!java_instanceof($shape, new JavaClass("com.aspose.slides.IChart"))) {
                continue;
            }

            $chart = $shape;
            $categoryCount = java_values($chart->getChartData()->getCategories()->size());
            for ($categoryIndex = 0; $categoryIndex < $categoryCount; $categoryIndex++) {
                $category = $chart->getChartData()->getCategories()->get_Item($categoryIndex);
                printCache("Category", $category->getCachedValue());
            }

            $seriesCount = java_values($chart->getChartData()->getSeries()->size());
            for ($seriesIndex = 0; $seriesIndex < $seriesCount; $seriesIndex++) {
                $series = $chart->getChartData()->getSeries()->get_Item($seriesIndex);
                $pointCount = java_values($series->getDataPoints()->size());
                for ($pointIndex = 0; $pointIndex < $pointCount; $pointIndex++) {
                    $point = $series->getDataPoints()->get_Item($pointIndex);
                    printCache("Value", $point->getCachedValue());
                    printCache("X", $point->getCachedXValue());
                    printCache("Y", $point->getCachedYValue());
                    printCache("Bubble size", $point->getCachedBubbleSize());
                }
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Refresh the chart when you need current source data. Read the cache when the stored snapshot is sufficient. The cache is not a complete copy of the workbook and cannot supply changes made after it was last updated.

## **Recover a Workbook from the Chart Cache**

If a chart uses an external workbook that is missing or unavailable, Aspose.Slides can reconstruct the chart workbook from the data cached in the presentation. Create [LoadOptions](https://reference.aspose.com/slides/php-java/aspose.slides/loadoptions/), call [LoadOptions::setSpreadsheetOptions](https://reference.aspose.com/slides/php-java/aspose.slides/loadoptions/#setSpreadsheetOptions), and set [SpreadsheetOptions::setRecoverWorkbookFromChartCache](https://reference.aspose.com/slides/php-java/aspose.slides/spreadsheetoptions/#setRecoverWorkbookFromChartCache) to `true` before opening the presentation.

The following PHP example recovers workbook data for a chart that is the first shape on the first slide and references an unavailable external workbook. It accesses the recovered data through [Chart::getChartData](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#getChartData) and [ChartData::getChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getChartDataWorkbook):

```php
use aspose\slides\Presentation;
use aspose\slides\SpreadsheetOptions;
use aspose\slides\LoadOptions;

$spreadsheetOptions = new SpreadsheetOptions();
$spreadsheetOptions->setRecoverWorkbookFromChartCache(true);

$loadOptions = new LoadOptions();
$loadOptions->setSpreadsheetOptions($spreadsheetOptions);

$presentation = new Presentation("presentation.pptx", $loadOptions);
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shapeCount = java_values($slide->getShapes()->size());
    if ($shapeCount > 0 && java_instanceof($slide->getShapes()->get_Item(0), new JavaClass("com.aspose.slides.IChart"))) {
        $chart = $slide->getShapes()->get_Item(0);
        $recoveredWorkbook = $chart->getChartData()->getChartDataWorkbook();

        // Read or modify the recovered workbook data here.
    } else {
        echo "The first shape is not a chart.", PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

If the external workbook is unavailable and recovery is disabled, Aspose.Slides throws an exception. Enable recovery only when using the cached chart data is an acceptable fallback, because the cache may not contain changes made to the external workbook after the presentation was last updated.

## **FAQ**

**Do I need to recover a workbook to read a cached value?**

No. Read the cached fields directly if you only need the stored values. Enable recovery when you need to work with worksheet cells.

**Can I recreate the entire Excel file from the cache?**

No. The cache may omit values and cannot capture changes made after the chart was last updated. Use the original workbook when you need a complete, current data source.
