---
title: Create and Customize Bubble Charts in C++
linktitle: Bubble Chart
type: docs
weight: 162
url: /cpp/bubble-chart/
keywords:
- bubble chart
- bubble size
- bubble area
- bubble diameter
- bubble scale
- PowerPoint
- presentation
- C++
- Aspose.Slides
description: "Create PowerPoint bubble charts with Aspose.Slides for C++. Set X, Y, and size values, scale the bubbles, and compare area and diameter sizing."
---

## **Overview**

A bubble chart shows three numbers for each observation. The X and Y values position the center of the bubble, and the third value determines its size. For example, you can plot advertising spend against revenue and use bubble size to show the number of orders.

Use the scale setting to make all bubbles larger or smaller. Choose area or width to control how the size of one bubble compares with another.

## **Bubble Chart Size Scaling**

Call [IChartSeriesGroup::set_BubbleSizeScale](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseriesgroup/set_bubblesizescale/) with a percentage from 0 to 300. A scale of 100 keeps the default size. Reduce the scale if bubbles overlap, or increase it if small bubbles are difficult to see.

This example creates a bubble chart with sample data on the first slide. It calls [set_BubbleSizeScale](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseriesgroup/set_bubblesizescale/) with 150 for the first series group (index 0) and saves the presentation as `Result.pptx`. The X, Y, and size values stay the same.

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

auto chart = slide->get_Shapes()->AddChart(ChartType::Bubble, 100, 100, 400, 300);
chart->get_ChartData()->get_SeriesGroups()->idx_get(0)->set_BubbleSizeScale(150);

presentation->Save(u"Result.pptx", SaveFormat::Pptx);
```

## **Represent Data as Bubble Chart Sizes**

Call [IChartSeriesGroup::set_BubbleSizeRepresentation](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseriesgroup/set_bubblesizerepresentation/) with one of the two values in [BubbleSizeRepresentationType](https://reference.aspose.com/slides/cpp/aspose.slides.charts/bubblesizerepresentationtype/). The illustration compares the same three points with size values of 1, 4, and 9.

- **Area** makes each circle's area proportional to its value. The diameters are in the ratio 1:2:3.
- **Width** makes each circle's diameter proportional to its value. The diameters are in the ratio 1:4:9.

<!-- visual-explanation:bubble-chart:start -->
[![Two plots use identical X and Y coordinates and size values 1, 4 and 9. In Area mode their circle areas follow 1 to 4 to 9. In Width mode their diameters follow that ratio.](visual-bubble-chart-bf890435c020.svg)](visual-bubble-chart-bf890435c020.svg)
<!-- visual-explanation:bubble-chart:end -->

### **Set X, Y, and Size Values**

The following example uses the coordinates and size values from the illustration. It saves a chart in width mode. To reproduce the area comparison, change `Width` to `Area` in the method call before saving.

The first worksheet (index 0) holds the series heading in row 1. Each subsequent row contains the X coordinate in column A, the Y coordinate in B, and the bubble size in C. The example passes these cells to [AddDataPointForBubbleSeries](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointcollection/adddatapointforbubbleseries/) in that order and sets the size representation through [get_ParentSeriesGroup](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseries/get_parentseriesgroup/).

```cpp
#include <DOM/Chart/BubbleSizeRepresentationType.h>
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

auto chart = slide->get_Shapes()->AddChart(ChartType::Bubble, 50, 50, 600, 400);
chart->get_ChartData()->get_Series()->Clear();
chart->get_ChartData()->get_Categories()->Clear();

auto workbook = chart->get_ChartData()->get_ChartDataWorkbook();
workbook->Clear(0);
workbook->GetCell(0, u"A1", ObjectExt::Box(String(u"X")));
auto seriesName = workbook->GetCell(0, u"B1", ObjectExt::Box(String(u"Y")));
workbook->GetCell(0, u"C1", ObjectExt::Box(String(u"Size")));
auto series = chart->get_ChartData()->get_Series()->Add(seriesName, ChartType::Bubble);

struct Point { int x, y, size; };
auto points = std::vector<Point>{ { 2, 3, 1 }, { 5, 5, 4 }, { 8, 7, 9 } };
for (auto i = 0; i < static_cast<int>(points.size()); i++)
{
    const auto& point = points[i];
    auto xCell = workbook->GetCell(0, i + 1, 0, ObjectExt::Box(point.x));
    auto yCell = workbook->GetCell(0, i + 1, 1, ObjectExt::Box(point.y));
    auto sizeCell = workbook->GetCell(0, i + 1, 2, ObjectExt::Box(point.size));
    series->get_DataPoints()->AddDataPointForBubbleSeries(xCell, yCell, sizeCell);
}

series->get_ParentSeriesGroup()->set_BubbleSizeRepresentation(BubbleSizeRepresentationType::Width);

presentation->Save(u"Presentation_BubbleSizeRepresentation.pptx", SaveFormat::Pptx);
```

## **FAQ**

**Can I change the bubble scale for just one series?**

The settings apply to every series in the group. [IChartSeries::get_BubbleSizeScale](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseries/get_bubblesizescale/) and [IChartSeries::get_BubbleSizeRepresentation](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartseries/get_bubblesizerepresentation/) are read-only views of the group settings.

**Does a 3D bubble chart require another coordinate?**

No. The [BubbleWith3D](https://reference.aspose.com/slides/cpp/aspose.slides.charts/charttype/) chart type adds a 3D effect to the bubbles. Each point still uses X, Y, and size.

**How many series and points can I use?**

Check the limits of the target PowerPoint version and test rendering speed with your data. If many bubbles overlap, reduce the scale or split the series across charts.

**How can I keep bubbles clear when exporting to PDF or images?**

Aspose.Slides renders the chart with its size settings. Check the result at the intended display or print size. For raster images, choose a resolution that keeps the smallest bubbles and axis labels legible.
