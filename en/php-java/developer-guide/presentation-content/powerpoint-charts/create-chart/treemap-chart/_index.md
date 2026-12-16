---
title: Create Treemap Charts in PHP
linktitle: Treemap Charts
type: docs
weight: 60
url: /php-java/treemap-chart/
aliases:
- /php-java/data-points-of-treemap-and-sunburst-chart/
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
- PHP
- Aspose.Slides
description: "Create treemap charts in PowerPoint with Aspose.Slides for PHP via Java. Group leaves into nested rectangles, color branches, and format parent and value labels in PHP."
---

## **Overview**

A treemap uses nested rectangles to show which items account for the largest share of a total. In a revenue report, the area of each product rectangle represents its sales. The rectangle around a product group shows the combined sales of its products.

Supply values for the individual products and group them by product line and division. The examples show how to label the nested rectangles and change the color of an entire branch through its first data point.

## **Create Treemap Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a treemap with eight leaves grouped into four stems and two branches. The [setGroupingItem](https://reference.aspose.com/slides/php-java/aspose.slides/chartcategorylevelsmanager/#setGroupingItem) method assigns stems at grouping level 1 and branches at level 2. Values determine the relative rectangle sizes, while category labels and overlapping parent labels identify the hierarchy.

```php
use aspose\slides\ChartType;
use aspose\slides\ParentLabelLayoutType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try
{
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::Treemap, 20, 20, 500, 300);

    $chart->getChartData()->getCategories()->clear();
    $chart->getChartData()->getSeries()->clear();

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $workbook->clear(0);

    $categoryCell = $workbook->getCell(0, "C1", "Leaf1");
    $leaf = $chart->getChartData()->getCategories()->add($categoryCell);
    $leaf->getGroupingLevels()->setGroupingItem(1, "Stem1");
    $leaf->getGroupingLevels()->setGroupingItem(2, "Branch1");

    $categoryCell = $workbook->getCell(0, "C2", "Leaf2");
    $chart->getChartData()->getCategories()->add($categoryCell);

    $categoryCell = $workbook->getCell(0, "C3", "Leaf3");
    $leaf = $chart->getChartData()->getCategories()->add($categoryCell);
    $leaf->getGroupingLevels()->setGroupingItem(1, "Stem2");

    $categoryCell = $workbook->getCell(0, "C4", "Leaf4");
    $chart->getChartData()->getCategories()->add($categoryCell);

    $categoryCell = $workbook->getCell(0, "C5", "Leaf5");
    $leaf = $chart->getChartData()->getCategories()->add($categoryCell);
    $leaf->getGroupingLevels()->setGroupingItem(1, "Stem3");
    $leaf->getGroupingLevels()->setGroupingItem(2, "Branch2");

    $categoryCell = $workbook->getCell(0, "C6", "Leaf6");
    $chart->getChartData()->getCategories()->add($categoryCell);

    $categoryCell = $workbook->getCell(0, "C7", "Leaf7");
    $leaf = $chart->getChartData()->getCategories()->add($categoryCell);
    $leaf->getGroupingLevels()->setGroupingItem(1, "Stem4");

    $categoryCell = $workbook->getCell(0, "C8", "Leaf8");
    $chart->getChartData()->getCategories()->add($categoryCell);

    $series = $chart->getChartData()->getSeries()->add(ChartType::Treemap);
    $series->getLabels()->getDefaultDataLabelFormat()->setShowCategoryName(true);
    $valueCell = $workbook->getCell(0, "D1", 4);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D2", 5);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D3", 3);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D4", 6);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D5", 9);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D6", 9);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D7", 4);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    $valueCell = $workbook->getCell(0, "D8", 3);
    $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);

    $series->setParentLabelLayout(ParentLabelLayoutType::Overlapping);

    $presentation->save("Treemap.pptx", SaveFormat::Pptx);
}
finally
{
    $presentation->dispose();
}
```

![The Treemap chart](treemap_chart.png)

## **Format Treemap Data Points**

For the same hierarchy displayed as rings, see [Format Sunburst Data Points](/slides/php-java/sunburst-chart/#format-sunburst-data-points).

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

Each [ChartDataPoint](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/) represents one leaf. The collection returned by [getDataPointLevels](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getDataPointLevels) starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Rectangle |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Value rectangle |
| 1 | Stem | Computers | Parent rectangle or header |
| 2 | Branch | Consumer | Top-level rectangle or header |

Use the first point in a group to format its shared parent. Keep a reference to that point when you create it. For an existing chart, check the category order before selecting a point.

### **Apply Colors and Labels**

The series heading occupies the first row. Each subsequent row pairs a product name in column C with its revenue in column D. The example uses [getDataPointLevels](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getDataPointLevels) to show the name and dollar value of Tablets on separate lines at level 0. It colors the Software group green through Licenses at level 1 and the Consumer branch dark blue through Laptops at level 2. The white branch label stands out against the blue fill.

The [setParentLabelLayout](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setParentLabelLayout) setting places parent labels over the rectangles. The example saves the editable chart to `treemap-hierarchy.pptx`.

```php
use aspose\slides\ChartType;
use aspose\slides\FillType;
use aspose\slides\ParentLabelLayoutType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try
{
    $slide = $presentation->getSlides()->get_Item(0);
    $worksheetIndex = 0;
    $leafLevelIndex = 0;
    $stemLevelIndex = 1;
    $branchLevelIndex = 2;

    $chart = $slide->getShapes()->addChart(ChartType::Treemap, 40, 40, 640, 440);
    $chart->setTitle(false);
    $chart->setLegend(false);
    $chart->getChartData()->getCategories()->clear();
    $chart->getChartData()->getSeries()->clear();

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $workbook->clear($worksheetIndex);

    $seriesNameCell = $workbook->getCell($worksheetIndex, 0, 3, "Revenue");
    $series = $chart->getChartData()->getSeries()->add($seriesNameCell, ChartType::Treemap);
    $series->getLabels()->getDefaultDataLabelFormat()->setShowCategoryName(true);

    $addCategory = function ($rowIndex, $leafName) use ($workbook, $worksheetIndex, $chart)
    {
        $categoryCell = $workbook->getCell($worksheetIndex, $rowIndex, 2, $leafName);
        return $chart->getChartData()->getCategories()->add($categoryCell);
    };

    $addDataPoint = function ($rowIndex, $value) use ($workbook, $worksheetIndex, $series)
    {
        $valueCell = $workbook->getCell($worksheetIndex, $rowIndex, 3, $value);

        return $series->getDataPoints()->addDataPointForTreemapSeries($valueCell);
    };

    $setSolidFill = function ($fillFormat, $color)
    {
        $fillFormat->setFillType(FillType::Solid);
        $fillFormat->getSolidFillColor()->setColor($color);
    };

    // A group label applies to subsequent leaves until the next group starts.
    $laptopsCategory = $addCategory(1, "Laptops");
    $laptopsCategory->getGroupingLevels()->setGroupingItem($stemLevelIndex, "Computers");
    $laptopsCategory->getGroupingLevels()->setGroupingItem($branchLevelIndex, "Consumer");

    $addCategory(2, "Desktops");

    $phonesCategory = $addCategory(3, "Phones");
    $phonesCategory->getGroupingLevels()->setGroupingItem($stemLevelIndex, "Mobile");

    $addCategory(4, "Tablets");

    $consultingCategory = $addCategory(5, "Consulting");
    $consultingCategory->getGroupingLevels()->setGroupingItem($stemLevelIndex, "Services");
    $consultingCategory->getGroupingLevels()->setGroupingItem($branchLevelIndex, "Business");

    $addCategory(6, "Support");

    $licensesCategory = $addCategory(7, "Licenses");
    $licensesCategory->getGroupingLevels()->setGroupingItem($stemLevelIndex, "Software");

    $addCategory(8, "Subscriptions");

    $laptopsDataPoint = $addDataPoint(1, 12);
    $addDataPoint(2, 8);
    $addDataPoint(3, 15);
    $tabletsDataPoint = $addDataPoint(4, 6);
    $addDataPoint(5, 10);
    $addDataPoint(6, 7);
    $licensesDataPoint = $addDataPoint(7, 11);
    $addDataPoint(8, 14);

    $tabletsLabelFormat = $tabletsDataPoint->getDataPointLevels()->get_Item($leafLevelIndex)->getLabel()->getDataLabelFormat();
    $tabletsLabelFormat->setShowCategoryName(true);
    $tabletsLabelFormat->setShowValue(true);
    $tabletsLabelFormat->setSeparator("\n");
    $tabletsLabelFormat->setNumberFormat("$0");

    $consumerBranchLevel = $laptopsDataPoint->getDataPointLevels()->get_Item($branchLevelIndex);
    $consumerBranchFill = $consumerBranchLevel->getFormat()->getFill();
    $consumerBranchColor = new Java("java.awt.Color", 31, 78, 121);
    $setSolidFill($consumerBranchFill, $consumerBranchColor);

    $consumerLabelFormat = $consumerBranchLevel->getLabel()->getDataLabelFormat();
    $consumerLabelFormat->setShowCategoryName(true);
    $consumerLabelFormat->setShowSeriesName(false);
    $consumerLabelTextFill = $consumerLabelFormat->getTextFormat()->getPortionFormat()->getFillFormat();
    $setSolidFill($consumerLabelTextFill, java("java.awt.Color")->WHITE);

    $softwareStemLevel = $licensesDataPoint->getDataPointLevels()->get_Item($stemLevelIndex);
    $softwareStemFill = $softwareStemLevel->getFormat()->getFill();
    $softwareStemColor = new Java("java.awt.Color", 112, 173, 71);
    $setSolidFill($softwareStemFill, $softwareStemColor);

    $series->setParentLabelLayout(ParentLabelLayoutType::Overlapping);

    $presentation->save("treemap-hierarchy.pptx", SaveFormat::Pptx);
}
finally
{
    $presentation->dispose();
}
```

![Treemap with a blue Consumer branch, a green Software group, and a value label for Tablets](treemap-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines rectangle positions from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Theme and Fixed Colors**

Unformatted chart levels inherit colors from the presentation theme. The example uses explicit RGB fills for predictable output. If the chart should follow theme changes, use scheme colors instead of fixed RGB values and avoid overriding every level. Also check label contrast after changing a branch or stem fill.

### **Labels and Available Space**

PowerPoint may hide or truncate labels when a segment is too small. Increasing the chart size, shortening category names, or showing fewer label fields usually produces a clearer result. A label can combine the category name, series name, and value through [DataLabelFormat](https://reference.aspose.com/slides/php-java/aspose.slides/datalabelformat/), but enabling every field often makes hierarchical charts difficult to read.

### **Export and Rendering**

Saving to PPTX keeps the chart editable. When Aspose.Slides renders the presentation to PDF or an image, the supported fills and label settings are rendered with the chart. Font substitution and small differences in available layout space can change line wrapping or label visibility, so install the required fonts and verify important export targets.

## **FAQ**

**How do I show the same hierarchy as rings?**

Keep the grouping levels and weights and create a [sunburst chart](/slides/php-java/sunburst-chart/).

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [ChartDataPointLevel](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [DataLabelFormat](https://reference.aspose.com/slides/php-java/aspose.slides/datalabelformat/) object. Then check whether the segment has enough space. Parent-label layout, chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact rectangle positions. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format sunburst data points](/slides/php-java/sunburst-chart/#format-sunburst-data-points)
- [Export presentation charts](/slides/php-java/export-chart/)
- [Customize and apply presentation themes](/slides/php-java/customize-and-apply-presentation-themes/)
