---
title: 使用 JavaScript 於簡報中管理圖表資料系列
linktitle: 資料系列
type: docs
url: /zh-hant/nodejs-java/chart-series/
keywords:
- 圖表系列
- 系列重疊
- 系列顏色
- 系列名稱
- 資料點
- 活頁簿儲存格
- 系列間隙
- 負值
- PowerPoint
- 簡報
- Node.js
- JavaScript
- Aspose.Slides
description: "了解如何使用 JavaScript 在簡報中管理圖表系列、資料點、活頁簿儲存格、格式設定、重疊、間隙寬度以及負值。"
---
## **概述**

圖表可以將繪製的值儲存在活頁簿儲存格中，或直接作為數值文字。[ChartSeries](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/) 代表一組相關的值，而每個 [ChartDataPoint](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/) 代表該系列中的一個點。[ChartCategory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartcategory/) 物件提供系列共用的標籤或分組值。在使用預設資料建立的圖表中，系列名稱、類別和點值使用來自圖表活頁簿的 [ChartDataCell](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatacell/) 物件。

對於一般的類別圖表，預設活頁簿使用第 0 列存放系列名稱，第 0 欄存放類別名稱，剩餘儲存格則存放系列值。傳遞給 [ChartDataWorkbook.getCell](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdataworkbook/#getCell) 的工作表、列與欄索引採用零基索引。此布局在建立使用預設資料的圖表時很有用，但不要假設所有現有圖表皆使用此方式。對於已載入的簡報，請在變更活頁簿值之前，先檢查系列、類別和資料點所參照的儲存格。

圖表設定具有三種不同的範圍：

- 系列層級的設定，例如 [ChartSeries.getFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getFormat)，提供單一系列中所有點的預設外觀。
- 資料點層級的設定，例如 [ChartDataPoint.getFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getFormat)，會覆寫該點的系列外觀。
- 群組設定套用於屬於相同 [ChartSeriesGroup](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/) 的相容系列。當需要設定重疊或間隙寬度等選項時，透過 [ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getParentSeriesGroup) 取得群組。

當未設定明確的點或系列填色時，圖表樣式與主題會決定自動外觀。當同時存在系列與點的格式設定時，點的格式會優先於該點。

![chart-series-powerpoint](chart-series-powerpoint.png)

對於群聚圓柱圖，請參閱[changing the 3D series type or bar shape](/slides/zh-hant/nodejs-java/3d-chart/#change-the-3d-series-type-and-bar-shape)如何影響第一系列。

## **使用數值文字設定系列值**

當系列值來自應用程式資料或計算且不需要工作表儲存格參照時，請使用數值文字。先呼叫 [setDataSourceTypeForValues](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues) 並傳入 [DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/nodejs-java/aspose.slides/datasourcetype/)，再透過 [setAsLiteralDouble](https://reference.aspose.com/slides/nodejs-java/aspose.slides/doublechartvalue/#setAsLiteralDouble) 為每個點的 [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getValue) 結果指派值。

此集合設定會控制該系列中所有點值的來源類型。每個點值的 [getDataSourceType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/basechartvalue/#getDataSourceType) 方法會回報所選類型；可透過集合設定變更。若使用 `Worksheet`，請使用 [getAsCell](https://reference.aspose.com/slides/nodejs-java/aspose.slides/doublechartvalue/#getAsCell) 取得參照的儲存格。若使用 `DoubleLiterals`，則使用 [getAsLiteralDouble](https://reference.aspose.com/slides/nodejs-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) 或 `setAsLiteralDouble` 直接讀寫數字。

以下範例建立一個具有預設系列與類別的直條圖，然後將計算得到的 10、20 等值指派給其第一系列的現有點。它會儲存簡報、重新開啟，並列印儲存的值。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 300);
    const series = chart.getChartData().getSeries().get_Item(0);

    series.getDataPoints().setDataSourceTypeForValues(aspose.slides.DataSourceType.DoubleLiterals);
    for (let i = 0; i < series.getDataPoints().size(); i++) {
        series.getDataPoints().get_Item(i).getValue().setAsLiteralDouble((i + 1) * 10);
    }

    presentation.save("numeric_literals.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

const reopenedPresentation = new aspose.slides.Presentation("numeric_literals.pptx");
try {
    const reopenedSlide = reopenedPresentation.getSlides().get_Item(0);
    const reopenedChart = reopenedSlide.getShapes().get_Item(0);
    const reopenedSeries = reopenedChart.getChartData().getSeries().get_Item(0);
    for (let i = 0; i < reopenedSeries.getDataPoints().size(); i++) {
        const point = reopenedSeries.getDataPoints().get_Item(i);
        console.log(point.getValue().getAsLiteralDouble());
    }
} finally {
    reopenedPresentation.dispose();
}
```

點值來源類型與 [ChartData.getDataSourceType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdata/#getDataSourceType) 分開，後者識別圖表的內部或外部活頁簿設定。使用數值文字本身不會移除內嵌活頁簿。在此範例中，活頁簿仍用於類別標籤、系列名稱以及其他系列。請參閱[Chart Workbook](/slides/zh-hant/nodejs-java/chart-workbook/) 以了解活頁簿管理。

對於散佈圖與泡泡圖，請分別使用 [setDataSourceTypeForXValues](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) 與 [setDataSourceTypeForYValues](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) 來選擇 [getXValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getXValue) 與 [getYValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getYValue) 的來源。泡泡圖亦使用 [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) 來設定 [getBubbleSize](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getBubbleSize)。在指派數字之前，請將每個相關的來源設定為 `DoubleLiterals`，並透過該值的 `setAsLiteralDouble` 方法寫入。

## **設定圖表系列重疊**

[ChartSeries.getOverlap](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getOverlap) 會回報 2D 圖表中條形或直條的重疊程度，範圍從 -100 到 100 百分比。它是父系列群組設定的唯讀投影。使用 [ChartSeriesGroup.setOverlap](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/#setOverlap) 可更新該群組中所有相容的系列。此選項適用於顯示分組條形或直條的圖表類型；不會影響組合圖中不相關的系列群組。

以下範例設定包含第一系列的群組的重疊：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const firstSlideIndex = 0;
const firstSeriesIndex = 0;
const overlapPercent = java.newByte(30);

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    // 新圖表包含示例系列、類別和數值。
    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    series.getParentSeriesGroup().setOverlap(overlapPercent);

    presentation.save("series_overlap.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![The series overlap](series_overlap.png)

## **變更系列填色**

使用 [ChartSeries.getFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getFormat) 為整個系列設定預設填色。如果某個點已明確設定填色，其 [ChartDataPoint.getFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getFormat) 會覆寫該系列的填色。

以下範例對第一系列套用實心藍色填色：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const firstSlideIndex = 0;
const firstSeriesIndex = 0;
const solidFillType = java.newByte(aspose.slides.FillType.Solid);
const blueColor = java.getStaticFieldValue("java.awt.Color", "BLUE");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    series.getFormat().getFill().setFillType(solidFillType);
    series.getFormat().getFill().getSolidFillColor().setColor(blueColor);

    presentation.save("series_color.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![The color of the series](series_color.png)

## **變更系列名稱**

系列名稱儲存在圖表資料活頁簿中，通常顯示於圖例。在預設為群聚直條圖建立的活頁簿中，儲存格 B1 位於第 0 列第 1 欄，內含第一系列的名稱。以下範例中的具名常數明確說明了此結構：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const firstSlideIndex = 0;
const worksheetIndex = 0;
const seriesNameRowIndex = 0;
const firstSeriesColumnIndex = 1;

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const workbook = chart.getChartData().getChartDataWorkbook();
    const seriesNameCell = workbook.getCell(worksheetIndex, seriesNameRowIndex, firstSeriesColumnIndex);
    seriesNameCell.setValue("Revenue");

    presentation.save("series_name.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

您也可以直接更新由 [ChartSeries.getName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getName) 參照的儲存格。此作法避免假設現有圖表中的特定列與欄：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const firstSlideIndex = 0;
const firstSeriesIndex = 0;
const firstNameCellIndex = 0;

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    const seriesNameCell = series.getName().getAsCells().get_Item(firstNameCellIndex);
    seriesNameCell.setValue("Revenue");

    presentation.save("series_name.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![The series name](series_name.png)

### **從多個儲存格建立具名稱的系列**

當產品名稱與報告期間分別儲存在不同活頁簿儲存格時，合成系列名稱非常實用。例如，您可以將 B1 的 `Product A` 與 C1 的 `2026` 結合為單一系列名稱，同時保留兩個部分與來源儲存格的連結。

使用 [ChartDataWorkbook.getCellCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdataworkbook/#getCellCollection) 取得名稱範圍，然後將該集合傳遞給 [ChartSeriesCollection.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriescollection/#add)。`skipHiddenCells` 參數控制是否包含隱藏儲存格：`true` 會排除，`false` 會包含。本例使用 `false` 以包含名稱範圍內的所有儲存格。

以下範例建立一個包含一個系列與兩個資料點的簡報。儲存格 B1:C1 只提供系列名稱；A2:A3 提供類別標籤，B2:B3 提供數值。

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 50, 50, 620, 180);

    chart.getChartData().getSeries().clear();
    chart.getChartData().getCategories().clear();
    chart.setLegend(true);

    const workbook = chart.getChartData().getChartDataWorkbook();
    workbook.clear(0);

    // 這兩個儲存格提供系列名稱。
    workbook.getCell(0, 0, 1, "Product A");
    workbook.getCell(0, 0, 2, "2026");
    const nameCells = workbook.getCellCollection("Sheet1!$B$1:$C$1", false);
    const series = chart.getChartData().getSeries().add(nameCells, aspose.slides.ChartType.ClusteredColumn);

    // 分別的儲存格提供類別和數值資料點。
    const northCategory = workbook.getCell(0, 1, 0, "North");
    const southCategory = workbook.getCell(0, 2, 0, "South");
    chart.getChartData().getCategories().add(northCategory);
    chart.getChartData().getCategories().add(southCategory);
    const northValue = workbook.getCell(0, 1, 1, 120);
    const southValue = workbook.getCell(0, 2, 1, 150);
    series.getDataPoints().addDataPointForBarSeries(northValue);
    series.getDataPoints().addDataPointForBarSeries(southValue);

    presentation.save("composite_series_name.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

最終的系列名稱為 `Product A 2026`，兩個儲存格值之間有一個空格。圖例會將其顯示為同一條目。以下圖示結果：

![Column chart with North and South values and the composite series name Product A 2026 in the legend](composite_series_name.png)

### **取得系列名稱的來源儲存格**

若要找出系列名稱的來源，請讀取 [ChartSeries.getName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getName) 並檢查其 [getDataSourceType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/basechartvalue/#getDataSourceType)。對於 `Worksheet`，[getCellsAddressInWorkbook](https://reference.aspose.com/slides/nodejs-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) 會回傳提供名稱的儲存格位址。此位址不包含系列的數值，亦不代表圖表完整的資料範圍。

對於其他來源類型，該方法會回傳空字串。即使沒有工作表位址，系列仍可擁有名稱，例如字串文字。

以下範例假設 `sample.pptx` 第一張投影片的第一個形狀是圖表。部分系列名稱來自工作表儲存格，另一個是字串文字。範例會列印每個名稱、其來源類型，以及（如果有）工作表位址。

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("sample.pptx");
try {
    const chart = presentation.getSlides().get_Item(0).getShapes().get_Item(0);
    const seriesCollection = chart.getChartData().getSeries();

    for (let i = 0; i < seriesCollection.size(); i++) {
        const series = seriesCollection.get_Item(i);
        const name = series.getName();
        const address = name.getCellsAddressInWorkbook();
        const sourceType = name.getDataSourceType();
        const source = sourceType === aspose.slides.DataSourceType.Worksheet ? "Worksheet" : "StringLiterals";

        console.log("Series name: " + name.toString());
        console.log("Data source: " + source);
        console.log(!address ? "No worksheet address is available for this source type." : "Worksheet address: " + address);
    }
} finally {
    presentation.dispose();
}
```

## **取得自動系列填色**

[ChartSeries.getAutomaticSeriesColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getAutomaticSeriesColor) 會回傳依系列索引與圖表樣式計算出的顏色。這是未明確定義系列填色時使用的顏色。呼叫此方法只會讀取計算出的顏色，並不會指派新填色。

以下範例列印每個預設系列的自動顏色：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const firstSlideIndex = 0;

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const seriesCount = chart.getChartData().getSeries().size();
    for (let seriesIndex = 0; seriesIndex < seriesCount; seriesIndex++) {
        const series = chart.getChartData().getSeries().get_Item(seriesIndex);
        const automaticColor = series.getAutomaticSeriesColor();
        const automaticColorText = automaticColor.toString();
        console.log("Series " + seriesIndex + ": " + automaticColorText);
    }
} finally {
    presentation.dispose();
}
```

預設圖表樣式的範例輸出：

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

實際顏色會依圖表樣式與主題而異。

## **為圖表系列設定負值倒轉填色**

對於條形、直條與泡泡系列，[ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#setInvertIfNegative) 可在負值時顯示不同的填色。先將系列的常規填色設為實心，啟用倒轉，並透過 [ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getInvertedSolidFillColor) 指定負值的顏色。負數在活頁簿中保持不變，僅改變其顯示顏色。

以下範例以單一系列取代預設圖表資料。工作表第 0 列為系列名稱，第 0 欄為類別名稱，第 1 欄為數值：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const firstSlideIndex = 0;
const worksheetIndex = 0;
const headerRowIndex = 0;
const categoryColumnIndex = 0;
const firstSeriesColumnIndex = 1;
const firstDataRowIndex = 1;
const solidFillType = java.newByte(aspose.slides.FillType.Solid);
const redColor = java.getStaticFieldValue("java.awt.Color", "RED");

const categoryNames = ["Category 1", "Category 2", "Category 3"];
const seriesValues = [-20, 50, -30];

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);
    const chartData = chart.getChartData();
    const workbook = chartData.getChartDataWorkbook();

    chartData.getSeries().clear();
    chartData.getCategories().clear();

    const seriesNameCell = workbook.getCell(worksheetIndex, headerRowIndex, firstSeriesColumnIndex, "Series 1");
    const chartType = chart.getType();
    const series = chartData.getSeries().add(seriesNameCell, chartType);

    for (let categoryIndex = 0; categoryIndex < categoryNames.length; categoryIndex++) {
        const dataRowIndex = firstDataRowIndex + categoryIndex;
        const categoryName = categoryNames[categoryIndex];
        const seriesValue = seriesValues[categoryIndex];

        const categoryCell = workbook.getCell(worksheetIndex, dataRowIndex, categoryColumnIndex, categoryName);
        chartData.getCategories().add(categoryCell);

        const valueCell = workbook.getCell(worksheetIndex, dataRowIndex, firstSeriesColumnIndex, seriesValue);
        series.getDataPoints().addDataPointForBarSeries(valueCell);
    }

    const automaticSeriesColor = series.getAutomaticSeriesColor();
    series.getFormat().getFill().setFillType(solidFillType);
    series.getFormat().getFill().getSolidFillColor().setColor(automaticSeriesColor);
    series.setInvertIfNegative(true);
    series.getInvertedSolidFillColor().setColor(redColor);

    presentation.save("inverted_solid_fill_color.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![The inverted solid fill color](inverted_solid_fill_color.png)

您也可以透過 [ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#setInvertIfNegative) 為單一點啟用倒轉。以下範例在系列上停用倒轉，僅為選取的點啟用，同時為該點指派負值以顯示效果：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const firstSlideIndex = 0;
const firstSeriesIndex = 0;
const targetDataPointIndex = 2;
const negativeValue = -30;
const solidFillType = java.newByte(aspose.slides.FillType.Solid);
const redColor = java.getStaticFieldValue("java.awt.Color", "RED");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    const automaticSeriesColor = series.getAutomaticSeriesColor();
    series.getFormat().getFill().setFillType(solidFillType);
    series.getFormat().getFill().getSolidFillColor().setColor(automaticSeriesColor);
    series.getInvertedSolidFillColor().setColor(redColor);
    series.setInvertIfNegative(false);

    const dataPoint = series.getDataPoints().get_Item(targetDataPointIndex);
    dataPoint.getValue().getAsCell().setValue(negativeValue);
    dataPoint.setInvertIfNegative(true);

    presentation.save("data_point_invert_color_if_negative.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **清除特定資料點的值**

若要讓單一點變為空白而不移除其他點，請將其背後的活頁簿儲存格設為 `null`。對於直條圖，繪製值可透過 [ChartDataPoint.getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#getValue) 取得。資料點仍保留於相同類別位置，但圖表會依其空白值設定將其視為空白。

以下範例僅清除第一系列的第二個點：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const firstSlideIndex = 0;
const firstSeriesIndex = 0;
const targetDataPointIndex = 1;

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.ClusteredColumn, 20, 20, 500, 200);

    const series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    const dataPoint = series.getDataPoints().get_Item(targetDataPointIndex);
    dataPoint.getValue().getAsCell().setValue(null);

    presentation.save("clear_data_point_value.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

散佈圖使用分別的 X 與 Y 儲存格，泡泡圖亦使用大小儲存格。僅清除您欲移除之值所對應的儲存格。若想保留其他點，請勿呼叫 [ChartDataPointCollection.clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#clear)，因為該方法會移除該系列所有資料點。

## **控制空儲存格的顯示方式**

包含值的隱藏儲存格屬於與空儲存格不同的情況。若要包含或排除隱藏工作表列與欄的資料，請參閱[Include Data from Hidden Rows and Columns](/slides/zh-hant/nodejs-java/chart-workbook/#include-data-from-hidden-rows-and-columns)。

空的活頁簿儲存格代表遺失的資料；含有 `0` 的儲存格代表已知的數值。呼叫 [ChartDataCell.setValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatacell/#setValue) 並傳入 `null` 可將儲存格設為空白。數值 0 無論在何種空白儲存格設定下都仍保持為 0。

使用 [Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chart/#setDisplayBlanksAs) 以選擇圖表如何呈現空儲存格。此設定套用於整個圖表，會改變空白的繪製方式，但不會將空白的活頁簿儲存格以 0 或插值填入。

以下自行完備的範例建立一個單系列折線圖，清除第 3 天的值，並以每種模式分別儲存同一圖表。此範例不需要輸入檔案。[ChartDataWorkbook](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdataworkbook/) 使用第 0 工作表，欄 0 為類別標籤，欄 1 為數值；列 0 保存系列名稱。最終資料為 `10, 20, empty, 30, 40`。

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.LineWithMarkers, 40, 40, 640, 400);
    const chartData = chart.getChartData();
    const workbook = chartData.getChartDataWorkbook();

    chartData.getSeries().clear();
    chartData.getCategories().clear();

    const seriesNameCell = workbook.getCell(0, 0, 1, "Measurements");
    const series = chartData.getSeries().add(seriesNameCell, chart.getType());
    const values = [10, 20, 25, 30, 40];

    for (let i = 0; i < values.length; i++) {
        const categoryCell = workbook.getCell(0, i + 1, 0, "Day " + (i + 1));
        chartData.getCategories().add(categoryCell);
        const valueCell = workbook.getCell(0, i + 1, 1, values[i]);
        series.getDataPoints().addDataPointForLineSeries(valueCell);
    }

    // 將第 3 天真正留空，同時保留其類別和資料點。
    workbook.getCell(0, 3, 1).setValue(null);

    const modes = [aspose.slides.DisplayBlanksAsType.Gap, aspose.slides.DisplayBlanksAsType.Zero, aspose.slides.DisplayBlanksAsType.Span];
    const modeNames = ["Gap", "Zero", "Span"];
    for (let i = 0; i < modes.length; i++) {
        chart.setDisplayBlanksAs(modes[i]);
        presentation.save("empty_cells_" + modeNames[i] + ".pptx", aspose.slides.SaveFormat.Pptx);
    }
} finally {
    presentation.dispose();
}
```

每個輸出檔案會在儲存前記錄所使用的模式：`empty_cells_Gap.pptx`、`empty_cells_Zero.pptx`、`empty_cells_Span.pptx`。若只需一個版本，請在儲存簡報前指定所需模式，然後一次儲存即可，無需遍歷所有模式。

下表比較了三個檔案中的相同資料。第 3 天在活頁簿中皆為空白：

![Line charts with identical data: Gap breaks the line at Day 3, Zero drops the line to zero, and Span connects Day 2 to Day 4.](display_blanks_as.png)

可見效果取決於圖表類型。折線圖最易於比較三種模式。條形與直條圖因缺少連接線而無法呈現 `Span` 產生的連接段落；缺少的欄位與零高度欄位在外觀上也可能相似。類似地，僅有標記的散佈圖也不會有連接線。不要期待每種圖表類型都有三種明顯不同的結果，請檢查您使用的圖表類型的輸出。

## **設定系列間隙寬度**

間隙寬度是相鄰條形或直條叢集之間的空間，表示為條形或直條寬度的百分比。與重疊相同，它屬於父系列群組，而非單一系列。對群組呼叫一次 [ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/#setGapWidth) 即可。較大的值會在叢集之間產生更多空間，較小的值則使它們更緊密。

以下範例變更間隙寬度並僅儲存最終簡報：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const firstSlideIndex = 0;
const firstSeriesIndex = 0;
const gapWidthPercent = 30;

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(firstSlideIndex);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.StackedColumn, 20, 20, 500, 200);

    const series = chart.getChartData().getSeries().get_Item(firstSeriesIndex);
    series.getParentSeriesGroup().setGapWidth(gapWidthPercent);

    presentation.save("gap_width_30.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

結果：

![The gap width](gap_width.png)

## **顯示或隱藏系列線條**

系列線條在圖表中視覺上連接相關部分。使用 [ChartSeriesGroup.setSeriesLines](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/#setSeriesLines) 可在受支援的堆疊條形與 Pie of Pie 圖表中顯示或隱藏它們。在二維堆疊條形與直條圖中，它們連接跨類別的對應堆疊邊界。在 Pie of Pie 與 Bar of Pie 圖表中，則連接主圖與次圖。此設定不適用於其他圖表類型作為一般連接器。

透過 [ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getParentSeriesGroup) 取得群組。設定會套用到該群組中的每個系列。[ChartSeries.hasSeriesLines](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#hasSeriesLines) 為唯讀屬性，反映父群組的設定；請呼叫群組的 setter 以更新。

以下範例建立一個具有預設資料的 [PieOfPie](https://reference.aspose.com/slides/nodejs-java/aspose.slides/charttype/) 圖表，分別儲存啟用與停用系列線條的兩個簡報以作比較。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const chart = slide.getShapes().addChart(aspose.slides.ChartType.PieOfPie, 50, 50, 600, 400);
    const series = chart.getChartData().getSeries().get_Item(0);
    const seriesGroup = series.getParentSeriesGroup();

    seriesGroup.setSeriesLines(true);
    presentation.save("series_lines_enabled.pptx", aspose.slides.SaveFormat.Pptx);

    seriesGroup.setSeriesLines(false);
    presentation.save("series_lines_disabled.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 系列線條已啟用 | 系列線條已停用 |
| --- | --- |
| ![Pie of Pie chart with series lines enabled](series_lines_enabled.png) | ![Pie of Pie chart with series lines disabled](series_lines_disabled.png) |
| 兩條線條連接主圓餅與次圓餅。 | 兩個圓餅仍可見，但連接線被隱藏。 |

系列線條不同於資料標籤的連接線（連接標籤與資料點）、格線（標示座標軸間隔）以及折線圖中的線條（表示資料值）。此設定不會控制上述元素。

## **常見問題**

**哪些圖表類型支援資料系列？**

所有由 [ChartType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/charttype/) 列舉的圖表類型皆使用圖表資料，但其系列並非全部具有相同的值結構或設定。例如，類別圖使用類別與數值，散佈圖使用 X 與 Y 值，泡泡圖則額外使用泡泡大小。請使用與系列類型相符的資料點建立方法。重疊與間隙寬度等選項僅適用於相容的條形或直條群組。

**什麼是圖表系列群組？**

[ChartSeriesGroup](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/) 包含共享群組層級繪圖設定的相容系列。組合圖可能包含多個群組，因此透過單一系列取得的群組設定不一定會變更圖表中所有系列。

**新建立的圖表會包含預設資料嗎？**

會。預設情況下，[ShapeCollection.addChart](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addChart) 會建立範例系列、類別與數值。您可以編輯這些儲存格，或在加入完全自訂的資料集之前先清除系列與類別集合。亦可使用其他重載建立不含預設資料的圖表。

**圖表物件如何與活頁簿儲存格連結？**

系列名稱、類別標籤與資料點值會參照 [ChartDataWorkbook](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdataworkbook/) 中的儲存格。變更參照的儲存格會更新對應的圖表元素。建立自訂資料時，請確保類別列與系列值列對齊，使每個點皆在預期的類別下繪製。

**如何只清除單一點而不是整個系列？**

將相關的值儲存格設定為 `null`，即可保留該點的類別位置作為空點。僅在您確實想移除該系列所有點時，才使用 [ChartDataPointCollection.clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapointcollection/#clear)。

**空點會如何顯示？**

顯示結果取決於圖表類型以及透過 [Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chart/#setDisplayBlanksAs) 設定的值。受支援的圖表可將空白顯示為間隙、零值，或連接相鄰點。請選擇符合簡報中遺失資料意涵的設定。詳情請參閱[Control the Display of Empty Cells](#control-the-display-of-empty-cells) 完整範例與視覺比較。

**負值的格式如何設定？**

對於受支援的條形、直條與泡泡系列，呼叫 [ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#setInvertIfNegative) 並設定由 [ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseries/#getInvertedSolidFillColor) 取得的顏色。您也可以透過 [ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartdatapoint/#setInvertIfNegative) 為個別點覆寫此行為。這些方法影響格式，而非儲存的數值。

**當系列與點同時設定格式時，哪個會生效？**

明確的資料點格式會優先套用於該點。其他點仍會使用明確的系列格式，或在系列格式未定義時使用自動圖表樣式與主題。群組設定如重疊與間隙寬度屬於版面配置，並非點層級的格式覆寫。

**圖表能容納多少個系列？有沒有上限？**

Aspose.Slides 沒有單獨的固定系列數上限。實務上，簡報檔案的限制、可用記憶體、渲染時間與圖表可讀性會決定實用的上限。

**當欄位太靠近或太遠時該怎麼調整？**

呼叫適當父系列群組的 [ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/chartseriesgroup/#setGapWidth)。增大數值會擴大叢集之間的間距，減小則使叢集更靠近。