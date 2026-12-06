---
title: 在 PHP 中管理簡報的圖表資料系列
linktitle: 資料系列
type: docs
url: /zh-hant/php-java/chart-series/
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
- PHP
- Aspose.Slides
description: "了解如何使用 PHP 在簡報中管理圖表系列、資料點、工作簿儲存格、格式設定、重疊、間距寬度和負值。"
---
## **概觀**

圖表可以將其繪製的值儲存在工作簿儲存格中，或直接作為數值文字常數。[ChartSeries](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/) 代表一組相關的值，而每個 [ChartDataPoint](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/) 代表該系列中的一個點。[ChartCategory](https://reference.aspose.com/slides/php-java/aspose.slides/chartcategory/) 物件提供系列共用的標籤或分組值。在使用預設資料建立的圖表中，系列名稱、類別和點值使用來自圖表工作簿的 [ChartDataCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/) 物件。

對於一般的類別圖表，預設工作簿將第 0 列用於系列名稱，第 0 欄用於類別名稱，其餘儲存格用於系列值。傳遞給 [ChartDataWorkbook::getCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCell) 的工作表、列和欄索引都是從 0 開始的。此佈局在建立預設資料圖表時很有用，但請不要假設每個現有圖表都使用它。對於已載入的簡報，請在變更工作簿值之前，先檢查系列、類別和資料點所參照的儲存格。

圖表設定有三種不同的範圍：

- 系列層級設定，例如 [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat)，提供該系列中所有點的預設外觀。
- 資料點層級設定，例如 [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat)，會覆寫該點的系列外觀。
- 群組設定套用於屬於同一個 [ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) 的相容系列。需要設定重疊或間隙寬度等選項時，請透過 [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) 取得群組。

當未明確設定點或系列的填色時，圖表樣式與佈景主題會決定自動外觀。當系列與點的格式同時存在時，點的格式會優先套用於該點。

![chart-series-powerpoint](chart-series-powerpoint.png)

對於群聚柱狀圓柱圖，請參考 [changing the 3D series type or bar shape](/slides/zh-hant/php-java/3d-chart/#change-the-3d-series-type-and-bar-shape) 如何影響第一個系列。

## **使用數值文字常數設定系列值**

當系列值來自應用程式資料或計算，且不需要工作表儲存格參照時，請使用數值文字常數。先以 [DataSourceType::DoubleLiterals](https://reference.aspose.com/slides/php-java/aspose.slides/datasourcetype/) 呼叫 [setDataSourceTypeForValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues)，再透過 [setAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#setAsLiteralDouble) 指派每個點的 [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) 結果。

集合設定會控制該系列中所有點值的來源類型。每個點值的 [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/) 方法會回報所選類型；可透過集合設定變更。使用 `Worksheet` 時，請以 [getAsCell](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsCell) 取得參照的儲存格。使用 `DoubleLiterals` 時，請以 [getAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) 或 `setAsLiteralDouble` 直接讀寫數字。

以下範例建立一個柱狀圖，使用預設的系列與類別，然後將計算出的 10、20 等值指派給第一個系列的現有點。最後儲存簡報，重新開啟，並印出儲存的值。

```php
use aspose\slides\ChartType;
use aspose\slides\DataSourceType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 300);
    $series = $chart->getChartData()->getSeries()->get_Item(0);

    $series->getDataPoints()->setDataSourceTypeForValues(DataSourceType::DoubleLiterals);
    $pointCount = java_values($series->getDataPoints()->size());
    for ($i = 0; $i < $pointCount; $i++) {
        $series->getDataPoints()->get_Item($i)->getValue()->setAsLiteralDouble(($i + 1) * 10);
    }

    $presentation->save("numeric_literals.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$reopenedPresentation = new Presentation("numeric_literals.pptx");
try {
    $reopenedSlide = $reopenedPresentation->getSlides()->get_Item(0);
    $reopenedChart = $reopenedSlide->getShapes()->get_Item(0);
    $reopenedSeries = $reopenedChart->getChartData()->getSeries()->get_Item(0);
    $pointCount = java_values($reopenedSeries->getDataPoints()->size());
    for ($i = 0; $i < $pointCount; $i++) {
        $point = $reopenedSeries->getDataPoints()->get_Item($i);
        echo java_values($point->getValue()->getAsLiteralDouble()), PHP_EOL;
    }
} finally {
    $reopenedPresentation->dispose();
}
```

點值的來源類型與 [ChartData::getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getDataSourceType) 不同，後者識別圖表的內部或外部工作簿設定。使用數值文字常數本身不會移除內嵌工作簿。在此範例中，工作簿仍保留用於類別標籤、系列名稱與其他系列。請參考 [Chart Workbook](/slides/zh-hant/php-java/chart-workbook/) 取得工作簿管理說明。

對於散佈圖與氣泡圖，請使用 [setDataSourceTypeForXValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) 與 [setDataSourceTypeForYValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) 分別選擇 [getXValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getXValue) 與 [getYValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getYValue) 的來源。氣泡圖亦使用 [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) 針對 [getBubbleSize](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getBubbleSize) 設定來源。在指派數字前，先將每個適用的來源設為 `DoubleLiterals`，然後使用該值的 `setAsLiteralDouble` 方法。

## **設定圖表系列重疊**

[ChartSeries::getOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getOverlap) 回報 2D 圖表中條形或柱形的重疊程度，範圍為 -100 到 100%。此屬性為唯讀，反映父系列群組的設定。請使用 [ChartSeriesGroup::setOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setOverlap) 更新該群組中所有相容系列。此選項僅適用於顯示分組條形或柱形的圖表類型；不會影響組合圖中不相關的系列群組。

以下範例設定包含第一個系列的群組的重疊值：

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$overlapPercent = 30;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    // 新的圖表包含範例系列、類別和數值。
    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $series->getParentSeriesGroup()->setOverlap($overlapPercent);

    $presentation->save("series_overlap.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

結果：

![The series overlap](series_overlap.png)

## **變更系列填色**

使用 [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat) 為整個系列設定預設填色。如果某個點已具有明確的填色，則其 [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat) 設定會覆寫系列的填色。

以下範例為第一個系列套用實心藍色填色：

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$blueColor = java("java.awt.Color")->BLUE;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor($blueColor);

    $presentation->save("series_color.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

結果：

![The color of the series](series_color.png)

## **變更系列名稱**

系列名稱儲存在圖表資料工作簿中，通常會顯示在圖例中。對於群聚柱狀圖的預設工作簿，儲存格 B1（第 0 列第 1 欄）即為第一個系列的名稱。以下範例中的變數說明了此結構：

```php
$firstSlideIndex = 0;
$worksheetIndex = 0;
$seriesNameRowIndex = 0;
$firstSeriesColumnIndex = 1;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $seriesNameCell = $workbook->getCell($worksheetIndex, $seriesNameRowIndex, $firstSeriesColumnIndex);
    $seriesNameCell->setValue("Revenue");

    $presentation->save("series_name.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

您也可以直接更新由 [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) 參照的儲存格。此做法避免在現有圖表中假設特定的列與欄：

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$firstNameCellIndex = 0;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $seriesNameCell = $series->getName()->getAsCells()->get_Item($firstNameCellIndex);
    $seriesNameCell->setValue("Revenue");

    $presentation->save("series_name.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

結果：

![The series name](series_name.png)

### **從多個儲存格建立系列名稱**

當產品名稱與報告期間分別儲存在不同的工作簿儲存格時，複合系列名稱會很有用。例如，您可以將 B1 的 `Product A` 與 C1 的 `2026` 合併為單一系列名稱，同時保留兩個部份與來源儲存格的連結。

使用 [ChartDataWorkbook::getCellCollection](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCellCollection) 取得名稱範圍，然後將該集合傳遞給 [ChartSeriesCollection::add](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriescollection/#add)。`skipHiddenCells` 參數決定是否排除隱藏儲存格：`true` 排除，`false` 包含。本範例以 `false` 包含名稱範圍內的所有儲存格。

以下範例建立一個簡報，內含一個系列與兩個資料點。B1:C1 提供系列名稱；A2:A3 提供類別標籤；B2:B3 提供數值。

```php
use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 50, 50, 620, 180);

    $chart->getChartData()->getSeries()->clear();
    $chart->getChartData()->getCategories()->clear();
    $chart->setLegend(true);

    $workbook = $chart->getChartData()->getChartDataWorkbook();
    $workbook->clear(0);

    // 這兩個儲存格提供系列名稱。
    $workbook->getCell(0, 0, 1, "Product A");
    $workbook->getCell(0, 0, 2, "2026");
    $nameCells = $workbook->getCellCollection('Sheet1!$B$1:$C$1', false);
    $series = $chart->getChartData()->getSeries()->add($nameCells, ChartType::ClusteredColumn);

    // 分開的儲存格提供類別和數值資料點。
    $northCategory = $workbook->getCell(0, 1, 0, "North");
    $southCategory = $workbook->getCell(0, 2, 0, "South");
    $chart->getChartData()->getCategories()->add($northCategory);
    $chart->getChartData()->getCategories()->add($southCategory);
    $northValue = $workbook->getCell(0, 1, 1, 120);
    $southValue = $workbook->getCell(0, 2, 1, 150);
    $series->getDataPoints()->addDataPointForBarSeries($northValue);
    $series->getDataPoints()->addDataPointForBarSeries($southValue);

    $presentation->save("composite_series_name.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

產生的系列名稱為 `Product A 2026`，兩個儲存格值之間有一個空格。圖例會將其顯示為單一條目。下圖示範結果：

![Column chart with North and South values and the composite series name Product A 2026 in the legend](composite_series_name.png)

### **取得系列名稱的來源儲存格**

若要查詢系列名稱的來源，先讀取 [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) 並檢查其 [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/#getDataSourceType)。當為 `Worksheet` 時，[getCellsAddressInWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) 會回傳提供名稱的儲存格位址。此位址不包含系列的數值，也不代表圖表的完整資料範圍。

對於其他來源類型，該方法會回傳空字串。即使沒有工作表位址，系列仍可有名稱（例如字串文字常數）。

以下範例假設 `sample.pptx` 第一張投影片的第一個圖形是圖表。某些系列名稱來自工作表儲存格，另有一個是字串文字常數。程式會列印每個名稱、其來源類型，以及（如有）工作表位址。

```php
use aspose\slides\DataSourceType;
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $chart = $presentation->getSlides()->get_Item(0)->getShapes()->get_Item(0);

    $seriesCollection = $chart->getChartData()->getSeries();
    $seriesCount = java_values($seriesCollection->size());
    for ($i = 0; $i < $seriesCount; $i++) {
        $name = $seriesCollection->get_Item($i)->getName();
        $address = java_values($name->getCellsAddressInWorkbook());
        $sourceType = java_values($name->getDataSourceType());
        $source = $sourceType == DataSourceType::Worksheet ? "Worksheet" : "StringLiterals";

        echo "Series name: ", $name, PHP_EOL;
        echo "Data source: ", $source, PHP_EOL;
        echo ($address === null || $address === "" ? "No worksheet address is available for this source type." : "Worksheet address: " . $address), PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **取得自動系列填色**

[ChartSeries::getAutomaticSeriesColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getAutomaticSeriesColor) 會回傳根據系列索引與圖表樣式計算出的顏色。這是系列未明確定義填色時使用的顏色。呼叫此方法僅讀取計算出的顏色，不會指派新填色。

以下範例列印每個預設系列的自動顏色：

```php
$firstSlideIndex = 0;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $seriesCount = java_values($chart->getChartData()->getSeries()->size());
    for ($seriesIndex = 0; $seriesIndex < $seriesCount; $seriesIndex++) {
        $series = $chart->getChartData()->getSeries()->get_Item($seriesIndex);
        $automaticColor = $series->getAutomaticSeriesColor();
        $red = java_values($automaticColor->getRed());
        $green = java_values($automaticColor->getGreen());
        $blue = java_values($automaticColor->getBlue());
        echo "Series " . $seriesIndex . ": java.awt.Color[r=" . $red . ",g=" . $green . ",b=" . $blue . "]" . PHP_EOL;
    }
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

預設圖表樣式的範例輸出：

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

實際顏色取決於圖表樣式與佈景主題。

## **為圖表系列設定負值倒置填色**

對於條形、柱形與氣泡系列，[ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) 可在負值時使用不同的填色。先將系列的常規填色設定為實心，啟用倒置，並透過 [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) 指定負值顏色。負數本身在工作簿中保持不變，僅改變顯示的顏色。

以下範例以一個系列取代預設圖表資料。工作表第 0 列為系列名稱，第 0 欄為類別名稱，第 1 欄為數值：

```php
$firstSlideIndex = 0;
$worksheetIndex = 0;
$headerRowIndex = 0;
$categoryColumnIndex = 0;
$firstSeriesColumnIndex = 1;
$firstDataRowIndex = 1;

$categoryNames = ["Category 1", "Category 2", "Category 3"];
$seriesValues = [-20, 50, -30];
$redColor = java("java.awt.Color")->RED;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);
    $chartData = $chart->getChartData();
    $workbook = $chartData->getChartDataWorkbook();

    $chartData->getSeries()->clear();
    $chartData->getCategories()->clear();

    $seriesNameCell = $workbook->getCell($worksheetIndex, $headerRowIndex, $firstSeriesColumnIndex, "Series 1");
    $chartType = $chart->getType();
    $series = $chartData->getSeries()->add($seriesNameCell, $chartType);

    $categoryCount = count($categoryNames);
    for ($categoryIndex = 0; $categoryIndex < $categoryCount; $categoryIndex++) {
        $dataRowIndex = $firstDataRowIndex + $categoryIndex;
        $categoryName = $categoryNames[$categoryIndex];
        $seriesValue = $seriesValues[$categoryIndex];

        $categoryCell = $workbook->getCell($worksheetIndex, $dataRowIndex, $categoryColumnIndex, $categoryName);
        $chartData->getCategories()->add($categoryCell);

        $valueCell = $workbook->getCell($worksheetIndex, $dataRowIndex, $firstSeriesColumnIndex, $seriesValue);
        $series->getDataPoints()->addDataPointForBarSeries($valueCell);
    }

    $automaticSeriesColor = $series->getAutomaticSeriesColor();
    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor($automaticSeriesColor);
    $series->setInvertIfNegative(true);
    $series->getInvertedSolidFillColor()->setColor($redColor);

    $presentation->save("inverted_solid_fill_color.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

結果：

![The inverted solid fill color](inverted_solid_fill_color.png)

您也可以對單一點啟用倒置，方法是呼叫 [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative)。以下範例在系列層面停用倒置，僅為選取的點啟用，同時為該點指派負值以顯示效果：

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$targetDataPointIndex = 2;
$negativeValue = -30;
$redColor = java("java.awt.Color")->RED;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $automaticSeriesColor = $series->getAutomaticSeriesColor();
    $series->getFormat()->getFill()->setFillType(FillType::Solid);
    $series->getFormat()->getFill()->getSolidFillColor()->setColor($automaticSeriesColor);
    $series->getInvertedSolidFillColor()->setColor($redColor);
    $series->setInvertIfNegative(false);

    $dataPoint = $series->getDataPoints()->get_Item($targetDataPointIndex);
    $dataPoint->getValue()->getAsCell()->setValue($negativeValue);
    $dataPoint->setInvertIfNegative(true);

    $presentation->save("data_point_invert_color_if_negative.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

## **清除特定資料點的值**

若要讓某個點變成空白而不移除其他點，請將其對應的工作簿儲存格設為 `null`。對於柱狀圖，可透過 [ChartDataPoint::getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) 取得繪製值。資料點仍保留在相同的類別位置，但圖表會根據空白值設定將其視為空白。

以下範例僅清除第一個系列的第二個點：

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$targetDataPointIndex = 1;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::ClusteredColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $dataPoint = $series->getDataPoints()->get_Item($targetDataPointIndex);
    $dataPoint->getValue()->getAsCell()->setValue(null);

    $presentation->save("clear_data_point_value.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

散佈圖使用獨立的 X 與 Y 儲存格，氣泡圖亦使用大小儲存格。僅清除您想移除的值所對應的儲存格。不要在想保留其他點時呼叫 [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear)，因為該方法會移除該系列的所有資料點。

## **控制空白儲存格的顯示方式**

隱藏儲存格內含值的情況與完全空白儲存格是不同的案例。若要包含或排除隱藏列與欄的資料，請參考 [Include Data from Hidden Rows and Columns](/slides/zh-hant/php-java/chart-workbook/#include-data-from-hidden-rows-and-columns)。

空白工作簿儲存格代表遺失的資料；包含 `0` 的儲存格則代表已知的數值。呼叫 [ChartDataCell::setValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/#setValue) 並傳入 `null`，即可使儲存格變為空白。數值零即使在空白儲存格設定下仍保持為零。

使用 [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) 選擇圖表如何顯示空白儲存格。此設定套用於整個圖表，會改變空白的繪製方式，而不會在工作簿儲存格中填入零或插值。

以下自包含範例建立一個折線圖，包含一個系列，清除第 3 天的值，並以每種模式分別儲存相同圖表。此範例不需要輸入檔案。[ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) 使用工作表 0，第 0 欄作為類別標籤，第 1 欄作為數值；第 0 列保存系列名稱。最終資料為 `10, 20, empty, 30, 40`。

```php
use aspose\slides\ChartType;
use aspose\slides\DisplayBlanksAsType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::LineWithMarkers, 40, 40, 640, 400);
    $chartData = $chart->getChartData();
    $workbook = $chartData->getChartDataWorkbook();

    $chartData->getSeries()->clear();
    $chartData->getCategories()->clear();

    $seriesNameCell = $workbook->getCell(0, 0, 1, "Measurements");
    $series = $chartData->getSeries()->add($seriesNameCell, $chart->getType());
    $values = [10, 20, 25, 30, 40];

    for ($i = 0; $i < count($values); $i++) {
        $categoryCell = $workbook->getCell(0, $i + 1, 0, "Day " . ($i + 1));
        $chartData->getCategories()->add($categoryCell);
        $valueCell = $workbook->getCell(0, $i + 1, 1, $values[$i]);
        $series->getDataPoints()->addDataPointForLineSeries($valueCell);
    }

    // 將第 3 天真正留空，同時保留其類別與資料點。
    $workbook->getCell(0, 3, 1)->setValue(null);

    $modes = [DisplayBlanksAsType::Gap, DisplayBlanksAsType::Zero, DisplayBlanksAsType::Span];
    $modeNames = ["Gap", "Zero", "Span"];
    for ($i = 0; $i < count($modes); $i++) {
        $chart->setDisplayBlanksAs($modes[$i]);
        $presentation->save("empty_cells_" . $modeNames[$i] . ".pptx", SaveFormat::Pptx);
    }
} finally {
    $presentation->dispose();
}
```

每個輸出檔案皆在儲存前設定對應模式：`empty_cells_Gap.pptx`、`empty_cells_Zero.pptx` 與 `empty_cells_Span.pptx`。若只想產生單一版本，請先指定所需模式，然後僅儲存一次簡報，而非對所有模式迭代。

以下比較顯示三個檔案中的相同資料。第 3 天在工作簿中皆為空白：

![Line charts with identical data: Gap breaks the line at Day 3, Zero drops the line to zero, and Span connects Day 2 to Day 4.](display_blanks_as.png)

可見效果取決於圖表類型。折線圖能清楚比較三種模式；條形與柱形圖沒有連線可跨過遺失的類別，因此 `Span` 無法產生上圖所示的連接段落；缺少的柱形與零高度柱形在外觀上也可能相似。同樣，僅有標記的散佈圖亦不會有連線。請不要期待每種圖表類型皆有三種明顯結果；請檢查您使用的圖表類型的輸出。

## **設定系列間距寬度**

間距寬度是相鄰條形或柱形叢集之間的空間，表示為條形或柱形寬度的百分比。與重疊類似，它屬於父系列群組，而非單一系列。對群組呼叫一次 [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) 即可。較大的值會在叢集之間產生更多空間，較小的值則使它們更緊密。

以下範例變更間距寬度，並僅儲存最終的簡報：

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$gapWidthPercent = 30;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    $chart = $slide->getShapes()->addChart(ChartType::StackedColumn, 20, 20, 500, 200);

    $series = $chart->getChartData()->getSeries()->get_Item($firstSeriesIndex);
    $series->getParentSeriesGroup()->setGapWidth($gapWidthPercent);

    $presentation->save("gap_width_30.pptx", SaveFormat::Pptx);
} finally {
    if (!java_is_null($presentation)) {
        $presentation->dispose();
    }
}
```

結果：

![The gap width](gap_width.png)

## **顯示或隱藏系列線條**

系列線條可視覺上連接圖表中相關的部分。使用 [ChartSeriesGroup::setSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setSeriesLines) 於支援的堆疊條形與堆疊餅圖中顯示或隱藏它們。在二維堆疊條形與柱形圖中，系列線條會連接跨類別的堆疊邊界；在 Pie of Pie 與 Bar of Pie 圖表中，則連接主圖與次圖。此設定並非一般圖表類型的連接器。

透過 [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) 取得群組。設定會套用至該群組中的每個系列。[ChartSeries::hasSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#hasSeriesLines) 為唯讀屬性，反映父群組的設定；請呼叫群組的 setter 以更新。

以下範例建立一個使用預設資料的 [ChartType::PieOfPie](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) 圖表，分別以啟用與停用系列線條儲存兩個簡報，以供比較。

```php
use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $chart = $slide->getShapes()->addChart(ChartType::PieOfPie, 50, 50, 600, 400);
    $series = $chart->getChartData()->getSeries()->get_Item(0);
    $seriesGroup = $series->getParentSeriesGroup();

    $seriesGroup->setSeriesLines(true);
    $presentation->save("series_lines_enabled.pptx", SaveFormat::Pptx);

    $seriesGroup->setSeriesLines(false);
    $presentation->save("series_lines_disabled.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Series lines enabled | Series lines disabled |
| --- | --- |
| ![Pie of Pie chart with series lines enabled](series_lines_enabled.png) | ![Pie of Pie chart with series lines disabled](series_lines_disabled.png) |
| 兩條線將主餅圖連接至次餅圖。 | 兩個餅圖仍可見，但連接線被隱藏。 |

系列線條不同於資料標籤領導線（將標籤連接至資料點）、格線（標示座標軸間隔）以及折線圖中的線條（表示資料值）。此設定不會控制上述這些元素。

## **常見問與答**

**哪些圖表類型支援資料系列？**

所有由 [ChartType](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) 列舉的圖表類型都使用圖表資料，但它們的系列結構與設定並不完全相同。例如，類別圖表使用類別與值，散佈圖使用 X 與 Y 值，氣泡圖則額外使用氣泡大小。請使用與系列類型相符的資料點建立方法。重疊與間距寬度等選項僅適用於相容的條形或柱形群組。

**什麼是圖表系列群組？**

[ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) 包含共享群組層級繪圖設定的相容系列。組合圖表可以包含多個群組，因此透過某一系列取得的群組設定不一定會影響圖表中的所有系列。

**新建立的圖表會有預設資料嗎？**

會。預設情況下，[ShapeCollection::addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) 會建立範例系列、類別與數值。您可以編輯這些儲存格，或在加入完全自訂的資料集之前先清除系列與類別集合。也有提供不含預設資料的重載方法。

**圖表物件如何與工作簿儲存格連結？**

系列名稱、類別標籤與資料點值皆參照 [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) 中的儲存格。變更參照的儲存格會更新相應的圖表元素。自行建立自訂資料時，請確保類別列與系列值列對齊，以使每個點都繪製在預期的類別下。

**如何只清除單一點而不是整個系列？**

將相關的值儲存格設為 `null`，即可保留該點的類別位置作為空白點。僅在您確實想移除該系列所有點時才使用 [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear)。

**空白點會如何顯示？**

結果取決於圖表類型以及透過 [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) 設定的顯示方式。支援的圖表可以將空白顯示為間隙、零值或連接相鄰點。請選擇符合簡報中遺失資料意涵的設定。完整範例與視覺比較請參考 [Control the Display of Empty Cells](#control-the-display-of-empty-cells)。

**負值的格式如何設定？**

對於支援的條形、柱形與氣泡系列，呼叫 [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) 並設定由 [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) 回傳的顏色。您也可以使用 [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) 為個別點覆寫此行為。這些方法影響格式，並不會變更儲存的數值。

**當系列與點同時設定格式時，哪個會生效？**

明確的資料點格式會優先套用於該點。其他點則繼續使用明確的系列格式，或在系列未定義格式時使用自動圖表樣式與佈景主題。群組設定（如重疊與間距寬度）屬於版面配置，並不會覆寫點層級的格式。

**圖表可以包含多少系列？有無上限？**

Aspose.Slides 本身未設定固定的系列數上限。實務上，簡報檔案的限制、可用記憶體、渲染時間與圖表可讀性會決定實際可容納的系列數量。

**當柱形太靠近或太分散時，應如何調整？**

對相應的父系列群組呼叫 [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth)。增大數值會擴大叢集之間的間距，減小則使叢集更緊密。