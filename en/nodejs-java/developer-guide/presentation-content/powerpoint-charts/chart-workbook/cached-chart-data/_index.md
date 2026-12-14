---
title: Read and Recover Cached Chart Data in JavaScript
linktitle: Cached Chart Data
type: docs
weight: 30
url: /nodejs-java/cached-chart-data/
keywords:
- chart cache
- cached values
- recover workbook
- missing external workbook
- XLSB
- bubble size
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Read cached chart values in JavaScript without opening Excel files, detect unsupported embedded workbooks, and recover chart data when a linked workbook is missing."
---

## **Overview**

A presentation can store a snapshot of the values plotted in a chart. If the linked workbook is missing, read the cached values to inspect the last saved data. If you need editable cells, enable workbook recovery before opening the presentation. To get the latest source values, [refresh the chart from an accessible workbook](/slides/nodejs-java/external-chart-workbooks/#refresh-chart-data-from-source-workbooks).

## **Detect Unsupported Embedded Workbook Formats**

Aspose.Slides does not support the Excel binary workbook (.xlsb) format that can be embedded in some charts. You can use the [getEmbeddedWorkbookType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdata/#getEmbeddedWorkbookType) method on [ChartData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdata/) together with the [WorkbookType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/workbooktype/) enumeration to detect unsupported formats and skip those charts. This example inspects the shapes on the first slide of an existing presentation, skips non-chart shapes, and prints a diagnostic message for each chart with an embedded .xlsb workbook.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("sample.pptx");
try {
    const slide = presentation.getSlides().get_Item(0);

    for (let shapeIndex = 0; shapeIndex < slide.getShapes().size(); shapeIndex++) {
        const shape = slide.getShapes().get_Item(shapeIndex);
        if (!(java.instanceOf(shape, "com.aspose.slides.IChart"))) {
            continue;
        }

        const chart = shape;
        const chartData = chart.getChartData();
        const isInternalWorkbook = chartData.getDataSourceType() == aspose.slides.ChartDataSourceType.InternalWorkbook;
        const isBinaryMacro = chartData.getEmbeddedWorkbookType() == aspose.slides.WorkbookType.WorkbookBinaryMacro;

        if (isInternalWorkbook && isBinaryMacro) {
            console.log("Skipping a chart with an unsupported .xlsb workbook.");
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
| Ordinary series data point | [getCachedValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getCachedValue) |
| Scatter or bubble data point | [getCachedXValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getCachedXValue), [getCachedYValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getCachedYValue) |
| Bubble data point | [getCachedBubbleSize](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getCachedBubbleSize) |
| Chart category | [getCachedValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartcategory/#getCachedValue) |

Each accessor returns [CachedChartValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/cachedchartvalue/). [getData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/cachedchartvalue/#getData) exposes the stored object; [toString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/cachedchartvalue/#toString) provides text; [toDouble](https://reference.aspose.com/slides/nodejs-java/aspose.slides/cachedchartvalue/#toDouble) returns `NaN` for an absent or nonnumeric value. A cache can be missing or stale, including on a newly created chart that has not been saved. Do not assume that every field exists or contains a number.

This example reads all those fields from `cached-chart.pptx`, a saved presentation containing charts. A missing external workbook is acceptable because the code does not access [getChartDataWorkbook](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdata/#getChartDataWorkbook) or live workbook cells.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

function printCache(name, value) {
    if (value == null || value.getData() == null) {
        console.log(name + ": no cached value");
        return;
    }

    const number = value.toDouble();
    if (Number.isNaN(number)) {
        console.log(name + ": " + value.toString() + " (not numeric)");
    } else {
        console.log(name + ": " + number);
    }
}

const presentation = new aspose.slides.Presentation("cached-chart.pptx");
try {
    for (let slideIndex = 0; slideIndex < presentation.getSlides().size(); slideIndex++) {
        const slide = presentation.getSlides().get_Item(slideIndex);
        for (let shapeIndex = 0; shapeIndex < slide.getShapes().size(); shapeIndex++) {
            const shape = slide.getShapes().get_Item(shapeIndex);
            if (!java.instanceOf(shape, "com.aspose.slides.IChart")) {
                continue;
            }

            const chartData = shape.getChartData();
            const categories = chartData.getCategories();
            for (let i = 0; i < categories.size(); i++) {
                const category = categories.get_Item(i);
                printCache("Category", category.getCachedValue());
            }

            const series = chartData.getSeries();
            for (let i = 0; i < series.size(); i++) {
                const points = series.get_Item(i).getDataPoints();
                for (let pointIndex = 0; pointIndex < points.size(); pointIndex++) {
                    const point = points.get_Item(pointIndex);
                    printCache("Value", point.getCachedValue());
                    printCache("X", point.getCachedXValue());
                    printCache("Y", point.getCachedYValue());
                    printCache("Bubble size", point.getCachedBubbleSize());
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

If a chart uses an external workbook that is missing or unavailable, Aspose.Slides can reconstruct the chart workbook from the data cached in the presentation. Create [LoadOptions](https://reference.aspose.com/slides/nodejs-java/aspose.slides/loadoptions/), call [LoadOptions.setSpreadsheetOptions](https://reference.aspose.com/slides/nodejs-java/aspose.slides/loadoptions/#setSpreadsheetOptions), and set [SpreadsheetOptions.setRecoverWorkbookFromChartCache](https://reference.aspose.com/slides/nodejs-java/aspose.slides/spreadsheetoptions/#setRecoverWorkbookFromChartCache) to `true` before opening the presentation.

The following JavaScript example recovers workbook data for a chart that is the first shape on the first slide and references an unavailable external workbook. It accesses the recovered data through [Chart.getChartData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chart/#getChartData) and [ChartData.getChartDataWorkbook](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdata/#getChartDataWorkbook):

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const spreadsheetOptions = new aspose.slides.SpreadsheetOptions();
spreadsheetOptions.setRecoverWorkbookFromChartCache(true);

const loadOptions = new aspose.slides.LoadOptions();
loadOptions.setSpreadsheetOptions(spreadsheetOptions);

const presentation = new aspose.slides.Presentation("presentation.pptx", loadOptions);
try {
    const slide = presentation.getSlides().get_Item(0);

    const shapeCount = slide.getShapes().size();
    if (shapeCount > 0 && java.instanceOf(slide.getShapes().get_Item(0), "com.aspose.slides.IChart")) {
        const chart = slide.getShapes().get_Item(0);
        const recoveredWorkbook = chart.getChartData().getChartDataWorkbook();

        // Read or modify the recovered workbook data here.
    } else {
        console.log("The first shape is not a chart.");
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
