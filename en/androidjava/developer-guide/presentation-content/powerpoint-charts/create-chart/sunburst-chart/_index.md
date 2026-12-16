---
title: Create Sunburst Charts on Android
linktitle: Sunburst Charts
type: docs
weight: 110
url: /androidjava/sunburst-chart/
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
- Android
- Java
- Aspose.Slides
description: "Create sunburst charts in PowerPoint with Aspose.Slides for Android via Java. Build concentric rings from hierarchical data and customize segment colors and labels in Java."
---

## **Overview**

A sunburst chart shows a hierarchy as concentric rings. Follow a segment from the center outward to see how a division's revenue breaks down by product group and then by product. The angle of each segment represents its share of the total.

Supply one value per product and keep products from the same group together. The examples show how to color a whole division on the inner ring and label a single product on the outer ring.

## **Create Sunburst Charts**

Each row pairs a leaf name in column C with a positive weight in column D. Keep siblings together so that each group starts at its first leaf.

This example creates a sunburst chart with eight leaves grouped into four stems and two branches. The [setGroupingItem](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartcategorylevelsmanager/#setGroupingItem-int-java.lang.Object-) method assigns stems at grouping level 1 and branches at level 2. Category labels identify the segments, and the values determine their relative sizes.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try
{
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.Sunburst, 20, 20, 500, 300);

    chart.getChartData().getCategories().clear();
    chart.getChartData().getSeries().clear();

    IChartDataWorkbook workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);

    IChartDataCell categoryCell = workbook.getCell(0, "C1", "Leaf1");
    IChartCategory leaf = chart.getChartData().getCategories().add(categoryCell);
    leaf.getGroupingLevels().setGroupingItem(1, "Stem1");
    leaf.getGroupingLevels().setGroupingItem(2, "Branch1");

    categoryCell = workbook.getCell(0, "C2", "Leaf2");
    chart.getChartData().getCategories().add(categoryCell);

    categoryCell = workbook.getCell(0, "C3", "Leaf3");
    leaf = chart.getChartData().getCategories().add(categoryCell);
    leaf.getGroupingLevels().setGroupingItem(1, "Stem2");

    categoryCell = workbook.getCell(0, "C4", "Leaf4");
    chart.getChartData().getCategories().add(categoryCell);

    categoryCell = workbook.getCell(0, "C5", "Leaf5");
    leaf = chart.getChartData().getCategories().add(categoryCell);
    leaf.getGroupingLevels().setGroupingItem(1, "Stem3");
    leaf.getGroupingLevels().setGroupingItem(2, "Branch2");

    categoryCell = workbook.getCell(0, "C6", "Leaf6");
    chart.getChartData().getCategories().add(categoryCell);

    categoryCell = workbook.getCell(0, "C7", "Leaf7");
    leaf = chart.getChartData().getCategories().add(categoryCell);
    leaf.getGroupingLevels().setGroupingItem(1, "Stem4");

    categoryCell = workbook.getCell(0, "C8", "Leaf8");
    chart.getChartData().getCategories().add(categoryCell);

    IChartSeries series = chart.getChartData().getSeries().add(ChartType.Sunburst);
    series.getLabels().getDefaultDataLabelFormat().setShowCategoryName(true);
    IChartDataCell valueCell = workbook.getCell(0, "D1", 4);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D2", 5);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D3", 3);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D4", 6);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D5", 9);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D6", 9);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D7", 4);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);
    valueCell = workbook.getCell(0, "D8", 3);
    series.getDataPoints().addDataPointForSunburstSeries(valueCell);

    presentation.save("Sunburst.pptx", SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![The Sunburst chart](sunburst_chart.png)

## **Format Sunburst Data Points**

Read the sample chart from the center outward. The Consumer branch groups Computers and Mobile. The Business branch groups Services and Software. Each product on the outer ring contributes its revenue to the two rings inside it. For example, Laptops (12) and Desktops (8) give Computers a total of 20. Supply only leaf values so that the chart can calculate each parent total.

### **Select a Level**

Each [IChartDataPoint](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/) represents one leaf. The collection returned by [getDataPointLevels](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getDataPointLevels--) starts at the leaf and works upward. For the path `Consumer > Computers > Laptops`, use these indexes.

| Index | Level | Example | Ring segment |
| ---: | --- | --- | --- |
| 0 | Leaf | Laptops | Outer ring |
| 1 | Stem | Computers | Middle ring |
| 2 | Branch | Consumer | Inner ring |

### **Apply Colors and Labels**

The worksheet pairs each product in column C with its revenue in column D, starting below the series heading. The loop compares each row with the previous one to detect the start of a branch or stem. It uses [getDataPointLevels](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getDataPointLevels--) on the first point in each group to give Consumer a blue segment with a white label and Software a green segment. The Tablets label shows both the product name and its dollar value on the outer ring.

The label for each ring segment belongs to its [IChartDataPointLevel](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointlevel/). [setParentLabelLayout](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#setParentLabelLayout-int-) applies to treemaps and has no effect on ring labels. The example saves the editable chart to `sunburst-hierarchy.pptx`.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try
{
    ISlide slide = presentation.getSlides().get_Item(0);
    final int worksheetIndex = 0;
    final int leafLevelIndex = 0;
    final int stemLevelIndex = 1;
    final int branchLevelIndex = 2;

    IChart chart = slide.getShapes().addChart(ChartType.Sunburst, 40, 40, 640, 440);
    chart.setTitle(false);
    chart.setLegend(false);
    chart.getChartData().getCategories().clear();
    chart.getChartData().getSeries().clear();

    IChartDataWorkbook workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(worksheetIndex);

    class SalesRow
    {
        final String branch;
        final String stem;
        final String product;
        final int revenue;

        SalesRow(String branch, String stem, String product, int revenue)
        {
            this.branch = branch;
            this.stem = stem;
            this.product = product;
            this.revenue = revenue;
        }
    }

    SalesRow[] rows = {
        new SalesRow("Consumer", "Computers", "Laptops", 12),
        new SalesRow("Consumer", "Computers", "Desktops", 8),
        new SalesRow("Consumer", "Mobile", "Phones", 15),
        new SalesRow("Consumer", "Mobile", "Tablets", 6),
        new SalesRow("Business", "Services", "Consulting", 10),
        new SalesRow("Business", "Services", "Support", 7),
        new SalesRow("Business", "Software", "Licenses", 11),
        new SalesRow("Business", "Software", "Subscriptions", 14)
    };

    IChartDataCell seriesNameCell = workbook.getCell(worksheetIndex, 0, 3, "Revenue");
    IChartSeries series = chart.getChartData().getSeries().add(seriesNameCell, ChartType.Sunburst);
    series.getLabels().getDefaultDataLabelFormat().setShowCategoryName(true);

    for (int i = 0; i < rows.length; i++)
    {
        SalesRow row = rows[i];
        IChartDataCell categoryCell = workbook.getCell(worksheetIndex, i + 1, 2, row.product);
        IChartCategory category = chart.getChartData().getCategories().add(categoryCell);
        boolean newBranch = i == 0 || !row.branch.equals(rows[i - 1].branch);
        boolean newStem = newBranch || !row.stem.equals(rows[i - 1].stem);
        if (newStem)
        {
            category.getGroupingLevels().setGroupingItem(stemLevelIndex, row.stem);
        }
        if (newBranch)
        {
            category.getGroupingLevels().setGroupingItem(branchLevelIndex, row.branch);
        }

        IChartDataCell valueCell = workbook.getCell(worksheetIndex, i + 1, 3, row.revenue);
        IChartDataPoint point = series.getDataPoints().addDataPointForSunburstSeries(valueCell);
        if (newBranch && row.branch.equals("Consumer"))
        {
            IChartDataPointLevel branch = point.getDataPointLevels().get_Item(branchLevelIndex);
            IFillFormat branchFill = branch.getFormat().getFill();
            branchFill.setFillType(FillType.Solid);
            branchFill.getSolidFillColor().setColor(Color.rgb(31, 78, 121));
            IDataLabelFormat label = branch.getLabel().getDataLabelFormat();
            label.setShowCategoryName(true);
            label.setShowSeriesName(false);
            IFillFormat textFill = label.getTextFormat().getPortionFormat().getFillFormat();
            textFill.setFillType(FillType.Solid);
            textFill.getSolidFillColor().setColor(Color.WHITE);
        }
        if (newStem && row.stem.equals("Software"))
        {
            IFillFormat stemFill = point.getDataPointLevels().get_Item(stemLevelIndex).getFormat().getFill();
            stemFill.setFillType(FillType.Solid);
            stemFill.getSolidFillColor().setColor(Color.rgb(112, 173, 71));
        }
        if (row.product.equals("Tablets"))
        {
            IDataLabelFormat label = point.getDataPointLevels().get_Item(leafLevelIndex).getLabel().getDataLabelFormat();
            label.setShowCategoryName(true);
            label.setShowValue(true);
            label.setSeparator("\n");
            label.setNumberFormat("$0");
        }
    }

    presentation.save("sunburst-hierarchy.pptx", SaveFormat.Pptx);
}
finally
{
    presentation.dispose();
}
```

![Sunburst with Consumer on the inner ring, Software on the middle ring, and Tablets on the outer ring](sunburst-hierarchy.png)

## **Behavior and Practical Considerations**

### **Sorting and Segment Order**

The chart determines segment positions and starting angles from the hierarchy, values, and available space. If sequence matters, include it in the labels or choose a chart with a category axis.

### **Colors, Labels, and Export**

A fixed RGB fill keeps the same color when the presentation theme changes. Leave a level unformatted or choose a scheme color to follow the theme. Check the contrast of the label against its segment after changing a fill.

Use [IDataLabelFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/idatalabelformat/) to choose which fields to show. Narrow outer segments may have space for only a short name. Try a larger chart or fewer label fields if PowerPoint hides or truncates the text.

Save as PPTX to keep the chart editable. When exporting to PDF or an image, check the result at the final size with the required fonts installed. Font substitution can change which labels fit.

## **FAQ**

**Which labels belong on the inner ring?**

The outermost parent groups (Branch1 and Branch2 here) appear at the center. Stems and leaves occupy the next two rings.

**Why does changing a parent level affect several leaves?**

A branch or stem is a shared visual segment. Its [IChartDataPointLevel](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointlevel/) can be reached through a descendant leaf, but the formatting belongs to the shared parent segment rather than only to that leaf.

**Why is a data label missing?**

First enable the required fields on the label's [IDataLabelFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/idatalabelformat/) object. Then check whether the segment has enough space. Chart dimensions, label length, font size, and the number of enabled fields all affect whether a label can be displayed.

**Can I set the exact order or coordinates of segments?**

You can control the source-row order and keep each group contiguous, but you cannot assign exact segment angles. The chart layout engine calculates them from the hierarchy, values, and available space.

**Why do colors change after the presentation theme changes?**

Theme-based fills are designed to follow the presentation palette. Apply explicit RGB colors to the levels that must remain fixed, or keep scheme colors when adapting to a new theme is preferred.

**Will custom formatting be preserved in PDF and image exports?**

Yes, supported chart fills and label settings are included during rendering. For consistent results across systems, make the required fonts available and test the final export size because label fitting is layout-dependent.

## **See Also**

- [Format treemap data points](/slides/androidjava/treemap-chart/#format-treemap-data-points)
- [Export presentation charts](/slides/androidjava/export-chart/)
- [Customize and apply presentation themes](/slides/androidjava/customize-and-apply-presentation-themes/)
