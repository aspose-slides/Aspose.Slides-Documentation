---
title: Update PowerPoint Charts in C++
linktitle: Update Charts
type: docs
weight: 170
url: /cpp/update-chart/
keywords:
- update charts
- chart data range
- edit chart data
- embedded chart workbook
- add a chart series
- change chart type
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Edit existing chart data, add a series, and change the worksheet range. Use Aspose.Slides for C++ to update PowerPoint charts."
---

## **Overview**

When a new reporting period starts, you can reuse the chart in an existing PowerPoint slide. The right approach depends on whether the figures have changed or the chart needs to read a different part of its embedded worksheet.

The first example finds a chart by name, edits category labels and values, adds a third series, and changes the chart type. The second uses the original presentation and selects a smaller worksheet range to display just one series.

## **Update Charts**

Use `ExistingChart.pptx` for both examples. You can prepare it with the [clustered column example](/slides/cpp/clustered-column-chart/) by adding `chart->set_Name(u"My chart");` before saving and using `ExistingChart.pptx` as the output file name.

This example updates the chart named "My chart" on the first slide of an existing presentation. It requires two column series with three data points each, with category labels in column A and series names in the first row of the first worksheet. The example uses [GetCell](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdataworkbook/getcell/) to change workbook cells, updates series values, adds a third series, and changes the chart to clustered cylinders through [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichart/set_type/).

```cpp
#include <system/console.h>
#include <system/shared_ptr.h>
#include <system/object_ext.h>
#include <system/string.h>
#include <DOM/Chart/ChartType.h>
#include <DOM/Chart/IChartCategoryCollection.h>
#include <DOM/Chart/IChartData.h>
#include <DOM/Chart/IChartDataCell.h>
#include <DOM/Chart/IChartDataPoint.h>
#include <DOM/Chart/IChartDataPointCollection.h>
#include <DOM/Chart/IChartDataWorkbook.h>
#include <DOM/Chart/IChartSeries.h>
#include <DOM/Chart/IChartSeriesCollection.h>
#include <DOM/Chart/IDoubleChartValue.h>
#include <DOM/Chart/IFormat.h>
#include <DOM/IChart.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

const String chartName = u"My chart";

auto presentation = MakeObject<Presentation>(u"ExistingChart.pptx");
auto slide = presentation->get_Slide(0);

SharedPtr<IChart> chart;
for (auto shape : slide->get_Shapes())
{
    auto candidate = DynamicCast<IChart>(shape);
    if (candidate != nullptr && candidate->get_Name() == chartName)
    {
        chart = candidate;
        break;
    }
}
if (chart == nullptr)
{
    Console::WriteLine(u"Chart '{0}' was not found.", chartName);
    return;
}

auto chartSeries = chart->get_ChartData()->get_Series();
if (chartSeries->get_Count() != 2 || chartSeries->idx_get(0)->get_DataPoints()->get_Count() != 3 || chartSeries->idx_get(1)->get_DataPoints()->get_Count() != 3)
{
    Console::WriteLine(u"Expected two series with three points each.");
    return;
}

auto worksheetIndex = 0;

auto workbook = chart->get_ChartData()->get_ChartDataWorkbook();

workbook->GetCell(worksheetIndex, 1, 0, ObjectExt::Box(String(u"Modified Category 1")));
workbook->GetCell(worksheetIndex, 2, 0, ObjectExt::Box(String(u"Modified Category 2")));

auto series = chart->get_ChartData()->get_Series()->idx_get(0);

workbook->GetCell(worksheetIndex, 0, 1, ObjectExt::Box(String(u"New_Series 1")));
series->get_DataPoints()->idx_get(0)->get_Value()->set_Data(ObjectExt::Box(90));
series->get_DataPoints()->idx_get(1)->get_Value()->set_Data(ObjectExt::Box(123));
series->get_DataPoints()->idx_get(2)->get_Value()->set_Data(ObjectExt::Box(44));

series = chart->get_ChartData()->get_Series()->idx_get(1);

workbook->GetCell(worksheetIndex, 0, 2, ObjectExt::Box(String(u"New_Series 2")));
series->get_DataPoints()->idx_get(0)->get_Value()->set_Data(ObjectExt::Box(23));
series->get_DataPoints()->idx_get(1)->get_Value()->set_Data(ObjectExt::Box(67));
series->get_DataPoints()->idx_get(2)->get_Value()->set_Data(ObjectExt::Box(99));

auto seriesNameCell = workbook->GetCell(worksheetIndex, 0, 3, ObjectExt::Box(String(u"Series 3")));
series = chart->get_ChartData()->get_Series()->Add(seriesNameCell, chart->get_Type());

auto valueCell = workbook->GetCell(worksheetIndex, 1, 3, ObjectExt::Box(20));
series->get_DataPoints()->AddDataPointForBarSeries(valueCell);
valueCell = workbook->GetCell(worksheetIndex, 2, 3, ObjectExt::Box(50));
series->get_DataPoints()->AddDataPointForBarSeries(valueCell);
valueCell = workbook->GetCell(worksheetIndex, 3, 3, ObjectExt::Box(30));
series->get_DataPoints()->AddDataPointForBarSeries(valueCell);

chart->set_Type(ChartType::ClusteredCylinder);

presentation->Save(u"AsposeChartModified.pptx", SaveFormat::Pptx);
```

## **Set Data Range for a Chart**

To inspect the range already used by an existing chart, see [Retrieve a Chart's Data Range](/slides/cpp/manage-chart-workbook-data/#retrieve-a-charts-data-range).

Change the range to select which rows and columns supply the chart categories and series.

This example uses [SetRange](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdata/setrange/) to set the data source of the chart named "My chart" on the first slide of an existing presentation to `Sheet1!A1:B4`. The chart workbook must contain that worksheet and a populated range with a series heading in the first row, category labels in column A, and three values in column B.

```cpp
#include <system/console.h>
#include <system/shared_ptr.h>
#include <DOM/Chart/ChartType.h>
#include <DOM/Chart/IChartCategoryCollection.h>
#include <DOM/Chart/IChartData.h>
#include <DOM/Chart/IChartSeriesCollection.h>
#include <DOM/Chart/IFormat.h>
#include <DOM/IChart.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

const String chartName = u"My chart";

auto presentation = MakeObject<Presentation>(u"ExistingChart.pptx");
auto slide = presentation->get_Slide(0);

SharedPtr<IChart> chart;
for (auto shape : slide->get_Shapes())
{
    auto candidate = DynamicCast<IChart>(shape);
    if (candidate != nullptr && candidate->get_Name() == chartName)
    {
        chart = candidate;
        break;
    }
}
if (chart == nullptr)
{
    Console::WriteLine(u"Chart '{0}' was not found.", chartName);
    return;
}

chart->get_ChartData()->SetRange(u"Sheet1!A1:B4");

presentation->Save(u"SetDataRange.pptx", SaveFormat::Pptx);
```

## **FAQ**

**How can I update the data displayed in a chart?**

Edit cells in the [IChartDataWorkbook](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdataworkbook/) or replace the series and categories with your own data. To use a different block of existing cells, change the range.
