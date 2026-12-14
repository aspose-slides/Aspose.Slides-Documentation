---
title: Manage External Chart Workbooks with Python
linktitle: External Workbooks
type: docs
weight: 20
url: /python-net/external-chart-workbooks/
keywords:
- external workbook
- link Excel workbook
- XLSX
- chart data source
- workbook path
- refresh chart data
- PowerPoint
- presentation
- Python
- Aspose.Slides
description: "Link PowerPoint charts to Excel files, update workbook paths, edit local XLSX data, and refresh one or all charts with Aspose.Slides for Python via .NET."
---

## **Overview**

A linked chart stores the path to a separate workbook. Use an external workbook when several charts share a data source or when you update the Excel file separately from the presentation. To keep the source data inside the presentation, use an [embedded workbook](/slides/python-net/manage-chart-workbook-data/).

## **Create an External Workbook**

Use [read_workbook_stream](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/read_workbook_stream/) and [set_external_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/set_external_workbook/) to export an embedded chart workbook to a file and link the chart to that external workbook.

This example creates a pie chart with default data and exports its workbook. It closes the output stream before assigning the external workbook as the chart data source, then saves the linked presentation.

```python
from pathlib import Path
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.PIE, 50, 50, 400, 600)
    workbook_path = str(Path("externalWorkbook1.xlsx").resolve())

    workbook_stream = chart.chart_data.read_workbook_stream()
    workbook_data = workbook_stream.to_array()
    with open(workbook_path, "wb") as file_stream:
        file_stream.write(workbook_data)

    chart.chart_data.set_external_workbook(workbook_path)

    presentation.save("externalWorkbook.pptx", slides.export.SaveFormat.PPTX)
```

## **Set an External Workbook**

Use [set_external_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/set_external_workbook/) to link a chart to an Excel file or update the path after moving the file.

Aspose.Slides can read a remote workbook as a data source but cannot edit it directly. If you supply a relative path, Aspose.Slides converts it to an absolute path.

Create `externalWorkbook.xlsx` with a worksheet named `Sheet1`. Enter a series name in B1, category names in A2:A4, and numeric values in B2:B4. The example creates a pie chart, links the workbook, and uses [set_range](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/set_range/) to map A1:B4 to one series and three categories. It saves the presentation with the linked chart.

```python
from pathlib import Path
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.PIE, 50, 50, 400, 600, True)

    workbook_path = str(Path("externalWorkbook.xlsx").resolve())

    chart_data = chart.chart_data
    chart_data.set_external_workbook(workbook_path)
    chart_data.set_range("Sheet1!$A$1:$B$4")

    presentation.save("Presentation_with_externalWorkbook.pptx", slides.export.SaveFormat.PPTX)
```

The `update_chart_data` parameter of [set_external_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/set_external_workbook/) controls whether the workbook is loaded.

* When `update_chart_data` is `False`, only the workbook path is updated. The chart data is not loaded or updated from the target workbook, so the workbook can be unavailable.
* When `update_chart_data` is `True`, the chart data is updated from the target workbook.

The following example assigns a placeholder URL with `update_chart_data` set to `False`. It retains the pie chart's default data and saves the presentation without loading the unavailable workbook.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.PIE, 50, 50, 400, 600, True)
    chart.chart_data.set_external_workbook("https://example.com/unavailable-workbook.xlsx", False)

    presentation.save("SetExternalWorkbookWithUpdateChartData.pptx", slides.export.SaveFormat.PPTX)
```

## **Get the External Workbook Path**

To identify the workbook linked to a chart, check whether the chart uses an external data source and retrieve its workbook path.

This example inspects the first shape on the first slide of a presentation with a linked external workbook. If it is a chart linked to an external workbook, the example prints [external_workbook_path](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/external_workbook_path/) to the console. It then saves a copy of the presentation.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation("externalWorkbook.pptx") as presentation:
    slide = presentation.slides[0]

    if len(slide.shapes) > 0 and isinstance(slide.shapes[0], charts.Chart):
        chart = slide.shapes[0]
        chart_data = chart.chart_data
        if chart_data.data_source_type == charts.ChartDataSourceType.EXTERNAL_WORKBOOK:
            print(chart_data.external_workbook_path)
        else:
            print("The chart does not use an external workbook.")
    else:
        print("The first shape is not a chart.")

    presentation.save("Result.pptx", slides.export.SaveFormat.PPTX)
```

## **Edit External Chart Data**

You can edit the data in external workbooks the same way you make changes to the contents of internal workbooks. When an external workbook cannot be loaded, an exception is thrown.

This example uses a chart that is the first shape on the first slide and is linked to an accessible external workbook. It sets the cell-backed value of the first data point in the first series to 100 and saves the updated presentation. Editing cell values can update the linked external XLSX file, so use a copy if you need to preserve the original workbook.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation("presentation.pptx") as presentation:
    slide = presentation.slides[0]

    if len(slide.shapes) > 0 and isinstance(slide.shapes[0], charts.Chart):
        chart = slide.shapes[0]
        series = chart.chart_data.series
        if len(series) > 0 and len(series[0].data_points) > 0:
            value_cell = series[0].data_points[0].value.as_cell
            if value_cell is not None:
                value_cell.value = 100
                presentation.save("presentation_out.pptx", slides.export.SaveFormat.PPTX)
            else:
                print("The first data point is not linked to a workbook cell.")
        else:
            print("The chart has no data points to edit.")
    else:
        print("The first shape is not a chart.")
```

## **Refresh Chart Data from Source Workbooks**

Use [ChartData.refresh_data](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/refresh_data/) for one chart and [Presentation.refresh_charts_data](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/refresh_charts_data/) for the presentation. Both operations require an accessible, supported source workbook. To try them, change a value in the linked XLSX file and save the workbook before running each example.

### **Refresh a Single Chart**

This example refreshes the first chart on the first slide of `charts.pptx`. Its source workbook must be available. Save the result to retain the updated chart data.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation("charts.pptx") as presentation:
    slide = presentation.slides[0]

    chart = next((shape for shape in slide.shapes if isinstance(shape, charts.Chart)), None)
    if chart is None:
        print("The first slide must contain a chart.")
    else:
        chart.chart_data.refresh_data()

        presentation.save("refreshed-chart.pptx", slides.export.SaveFormat.PPTX)
```

### **Refresh All Charts**

Open a separate copy of `charts.pptx` to refresh every chart. Passing `False` makes a refresh failure propagate to the caller; it does not roll back charts already refreshed.

```python
import aspose.slides as slides

with slides.Presentation("charts.pptx") as presentation:
    presentation.refresh_charts_data(False)

    presentation.save("refreshed-charts.pptx", slides.export.SaveFormat.PPTX)
```

### **Handle Refresh Failures**

By default, `skip_failed_charts` is `True`. [refresh_charts_data](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/refresh_charts_data/) skips a failed chart and continues with others. It returns no per-chart results, so a completed call does not prove that every chart refreshed. Use individual [refresh_data](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/refresh_data/) calls if you need to identify each failing chart.

Refresh reloads source data. It is separate from formula calculation, chart layout validation and updating an OLE preview. Inspect live cell-backed values to check a refresh in memory. The [cached_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/cached_value/) property can still describe the previously saved chart until you save and reopen the presentation.

If the workbook is unavailable, you can [read the last saved chart values](/slides/python-net/cached-chart-data/#read-cached-chart-values-without-a-workbook) without loading it.

## **FAQ**

**Can I determine whether a specific chart is linked to an external or an embedded workbook?**

Yes. A chart has a [data source type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/data_source_type/) and a [path to an external workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/external_workbook_path/); if the source is an external workbook, you can read the full path to make sure an external file is being used.

**Are relative paths to external workbooks supported, and how are they stored?**

Yes. If you specify a relative path, it is automatically converted to an absolute path. The presentation stores the absolute path in the PPTX file, so moving the workbook may require updating the link.

**Can I use workbooks located on network resources/shares?**

Yes, such workbooks can be used as an external data source. However, editing remote workbooks directly from Aspose.Slides is not supported—they can only be used as a source.

**Does Aspose.Slides overwrite the external XLSX when saving the presentation?**

The presentation stores a [link to the external file](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/external_workbook_path/). Editing cell-backed chart data can also update the linked local XLSX file. Use a copy of the workbook if the original must remain unchanged.

**What should I do if the external file is password-protected?**

Aspose.Slides does not accept a password when linking. A common approach is to remove protection in advance or prepare a decrypted copy (for example, using [Aspose.Cells](https://reference.aspose.com/cells/python-net/)) and link to that copy.

**Can multiple charts reference the same external workbook?**

Yes. Each chart stores its own link. If they all point to the same file, updating that file will be reflected in each chart the next time the data is loaded.
