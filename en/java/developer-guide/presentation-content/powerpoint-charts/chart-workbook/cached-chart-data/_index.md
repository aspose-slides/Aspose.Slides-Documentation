---
title: Read and Recover Cached Chart Data in Java
linktitle: Cached Chart Data
type: docs
weight: 30
url: /java/cached-chart-data/
keywords:
- chart cache
- cached values
- recover workbook
- missing external workbook
- XLSB
- bubble size
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Read cached chart values in Java without opening Excel files, detect unsupported embedded workbooks, and recover chart data when a linked workbook is missing."
---

## **Overview**

A presentation can store a snapshot of the values plotted in a chart. If the linked workbook is missing, read the cached values to inspect the last saved data. If you need editable cells, enable workbook recovery before opening the presentation. To get the latest source values, [refresh the chart from an accessible workbook](/slides/java/external-chart-workbooks/#refresh-chart-data-from-source-workbooks).

## **Detect Unsupported Embedded Workbook Formats**

Aspose.Slides does not support the Excel binary workbook (.xlsb) format that can be embedded in some charts. You can use the [getEmbeddedWorkbookType](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdata/#getEmbeddedWorkbookType--) method on [IChartData](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdata/) together with the [WorkbookType](https://reference.aspose.com/slides/java/com.aspose.slides/workbooktype/) enumeration to detect unsupported formats and skip those charts. This example inspects the shapes on the first slide of an existing presentation, skips non-chart shapes, and prints a diagnostic message for each chart with an embedded .xlsb workbook.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    for (IShape shape : slide.getShapes()) {
        if (!(shape instanceof IChart)) {
            continue;
        }

        IChart chart = (IChart) shape;
        IChartData chartData = chart.getChartData();
        boolean isInternalWorkbook = chartData.getDataSourceType() == ChartDataSourceType.InternalWorkbook;
        boolean isBinaryMacro = chartData.getEmbeddedWorkbookType() == WorkbookType.WorkbookBinaryMacro;

        if (isInternalWorkbook && isBinaryMacro) {
            System.out.println("Skipping a chart with an unsupported .xlsb workbook.");
            continue;
        }

        // Read or modify supported chart workbook data here.
    }
} finally {
    presentation.dispose();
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

Each accessor returns [ICachedChartValue](https://reference.aspose.com/slides/java/com.aspose.slides/icachedchartvalue/). [getData](https://reference.aspose.com/slides/java/com.aspose.slides/icachedchartvalue/#getData--) exposes the stored object; [toString](https://reference.aspose.com/slides/java/com.aspose.slides/cachedchartvalue/#toString--) provides text; [toDouble](https://reference.aspose.com/slides/java/com.aspose.slides/icachedchartvalue/#toDouble--) returns `NaN` for an absent or nonnumeric value. A cache can be missing or stale, including on a newly created chart that has not been saved. Do not assume that every field exists or contains a number.

This example reads all those fields from `cached-chart.pptx`, a saved presentation containing charts. A missing external workbook is acceptable because the code does not access [getChartDataWorkbook](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdata/#getChartDataWorkbook--) or live workbook cells.

```java
import com.aspose.slides.*;

class CachePrinter {
    void printCache(String name, ICachedChartValue value) {
        if (value == null || value.getData() == null) {
            System.out.println(name + ": no cached value");
            return;
        }

        double number = value.toDouble();
        if (Double.isNaN(number)) {
            System.out.println(name + ": " + value + " (not numeric)");
        } else {
            System.out.println(name + ": " + number);
        }
    }
}

CachePrinter printer = new CachePrinter();
Presentation presentation = new Presentation("cached-chart.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        for (IShape shape : slide.getShapes()) {
            if (!(shape instanceof IChart)) {
                continue;
            }

            IChart chart = (IChart) shape;
            for (IChartCategory category : chart.getChartData().getCategories()) {
                printer.printCache("Category", category.getCachedValue());
            }

            for (IChartSeries series : chart.getChartData().getSeries()) {
                for (IChartDataPoint point : series.getDataPoints()) {
                    printer.printCache("Value", point.getCachedValue());
                    printer.printCache("X", point.getCachedXValue());
                    printer.printCache("Y", point.getCachedYValue());
                    printer.printCache("Bubble size", point.getCachedBubbleSize());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Refresh the chart when you need current source data. Read the cache when the stored snapshot is sufficient. The cache is not a complete copy of the workbook and cannot supply changes made after it was last updated.

## **Recover a Workbook from the Chart Cache**

If a chart uses an external workbook that is missing or unavailable, Aspose.Slides can reconstruct the chart workbook from the data cached in the presentation. Create [LoadOptions](https://reference.aspose.com/slides/java/com.aspose.slides/loadoptions/), call [LoadOptions.setSpreadsheetOptions](https://reference.aspose.com/slides/java/com.aspose.slides/loadoptions/#setSpreadsheetOptions-com.aspose.slides.ISpreadsheetOptions-), and set [ISpreadsheetOptions.setRecoverWorkbookFromChartCache](https://reference.aspose.com/slides/java/com.aspose.slides/ispreadsheetoptions/#setRecoverWorkbookFromChartCache-boolean-) to `true` before opening the presentation.

The following Java example recovers workbook data for a chart that is the first shape on the first slide and references an unavailable external workbook. It accesses the recovered data through [IChart.getChartData](https://reference.aspose.com/slides/java/com.aspose.slides/ichart/#getChartData--) and [IChartData.getChartDataWorkbook](https://reference.aspose.com/slides/java/com.aspose.slides/ichartdata/#getChartDataWorkbook--):

```java
import com.aspose.slides.*;

SpreadsheetOptions spreadsheetOptions = new SpreadsheetOptions();
spreadsheetOptions.setRecoverWorkbookFromChartCache(true);

LoadOptions loadOptions = new LoadOptions();
loadOptions.setSpreadsheetOptions(spreadsheetOptions);

Presentation presentation = new Presentation("presentation.pptx", loadOptions);
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    int shapeCount = slide.getShapes().size();
    if (shapeCount > 0 && slide.getShapes().get_Item(0) instanceof IChart) {
        IChart chart = (IChart) slide.getShapes().get_Item(0);
        IChartDataWorkbook recoveredWorkbook = chart.getChartData().getChartDataWorkbook();

        // Read or modify the recovered workbook data here.
    } else {
        System.out.println("The first shape is not a chart.");
    }
} finally {
    presentation.dispose();
}
```

If the external workbook is unavailable and recovery is disabled, Aspose.Slides throws an exception. Enable recovery only when using the cached chart data is an acceptable fallback, because the cache may not contain changes made to the external workbook after the presentation was last updated.

## **FAQ**

**Do I need to recover a workbook to read a cached value?**

No. Read the cached fields directly if you only need the stored values. Enable recovery when you need to work with worksheet cells.

**Can I recreate the entire Excel file from the cache?**

No. The cache may omit values and cannot capture changes made after the chart was last updated. Use the original workbook when you need a complete, current data source.
