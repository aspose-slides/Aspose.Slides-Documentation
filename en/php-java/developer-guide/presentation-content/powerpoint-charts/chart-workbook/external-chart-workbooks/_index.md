---
title: Manage External Chart Workbooks in PHP
linktitle: External Workbooks
type: docs
weight: 20
url: /php-java/external-chart-workbooks/
keywords:
- external workbook
- link Excel workbook
- XLSX
- chart data source
- workbook path
- refresh chart data
- PowerPoint
- presentation
- PHP
- Aspose.Slides
description: "Link PowerPoint charts to Excel files, update workbook paths, edit local XLSX data, and refresh one or all charts with Aspose.Slides for PHP via Java."
---

## **Overview**

A linked chart stores the path to a separate workbook. Use an external workbook when several charts share a data source or when you update the Excel file separately from the presentation. To keep the source data inside the presentation, use an [embedded workbook](/slides/php-java/manage-chart-workbook-data/).

## **Create an External Workbook**

Use [readWorkbookStream](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#readWorkbookStream) and [setExternalWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#setExternalWorkbook) to export an embedded chart workbook to a file and link the chart to that external workbook.

This example creates a pie chart with default data and exports its workbook. It writes the workbook bytes to disk before assigning the external workbook as the chart data source, then saves the linked presentation.

```php
use aspose\slides\Presentation;
use aspose\slides\ChartType;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::Pie, 50, 50, 400, 600);
    $workbookPath = new Java("java.io.File", "externalWorkbook1.xlsx");

    $workbookData = $chart->getChartData()->readWorkbookStream();
    try {
        $fileStream = new Java("java.io.FileOutputStream", $workbookPath);
        try {
            $fileStream->write($workbookData);
        } finally {
            $fileStream->close();
        }

        $chart->getChartData()->setExternalWorkbook($workbookPath->getAbsolutePath());

        $presentation->save("externalWorkbook.pptx", SaveFormat::Pptx);
    } catch (JavaException $exception) {
        echo "Could not write the external workbook: " . $exception->getMessage(), PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Set an External Workbook**

Use [setExternalWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#setExternalWorkbook) to link a chart to an Excel file or update the path after moving the file.

Aspose.Slides can read a remote workbook as a data source but cannot edit it directly. If you supply a relative path, Aspose.Slides converts it to an absolute path.

Create `externalWorkbook.xlsx` with a worksheet named `Sheet1`. Enter a series name in B1, category names in A2:A4, and numeric values in B2:B4. The example creates a pie chart, links the workbook, and uses [setRange](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#setRange) to map A1:B4 to one series and three categories. It saves the presentation with the linked chart.

```php
use aspose\slides\Presentation;
use aspose\slides\ChartType;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::Pie, 50, 50, 400, 600, true);

    $workbookFile = new Java("java.io.File", "externalWorkbook.xlsx");
    $workbookPath = $workbookFile->getAbsolutePath();

    $chartData = $chart->getChartData();
    $chartData->setExternalWorkbook($workbookPath);
    $chartData->setRange('Sheet1!$A$1:$B$4');

    $presentation->save("Presentation_with_externalWorkbook.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The `updateChartData` parameter of [setExternalWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#setExternalWorkbook) controls whether the workbook is loaded.

* When `updateChartData` is `false`, only the workbook path is updated. The chart data is not loaded or updated from the target workbook, so the workbook can be unavailable.
* When `updateChartData` is `true`, the chart data is updated from the target workbook.

The following example assigns a placeholder URL with `updateChartData` set to `false`. It retains the pie chart's default data and saves the presentation without loading the unavailable workbook.

```php
use aspose\slides\Presentation;
use aspose\slides\ChartType;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::Pie, 50, 50, 400, 600, true);
    $chart->getChartData()->setExternalWorkbook("https://example.com/unavailable-workbook.xlsx", false);

    $presentation->save("SetExternalWorkbookWithUpdateChartData.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Get the External Workbook Path**

To identify the workbook linked to a chart, check whether the chart uses an external data source and retrieve its workbook path.

This example inspects the first shape on the first slide of a presentation with a linked external workbook. If it is a chart linked to an external workbook, the example prints [getExternalWorkbookPath](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getExternalWorkbookPath) to the console. It then saves a copy of the presentation.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ChartDataSourceType;

$presentation = new Presentation("externalWorkbook.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shapeCount = java_values($slide->getShapes()->size());
    if ($shapeCount > 0 && java_instanceof($slide->getShapes()->get_Item(0), new JavaClass("com.aspose.slides.IChart"))) {
        $chart = $slide->getShapes()->get_Item(0);
        $chartData = $chart->getChartData();
        if (java_values($chartData->getDataSourceType()) == ChartDataSourceType::ExternalWorkbook) {
            echo $chartData->getExternalWorkbookPath(), PHP_EOL;
        } else {
            echo "The chart does not use an external workbook.", PHP_EOL;
        }
    } else {
        echo "The first shape is not a chart.", PHP_EOL;
    }

    $presentation->save("Result.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Edit External Chart Data**

You can edit the data in external workbooks the same way you make changes to the contents of internal workbooks. When an external workbook cannot be loaded, an exception is thrown.

This example uses a chart that is the first shape on the first slide and is linked to an accessible external workbook. It sets the cell-backed value of the first data point in the first series to 100 and saves the updated presentation. Editing cell values can update the linked external XLSX file, so use a copy if you need to preserve the original workbook.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shapeCount = java_values($slide->getShapes()->size());
    if ($shapeCount > 0 && java_instanceof($slide->getShapes()->get_Item(0), new JavaClass("com.aspose.slides.IChart"))) {
        $chart = $slide->getShapes()->get_Item(0);
        $series = $chart->getChartData()->getSeries();
        if (java_values($series->size()) > 0 && java_values($series->get_Item(0)->getDataPoints()->size()) > 0) {
            $valueCell = $series->get_Item(0)->getDataPoints()->get_Item(0)->getValue()->getAsCell();
            if (!java_is_null($valueCell)) {
                $valueCell->setValue(100);
                $presentation->save("presentation_out.pptx", SaveFormat::Pptx);
            } else {
                echo "The first data point is not linked to a workbook cell.", PHP_EOL;
            }
        } else {
            echo "The chart has no data points to edit.", PHP_EOL;
        }
    } else {
        echo "The first shape is not a chart.", PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Refresh Chart Data from Source Workbooks**

Use [ChartData::refreshData](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdata/#refreshData--) for one chart and [Presentation::refreshChartsData](https://reference.aspose.com/slides/java/com.aspose.slides/ipresentation/#refreshChartsData-boolean-) for the presentation. Both operations require an accessible, supported source workbook. To try them, change a value in the linked XLSX file and save the workbook before running each example.

### **Refresh a Single Chart**

This example refreshes the first chart on the first slide of `charts.pptx`. Its source workbook must be available. Save the result to retain the updated chart data.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("charts.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = null;
    $shapeCount = java_values($slide->getShapes()->size());
    for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
        $shape = $slide->getShapes()->get_Item($shapeIndex);
        if (java_instanceof($shape, new JavaClass("com.aspose.slides.IChart"))) {
            $chart = $shape;
            break;
        }
    }
    if ($chart === null) {
        echo "The first slide has no chart.", PHP_EOL;
        return;
    }

    $chart->getChartData()->refreshData();

    $presentation->save("refreshed-chart.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Refresh All Charts**

Open a separate copy of `charts.pptx` to refresh every chart. Passing `false` makes a refresh failure propagate to the caller; it does not roll back charts already refreshed.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("charts.pptx");
try {
    $presentation->refreshChartsData(false);

    $presentation->save("refreshed-charts.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Handle Refresh Failures**

By default, `skipFailedCharts` is `true`. [refreshChartsData](https://reference.aspose.com/slides/java/com.aspose.slides/ipresentation/#refreshChartsData-boolean-) skips a failed chart and continues with others. It returns no per-chart results, so a completed call does not prove that every chart refreshed. Use individual [refreshData](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdata/#refreshData--) calls if you need to identify each failing chart.

Refresh reloads source data. It is separate from formula calculation, chart layout validation and updating an OLE preview. Inspect live cell-backed values to check a refresh in memory. The value returned by [getCachedValue](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdatapoint/#getCachedValue--) can still describe the previously saved chart until you save and reopen the presentation.

If the workbook is unavailable, you can [read the last saved chart values](/slides/php-java/cached-chart-data/#read-cached-chart-values-without-a-workbook) without loading it.

## **FAQ**

**Can I determine whether a specific chart is linked to an external or an embedded workbook?**

Yes. A chart has a [data source type](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getDataSourceType) and a [path to an external workbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getExternalWorkbookPath); if the source is an external workbook, you can read the full path to make sure an external file is being used.

**Are relative paths to external workbooks supported, and how are they stored?**

Yes. If you specify a relative path, it is automatically converted to an absolute path. The presentation stores the absolute path in the PPTX file, so moving the workbook may require updating the link.

**Can I use workbooks located on network resources/shares?**

Yes, such workbooks can be used as an external data source. However, editing remote workbooks directly from Aspose.Slides is not supported—they can only be used as a source.

**Does Aspose.Slides overwrite the external XLSX when saving the presentation?**

The presentation stores a [link to the external file](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getExternalWorkbookPath). Editing cell-backed chart data can also update the linked local XLSX file. Use a copy of the workbook if the original must remain unchanged.

**What should I do if the external file is password-protected?**

Aspose.Slides does not accept a password when linking. A common approach is to remove protection in advance or prepare a decrypted copy (for example, using [Aspose.Cells](https://reference.aspose.com/cells/java/)) and link to that copy.

**Can multiple charts reference the same external workbook?**

Yes. Each chart stores its own link. If they all point to the same file, updating that file will be reflected in each chart the next time the data is loaded.
