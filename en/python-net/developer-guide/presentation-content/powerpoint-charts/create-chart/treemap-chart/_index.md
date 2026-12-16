---
title: Create Treemap Charts in Python
linktitle: Treemap Charts
type: docs
weight: 60
url: /python-net/treemap-chart/
aliases:
- /python-net/data-points-of-treemap-and-sunburst-chart/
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
- Aspose.Slides
description: "Create treemap charts in PowerPoint with Aspose.Slides for Python via .NET. Group leaves into nested rectangles, color branches, and format parent and value labels in Python."
---

## **Overview**

A treemap uses nested rectangles to show which items account for the largest share of a total. In a revenue report, the area of each product rectangle represents its sales. The rectangle around a product group shows the combined sales of its products.

Supply values for the individual products and group them by product line and division. The examples show how to label the nested rectangles and change the color of an entire branch through its first data point.

## **Create Treemap Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a treemap with eight leaves grouped into four stems and two branches. The [set_grouping_item](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartcategorylevelsmanager/set_grouping_item/) method assigns stems at grouping level 1 and branches at level 2. Values determine the relative rectangle sizes, while category labels and overlapping parent labels identify the hierarchy.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.TREEMAP, 20, 20, 500, 300)

    chart.chart_data.categories.clear()
    chart.chart_data.series.clear()

    workbook = chart.chart_data.chart_data_workbook
    workbook.clear(0)

    # Branch 1
    category_cell = workbook.get_cell(0, "C1", "Leaf1")
    leaf = chart.chart_data.categories.add(category_cell)
    leaf.grouping_levels.set_grouping_item(1, "Stem1")
    leaf.grouping_levels.set_grouping_item(2, "Branch1")

    category_cell = workbook.get_cell(0, "C2", "Leaf2")
    chart.chart_data.categories.add(category_cell)

    category_cell = workbook.get_cell(0, "C3", "Leaf3")
    leaf = chart.chart_data.categories.add(category_cell)
    leaf.grouping_levels.set_grouping_item(1, "Stem2")

    category_cell = workbook.get_cell(0, "C4", "Leaf4")
    chart.chart_data.categories.add(category_cell)

    # Branch 2
    category_cell = workbook.get_cell(0, "C5", "Leaf5")
    leaf = chart.chart_data.categories.add(category_cell)
    leaf.grouping_levels.set_grouping_item(1, "Stem3")
    leaf.grouping_levels.set_grouping_item(2, "Branch2")

    category_cell = workbook.get_cell(0, "C6", "Leaf6")
    chart.chart_data.categories.add(category_cell)

    category_cell = workbook.get_cell(0, "C7", "Leaf7")
    leaf = chart.chart_data.categories.add(category_cell)
    leaf.grouping_levels.set_grouping_item(1, "Stem4")

    category_cell = workbook.get_cell(0, "C8", "Leaf8")
    chart.chart_data.categories.add(category_cell)

    series = chart.chart_data.series.add(charts.ChartType.TREEMAP)
    series.labels.default_data_label_format.show_category_name = True
    value_cell = workbook.get_cell(0, "D1", 4)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D2", 5)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D3", 3)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D4", 6)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D5", 9)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D6", 9)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D7", 4)
    series.data_points.add_data_point_for_treemap_series(value_cell)
    value_cell = workbook.get_cell(0, "D8", 3)
    series.data_points.add_data_point_for_treemap_series(value_cell)

    series.parent_label_layout = charts.ParentLabelLayoutType.OVERLAPPING

    presentation.save("Treemap.pptx", slides.export.SaveFormat.PPTX)
```

![The Treemap chart](treemap_chart.png)

## **Format Treemap Data Points**

For the same hierarchy displayed as rings, see [Format Sunburst Data Points](/slides/python-net/sunburst-chart/#format-sunburst-data-points).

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

Each [ChartDataPoint](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/) represents one leaf. Its [data_point_levels](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/data_point_levels/) collection starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Rectangle |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Value rectangle |
| 1 | Stem | Computers | Parent rectangle or header |
| 2 | Branch | Consumer | Top-level rectangle or header |

Use the first point in a group to format its shared parent. Keep a reference to that point when you create it. For an existing chart, check the category order before selecting a point.

### **Apply Colors and Labels**

The series heading occupies the first row. Each subsequent row pairs a product name in column C with its revenue in column D. The example uses [data_point_levels](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/data_point_levels/) to show the name and dollar value of Tablets on separate lines at level 0. It colors the Software group green through Licenses at level 1 and the Consumer branch dark blue through Laptops at level 2. The white branch label stands out against the blue fill.

The [parent_label_layout](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_label_layout/) setting places parent labels over the rectangles. The example saves the editable chart to `treemap-hierarchy.pptx`.

```python
import aspose.slides as slides
import aspose.slides.charts as charts


def set_solid_fill(fill_format, color):
    fill_format.fill_type = slides.FillType.SOLID
    fill_format.solid_fill_color.color = color


with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    worksheet_index = 0
    leaf_level_index = 0
    stem_level_index = 1
    branch_level_index = 2

    chart = slide.shapes.add_chart(charts.ChartType.TREEMAP, 40, 40, 640, 440)
    chart.has_title = False
    chart.has_legend = False
    chart.chart_data.categories.clear()
    chart.chart_data.series.clear()

    workbook = chart.chart_data.chart_data_workbook
    workbook.clear(worksheet_index)

    def add_category(row_index, leaf_name):
        category_cell = workbook.get_cell(worksheet_index, row_index, 2, leaf_name)
        return chart.chart_data.categories.add(category_cell)

    # A group label applies to subsequent leaves until the next group starts.
    laptops_category = add_category(1, "Laptops")
    laptops_category.grouping_levels.set_grouping_item(stem_level_index, "Computers")
    laptops_category.grouping_levels.set_grouping_item(branch_level_index, "Consumer")

    add_category(2, "Desktops")

    phones_category = add_category(3, "Phones")
    phones_category.grouping_levels.set_grouping_item(stem_level_index, "Mobile")

    add_category(4, "Tablets")

    consulting_category = add_category(5, "Consulting")
    consulting_category.grouping_levels.set_grouping_item(stem_level_index, "Services")
    consulting_category.grouping_levels.set_grouping_item(branch_level_index, "Business")

    add_category(6, "Support")

    licenses_category = add_category(7, "Licenses")
    licenses_category.grouping_levels.set_grouping_item(stem_level_index, "Software")

    add_category(8, "Subscriptions")

    series_name_cell = workbook.get_cell(worksheet_index, 0, 3, "Revenue")
    series = chart.chart_data.series.add(series_name_cell, charts.ChartType.TREEMAP)
    series.labels.default_data_label_format.show_category_name = True

    def add_data_point(row_index, value):
        value_cell = workbook.get_cell(worksheet_index, row_index, 3, value)
        return series.data_points.add_data_point_for_treemap_series(value_cell)

    laptops_data_point = add_data_point(1, 12)
    add_data_point(2, 8)
    add_data_point(3, 15)
    tablets_data_point = add_data_point(4, 6)
    add_data_point(5, 10)
    add_data_point(6, 7)
    licenses_data_point = add_data_point(7, 11)
    add_data_point(8, 14)

    tablets_label_format = tablets_data_point.data_point_levels[leaf_level_index].label.data_label_format
    tablets_label_format.show_category_name = True
    tablets_label_format.show_value = True
    tablets_label_format.separator = "\n"
    tablets_label_format.number_format = "$0"

    consumer_branch_level = laptops_data_point.data_point_levels[branch_level_index]
    consumer_branch_fill = consumer_branch_level.format.fill
    consumer_branch_color = (31, 78, 121)
    set_solid_fill(consumer_branch_fill, consumer_branch_color)

    consumer_label_format = consumer_branch_level.label.data_label_format
    consumer_label_format.show_category_name = True
    consumer_label_format.show_series_name = False
    consumer_label_text_fill = consumer_label_format.text_format.portion_format.fill_format
    set_solid_fill(consumer_label_text_fill, "White")

    software_stem_level = licenses_data_point.data_point_levels[stem_level_index]
    software_stem_fill = software_stem_level.format.fill
    software_stem_color = (112, 173, 71)
    set_solid_fill(software_stem_fill, software_stem_color)

    series.parent_label_layout = charts.ParentLabelLayoutType.OVERLAPPING

    presentation.save("treemap-hierarchy.pptx", slides.export.SaveFormat.PPTX)
```

![Treemap with a blue Consumer branch, a green Software group, and a value label for Tablets](treemap-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines rectangle positions from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Theme and Fixed Colors**

Unformatted chart levels inherit colors from the presentation theme. The example uses explicit RGB fills for predictable output. If the chart should follow theme changes, use scheme colors instead of fixed RGB values and avoid overriding every level. Also check label contrast after changing a branch or stem fill.

### **Labels and Available Space**

PowerPoint may hide or truncate labels when a segment is too small. Increasing the chart size, shortening category names, or showing fewer label fields usually produces a clearer result. A label can combine the category name, series name, and value through [DataLabelFormat](https://reference.aspose.com/slides/python-net/aspose.slides.charts/datalabelformat/), but enabling every field often makes hierarchical charts difficult to read.

### **Export and Rendering**

Saving to PPTX keeps the chart editable. When Aspose.Slides renders the presentation to PDF or an image, the supported fills and label settings are rendered with the chart. Font substitution and small differences in available layout space can change line wrapping or label visibility, so install the required fonts and verify important export targets.

## **FAQ**

**How do I show the same hierarchy as rings?**

Keep the grouping levels and weights and create a [sunburst chart](/slides/python-net/sunburst-chart/).

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [ChartDataPointLevel](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [DataLabelFormat](https://reference.aspose.com/slides/python-net/aspose.slides.charts/datalabelformat/) object. Then check whether the segment has enough space. Parent-label layout, chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact rectangle positions. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format sunburst data points](/slides/python-net/sunburst-chart/#format-sunburst-data-points)
- [Export presentation charts](/slides/python-net/export-chart/)
- [Customize and apply presentation themes](/slides/python-net/customize-and-apply-presentation-themes/)
