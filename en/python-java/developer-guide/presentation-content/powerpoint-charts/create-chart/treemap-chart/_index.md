---
title: Create Treemap Charts in Python
linktitle: Treemap Charts
type: docs
weight: 60
url: /python-java/treemap-chart/
aliases:
- /python-java/data-points-of-treemap-and-sunburst-chart/
keywords:
- treemap charts
- hierarchical data
- data point
- data label
- branch color
- tree map
- nested rectangles
- parent label layout
- PowerPoint
- PPTX
- Python
- Java
- Aspose.Slides
description: "Create treemap charts in PowerPoint with Aspose.Slides for Python via Java. Group leaves into nested rectangles, color branches, and format parent and value labels in Python."
---

## **Overview**

A treemap uses nested rectangles to show which items account for the largest share of a total. In a revenue report, the area of each product rectangle represents its sales. The rectangle around a product group shows the combined sales of its products.

Supply values for the individual products and group them by product line and division. The examples show how to label the nested rectangles and change the color of an entire branch through its first data point.

## **Create Treemap Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a treemap with eight leaves grouped into four stems and two branches. The [setGroupingItem](https://reference.aspose.com/slides/python-java/aspose.slides/chartcategorylevelsmanager/#setGroupingItem) method assigns stems at grouping level 1 and branches at level 2. Values determine the relative rectangle sizes, while category labels and overlapping parent labels identify the hierarchy.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, ParentLabelLayoutType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.Treemap, 20, 20, 500, 300)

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

    series = chart.getChartData().getSeries().add(ChartType.Treemap)
    series.getLabels().getDefaultDataLabelFormat().setShowCategoryName(True)
    value_cell = workbook.getCell(0, "D1", 4)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D2", 5)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D3", 3)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D4", 6)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D5", 9)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D6", 9)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D7", 4)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)
    value_cell = workbook.getCell(0, "D8", 3)
    series.getDataPoints().addDataPointForTreemapSeries(value_cell)

    series.setParentLabelLayout(ParentLabelLayoutType.Overlapping)

    presentation.save("Treemap.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![The Treemap chart](treemap_chart.png)

## **Format Treemap Data Points**

For the same hierarchy displayed as rings, see [Format Sunburst Data Points](/slides/python-java/sunburst-chart/#format-sunburst-data-points).

The next example groups revenue by branch, product group (stem), and product (leaf). Each row supplies one leaf and one numeric value. Keep related rows together and start a new group on its first leaf. Parent totals come from the leaves, so adding a separate value for a parent would count its revenue twice.

| Branch | Stem | Leaf | Revenue |
| --- | --- | --- | ---: |
| Consumer | Computers | Laptops | 12 |
| Consumer | Computers | Desktops | 8 |
| Consumer | Mobile | Phones | 15 |
| Consumer | Mobile | Tablets | 6 |
| Business | Services | Consulting | 10 |
| Business | Services | Support | 7 |
| Business | Software | Licenses | 11 |
| Business | Software | Subscriptions | 14 |

### **Select a Level**

Each [ChartDataPoint](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/) represents one leaf. The collection returned by [getDataPointLevels](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getDataPointLevels) starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Rectangle |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Value rectangle |
| 1 | Stem | Computers | Parent rectangle or header |
| 2 | Branch | Consumer | Top-level rectangle or header |

Use the first point in a group to format its shared parent. Keep a reference to that point when you create it. For an existing chart, check the category order before selecting a point.

### **Apply Colors and Labels**

The series heading occupies the first row. Each subsequent row pairs a product name in column C with its revenue in column D. The example uses [getDataPointLevels](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getDataPointLevels) to show the name and dollar value of Tablets on separate lines at level 0. It colors the Software group green through Licenses at level 1 and the Consumer branch dark blue through Laptops at level 2. The white branch label stands out against the blue fill.

The [setParentLabelLayout](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setParentLabelLayout) setting places parent labels over the rectangles. The example saves the editable chart to `treemap-hierarchy.pptx`.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, FillType, ParentLabelLayoutType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    worksheet_index = 0
    leaf_level_index = 0
    stem_level_index = 1
    branch_level_index = 2

    chart = slide.getShapes().addChart(ChartType.Treemap, 40, 40, 640, 440)
    chart.setTitle(False)
    chart.setLegend(False)
    chart.getChartData().getCategories().clear()
    chart.getChartData().getSeries().clear()

    workbook = chart.getChartData().getChartDataWorkbook()
    workbook.clear(worksheet_index)

    series_name_cell = workbook.getCell(worksheet_index, 0, 3, "Revenue")
    series = chart.getChartData().getSeries().add(series_name_cell, ChartType.Treemap)
    series.getLabels().getDefaultDataLabelFormat().setShowCategoryName(True)

    def add_category(row_index, leaf_name):
        category_cell = workbook.getCell(worksheet_index, row_index, 2, leaf_name)
        return chart.getChartData().getCategories().add(category_cell)

    def add_data_point(row_index, value):
        value_cell = workbook.getCell(worksheet_index, row_index, 3, value)

        return series.getDataPoints().addDataPointForTreemapSeries(value_cell)

    def set_solid_fill(fill_format, color):
        fill_format.setFillType(FillType.Solid)
        fill_format.getSolidFillColor().setColor(color)

    # A group label applies to subsequent leaves until the next group starts.
    laptops_category = add_category(1, "Laptops")
    laptops_category.getGroupingLevels().setGroupingItem(stem_level_index, "Computers")
    laptops_category.getGroupingLevels().setGroupingItem(branch_level_index, "Consumer")

    add_category(2, "Desktops")

    phones_category = add_category(3, "Phones")
    phones_category.getGroupingLevels().setGroupingItem(stem_level_index, "Mobile")

    add_category(4, "Tablets")

    consulting_category = add_category(5, "Consulting")
    consulting_category.getGroupingLevels().setGroupingItem(stem_level_index, "Services")
    consulting_category.getGroupingLevels().setGroupingItem(branch_level_index, "Business")

    add_category(6, "Support")

    licenses_category = add_category(7, "Licenses")
    licenses_category.getGroupingLevels().setGroupingItem(stem_level_index, "Software")

    add_category(8, "Subscriptions")

    laptops_data_point = add_data_point(1, 12)
    add_data_point(2, 8)
    add_data_point(3, 15)
    tablets_data_point = add_data_point(4, 6)
    add_data_point(5, 10)
    add_data_point(6, 7)
    licenses_data_point = add_data_point(7, 11)
    add_data_point(8, 14)

    tablets_label_format = tablets_data_point.getDataPointLevels().get_Item(leaf_level_index).getLabel().getDataLabelFormat()
    tablets_label_format.setShowCategoryName(True)
    tablets_label_format.setShowValue(True)
    tablets_label_format.setSeparator("\n")
    tablets_label_format.setNumberFormat("$0")

    consumer_branch_level = laptops_data_point.getDataPointLevels().get_Item(branch_level_index)
    consumer_branch_fill = consumer_branch_level.getFormat().getFill()
    consumer_branch_color = Color(31, 78, 121)
    set_solid_fill(consumer_branch_fill, consumer_branch_color)

    consumer_label_format = consumer_branch_level.getLabel().getDataLabelFormat()
    consumer_label_format.setShowCategoryName(True)
    consumer_label_format.setShowSeriesName(False)
    consumer_label_text_fill = consumer_label_format.getTextFormat().getPortionFormat().getFillFormat()
    set_solid_fill(consumer_label_text_fill, Color.WHITE)

    software_stem_level = licenses_data_point.getDataPointLevels().get_Item(stem_level_index)
    software_stem_fill = software_stem_level.getFormat().getFill()
    software_stem_color = Color(112, 173, 71)
    set_solid_fill(software_stem_fill, software_stem_color)

    series.setParentLabelLayout(ParentLabelLayoutType.Overlapping)

    presentation.save("treemap-hierarchy.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Treemap with a blue Consumer branch, a green Software group, and a value label for Tablets](treemap-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines rectangle positions from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Theme and Fixed Colors**

Unformatted chart levels inherit colors from the presentation theme. The example uses explicit RGB fills for predictable output. If the chart should follow theme changes, use scheme colors instead of fixed RGB values and avoid overriding every level. Also check label contrast after changing a branch or stem fill.

### **Labels and Available Space**

PowerPoint may hide or truncate labels when a segment is too small. Increasing the chart size, shortening category names, or showing fewer label fields usually produces a clearer result. A label can combine the category name, series name, and value through [DataLabelFormat](https://reference.aspose.com/slides/python-java/aspose.slides/datalabelformat/), but enabling every field often makes hierarchical charts difficult to read.

### **Export and Rendering**

Saving to PPTX keeps the chart editable. When Aspose.Slides renders the presentation to PDF or an image, the supported fills and label settings are rendered with the chart. Font substitution and small differences in available layout space can change line wrapping or label visibility, so install the required fonts and verify important export targets.

## **FAQ**

**How do I show the same hierarchy as rings?**

Keep the grouping levels and weights and create a [sunburst chart](/slides/python-java/sunburst-chart/).

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [ChartDataPointLevel](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [DataLabelFormat](https://reference.aspose.com/slides/python-java/aspose.slides/datalabelformat/) object. Then check whether the segment has enough space. Parent-label layout, chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact rectangle positions. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format sunburst data points](/slides/python-java/sunburst-chart/#format-sunburst-data-points)
- [Export presentation charts](/slides/python-java/export-chart/)
- [Customize and apply presentation themes](/slides/python-java/customize-and-apply-presentation-themes/)
