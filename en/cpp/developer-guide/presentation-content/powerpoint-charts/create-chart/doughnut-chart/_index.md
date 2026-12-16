---
title: Create and Customize Doughnut Charts in C++
linktitle: Doughnut Chart
type: docs
weight: 163
url: /cpp/doughnut-chart/
keywords:
- doughnut chart
- center gap
- donut chart
- doughnut hole size
- multi-ring doughnut chart
- PowerPoint
- presentation
- C++
- Aspose.Slides
description: "Create PowerPoint doughnut charts with Aspose.Slides for C++. Set the center hole size and compare category shares across multiple rings."
---

## **Overview**

A doughnut chart shows how each category contributes to a total. Each series forms a ring with its own total. For example, two rings can show how each department's share of a budget changed from one year to the next, even if the overall budget grew.

The center hole determines how much space the rings have. The first example shows a single thin ring. The second uses a smaller hole and keeps each department's color consistent across two rings so you can follow its share from year to year.

## **Specify the Center Gap in a Doughnut Chart**

The [set_DoughnutHoleSize](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseriesgroup/set_doughnutholesize/) method sets the size of the center hole as a percentage of the plot area size. It accepts values from 10 to 90. A larger hole leaves less room for the rings.

On the first slide of a new [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/), [AddChart](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addchart/) creates a [Doughnut](https://reference.aspose.com/slides/cpp/aspose.slides.charts/charttype/) chart with sample data. The example sets the hole size on the first series group (index 0) to 90%, the largest supported value. Open `DoughnutHoleSize_out.pptx` to see the thin ring around the center.

```cpp
#include <DOM/Chart/ChartType.h>
#include <DOM/Chart/IChartCategoryCollection.h>
#include <DOM/Chart/IChartData.h>
#include <DOM/Chart/IChartDataCell.h>
#include <DOM/Chart/IChartDataPoint.h>
#include <DOM/Chart/IChartDataPointCollection.h>
#include <DOM/Chart/IChartDataWorkbook.h>
#include <DOM/Chart/IChartSeries.h>
#include <DOM/Chart/IChartSeriesCollection.h>
#include <DOM/Chart/IChartSeriesGroup.h>
#include <DOM/Chart/IChartSeriesGroupCollection.h>
#include <DOM/Chart/IFormat.h>
#include <DOM/IChart.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/object_ext.h>
#include <system/shared_ptr.h>
#include <system/string.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto chart = slide->get_Shapes()->AddChart(ChartType::Doughnut, 50, 50, 400, 400);
chart->get_ChartData()->get_SeriesGroups()->idx_get(0)->set_DoughnutHoleSize(90);

presentation->Save(u"DoughnutHoleSize_out.pptx", SaveFormat::Pptx);
```

## **Create a Doughnut Chart with Two Rings**

The following example compares budget allocations for two years. Each column of amounts forms a separate ring. PowerPoint calculates slice proportions within each ring, so you can supply the original amounts even when the yearly totals differ.

| Department | 2024 | 2025 |
| --- | ---: | ---: |
| Engineering | 60 | 90 |
| Sales | 40 | 30 |
| Support | 20 | 30 |

The example replaces the sample data with department names in column A and year headings in B1 and C1. Each year has its own series. The loop passes the amount cells to [AddDataPointForDoughnutSeries](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointcollection/adddatapointfordoughnutseries/) in department order.

With [set_IsColorVaried](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseriesgroup/set_iscolorvaried/) called with `true`, each department has the same color on both rings. A 50% hole leaves room for the two series. Engineering accounts for 50% of the first ring (60 of 120) and 60% of the second (90 of 150).

```cpp
#include <DOM/Chart/ChartType.h>
#include <DOM/Chart/IChartCategoryCollection.h>
#include <DOM/Chart/IChartData.h>
#include <DOM/Chart/IChartDataCell.h>
#include <DOM/Chart/IChartDataPoint.h>
#include <DOM/Chart/IChartDataPointCollection.h>
#include <DOM/Chart/IChartDataWorkbook.h>
#include <DOM/Chart/IChartSeries.h>
#include <DOM/Chart/IChartSeriesCollection.h>
#include <DOM/Chart/IChartSeriesGroup.h>
#include <DOM/Chart/IChartSeriesGroupCollection.h>
#include <DOM/Chart/IFormat.h>
#include <DOM/IChart.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/object_ext.h>
#include <system/shared_ptr.h>
#include <system/string.h>
#include <vector>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto chart = slide->get_Shapes()->AddChart(ChartType::Doughnut, 50, 50, 600, 400);
chart->set_HasTitle(false);

auto data = chart->get_ChartData();
data->get_Series()->Clear();
data->get_Categories()->Clear();

auto workbook = data->get_ChartDataWorkbook();
workbook->Clear(0);

auto departments = std::vector<String>{ u"Engineering", u"Sales", u"Support" };
auto years = std::vector<String>{ u"2024", u"2025" };
const int amounts[][2] = { { 60, 90 }, { 40, 30 }, { 20, 30 } };

for (auto row = 0; row < static_cast<int>(departments.size()); row++)
{
    auto categoryCell = workbook->GetCell(0, row + 1, 0, ObjectExt::Box(departments[row]));
    data->get_Categories()->Add(categoryCell);
}

for (auto column = 0; column < static_cast<int>(years.size()); column++)
{
    auto headingCell = workbook->GetCell(0, 0, column + 1, ObjectExt::Box(years[column]));
    auto series = data->get_Series()->Add(headingCell, ChartType::Doughnut);
    for (auto row = 0; row < static_cast<int>(departments.size()); row++)
    {
        auto valueCell = workbook->GetCell(0, row + 1, column + 1, ObjectExt::Box(amounts[row][column]));
        series->get_DataPoints()->AddDataPointForDoughnutSeries(valueCell);
    }
}

data->get_SeriesGroups()->idx_get(0)->set_IsColorVaried(true);
data->get_SeriesGroups()->idx_get(0)->set_DoughnutHoleSize(50);

presentation->Save(u"BudgetByYear.pptx", SaveFormat::Pptx);
```

![Budget by department with 2024 on the inner ring and 2025 on the outer ring. The blue Engineering slice grows from 50% to 60%.](budget-by-year.png)

## **FAQ**

**How do I control the order of the rings?**

Add the series in the order you want them to appear, starting with the innermost ring. In the budget example, 2024 is the inner ring and 2025 is the outer ring.

**Can I set a different hole size for each ring?**

The series group shares one hole size. [IChartSeries::get_DoughnutHoleSize](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseries/get_doughnutholesize/) reports the group setting and is read-only.

**Can I separate the slices of a doughnut chart?**

Yes. Use the [ExplodedDoughnut](https://reference.aspose.com/slides/cpp/aspose.slides.charts/charttype/) chart type to separate all slices. To move just one slice away from the center, call its [set_Explosion](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapoint/set_explosion/) method.

**How do I export the chart as a PNG or SVG image?**

Call [GetImage](https://reference.aspose.com/slides/cpp/aspose.slides/shape/getimage/) on the chart and save the resulting image as PNG. For SVG, use [WriteAsSvg](https://reference.aspose.com/slides/cpp/aspose.slides/shape/writeassvg/).
