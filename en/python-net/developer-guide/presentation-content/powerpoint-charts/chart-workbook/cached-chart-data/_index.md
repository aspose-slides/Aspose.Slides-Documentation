---
title: Read and Recover Cached Chart Data with Python
linktitle: Cached Chart Data
type: docs
weight: 30
url: /python-net/cached-chart-data/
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
- Aspose.Slides
description: "Read cached chart values in Python without opening Excel files, detect unsupported embedded workbooks, and recover chart data when a linked workbook is missing."
---

## **Overview**

A presentation can store a snapshot of the values plotted in a chart. If the linked workbook is missing, read the cached values to inspect the last saved data. If you need editable cells, enable workbook recovery before opening the presentation. To get the latest source values, [refresh the chart from an accessible workbook](/slides/python-net/external-chart-workbooks/#refresh-chart-data-from-source-workbooks).

## **Detect Unsupported Embedded Workbook Formats**

Aspose.Slides does not support the Excel binary workbook (.xlsb) format that can be embedded in some charts. You can use the [embedded_workbook_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/embedded_workbook_type/) property on [ChartData](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/) together with the [WorkbookType](https://reference.aspose.com/slides/python-net/aspose.slides.charts/workbooktype/) enumeration to detect unsupported formats and skip those charts. This example inspects the shapes on the first slide of an existing presentation, skips non-chart shapes, and prints a diagnostic message for each chart with an embedded .xlsb workbook.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation("sample.pptx") as presentation:
    slide = presentation.slides[0]

    for shape in slide.shapes:
        if not isinstance(shape, charts.Chart):
            continue

        chart_data = shape.chart_data
        is_internal_workbook = chart_data.data_source_type == charts.ChartDataSourceType.INTERNAL_WORKBOOK
        is_binary_macro = chart_data.embedded_workbook_type == charts.WorkbookType.WORKBOOK_BINARY_MACRO

        if is_internal_workbook and is_binary_macro:
            print("Skipping a chart with an unsupported .xlsb workbook.")
            continue

        # Read or modify supported chart workbook data here.
```

This check identifies an unsupported embedded file. The recovery example below addresses a missing external workbook and does not convert an embedded `.xlsb` file.

## **Read Cached Chart Values without a Workbook**

Cached value accessors read the values stored with the chart without opening its workbook. They are useful when the linked file is unavailable and you only need the chart's last stored data. This is different from reconstructing a workbook using the recovery option below.

| Object | Cached accessor |
| --- | --- |
| Ordinary series data point | [cached_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/cached_value/) |
| Scatter or bubble data point | [cached_x_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/cached_x_value/), [cached_y_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/cached_y_value/) |
| Bubble data point | [cached_bubble_size](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/cached_bubble_size/) |
| Chart category | [cached_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartcategory/cached_value/) |

Each accessor returns [CachedChartValue](https://reference.aspose.com/slides/python-net/aspose.slides.charts/cachedchartvalue/). [data](https://reference.aspose.com/slides/python-net/aspose.slides.charts/cachedchartvalue/data/) exposes the stored object; `to_string` provides text; [to_double](https://reference.aspose.com/slides/python-net/aspose.slides.charts/cachedchartvalue/to_double/) returns `NaN` for an absent or nonnumeric value. A cache can be missing or stale, including on a newly created chart that has not been saved. Do not assume that every field exists or contains a number.

This example reads all those fields from `cached-chart.pptx`, a saved presentation containing charts. A missing external workbook is acceptable because the code does not access [chart_data_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/chart_data_workbook/) or live workbook cells.

```python
import math
import aspose.slides as slides
import aspose.slides.charts as charts


def print_cache(name, value):
    if value is None or value.data is None:
        print(f"{name}: no cached value")
        return

    number = value.to_double()
    if math.isnan(number):
        print(f"{name}: {value.to_string()} (not numeric)")
    else:
        print(f"{name}: {number}")


with slides.Presentation("cached-chart.pptx") as presentation:
    for slide in presentation.slides:
        for shape in slide.shapes:
            if not isinstance(shape, charts.Chart):
                continue

            for category in shape.chart_data.categories:
                print_cache("Category", category.cached_value)

            for series in shape.chart_data.series:
                for point in series.data_points:
                    print_cache("Value", point.cached_value)
                    print_cache("X", point.cached_x_value)
                    print_cache("Y", point.cached_y_value)
                    print_cache("Bubble size", point.cached_bubble_size)
```

Refresh the chart when you need current source data. Read the cache when the stored snapshot is sufficient. The cache is not a complete copy of the workbook and cannot supply changes made after it was last updated.

## **Recover a Workbook from the Chart Cache**

If a chart uses an external workbook that is missing or unavailable, Aspose.Slides can reconstruct the chart workbook from the data cached in the presentation. Create [LoadOptions](https://reference.aspose.com/slides/python-net/aspose.slides/loadoptions/), configure its [spreadsheet_options](https://reference.aspose.com/slides/python-net/aspose.slides/loadoptions/spreadsheet_options/), and set [SpreadsheetOptions.recover_workbook_from_chart_cache](https://reference.aspose.com/slides/python-net/aspose.slides/spreadsheetoptions/recover_workbook_from_chart_cache/) to `True` before opening the presentation.

The following Python example recovers workbook data for a chart that is the first shape on the first slide and references an unavailable external workbook. It accesses the recovered data through [Chart.chart_data](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/chart_data/) and [ChartData.chart_data_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/chart_data_workbook/):

```python
import aspose.slides as slides
import aspose.slides.charts as charts

load_options = slides.LoadOptions()
load_options.spreadsheet_options.recover_workbook_from_chart_cache = True

with slides.Presentation("presentation.pptx", load_options) as presentation:
    slide = presentation.slides[0]

    if len(slide.shapes) > 0 and isinstance(slide.shapes[0], charts.Chart):
        chart = slide.shapes[0]
        recovered_workbook = chart.chart_data.chart_data_workbook

        # Read or modify the recovered workbook data here.
    else:
        print("The first shape is not a chart.")
```

If code accesses the external workbook while it is unavailable and recovery is disabled, Aspose.Slides raises an exception. Enable recovery only when using the cached chart data is an acceptable fallback, because the cache may not contain changes made to the external workbook after the presentation was last updated.

## **FAQ**

**Do I need to recover a workbook to read a cached value?**

No. Read the cached fields directly if you only need the stored values. Enable recovery when you need to work with worksheet cells.

**Can I recreate the entire Excel file from the cache?**

No. The cache may omit values and cannot capture changes made after the chart was last updated. Use the original workbook when you need a complete, current data source.
