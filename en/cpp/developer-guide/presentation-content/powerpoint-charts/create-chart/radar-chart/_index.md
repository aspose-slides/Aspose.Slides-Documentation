---
title: Create Radar Charts in C++
linktitle: Radar Charts
type: docs
weight: 130
url: /cpp/radar-chart/
keywords:
- radar charts
- spider chart
- radar chart categories
- compare multiple metrics
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Compare profiles across metrics on radial axes. Use Aspose.Slides for C++ to create radar charts in PowerPoint."
---

## **Overview**

A radar chart gives each metric a spoke and connects the scores for one series to form a profile. For example, a team can score highly on accuracy but have a lower score for reliability. The higher score appears farther from the center.

The custom example uses four scores on a scale from 0 to 10. To compare teams, add a series for each team and keep the metrics in the same order so that corresponding scores share a spoke.

## **Create Radar Charts**

This example uses [AddChart](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addchart/) to create a radar chart with the default series and categories, then saves the presentation as PPTX.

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

slide->get_Shapes()->AddChart(ChartType::Radar, 20, 20, 500, 300);

presentation->Save(u"Radar-chart.pptx", SaveFormat::Pptx);
```

![The Radar chart](radar_chart.png)

## **Use Custom Radar Data**

The four scores use a common scale from 0 to 10. Each category becomes one spoke. The loop passes each score cell to [AddDataPointForRadarSeries](https://reference.aspose.com/slides/cpp/aspose.slides.charts/ichartdatapointcollection/adddatapointforradarseries/) in metric order. Use the same order for each additional profile. Row 1 holds the series name, so the loop starts writing data at row 2.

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

auto chart = slide->get_Shapes()->AddChart(ChartType::Radar, 20, 20, 500, 300);

auto data = chart->get_ChartData();
data->get_Series()->Clear();
data->get_Categories()->Clear();

auto workbook = data->get_ChartDataWorkbook();
workbook->Clear(0);

auto labels = std::vector<String>{ u"Speed", u"Accuracy", u"Reliability", u"Support" };
auto values = std::vector<int>{ 8, 9, 6, 7 };
auto heading = workbook->GetCell(0, 0, 1, ObjectExt::Box(String(u"Team A")));
auto series = data->get_Series()->Add(heading, ChartType::Radar);
for (auto i = 0; i < static_cast<int>(labels.size()); i++)
{
    auto categoryCell = workbook->GetCell(0, i + 1, 0, ObjectExt::Box(labels[i]));
    data->get_Categories()->Add(categoryCell);
    auto valueCell = workbook->GetCell(0, i + 1, 1, ObjectExt::Box(values[i]));
    series->get_DataPoints()->AddDataPointForRadarSeries(valueCell);
}

presentation->Save(u"custom-radar-chart.pptx", SaveFormat::Pptx);
```

## **FAQ**

**Why does the order of metrics matter?**

Each metric occupies a spoke. Reordering the spokes changes which points are connected and can change the shape of the profile.
