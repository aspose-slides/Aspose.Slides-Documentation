---
title: 在 Android 上管理簡報中的圖表資料系列
linktitle: 資料系列
type: docs
url: /zh-hant/androidjava/chart-series/
keywords:
- 圖表系列
- 系列重疊
- 系列顏色
- 系列名稱
- 資料點
- 工作簿儲存格
- 系列間距
- 負值
- PowerPoint
- 簡報
- Android
- Java
- Aspose.Slides
description: "了解如何在 Android 簡報中管理圖表系列、資料點、工作簿儲存格、格式設定、重疊、間距寬度和負值。"
---
## **概觀**

圖表可以將繪製的數值儲存在工作簿儲存格中，或直接作為數值字面值。 [IChartSeries](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/) 代表一組相關的數值，而每個 [IChartDataPoint](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/) 代表該系列中的一個點。 [IChartCategory](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartcategory/) 物件提供系列共用的標籤或分組值。 在使用預設資料建立的圖表中，系列名稱、類別與點值使用來自圖表工作簿的 [IChartDataCell](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatacell/) 物件。

對於一般的類別圖表，預設工作簿使用第 0 行儲存系列名稱，第 0 欄儲存類別名稱，其餘儲存格則存放系列數值。 傳遞給 [IChartDataWorkbook.getCell](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdataworkbook/#getCell-int-int-int-) 的工作表、列、欄索引皆為零基礎。 此佈局在建立預設資料圖表時很有用，但不要假設每個既有圖表都使用此佈局。 若為已載入的簡報，請在變更工作簿數值前，先檢查系列、類別與資料點所參照的儲存格。

圖表設定有三種不同的範圍：

- 系列層級設定，例如 [IChartSeries.getFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getFormat--)，提供整個系列所有點的預設外觀。
- 資料點層級設定，例如 [IChartDataPoint.getFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getFormat--)，會覆寫該點的系列外觀。
- 群組設定套用於屬於相同 [IChartSeriesGroup](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/) 的相容系列。 需要設定重疊或間隙寬度等選項時，請透過 [IChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getParentSeriesGroup--) 取得群組。

當未明確設定點或系列的填色時，圖表樣式與佈景主題會決定自動外觀。 當同時存在系列與點的格式設定時，點的格式會優先套用於該點。

![圖表系列-PowerPoint](chart-series-powerpoint.png)

對於叢集圓柱圖，請參考 [變更 3D 系列類型或長條形狀](/slides/zh-hant/androidjava/3d-chart/#change-the-3d-series-type-and-bar-shape) 如何影響第一個系列。

## **使用數值字面值設定系列值**

當系列值來源於應用程式資料或計算，且不需要工作表儲存格參照時，請使用數值字面值。 先以 [DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/androidjava/com.aspose.slides/datasourcetype/#DoubleLiterals) 呼叫 [setDataSourceTypeForValues](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#setDataSourceTypeForValues-int-)，再透過 [setAsLiteralDouble](https://reference.aspose.com/slides/androidjava/com.aspose.slides/idoublechartvalue/#setAsLiteralDouble-double-) 為每個點的 [getValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getValue--) 結果指派。

集合設定會控制該系列所有點值的來源類型。 每個點值的 [getDataSourceType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibasechartvalue/#getDataSourceType--) 方法會回報所選類型；可透過集合設定變更。 若使用 `Worksheet`，請以 [getAsCell](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isinglecellchartvalue/#getAsCell--) 取得參照的儲存格。 若使用 `DoubleLiterals`，則以 [getAsLiteralDouble](https://reference.aspose.com/slides/androidjava/com.aspose.slides/idoublechartvalue/#getAsLiteralDouble--) 或 `setAsLiteralDouble` 直接讀寫數字。

以下範例建立一個預設系列與類別的直條圖，然後將計算得到的 10、20 等值指派給第一個系列的現有點，接著儲存簡報、重新開啟並列印已儲存的值。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 300);
    IChartSeries series = chart.getChartData().getSeries().get_Item(0);

    series.getDataPoints().setDataSourceTypeForValues(DataSourceType.DoubleLiterals);
    for (int i = 0; i < series.getDataPoints().size(); i++) {
        series.getDataPoints().get_Item(i).getValue().setAsLiteralDouble((i + 1) * 10);
    }

    presentation.save("numeric_literals.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation reopenedPresentation = new Presentation("numeric_literals.pptx");
try {
    ISlide reopenedSlide = reopenedPresentation.getSlides().get_Item(0);
    IChart reopenedChart = (IChart) reopenedSlide.getShapes().get_Item(0);
    IChartSeries reopenedSeries = reopenedChart.getChartData().getSeries().get_Item(0);
    for (IChartDataPoint point : reopenedSeries.getDataPoints()) {
        System.out.println(point.getValue().getAsLiteralDouble());
    }
} finally {
    reopenedPresentation.dispose();
}
```

點值的來源類型與 [IChartData.getDataSourceType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdata/#getDataSourceType--) 分開，後者用來辨識圖表的內部或外部工作簿配置。 使用數值字面值本身不會移除嵌入的工作簿。 本例中，工作簿仍保留供類別標籤、系列名稱與其他系列使用。 如需管理工作簿，請參考 [圖表工作簿](/slides/zh-hant/androidjava/chart-workbook/)。

對於散佈圖與氣泡圖，請使用 [setDataSourceTypeForXValues](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#setDataSourceTypeForXValues-int-) 與 [setDataSourceTypeForYValues](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#setDataSourceTypeForYValues-int-) 來選擇 [getXValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getXValue--) 與 [getYValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getYValue--) 的來源。 氣泡圖亦使用 [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#setDataSourceTypeForBubbleSizes-int-) 來設定 [getBubbleSize](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getBubbleSize--) 的來源。 在指派數字前，先將每個適用的來源設為 `DoubleLiterals`，並透過該值的 `setAsLiteralDouble` 方法寫入。

## **設定圖表系列的重疊度**

[IChartSeries.getOverlap](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getOverlap--) 會回報 2D 圖表中長條或柱形的重疊比例，範圍為 -100 到 100%。 這是父系列群組設定的唯讀投影。 若要更新該群組中所有相容系列，請使用 [IChartSeriesGroup.setOverlap](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setOverlap-byte-)。 此選項僅適用於以群組方式顯示長條或柱形的圖表類型；不會影響組合圖中不相關的系列群組。

以下範例設定包含第一個系列的群組之重疊度：

```java
import com.aspose.slides.*;

final int firstSlideIndex = 0;
final int firstSeriesIndex = 0;
final byte overlapPercent = 30;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    // 新圖表包含範例系列、類別和數值。
    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    IChartSeries series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    series.getParentSeriesGroup().setOverlap(overlapPercent);

    presentation.save("series_overlap.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![系列重疊度](series_overlap.png)

## **變更系列填色**

使用 [IChartSeries.getFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getFormat--) 來設定整個系列的預設填色。 若某個點已明確設定填色，則其 [IChartDataPoint.getFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getFormat--) 會覆寫系列的填色。

以下範例為第一個系列套用實心藍色填色：

```java
import com.aspose.slides.*;
import android.graphics.Color;

final int firstSlideIndex = 0;
final int firstSeriesIndex = 0;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    IChartSeries series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    series.getFormat().getFill().setFillType(FillType.Solid);
    series.getFormat().getFill().getSolidFillColor().setColor(Color.BLUE);

    presentation.save("series_color.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![系列顏色](series_color.png)

## **變更系列名稱**

系列名稱儲存在圖表資料工作簿中，通常會顯示在圖例中。 以預設建立的叢集直條圖為例，儲存格 B1（第 0 列第 1 欄）即為第一個系列的名稱。 以下範例以具名常數將此結構寫得更清楚：

```java
import com.aspose.slides.*;

final int firstSlideIndex = 0;
final int worksheetIndex = 0;
final int seriesNameRowIndex = 0;
final int firstSeriesColumnIndex = 1;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    IChartDataWorkbook workbook = chart.getChartData().getChartDataWorkbook();
    IChartDataCell seriesNameCell = workbook.getCell(worksheetIndex, seriesNameRowIndex, firstSeriesColumnIndex);
    seriesNameCell.setValue("Revenue");

    presentation.save("series_name.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

您也可以直接更新由 [IChartSeries.getName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getName--) 參照的儲存格。 這種做法不必假設既有圖表使用特定的列與欄：

```java
import com.aspose.slides.*;

final int firstSlideIndex = 0;
final int firstSeriesIndex = 0;
final int firstNameCellIndex = 0;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    IChartSeries series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    IChartDataCell seriesNameCell = series.getName().getAsCells().get_Item(firstNameCellIndex);
    seriesNameCell.setValue("Revenue");

    presentation.save("series_name.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![系列名稱](series_name.png)

### **從多個儲存格建立系列名稱**

當產品名稱與報告期間分別存放於不同工作簿儲存格時，組合系列名稱會很實用。 例如，您可以將 B1 的 `Product A` 與 C1 的 `2026` 合併為單一系列名稱，同時保持兩個部份皆連結至來源儲存格。

使用 [IChartDataWorkbook.getCellCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdataworkbook/#getCellCollection-java.lang.String-boolean-) 取得名稱範圍，然後將該集合傳遞給 [IChartSeriesCollection.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriescollection/#add-com.aspose.slides.IChartCellCollection-int-)。 `skipHiddenCells` 參數控制是否排除隱藏儲存格：`true` 會排除，`false` 會包含。 本例使用 `false` 以包含名稱範圍內的所有儲存格。

以下範例建立一個含一個系列與兩個資料點的簡報。 B1:C1 只提供系列名稱；A2:A3 提供類別標籤；B2:B3 提供數值。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 50, 50, 620, 180);

    chart.getChartData().getSeries().clear();
    chart.getChartData().getCategories().clear();
    chart.setLegend(true);

    IChartDataWorkbook workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);

    // 這兩個儲存格提供系列名稱。
    workbook.getCell(0, 0, 1, "Product A");
    workbook.getCell(0, 0, 2, "2026");
    IChartCellCollection nameCells = workbook.getCellCollection("Sheet1!$B$1:$C$1", false);
    IChartSeries series = chart.getChartData().getSeries().add(nameCells, ChartType.ClusteredColumn);

    // 分開的儲存格提供類別與數值資料點。
    IChartDataCell northCategory = workbook.getCell(0, 1, 0, "North");
    IChartDataCell southCategory = workbook.getCell(0, 2, 0, "South");
    chart.getChartData().getCategories().add(northCategory);
    chart.getChartData().getCategories().add(southCategory);
    IChartDataCell northValue = workbook.getCell(0, 1, 1, 120);
    IChartDataCell southValue = workbook.getCell(0, 2, 1, 150);
    series.getDataPoints().addDataPointForBarSeries(northValue);
    series.getDataPoints().addDataPointForBarSeries(southValue);

    presentation.save("composite_series_name.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

最終的系列名稱為 `Product A 2026`，兩個儲存格值之間有一個空格。 圖例會將其顯示為單一條目。 結果圖如下：

![含北部與南部數值的直條圖，圖例中顯示合成系列名稱 Product A 2026](composite_series_name.png)

### **取得系列名稱的來源儲存格**

若要查詢系列名稱的來源，讀取 [IChartSeries.getName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getName--) 並檢查其 [getDataSourceType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibasechartvalue/#getDataSourceType--)。 若為 `Worksheet`，[getCellsAddressInWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/istringchartvalue/#getCellsAddressInWorkbook--) 會回傳提供名稱的儲存格位址。 此位址不包含系列的數值，亦不代表圖表的完整資料範圍。

其他來源類型則回傳空字串。 即使沒有工作表位址，系列仍可有名稱（例如字串常量）。

以下範例假設 `sample.pptx` 第一張投影片的第一個圖形是圖表。 部分系列名稱來自工作表儲存格，另一個則為字串常量。 程式會列印每個名稱、其來源類型以及（若有）工作表位址。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IChart chart = (IChart) presentation.getSlides().get_Item(0).getShapes().get_Item(0);

    for (IChartSeries series : chart.getChartData().getSeries()) {
        IStringChartValue name = series.getName();
        String address = name.getCellsAddressInWorkbook();
        int sourceType = name.getDataSourceType();
        String source = sourceType == DataSourceType.Worksheet ? "Worksheet" : "StringLiterals";

        System.out.println("Series name: " + name);
        System.out.println("Data source: " + source);
        System.out.println(address == null || address.isEmpty() ? "No worksheet address is available for this source type." : "Worksheet address: " + address);
    }
} finally {
    presentation.dispose();
}
```

## **取得自動系列填色**

[IChartSeries.getAutomaticSeriesColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getAutomaticSeriesColor--) 會回傳依系列索引與圖表樣式計算出的 Android ARGB 顏色整數。 這是未明確定義系列填色時使用的顏色。 呼叫此方法只會讀取計算出的顏色，不會設定新的填色。

以下範例列印每個預設系列的自動顏色整數：

```java
import com.aspose.slides.*;

final int firstSlideIndex = 0;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    int seriesCount = chart.getChartData().getSeries().size();
    for (int seriesIndex = 0; seriesIndex < seriesCount; seriesIndex++) {
        IChartSeries series = chart.getChartData().getSeries().get_Item(seriesIndex);
        int automaticColor = series.getAutomaticSeriesColor();
        System.out.println("Series " + seriesIndex + ": " + automaticColor);
    }
} finally {
    presentation.dispose();
}
```

具體整數值會依圖表樣式與佈景主題而異。

## **為圖表系列設定反轉填色**

對於長條、柱形與氣泡系列，[IChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#setInvertIfNegative-boolean-) 可在負值時使用不同的填色。 先將一般系列填色設為實心，啟用反轉，並透過 [IChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getInvertedSolidFillColor--) 設定負值的顏色。 負數在工作簿中仍保持不變，僅改變其顯示顏色。

以下範例以單一系列取代預設圖表資料。 工作表第 0 列為系列名稱，第 0 欄為類別名稱，第 1 欄為數值：

```java
import com.aspose.slides.*;
import android.graphics.Color;

final int firstSlideIndex = 0;
final int worksheetIndex = 0;
final int headerRowIndex = 0;
final int categoryColumnIndex = 0;
final int firstSeriesColumnIndex = 1;
final int firstDataRowIndex = 1;

String[] categoryNames = { "Category 1", "Category 2", "Category 3" };
int[] seriesValues = { -20, 50, -30 };

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);
    IChartData chartData = chart.getChartData();
    IChartDataWorkbook workbook = chartData.getChartDataWorkbook();

    chartData.getSeries().clear();
    chartData.getCategories().clear();

    IChartDataCell seriesNameCell = workbook.getCell(worksheetIndex, headerRowIndex, firstSeriesColumnIndex, "Series 1");
    int chartType = chart.getType();
    IChartSeries series = chartData.getSeries().add(seriesNameCell, chartType);

    for (int categoryIndex = 0; categoryIndex < categoryNames.length; categoryIndex++) {
        int dataRowIndex = firstDataRowIndex + categoryIndex;
        String categoryName = categoryNames[categoryIndex];
        int seriesValue = seriesValues[categoryIndex];

        IChartDataCell categoryCell = workbook.getCell(worksheetIndex, dataRowIndex, categoryColumnIndex, categoryName);
        chartData.getCategories().add(categoryCell);

        IChartDataCell valueCell = workbook.getCell(worksheetIndex, dataRowIndex, firstSeriesColumnIndex, seriesValue);
        series.getDataPoints().addDataPointForBarSeries(valueCell);
    }

    int automaticSeriesColor = series.getAutomaticSeriesColor();
    series.getFormat().getFill().setFillType(FillType.Solid);
    series.getFormat().getFill().getSolidFillColor().setColor(automaticSeriesColor);
    series.setInvertIfNegative(true);
    series.getInvertedSolidFillColor().setColor(Color.RED);

    presentation.save("inverted_solid_fill_color.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![反轉實心填色](inverted_solid_fill_color.png)

您也可以對單一資料點啟用反轉，方法是呼叫 [IChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#setInvertIfNegative-boolean-)。 以下範例在系列層面停用反轉，僅對選取的點啟用，並將該點指派為負值以便觀察效果：

```java
import com.aspose.slides.*;
import android.graphics.Color;

final int firstSlideIndex = 0;
final int firstSeriesIndex = 0;
final int targetDataPointIndex = 2;
final int negativeValue = -30;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    IChartSeries series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    int automaticSeriesColor = series.getAutomaticSeriesColor();
    series.getFormat().getFill().setFillType(FillType.Solid);
    series.getFormat().getFill().getSolidFillColor().setColor(automaticSeriesColor);
    series.getInvertedSolidFillColor().setColor(Color.RED);
    series.setInvertIfNegative(false);

    IChartDataPoint dataPoint = series.getDataPoints().get_Item(targetDataPointIndex);
    dataPoint.getValue().getAsCell().setValue(negativeValue);
    dataPoint.setInvertIfNegative(true);

    presentation.save("data_point_invert_color_if_negative.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **清除特定資料點的值**

若要讓某一個點變為空白而不移除其他點，請將其對應的工作簿儲存格設為 `null`。 以直條圖為例，繪製的數值可透過 [IChartDataPoint.getValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#getValue--) 取得。 資料點仍保留在相同的類別位置，圖表會依其空白值設定將其視為空白。

以下範例只清除第一個系列的第二個點：

```java
import com.aspose.slides.*;

final int firstSlideIndex = 0;
final int firstSeriesIndex = 0;
final int targetDataPointIndex = 1;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

    IChartSeries series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    IChartDataPoint dataPoint = series.getDataPoints().get_Item(targetDataPointIndex);
    dataPoint.getValue().getAsCell().setValue(null);

    presentation.save("clear_data_point_value.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

散佈圖使用分別的 X 與 Y 儲存格，氣泡圖亦使用大小儲存格。 只需清除欲移除的那個儲存格。 請勿在想保留其他點時呼叫 [IChartDataPointCollection.clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#clear--)，因為該方法會移除整個系列的所有資料點。

## **控制空白儲存格的顯示方式**

隱藏且含有數值的儲存格屬於另一種情況，與空白儲存格不同。 若要包含或排除隱藏工作表列與欄的資料，請參考 [從隱藏列與欄中包含資料](/slides/zh-hant/androidjava/chart-workbook/#include-data-from-hidden-rows-and-columns)。

空白工作簿儲存格代表遺失的資料；包含 `0` 的儲存格則代表已知的數值。 呼叫 [IChartDataCell.setValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatacell/#setValue-java.lang.Object-) 並傳入 `null` 即可讓儲存格變為空白。 數值零不會因空白儲存格設定而改變。

使用 [IChart.setDisplayBlanksAs](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichart/#setDisplayBlanksAs-int-) 來選擇圖表如何顯示空白儲存格。 此設定套用於整個圖表，會改變空白點的繪製方式，而不會在工作簿儲存格中填入零或插值。

以下自包含範例建立一個含單一系列的折線圖，清除第 3 天的值，並以每種模式分別儲存同一張圖表。 不需要輸入檔案。 [IChartDataWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdataworkbook/) 使用第 0 工作表，第 0 欄作為類別標籤，第 1 欄作為數值；第 0 列保存系列名稱。 最終資料為 `10, 20, empty, 30, 40`。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.LineWithMarkers, 40, 40, 640, 400);
    IChartData chartData = chart.getChartData();
    IChartDataWorkbook workbook = chartData.getChartDataWorkbook();

    chartData.getSeries().clear();
    chartData.getCategories().clear();

    IChartDataCell seriesNameCell = workbook.getCell(0, 0, 1, "Measurements");
    IChartSeries series = chartData.getSeries().add(seriesNameCell, chart.getType());
    int[] values = { 10, 20, 25, 30, 40 };

    for (int i = 0; i < values.length; i++) {
        IChartDataCell categoryCell = workbook.getCell(0, i + 1, 0, "Day " + (i + 1));
        chartData.getCategories().add(categoryCell);
        IChartDataCell valueCell = workbook.getCell(0, i + 1, 1, values[i]);
        series.getDataPoints().addDataPointForLineSeries(valueCell);
    }

    // 將第 3 天真正留空，同時保留其類別和資料點。
    workbook.getCell(0, 3, 1).setValue(null);

    int[] modes = { DisplayBlanksAsType.Gap, DisplayBlanksAsType.Zero, DisplayBlanksAsType.Span };
    String[] modeNames = { "Gap", "Zero", "Span" };
    for (int i = 0; i < modes.length; i++) {
        chart.setDisplayBlanksAs(modes[i]);
        presentation.save("empty_cells_" + modeNames[i] + ".pptx", SaveFormat.Pptx);
    }
} finally {
    presentation.dispose();
}
```

每個輸出檔案會在儲存前記錄所使用的模式：`empty_cells_Gap.pptx`、`empty_cells_Zero.pptx`、`empty_cells_Span.pptx`。 若只想產生單一版本，請在儲存前設定所需模式，僅儲存一次簡報即可。

下圖比較了三個檔案的相同資料。 第 3 天在工作簿中皆為空白：

![折線圖的空白顯示比較：Gap 在第 3 天斷線，Zero 將線條降至零，Span 將第 2 天與第 4 天相連。](display_blanks_as.png)

可見效果取決於圖表類型。 折線圖最能清楚比較三種模式。 長條圖與柱形圖因缺少連接線，`Span` 無法產生如上圖所示的連接段落；缺失的柱形與零高柱形看起來也會相似。 同樣地，僅有標記的散佈圖亦無連線。 不要期望所有圖表類型都會得到三種截然不同的結果；請依您使用的圖表類型檢查實際輸出。

## **設定系列間距寬度**

間距寬度是相鄰長條或柱形叢集之間的間隔，表達為長條或柱形寬度的百分比。 與重疊度相似，間距屬於父系列群組而非單一系列。 只需對群組呼叫一次 [IChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setGapWidth-int-)。 值越大，叢集之間的空間越寬；值越小則叢集更緊密。

以下範例變更間距寬度，並僅儲存最終的簡報：

```java
import com.aspose.slides.*;

final int firstSlideIndex = 0;
final int firstSeriesIndex = 0;
final int gapWidthPercent = 30;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(firstSlideIndex);

    IChart chart = slide.getShapes().addChart(ChartType.StackedColumn, 20, 20, 500, 200);

    IChartSeries series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    series.getParentSeriesGroup().setGapWidth(gapWidthPercent);

    presentation.save("gap_width_30.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![間距寬度](gap_width.png)

## **顯示或隱藏系列線條**

系列線條在圖表中視覺上連接相關的部份。 於支援的堆疊長條與堆疊圓餅圖中，使用 [IChartSeriesGroup.setSeriesLines](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setSeriesLines-boolean-) 來顯示或隱藏它們。 在二維堆疊長條與柱形圖中，線條會跨類別連接相應的堆疊邊界。 在「圓餅的圓餅」與「長條的圓餅」圖表中，線條會將主圖與次圖連接。本設定並非針對其他圖表類型的通用連接器。

請透過 [IChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getParentSeriesGroup--) 取得群組。 設定會套用於該群組中的所有系列。 [IChartSeries.hasSeriesLines](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#hasSeriesLines--) 為唯讀屬性，反映父群組的設定；若要變更，請呼叫群組的設定子程式。

以下範例建立一個使用預設資料的 [PieOfPie](https://reference.aspose.com/slides/androidjava/com.aspose.slides/charttype/#PieOfPie) 圖表，分別儲存啟用與停用系列線條的兩個簡報以作比較。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IChart chart = slide.getShapes().addChart(ChartType.PieOfPie, 50, 50, 600, 400);
    IChartSeries series = chart.getChartData().getSeries().get_Item(0);
    IChartSeriesGroup seriesGroup = series.getParentSeriesGroup();

    seriesGroup.setSeriesLines(true);
    presentation.save("series_lines_enabled.pptx", SaveFormat.Pptx);

    seriesGroup.setSeriesLines(false);
    presentation.save("series_lines_disabled.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 系列線條已啟用 | 系列線條已停用 |
| --- | --- |
| ![啟用系列線條的 Pie of Pie 圖表](series_lines_enabled.png) | ![停用系列線條的 Pie of Pie 圖表](series_lines_disabled.png) |
| 兩條線條將主圓餅與次圓餅連接起來。 | 兩個圓餅仍然可見，但連接線被隱藏。 |

系列線條不同於資料標籤引線（將標籤連接到資料點）、格線（標示坐標軸間隔），以及折線圖中的線條（表示資料值）。 此設定不會控制上述元素。

## **常見問題**

**哪些圖表類型支援資料系列？**

所有由 [ChartType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/charttype/) 列舉的圖表類型都使用圖表資料，但其系列並非全部具有相同的值結構或設定。例如，類別圖使用類別與值，散佈圖使用 X 與 Y 值，氣泡圖則額外使用氣泡大小。 請使用與系列類型相符的資料點建立方法。 像重疊度與間距寬度此類選項僅適用於相容的長條或柱形群組。

**什麼是圖表系列群組？**

[IChartSeriesGroup](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/) 包含共享群組層級繪製設定的相容系列。 組合圖可能包含多個群組，因此透過某一系列取得的群組設定不一定會影響圖表中所有系列。

**新建立的圖表會有預設資料嗎？**

會。 預設情況下，[IShapeCollection.addChart](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addChart-int-float-float-float-float-) 會建立範例系列、類別與數值。 您可以編輯這些儲存格，或在加入完全自訂的資料集前先清除系列與類別集合。 亦可使用其他載入方式建立不含預設資料的圖表。

**圖表物件如何與工作簿儲存格連結？**

系列名稱、類別標籤與資料點數值皆參照 [IChartDataWorkbook](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdataworkbook/) 中的儲存格。 變更參照的儲存格會即時更新相應的圖表元素。 建立自訂資料時，請保持類別列與系列值列對齊，以確保每個點繪製於正確的類別下。

**如何只清除單一點而非整個系列？**

將相關的數值儲存格設為 `null`，即可保留點的類別位置並將其視為空白點。 僅在確實要移除該系列所有點時，才使用 [IChartDataPointCollection.clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapointcollection/#clear--)；否則會刪除整個系列的所有資料點。

**空白點會如何顯示？**

結果取決於圖表類型以及透過 [IChart.setDisplayBlanksAs](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichart/#setDisplayBlanksAs-int-) 設定的顯示方式。 支援的圖表可以將空白顯示為間隙、零值或連接相鄰點。 請選擇符合簡報中遺失資料意義的設定。 完整範例與視覺比較請參考 [控制空白儲存格的顯示方式](#control-the-display-of-empty-cells)。

**負值的格式如何設定？**

對於支援的長條、柱形與氣泡系列，呼叫 [IChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#setInvertIfNegative-boolean-)，並設定由 [IChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseries/#getInvertedSolidFillColor--) 取得的顏色。 可使用 [IChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartdatapoint/#setInvertIfNegative-boolean-) 為個別點覆寫此行為。 這些方法影響的是格式，而非儲存的數值。

**當系列與點同時設定格式時，哪個會生效？**

明確的資料點格式會優先套用於該點。 其他點則使用明確的系列格式，或在系列未定義格式時使用自動圖表樣式與佈景主題。 群組設定（如重疊度與間距寬度）屬於版面配置，並非點層級的格式覆寫。

**圖表可以包含多少系列？是否有限制？**

Aspose.Slides 本身沒有固定的系列數量上限。 實務上受限於簡報檔案大小、可用記憶體、渲染時間以及圖表可讀性等因素。

**當柱形或長條過於接近或過於分離時，該怎麼調整？**

對相應的父系列群組呼叫 [IChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ichartseriesgroup/#setGapWidth-int-)。 增大數值可擴大叢集之間的間距，減少數值則使叢集更緊密。