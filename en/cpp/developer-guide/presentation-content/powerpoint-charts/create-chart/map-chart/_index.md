---
title: Create Map Charts in C++
linktitle: Map Charts
type: docs
weight: 150
url: /cpp/map-chart/
keywords:
- map charts
- geographic data
- filled map
- country names
- regional values
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Compare geographic values by country or region in PowerPoint. Use Aspose.Slides for C++ to create map charts in PowerPoint."
---

## **Overview**

A filled map uses shading to show how a value varies by location. To compare order volumes across countries, pair each country name with its order count. PowerPoint uses the names to identify the regions and the values to determine their shading.

The examples show a map with sample data and a map with order counts for Canada, Mexico, and Brazil. Open the saved PPTX in PowerPoint to see the map. Aspose.Slides preserves the chart data but leaves the map area blank when rendering to PDF, SVG, or an image.

## **Create Map Charts**

This example uses [AddChart](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addchart/) to create a map chart with the default geographical data and saves it for viewing in PowerPoint.

```cpp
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
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Charts;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto chart = slide->get_Shapes()->AddChart(ChartType::Map, 20, 20, 500, 300);

presentation->Save(u"mapChart.pptx", SaveFormat::Pptx);
```

![The Map chart](map_chart.png)

{{% alert color="info" title="Note" %}}

The picture above shows the saved presentation opened in PowerPoint. Aspose.Slides writes the map chart and its data correctly, but it does not draw map charts itself: when a slide holding one is rendered to an image or converted to PDF or SVG, the chart area comes out blank. Other shapes on the same slide are unaffected.

{{% /alert %}}

## **Use Custom Map Data**

The map uses country names in column A and order counts in column B. Each count controls the shading of its country. The loop passes each count cell to [AddDataPointForMapSeries](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointcollection/adddatapointformapseries/) in the same order as the country names. Row 1 holds the series name, so the loop starts writing data at row 2.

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

auto chart = slide->get_Shapes()->AddChart(ChartType::Map, 20, 20, 500, 300);

auto data = chart->get_ChartData();
data->get_Series()->Clear();
data->get_Categories()->Clear();

auto workbook = data->get_ChartDataWorkbook();
workbook->Clear(0);

auto labels = std::vector<String>{ u"Canada", u"Mexico", u"Brazil" };
auto values = std::vector<int>{ 120, 85, 150 };
auto heading = workbook->GetCell(0, 0, 1, ObjectExt::Box(String(u"Orders")));
auto series = data->get_Series()->Add(heading, ChartType::Map);
for (auto i = 0; i < static_cast<int>(labels.size()); i++)
{
    auto categoryCell = workbook->GetCell(0, i + 1, 0, ObjectExt::Box(labels[i]));
    data->get_Categories()->Add(categoryCell);
    auto valueCell = workbook->GetCell(0, i + 1, 1, ObjectExt::Box(values[i]));
    series->get_DataPoints()->AddDataPointForMapSeries(valueCell);
}

presentation->Save(u"custom-map-chart.pptx", SaveFormat::Pptx);
```

## **FAQ**

**Why is the map blank in a PDF?**

Aspose.Slides saves the map data in PPTX but does not render the map when exporting slides to PDF, SVG, or images.
