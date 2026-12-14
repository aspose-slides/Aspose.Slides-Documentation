---
title: Manage External Chart Workbooks on Android
linktitle: External Workbooks
type: docs
weight: 20
url: /androidjava/external-chart-workbooks/
keywords:
- external workbook
- link Excel workbook
- XLSX
- chart data source
- workbook path
- refresh chart data
- PowerPoint
- presentation
- Android
- Java
- Aspose.Slides
description: "Link PowerPoint charts to Excel files, update workbook paths, edit local XLSX data, and refresh one or all charts with Aspose.Slides for Android via Java."
---

## **Overview**

A linked chart stores the path to a separate workbook. Use an external workbook when several charts share a data source or when you update the Excel file separately from the presentation. To keep the source data inside the presentation, use an [embedded workbook](/slides/androidjava/manage-chart-workbook-data/).

## **Create an External Workbook**

Use [readWorkbookStream](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#readWorkbookStream--) and [setExternalWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#setExternalWorkbook-java.lang.String-) to export an embedded chart workbook to a file and link the chart to that external workbook.

This example creates a pie chart with default data and exports its workbook. It writes the workbook bytes to disk before assigning the external workbook as the chart data source, then saves the linked presentation.

```java
import com.aspose.slides.*;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Pie, 50, 50, 400, 600);
    File workbookFile = new File("externalWorkbook1.xlsx").getAbsoluteFile();

    byte[] workbookData = chart.getChartData().readWorkbookStream();
    try {
        try (FileOutputStream workbookStream = new FileOutputStream(workbookFile)) {
            workbookStream.write(workbookData);
        }

        chart.getChartData().setExternalWorkbook(workbookFile.getAbsolutePath());

        presentation.save("externalWorkbook.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Could not write the external workbook: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

## **Set an External Workbook**

Use [setExternalWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#setExternalWorkbook-java.lang.String-) to link a chart to an Excel file or update the path after moving the file.

Aspose.Slides can read a remote workbook as a data source but cannot edit it directly. If you supply a relative path, Aspose.Slides converts it to an absolute path.

Create `externalWorkbook.xlsx` with a worksheet named `Sheet1`. Enter a series name in B1, category names in A2:A4, and numeric values in B2:B4. The example creates a pie chart, links the workbook, and uses [setRange](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#setRange-java.lang.String-) to map A1:B4 to one series and three categories. It saves the presentation with the linked chart.

```java
import com.aspose.slides.*;
import java.io.File;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Pie, 50, 50, 400, 600, true);

    File workbookFile = new File("externalWorkbook.xlsx");
    String workbookPath = workbookFile.getAbsolutePath();

    IChartData chartData = chart.getChartData();
    chartData.setExternalWorkbook(workbookPath);
    chartData.setRange("Sheet1!$A$1:$B$4");

    presentation.save("Presentation_with_externalWorkbook.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The `updateChartData` parameter of [setExternalWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#setExternalWorkbook-java.lang.String-boolean-) controls whether the workbook is loaded.

* When `updateChartData` is `false`, only the workbook path is updated. The chart data is not loaded or updated from the target workbook, so the workbook can be unavailable.
* When `updateChartData` is `true`, the chart data is updated from the target workbook.

The following example assigns a placeholder URL with `updateChartData` set to `false`. It retains the pie chart's default data and saves the presentation without loading the unavailable workbook.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Pie, 50, 50, 400, 600, true);
    chart.getChartData().setExternalWorkbook("https://example.com/unavailable-workbook.xlsx", false);

    presentation.save("SetExternalWorkbookWithUpdateChartData.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Get the External Workbook Path**

To identify the workbook linked to a chart, check whether the chart uses an external data source and retrieve its workbook path.

This example inspects the first shape on the first slide of a presentation with a linked external workbook. If it is a chart linked to an external workbook, the example prints [getExternalWorkbookPath](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#getExternalWorkbookPath--) to the console. It then saves a copy of the presentation.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("externalWorkbook.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    int shapeCount = slide.getShapes().size();
    if (shapeCount > 0 && slide.getShapes().get_Item(0) instanceof IChart) {
        IChart chart = (IChart) slide.getShapes().get_Item(0);
        IChartData chartData = chart.getChartData();
        if (chartData.getDataSourceType() == ChartDataSourceType.ExternalWorkbook) {
            System.out.println(chartData.getExternalWorkbookPath());
        } else {
            System.out.println("The chart does not use an external workbook.");
        }
    } else {
        System.out.println("The first shape is not a chart.");
    }

    presentation.save("Result.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Edit External Chart Data**

You can edit the data in external workbooks the same way you make changes to the contents of internal workbooks. When an external workbook cannot be loaded, an exception is thrown.

This example uses a chart that is the first shape on the first slide and is linked to an accessible external workbook. It sets the cell-backed value of the first data point in the first series to 100 and saves the updated presentation. Editing cell values can update the linked external XLSX file, so use a copy if you need to preserve the original workbook.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    int shapeCount = slide.getShapes().size();
    if (shapeCount > 0 && slide.getShapes().get_Item(0) instanceof IChart) {
        IChart chart = (IChart) slide.getShapes().get_Item(0);
        IChartSeriesCollection series = chart.getChartData().getSeries();
        if (series.size() > 0 && series.get_Item(0).getDataPoints().size() > 0) {
            IChartDataCell valueCell = series.get_Item(0).getDataPoints().get_Item(0).getValue().getAsCell();
            if (valueCell != null) {
                valueCell.setValue(100);
                presentation.save("presentation_out.pptx", SaveFormat.Pptx);
            } else {
                System.out.println("The first data point is not linked to a workbook cell.");
            }
        } else {
            System.out.println("The chart has no data points to edit.");
        }
    } else {
        System.out.println("The first shape is not a chart.");
    }
} finally {
    presentation.dispose();
}
```

## **Refresh Chart Data from Source Workbooks**

Pass the current workbook path to [setExternalWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#setExternalWorkbook-java.lang.String-boolean-) with `updateChartData` set to `true` to reload the linked data. Both examples require an accessible, supported source workbook. To try them, change a value in the linked XLSX file and save the workbook before running each example.

### **Refresh a Single Chart**

This example refreshes the first chart on the first slide of `charts.pptx`. Its source workbook must be available. Save the result to retain the updated chart data.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("charts.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = null;
    for (IShape shape : slide.getShapes()) {
        if (shape instanceof IChart) {
            chart = (IChart) shape;
            break;
        }
    }
    if (chart == null) {
        System.out.println("The first slide has no chart.");
        return;
    }

    IChartData chartData = chart.getChartData();
    if (chartData.getDataSourceType() != ChartDataSourceType.ExternalWorkbook) {
        System.out.println("The first chart has no external workbook.");
        return;
    }

    String workbookPath = chartData.getExternalWorkbookPath();
    chartData.setExternalWorkbook(workbookPath, true);

    presentation.save("refreshed-chart.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Refresh All Charts**

Open a separate copy of `charts.pptx` to refresh each chart linked to an external workbook. The example checks the top-level shapes on every slide and skips charts with embedded workbooks.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("charts.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        for (IShape shape : slide.getShapes()) {
            if (!(shape instanceof IChart)) {
                continue;
            }

            IChart chart = (IChart) shape;
            IChartData chartData = chart.getChartData();
            if (chartData.getDataSourceType() != ChartDataSourceType.ExternalWorkbook) {
                continue;
            }

            String workbookPath = chartData.getExternalWorkbookPath();
            try {
                chartData.setExternalWorkbook(workbookPath, true);
            } catch (RuntimeException exception) {
                System.out.println("Could not refresh " + workbookPath + ": " + exception.getMessage());
            }
        }
    }

    presentation.save("refreshed-charts.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Handle Refresh Failures**

The second example reports the workbook path and error message if a refresh fails, then continues with the other charts. Inspect live cell-backed values to check a refresh in memory.

If the workbook is unavailable, you can [recover a workbook from the chart cache](/slides/androidjava/cached-chart-data/#recover-a-workbook-from-the-chart-cache) to inspect the last saved values.

## **FAQ**

**Can I determine whether a specific chart is linked to an external or an embedded workbook?**

Yes. A chart has a [data source type](https://reference.aspose.com/slides/androidjava/com.aspose.slides/chartdata/#getDataSourceType--) and a [path to an external workbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/chartdata/#getExternalWorkbookPath--); if the source is an external workbook, you can read the full path to make sure an external file is being used.

**Are relative paths to external workbooks supported, and how are they stored?**

Yes. If you specify a relative path, it is automatically converted to an absolute path. The presentation stores the absolute path in the PPTX file, so moving the workbook may require updating the link.

**Can I use workbooks located on network resources/shares?**

Yes, such workbooks can be used as an external data source. However, editing remote workbooks directly from Aspose.Slides is not supported—they can only be used as a source.

**Does Aspose.Slides overwrite the external XLSX when saving the presentation?**

The presentation stores a [link to the external file](https://reference.aspose.com/slides/androidjava/com.aspose.slides/chartdata/#getExternalWorkbookPath--). Editing cell-backed chart data can also update the linked local XLSX file. Use a copy of the workbook if the original must remain unchanged.

**What should I do if the external file is password-protected?**

Aspose.Slides does not accept a password when linking. A common approach is to remove protection in advance or prepare a decrypted copy (for example, using [Aspose.Cells](https://reference.aspose.com/cells/java/)) and link to that copy.

**Can multiple charts reference the same external workbook?**

Yes. Each chart stores its own link. If they all point to the same file, updating that file will be reflected in each chart the next time the data is loaded.
