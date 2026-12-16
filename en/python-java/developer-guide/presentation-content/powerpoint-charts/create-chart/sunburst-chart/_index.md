---
title: Create Sunburst Charts in Python
linktitle: Sunburst Charts
type: docs
weight: 110
url: /python-java/sunburst-chart/
keywords:
- sunburst charts
- hierarchical categories
- data point
- data label
- branch color
- concentric rings
- ring segment colors
- leaf labels
- PowerPoint
- PPTX
- Python
- Java
- Aspose.Slides
description: "Create sunburst charts in PowerPoint with Aspose.Slides for Python via Java. Build concentric rings from hierarchical data and customize segment colors and labels in Python."
---

## **Overview**

A sunburst chart shows a hierarchy as concentric rings. Follow a segment from the center outward to see how a division's revenue breaks down by product group and then by product. The angle of each segment represents its share of the total.

Supply one value per product and keep products from the same group together. The examples show how to color a whole division on the inner ring and label a single product on the outer ring.

## **Create Sunburst Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a sunburst chart with eight leaves grouped into four stems and two branches. The [setGroupingItem](https://reference.aspose.com/slides/python-java/aspose.slides/chartcategorylevelsmanager/#setGroupingItem) method assigns stems at grouping level 1 and branches at level 2. Category labels identify the segments, and the values determine their relative sizes.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.Sunburst, 20, 20, 500, 300)

    chart.getChartData().getCategories().clear()
    chart.getChartData().getSeries().clear()

    workbook = chart.getChartData().getChartDataWorkbook()
    workbook.clear(0)

    category_cell = workbook.getCell(0, "C1", "Leaf1")
    leaf = chart.getChartData().getCategories().add(category_cell)
    leaf.getGroupingLevels().setGroupingItem(1, "Stem1")
    leaf.getGroupingLevels().setGroupingItem(2, "Branch1")

    category_cell = workbook.getCell(0, "C2", "Leaf2")
    chart.getChartData().getCategories().add(category_cell)

    category_cell = workbook.getCell(0, "C3", "Leaf3")
    leaf = chart.getChartData().getCategories().add(category_cell)
    leaf.getGroupingLevels().setGroupingItem(1, "Stem2")

    category_cell = workbook.getCell(0, "C4", "Leaf4")
    chart.getChartData().getCategories().add(category_cell)

    category_cell = workbook.getCell(0, "C5", "Leaf5")
    leaf = chart.getChartData().getCategories().add(category_cell)
    leaf.getGroupingLevels().setGroupingItem(1, "Stem3")
    leaf.getGroupingLevels().setGroupingItem(2, "Branch2")

    category_cell = workbook.getCell(0, "C6", "Leaf6")
    chart.getChartData().getCategories().add(category_cell)

    category_cell = workbook.getCell(0, "C7", "Leaf7")
    leaf = chart.getChartData().getCategories().add(category_cell)
    leaf.getGroupingLevels().setGroupingItem(1, "Stem4")

    category_cell = workbook.getCell(0, "C8", "Leaf8")
    chart.getChartData().getCategories().add(category_cell)

    series = chart.getChartData().getSeries().add(ChartType.Sunburst)
    series.getLabels().getDefaultDataLabelFormat().setShowCategoryName(True)
    value_cell = workbook.getCell(0, "D1", 4)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D2", 5)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D3", 3)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D4", 6)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D5", 9)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D6", 9)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D7", 4)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)
    value_cell = workbook.getCell(0, "D8", 3)
    series.getDataPoints().addDataPointForSunburstSeries(value_cell)

    presentation.save("Sunburst.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![The Sunburst chart](sunburst_chart.png)

## **Format Sunburst Data Points**

Read the sample chart from the center outward. The Consumer branch groups Computers and Mobile. The Business branch groups Services and Software. Each product on the outer ring contributes its revenue to the two rings inside it. For example, Laptops (12) and Desktops (8) give Computers a total of 20. Supply only leaf values so that the chart can calculate each parent total.

### **Select a Level**

Each [ChartDataPoint](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/) represents one leaf. The collection returned by [getDataPointLevels](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getDataPointLevels) starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Ring segment |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Outer ring |
| 1 | Stem | Computers | Middle ring |
| 2 | Branch | Consumer | Inner ring |

### **Apply Colors and Labels**

The worksheet pairs each product in column C with its revenue in column D, starting below the series heading. The loop compares each row with the previous one to detect the start of a branch or stem. It uses [getDataPointLevels](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getDataPointLevels) on the first point in each group to give Consumer a blue segment with a white label and Software a green segment. The Tablets label shows both the product name and its dollar value on the outer ring.

The label for each ring segment belongs to its [ChartDataPointLevel](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointlevel/). [setParentLabelLayout](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setParentLabelLayout) applies to treemaps and has no effect on ring labels. The example saves the editable chart to `sunburst-hierarchy.pptx`.

```python
from collections import namedtuple

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, FillType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    worksheet_index = 0
    leaf_level_index = 0
    stem_level_index = 1
    branch_level_index = 2

    chart = slide.getShapes().addChart(ChartType.Sunburst, 40, 40, 640, 440)
    chart.setTitle(False)
    chart.setLegend(False)
    chart.getChartData().getCategories().clear()
    chart.getChartData().getSeries().clear()

    workbook = chart.getChartData().getChartDataWorkbook()
    workbook.clear(worksheet_index)

    SalesRow = namedtuple("SalesRow", "branch stem product revenue")
    rows = [
        SalesRow("Consumer", "Computers", "Laptops", 12),
        SalesRow("Consumer", "Computers", "Desktops", 8),
        SalesRow("Consumer", "Mobile", "Phones", 15),
        SalesRow("Consumer", "Mobile", "Tablets", 6),
        SalesRow("Business", "Services", "Consulting", 10),
        SalesRow("Business", "Services", "Support", 7),
        SalesRow("Business", "Software", "Licenses", 11),
        SalesRow("Business", "Software", "Subscriptions", 14)
    ]

    series_name_cell = workbook.getCell(worksheet_index, 0, 3, "Revenue")
    series = chart.getChartData().getSeries().add(series_name_cell, ChartType.Sunburst)
    series.getLabels().getDefaultDataLabelFormat().setShowCategoryName(True)

    for i in range(len(rows)):
        row = rows[i]
        category_cell = workbook.getCell(worksheet_index, i + 1, 2, row.product)
        category = chart.getChartData().getCategories().add(category_cell)
        new_branch = i == 0 or row.branch != rows[i - 1].branch
        new_stem = new_branch or row.stem != rows[i - 1].stem
        if new_stem:
            category.getGroupingLevels().setGroupingItem(stem_level_index, row.stem)
        if new_branch:
            category.getGroupingLevels().setGroupingItem(branch_level_index, row.branch)

        value_cell = workbook.getCell(worksheet_index, i + 1, 3, row.revenue)
        point = series.getDataPoints().addDataPointForSunburstSeries(value_cell)
        if new_branch and row.branch == "Consumer":
            branch = point.getDataPointLevels().get_Item(branch_level_index)
            branch_fill = branch.getFormat().getFill()
            branch_fill.setFillType(FillType.Solid)
            branch_fill.getSolidFillColor().setColor(Color(31, 78, 121))
            label = branch.getLabel().getDataLabelFormat()
            label.setShowCategoryName(True)
            label.setShowSeriesName(False)
            text_fill = label.getTextFormat().getPortionFormat().getFillFormat()
            text_fill.setFillType(FillType.Solid)
            text_fill.getSolidFillColor().setColor(Color.WHITE)
        if new_stem and row.stem == "Software":
            stem_fill = point.getDataPointLevels().get_Item(stem_level_index).getFormat().getFill()
            stem_fill.setFillType(FillType.Solid)
            stem_fill.getSolidFillColor().setColor(Color(112, 173, 71))
        if row.product == "Tablets":
            label = point.getDataPointLevels().get_Item(leaf_level_index).getLabel().getDataLabelFormat()
            label.setShowCategoryName(True)
            label.setShowValue(True)
            label.setSeparator("\n")
            label.setNumberFormat("$0")

    presentation.save("sunburst-hierarchy.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Sunburst with Consumer on the inner ring, Software on the middle ring, and Tablets on the outer ring](sunburst-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines segment positions and starting angles from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Colors, Labels, and Export**

A fixed RGB fill keeps the same color when the presentation theme changes. Leave a level unformatted or choose a scheme color to follow the theme. Check the contrast of the label against its segment after changing a fill.

Use [DataLabelFormat](https://reference.aspose.com/slides/python-java/aspose.slides/datalabelformat/) to choose which fields to show. Narrow outer segments may have space for only a short name. Try a larger chart or fewer label fields if PowerPoint hides or truncates the text.

Save as PPTX to keep the chart editable. When exporting to PDF or an image, check the result at the final size with the required fonts installed. Font substitution can change which labels fit.

## **FAQ**

**Which labels belong on the inner ring?**

The outermost parent groups (Branch1 and Branch2 here) appear at the center. Stems and leaves occupy the next two rings.

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [ChartDataPointLevel](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [DataLabelFormat](https://reference.aspose.com/slides/python-java/aspose.slides/datalabelformat/) object. Then check whether the segment has enough space. Chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact segment angles. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format treemap data points](/slides/python-java/treemap-chart/#format-treemap-data-points)
- [Export presentation charts](/slides/python-java/export-chart/)
- [Customize and apply presentation themes](/slides/python-java/customize-and-apply-presentation-themes/)
