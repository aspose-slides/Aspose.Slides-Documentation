---
title: Read and Recover Cached Chart Data Using Python via Java
linktitle: Cached Chart Data
type: docs
weight: 30
url: /python-java/cached-chart-data/
keywords:
- chart cache
- cached values
- recover workbook
- missing external workbook
- XLSB
- bubble size
- PowerPoint
- presentation
- Python
- Java
- Aspose.Slides
description: "Read cached chart values in Python via Java without opening Excel files, detect unsupported embedded workbooks, and recover chart data when a linked workbook is missing."
---

## **Overview**

A presentation can store a snapshot of the values plotted in a chart. If the linked workbook is missing, read the cached values to inspect the last saved data. If you need editable cells, enable workbook recovery before opening the presentation. To get the latest source values, [refresh the chart from an accessible workbook](/slides/python-java/external-chart-workbooks/#refresh-chart-data-from-source-workbooks).

## **Detect Unsupported Embedded Workbook Formats**

Aspose.Slides does not support the Excel binary workbook (.xlsb) format that can be embedded in some charts. You can use the [getEmbeddedWorkbookType](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#getEmbeddedWorkbookType) method on [ChartData](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/) together with the [WorkbookType](https://reference.aspose.com/slides/python-java/aspose.slides/workbooktype/) enumeration to detect unsupported formats and skip those charts. This example inspects the shapes on the first slide of an existing presentation, skips non-chart shapes, and prints a diagnostic message for each chart with an embedded .xlsb workbook.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Chart, ChartDataSourceType, Presentation, WorkbookType

presentation = Presentation("sample.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    for shape in slide.getShapes():
        if not isinstance(shape, Chart):
            continue

        chart_data = shape.getChartData()
        is_internal_workbook = chart_data.getDataSourceType() == ChartDataSourceType.InternalWorkbook
        is_binary_macro = chart_data.getEmbeddedWorkbookType() == WorkbookType.WorkbookBinaryMacro

        if is_internal_workbook and is_binary_macro:
            print("Skipping a chart with an unsupported .xlsb workbook.")
            continue

        # Read or modify supported chart workbook data here.
finally:
    presentation.dispose()
```

This check identifies an unsupported embedded file. The recovery example below addresses a missing external workbook and does not convert an embedded `.xlsb` file.

## **Read Cached Chart Values without a Workbook**

Cached value accessors read the values stored with the chart without opening its workbook. They are useful when the linked file is unavailable and you only need the chart's last stored data. This is different from reconstructing a workbook using the recovery option below.

| Object | Cached accessor |
| --- | --- |
| Ordinary series data point | `getCachedValue` |
| Scatter or bubble data point | `getCachedXValue`, `getCachedYValue` |
| Bubble data point | `getCachedBubbleSize` |
| Chart category | `getCachedValue` |

Each accessor returns `CachedChartValue`. `getData` exposes the stored object; `toString` provides text; `toDouble` returns `NaN` for an absent or nonnumeric value. A cache can be missing or stale, including on a newly created chart that has not been saved. Do not assume that every field exists or contains a number.

This example reads all those fields from `cached-chart.pptx`, a saved presentation containing charts. A missing external workbook is acceptable because the code does not access [getChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#getChartDataWorkbook) or live workbook cells.

```python
import math

import jpype
import jpype.imports

if not jpype.isJVMStarted():
    jpype.startJVM(classpath=["aspose-slides.jar"])

from com.aspose.slides import Chart, Presentation


def print_cache(name, value):
    if value is None or value.getData() is None:
        print(f"{name}: no cached value")
        return

    number = value.toDouble()
    if math.isnan(number):
        print(f"{name}: {value} (not numeric)")
    else:
        print(f"{name}: {number}")


presentation = Presentation("cached-chart.pptx")
try:
    for slide in presentation.getSlides():
        for shape in slide.getShapes():
            if not isinstance(shape, Chart):
                continue

            for category in shape.getChartData().getCategories():
                print_cache("Category", category.getCachedValue())

            for series in shape.getChartData().getSeries():
                for point in series.getDataPoints():
                    print_cache("Value", point.getCachedValue())
                    print_cache("X", point.getCachedXValue())
                    print_cache("Y", point.getCachedYValue())
                    print_cache("Bubble size", point.getCachedBubbleSize())
finally:
    presentation.dispose()
```

Refresh the chart when you need current source data. Read the cache when the stored snapshot is sufficient. The cache is not a complete copy of the workbook and cannot supply changes made after it was last updated.

## **Recover a Workbook from the Chart Cache**

If a chart uses an external workbook that is missing or unavailable, Aspose.Slides can reconstruct the chart workbook from the data cached in the presentation. Create [LoadOptions](https://reference.aspose.com/slides/python-java/aspose.slides/loadoptions/), call [LoadOptions.setSpreadsheetOptions](https://reference.aspose.com/slides/python-java/aspose.slides/loadoptions/#setSpreadsheetOptions), and set [SpreadsheetOptions.setRecoverWorkbookFromChartCache](https://reference.aspose.com/slides/python-java/aspose.slides/spreadsheetoptions/#setRecoverWorkbookFromChartCache) to `True` before opening the presentation.

The following Python example recovers workbook data for a chart that is the first shape on the first slide and references an unavailable external workbook. It accesses the recovered data through [Chart.getChartData](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#getChartData) and [ChartData.getChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#getChartDataWorkbook):

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Chart, LoadOptions, Presentation, SpreadsheetOptions

spreadsheet_options = SpreadsheetOptions()
spreadsheet_options.setRecoverWorkbookFromChartCache(True)

load_options = LoadOptions()
load_options.setSpreadsheetOptions(spreadsheet_options)

presentation = Presentation("presentation.pptx", load_options)
try:
    slide = presentation.getSlides().get_Item(0)

    shape_count = slide.getShapes().size()
    if shape_count > 0 and isinstance(slide.getShapes().get_Item(0), Chart):
        chart = slide.getShapes().get_Item(0)
        recovered_workbook = chart.getChartData().getChartDataWorkbook()

        # Read or modify the recovered workbook data here.
    else:
        print("The first shape is not a chart.")
finally:
    presentation.dispose()
```

If the external workbook is unavailable and recovery is disabled, Aspose.Slides throws an exception. Enable recovery only when using the cached chart data is an acceptable fallback, because the cache may not contain changes made to the external workbook after the presentation was last updated.

## **FAQ**

**Do I need to recover a workbook to read a cached value?**

No. Read the cached fields directly if you only need the stored values. Enable recovery when you need to work with worksheet cells.

**Can I recreate the entire Excel file from the cache?**

No. The cache may omit values and cannot capture changes made after the chart was last updated. Use the original workbook when you need a complete, current data source.
