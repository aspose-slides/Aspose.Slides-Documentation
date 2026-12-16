---
title: Create Sunburst Charts in Python
linktitle: Sunburst Charts
type: docs
weight: 110
url: /python-net/sunburst-chart/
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
- Aspose.Slides
description: "Create sunburst charts in PowerPoint with Aspose.Slides for Python via .NET. Build concentric rings from hierarchical data and customize segment colors and labels in Python."
---

## **Overview**

A sunburst chart shows a hierarchy as concentric rings. Follow a segment from the center outward to see how a division's revenue breaks down by product group and then by product. The angle of each segment represents its share of the total.

Supply one value per product and keep products from the same group together. The examples show how to color a whole division on the inner ring and label a single product on the outer ring.

## **Create Sunburst Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a sunburst chart with eight leaves grouped into four stems and two branches. The [set_grouping_item](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartcategorylevelsmanager/set_grouping_item/) method assigns stems at grouping level 1 and branches at level 2. Category labels identify the segments, and the values determine their relative sizes.

```python
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.SUNBURST, 20, 20, 500, 300)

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

    series = chart.chart_data.series.add(charts.ChartType.SUNBURST)
    series.labels.default_data_label_format.show_category_name = True
    value_cell = workbook.get_cell(0, "D1", 4)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D2", 5)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D3", 3)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D4", 6)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D5", 9)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D6", 9)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D7", 4)
    series.data_points.add_data_point_for_sunburst_series(value_cell)
    value_cell = workbook.get_cell(0, "D8", 3)
    series.data_points.add_data_point_for_sunburst_series(value_cell)

    presentation.save("Sunburst.pptx", slides.export.SaveFormat.PPTX)
```

![The Sunburst chart](sunburst_chart.png)

## **Format Sunburst Data Points**

Read the sample chart from the center outward. The Consumer branch groups Computers and Mobile. The Business branch groups Services and Software. Each product on the outer ring contributes its revenue to the two rings inside it. For example, Laptops (12) and Desktops (8) give Computers a total of 20. Supply only leaf values so that the chart can calculate each parent total.

### **Select a Level**

Each [ChartDataPoint](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/) represents one leaf. Its [data_point_levels](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/data_point_levels/) collection starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Ring segment |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Outer ring |
| 1 | Stem | Computers | Middle ring |
| 2 | Branch | Consumer | Inner ring |

### **Apply Colors and Labels**

The worksheet pairs each product in column C with its revenue in column D, starting below the series heading. The loop compares each row with the previous one to detect the start of a branch or stem. It uses [data_point_levels](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/data_point_levels/) on the first point in each group to give Consumer a blue segment with a white label and Software a green segment. The Tablets label shows both the product name and its dollar value on the outer ring.

The label for each ring segment belongs to its [ChartDataPointLevel](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointlevel/). [parent_label_layout](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_label_layout/) applies to treemaps and has no effect on ring labels. The example saves the editable chart to `sunburst-hierarchy.pptx`.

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

    chart = slide.shapes.add_chart(charts.ChartType.SUNBURST, 40, 40, 640, 440)
    chart.has_title = False
    chart.has_legend = False
    chart.chart_data.categories.clear()
    chart.chart_data.series.clear()

    workbook = chart.chart_data.chart_data_workbook
    workbook.clear(worksheet_index)

    rows = [
        ("Consumer", "Computers", "Laptops", 12),
        ("Consumer", "Computers", "Desktops", 8),
        ("Consumer", "Mobile", "Phones", 15),
        ("Consumer", "Mobile", "Tablets", 6),
        ("Business", "Services", "Consulting", 10),
        ("Business", "Services", "Support", 7),
        ("Business", "Software", "Licenses", 11),
        ("Business", "Software", "Subscriptions", 14),
    ]

    series_name_cell = workbook.get_cell(worksheet_index, 0, 3, "Revenue")
    series = chart.chart_data.series.add(series_name_cell, charts.ChartType.SUNBURST)
    series.labels.default_data_label_format.show_category_name = True

    for i, (branch_name, stem_name, product, revenue) in enumerate(rows):
        category_cell = workbook.get_cell(worksheet_index, i + 1, 2, product)
        category = chart.chart_data.categories.add(category_cell)
        new_branch = i == 0 or branch_name != rows[i - 1][0]
        new_stem = new_branch or stem_name != rows[i - 1][1]
        if new_stem:
            category.grouping_levels.set_grouping_item(stem_level_index, stem_name)
        if new_branch:
            category.grouping_levels.set_grouping_item(branch_level_index, branch_name)

        value_cell = workbook.get_cell(worksheet_index, i + 1, 3, revenue)
        point = series.data_points.add_data_point_for_sunburst_series(value_cell)
        if new_branch and branch_name == "Consumer":
            branch = point.data_point_levels[branch_level_index]
            blue = (31, 78, 121)
            set_solid_fill(branch.format.fill, blue)
            label = branch.label.data_label_format
            label.show_category_name = True
            label.show_series_name = False
            set_solid_fill(label.text_format.portion_format.fill_format, "White")
        if new_stem and stem_name == "Software":
            green = (112, 173, 71)
            set_solid_fill(point.data_point_levels[stem_level_index].format.fill, green)
        if product == "Tablets":
            label = point.data_point_levels[leaf_level_index].label.data_label_format
            label.show_category_name = True
            label.show_value = True
            label.separator = "\n"
            label.number_format = "$0"

    presentation.save("sunburst-hierarchy.pptx", slides.export.SaveFormat.PPTX)
```

![Sunburst with Consumer on the inner ring, Software on the middle ring, and Tablets on the outer ring](sunburst-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines segment positions and starting angles from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Colors, Labels, and Export**

A fixed RGB fill keeps the same color when the presentation theme changes. Leave a level unformatted or choose a scheme color to follow the theme. Check the contrast of the label against its segment after changing a fill.

Use [DataLabelFormat](https://reference.aspose.com/slides/python-net/aspose.slides.charts/datalabelformat/) to choose which fields to show. Narrow outer segments may have space for only a short name. Try a larger chart or fewer label fields if PowerPoint hides or truncates the text.

Save as PPTX to keep the chart editable. When exporting to PDF or an image, check the result at the final size with the required fonts installed. Font substitution can change which labels fit.

## **FAQ**

**Which labels belong on the inner ring?**

The outermost parent groups (Branch1 and Branch2 here) appear at the center. Stems and leaves occupy the next two rings.

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [ChartDataPointLevel](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [DataLabelFormat](https://reference.aspose.com/slides/python-net/aspose.slides.charts/datalabelformat/) object. Then check whether the segment has enough space. Chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact segment angles. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format treemap data points](/slides/python-net/treemap-chart/#format-treemap-data-points)
- [Export presentation charts](/slides/python-net/export-chart/)
- [Customize and apply presentation themes](/slides/python-net/customize-and-apply-presentation-themes/)
