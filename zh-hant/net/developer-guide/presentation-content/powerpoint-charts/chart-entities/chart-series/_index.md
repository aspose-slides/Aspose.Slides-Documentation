---
title: 在 .NET 中管理簡報的圖表資料系列
linktitle: 資料系列
type: docs
url: /zh-hant/net/chart-series/
keywords:
- 圖表系列
- 系列重疊
- 系列顏色
- 類別顏色
- 系列名稱
- 資料點
- 系列間距
- PowerPoint
- 簡報
- .NET
- C#
- Aspose.Slides
description: "了解如何在簡報中使用 C# 管理圖表系列、資料點、工作簿儲存格、格式設定、重疊、間距寬度與負值。"
---
## **概觀**

圖表可以將其繪製的值儲存在工作簿儲存格中，或直接以數值文字呈現。[IChartSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/) 代表一組相關值，而每個 [IChartDataPoint](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/) 代表該系列中的一個資料點。[IChartCategory](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartcategory/) 物件提供系列共用的標籤或分組值。在使用預設資料建立的圖表中，系列名稱、類別和資料點值使用來自圖表工作簿的 [IChartDataCell](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatacell/) 物件。

對於一般的類別圖表，預設工作簿使用第 0 列儲存系列名稱，第 0 欄儲存類別名稱，其餘儲存格則存放系列值。傳遞給 [IChartDataWorkbook.GetCell](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/getcell/) 的工作表、列與欄索引皆以 0 為基礎。此佈局在建立使用預設資料的圖表時很有用，但不要假設每個現有圖表都採用此佈局。對於已載入的簡報，請在變更工作簿值之前，先檢查系列、類別與資料點所參照的儲存格。

圖表設定有三種不同的範圍：

- 系列層級設定，例如 [IChartSeries.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/format/) ，提供整個系列中所有資料點的預設外觀。
- 資料點層級設定，例如 [IChartDataPoint.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/format/) ，會覆寫該系列的外觀，僅針對單一資料點。
- 群組設定套用於屬於同一個 [IChartSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/) 的相容系列。需要設定重疊或間距寬度等選項時，請透過 [IChartSeries.ParentSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentseriesgroup/) 取得該群組。

當未明確設定資料點或系列的填色時，圖表樣式與佈景主題會決定自動外觀。當系列與資料點格式同時存在時，資料點的格式會優先套用於該點。

![chart-series-powerpoint](chart-series-powerpoint.png)

對於群組圓柱圖，請參考「[變更 3D 系列類型或長條形狀](/slides/zh-hant/net/3d-chart/#change-the-3d-series-type-and-bar-shape)」對第一系列的影響。

## **使用數值文字設定系列值**

當系列值來源於應用程式資料或計算，且不需要工作表儲存格參照時，請使用數值文字。將 [DataSourceTypeForValues](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforvalues/) 設為 [DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/net/aspose.slides.charts/datasourcetype/) 後，透過 [AsLiteralDouble](https://reference.aspose.com/slides/net/aspose.slides.charts/idoublechartvalue/asliteraldouble/) 指派每個點的 [Value](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/value/)。

此集合設定會控制該系列所有資料點值的來源類型。每個點的 [Value.DataSourceType](https://reference.aspose.com/slides/net/aspose.slides.charts/ibasechartvalue/datasourcetype/) 會回報已選取的類型；請透過集合設定變更它。若使用 `Worksheet`，請使用 [AsCell](https://reference.aspose.com/slides/net/aspose.slides.charts/isinglecellchartvalue/ascell/) 取得參照的儲存格。若使用 `DoubleLiterals`，則以 `AsLiteralDouble` 直接讀寫數值。

以下範例建立一個使用預設系列與類別的直條圖，然後為其第一系列的現有資料點指派計算得到的 10、20 等值。它會儲存簡報、重新開啟，並列印儲存的值。

```cs
using System;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 300);
var series = chart.ChartData.Series[0];

series.DataPoints.DataSourceTypeForValues = DataSourceType.DoubleLiterals;
for (var i = 0; i < series.DataPoints.Count; i++)
{
    series.DataPoints[i].Value.AsLiteralDouble = (i + 1) * 10;
}

presentation.Save("numeric_literals.pptx", SaveFormat.Pptx);

using var reopenedPresentation = new Presentation("numeric_literals.pptx");
var reopenedSlide = reopenedPresentation.Slides[0];
var reopenedChart = (IChart)reopenedSlide.Shapes[0];
var reopenedSeries = reopenedChart.ChartData.Series[0];
foreach (var point in reopenedSeries.DataPoints)
{
    Console.WriteLine(point.Value.AsLiteralDouble);
}
```

資料點值的來源類型與 [IChartData.DataSourceType](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdata/datasourcetype/) 是分開的，後者識別圖表的內部或外部工作簿配置。使用數值文字本身不會移除內嵌工作簿。在此範例中，工作簿仍保留供類別標籤、系列名稱與其他系列使用。請參考 [圖表工作簿](/slides/zh-hant/net/chart-workbook/) 了解工作簿管理。

對於散佈圖與氣泡圖，請設定 [DataSourceTypeForXValues](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforxvalues/) 與 [DataSourceTypeForYValues](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforyvalues/) 以選擇 [XValue](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/xvalue/) 與 [YValue](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/yvalue/) 的來源。氣泡圖亦使用 [DataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforbubblesizes/) 取得 [BubbleSize](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/bubblesize/)。在指派數字前，請先將每個適用的來源設為 `DoubleLiterals`，然後透過該值的 `AsLiteralDouble` 屬性讀寫。

## **設定圖表系列的重疊度**

[IChartSeries.Overlap](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/overlap/) 會回報 2D 圖表中條狀或直條的重疊百分比，範圍為 -100 到 100。它是父系列群組設定的唯讀投射。請設定 [IChartSeriesGroup.Overlap](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/overlap/) 以更新該群組中所有相容的系列。此選項僅套用於顯示群組條狀或直條的圖表類型；對組合圖中不相關的系列群組不會產生影響。

以下範例為包含第一系列的群組設定重疊度：

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;
const sbyte overlapPercent = 30;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

// 新增的圖表包含範例系列、類別與數值。
var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
series.ParentSeriesGroup.Overlap = overlapPercent;

presentation.Save("series_overlap.pptx", SaveFormat.Pptx);
```

結果：

![The series overlap](series_overlap.png)

## **變更系列填色**

使用 [IChartSeries.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/format/) 為整個系列設定預設填色。如果資料點已明確設定填色，其 [IChartDataPoint.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/format/) 會覆寫該系列的填色。

以下範例為第一系列套用實心藍色填色：

```cs
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
series.Format.Fill.FillType = FillType.Solid;
series.Format.Fill.SolidFillColor.Color = Color.Blue;

presentation.Save("series_color.pptx", SaveFormat.Pptx);
```

結果：

![The color of the series](series_color.png)

## **變更系列名稱**

系列名稱儲存在圖表資料工作簿中，通常顯示於圖例。預設為群組直條圖建立的工作簿中，儲存格 B1（第 0 列第 1 欄）即為第一系列的名稱。以下範例的具名常數會明確說明該結構：

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int worksheetIndex = 0;
const int seriesNameRowIndex = 0;
const int firstSeriesColumnIndex = 1;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var workbook = chart.ChartData.ChartDataWorkbook;
var seriesNameCell = workbook.GetCell(worksheetIndex, seriesNameRowIndex, firstSeriesColumnIndex);
seriesNameCell.Value = "Revenue";

presentation.Save("series_name.pptx", SaveFormat.Pptx);
```

也可以直接更新由 [IChartSeries.Name](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/name/) 參照的儲存格。此方式可避免假設現有圖表中的特定列與欄：

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;
const int firstNameCellIndex = 0;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
var seriesNameCell = series.Name.AsCells[firstNameCellIndex];
seriesNameCell.Value = "Revenue";

presentation.Save("series_name.pptx", SaveFormat.Pptx);
```

結果：

![The series name](series_name.png)

### **建立來自多個儲存格的系列名稱**

當產品名稱與報表期間分別儲存在不同工作簿儲存格時，合成系列名稱相當有用。例如，您可以將 B1 中的 `Product A` 與 C1 中的 `2026` 結合為單一系列名稱，同時保持兩部分與來源儲存格的連結。

使用 [IChartDataWorkbook.GetCellCollection](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/getcellcollection/) 取得名稱範圍，然後將該集合傳遞給 [IChartSeriesCollection.Add](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriescollection/add/)。`skipHiddenCells` 參數決定是否排除隱藏儲存格：`true` 會排除，`false` 會包含。本範例使用 `false` 以包含名稱範圍內的所有儲存格。

以下範例建立一個簡報，包含一個系列與兩個資料點。儲存格 B1:C1 僅提供系列名稱；A2:A3 提供類別標籤；B2:B3 提供數值。

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 50, 50, 620, 180);

chart.ChartData.Series.Clear();
chart.ChartData.Categories.Clear();
chart.HasLegend = true;

var workbook = chart.ChartData.ChartDataWorkbook;
workbook.Clear(0);

// 這兩個儲存格提供系列名稱。
workbook.GetCell(0, 0, 1, "Product A");
workbook.GetCell(0, 0, 2, "2026");
var nameCells = workbook.GetCellCollection("Sheet1!$B$1:$C$1", skipHiddenCells: false);
var series = chart.ChartData.Series.Add(nameCells, ChartType.ClusteredColumn);

// 分別的儲存格提供類別與數值資料點。
var northCategory = workbook.GetCell(0, 1, 0, "North");
var southCategory = workbook.GetCell(0, 2, 0, "South");
chart.ChartData.Categories.Add(northCategory);
chart.ChartData.Categories.Add(southCategory);
var northValue = workbook.GetCell(0, 1, 1, 120);
var southValue = workbook.GetCell(0, 2, 1, 150);
series.DataPoints.AddDataPointForBarSeries(northValue);
series.DataPoints.AddDataPointForBarSeries(southValue);

presentation.Save("composite_series_name.pptx", SaveFormat.Pptx);
```

最終的系列名稱為 `Product A 2026`，兩個儲存格值之間有一個空格。圖例會將其顯示為單一條目。以下影像為儲存後的簡報所呈現的結果：

![Column chart with North and South values and the composite series name Product A 2026 in the legend](composite_series_name.png)

### **取得系列名稱的來源儲存格**

若要查詢系列名稱的來源，請讀取 [IChartSeries.Name](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/name/) 並檢查其 [DataSourceType](https://reference.aspose.com/slides/net/aspose.slides.charts/ibasechartvalue/datasourcetype/)。若為 `Worksheet`，[GetCellsAddressInWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/istringchartvalue/getcellsaddressinworkbook/) 會回傳提供名稱的儲存格位址。此位址不包含系列的數值，亦不代表圖表的完整資料範圍。

對於其他來源類型，該方法會回傳空字串。即使沒有工作表位址，系列仍可擁有名稱（例如字串文字）。

以下範例假設 `sample.pptx` 第一張投影片的第一個圖形是圖表。部分系列名稱來自工作表儲存格，另一個則為字串文字。範例會列印每個名稱、其來源類型，以及（若有）工作表位址。

```cs
using System;
using Aspose.Slides;
using Aspose.Slides.Charts;

using var presentation = new Presentation("sample.pptx");
var chart = (IChart)presentation.Slides[0].Shapes[0];

foreach (var series in chart.ChartData.Series)
{
    var name = series.Name;
    var address = name.GetCellsAddressInWorkbook();

    Console.WriteLine($"Series name: {name}");
    Console.WriteLine($"Data source: {name.DataSourceType}");
    Console.WriteLine(string.IsNullOrEmpty(address) ? "No worksheet address is available for this source type." : $"Worksheet address: {address}");
}
```

## **取得自動系列填色**

[IChartSeries.GetAutomaticSeriesColor](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/getautomaticseriescolor/) 會根據系列索引與圖表樣式計算顏色。這是未明確定義系列填色時所使用的顏色。呼叫此方法只會讀取計算出的顏色，並不會指派新填色。

以下範例列印每個預設系列的自動顏色：

```cs
using System;
using Aspose.Slides;
using Aspose.Slides.Charts;

const int firstSlideIndex = 0;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var seriesCount = chart.ChartData.Series.Count;
for (var seriesIndex = 0; seriesIndex < seriesCount; seriesIndex++)
{
    var series = chart.ChartData.Series[seriesIndex];
    var automaticColor = series.GetAutomaticSeriesColor();
    Console.WriteLine($"Series {seriesIndex}: {automaticColor.Name}");
}
```

預設圖表樣式的範例輸出：

```text
Series 0: ff4f81bd
Series 1: ffc0504d
Series 2: ff9bbb59
```

精確顏色取決於圖表樣式與佈景主題。

## **為圖表系列設定負值反轉填色**

對於長條、直條與氣泡系列，[IChartSeries.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertifnegative/) 可在負值時顯示不同的填色。將常規系列填色設為實心，啟用反轉，並透過 [IChartSeries.InvertedSolidFillColor](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertedsolidfillcolor/) 指定負值的顏色。負數在工作簿中保持不變，僅變更顯示顏色。

以下範例以單一系列取代預設圖表資料。工作表第 0 列儲存系列名稱，第 0 欄儲存類別名稱，第 1 欄儲存值：

```cs
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int worksheetIndex = 0;
const int headerRowIndex = 0;
const int categoryColumnIndex = 0;
const int firstSeriesColumnIndex = 1;
const int firstDataRowIndex = 1;

var categoryNames = new[] { "Category 1", "Category 2", "Category 3" };
var seriesValues = new[] { -20, 50, -30 };

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);
var chartData = chart.ChartData;
var workbook = chartData.ChartDataWorkbook;

chartData.Series.Clear();
chartData.Categories.Clear();

var seriesNameCell = workbook.GetCell(worksheetIndex, headerRowIndex, firstSeriesColumnIndex, "Series 1");
var series = chartData.Series.Add(seriesNameCell, chart.Type);

for (var categoryIndex = 0; categoryIndex < categoryNames.Length; categoryIndex++)
{
    var dataRowIndex = firstDataRowIndex + categoryIndex;
    var categoryName = categoryNames[categoryIndex];
    var seriesValue = seriesValues[categoryIndex];

    var categoryCell = workbook.GetCell(worksheetIndex, dataRowIndex, categoryColumnIndex, categoryName);
    chartData.Categories.Add(categoryCell);

    var valueCell = workbook.GetCell(worksheetIndex, dataRowIndex, firstSeriesColumnIndex, seriesValue);
    series.DataPoints.AddDataPointForBarSeries(valueCell);
}

var automaticSeriesColor = series.GetAutomaticSeriesColor();
series.Format.Fill.FillType = FillType.Solid;
series.Format.Fill.SolidFillColor.Color = automaticSeriesColor;
series.InvertIfNegative = true;
series.InvertedSolidFillColor.Color = Color.Red;

presentation.Save("inverted_solid_fill_color.pptx", SaveFormat.Pptx);
```

結果：

![The inverted solid fill color](inverted_solid_fill_color.png)

您也可以對單一資料點啟用反轉，使用 [IChartDataPoint.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/invertifnegative/)。以下範例在系列層面停用反轉，僅於選取的資料點啟用，且同時指派負值以顯示效果：

```cs
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;
const int targetDataPointIndex = 2;
const int negativeValue = -30;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
var automaticSeriesColor = series.GetAutomaticSeriesColor();
series.Format.Fill.FillType = FillType.Solid;
series.Format.Fill.SolidFillColor.Color = automaticSeriesColor;
series.InvertedSolidFillColor.Color = Color.Red;
series.InvertIfNegative = false;

var dataPoint = series.DataPoints[targetDataPointIndex];
dataPoint.YValue.AsCell.Value = negativeValue;
dataPoint.InvertIfNegative = true;

presentation.Save("data_point_invert_color_if_negative.pptx", SaveFormat.Pptx);
```

## **清除特定資料點的值**

若要將單一資料點設為空白而不移除其他點，請將其對應的工作簿儲存格設為 `null`。對於直條圖，繪製的值可透過 [IChartDataPoint.YValue](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/yvalue/) 取得。資料點仍保留在相同類別位置，圖表會根據空白值設定將其視為空白。

以下範例僅清除第一系列的第二個資料點：

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;
const int targetDataPointIndex = 1;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
var dataPoint = series.DataPoints[targetDataPointIndex];
dataPoint.YValue.AsCell.Value = null;

presentation.Save("clear_data_point_value.pptx", SaveFormat.Pptx);
```

散佈圖使用分別的 X 與 Y 儲存格，氣泡圖亦使用大小儲存格。僅清除您想移除的值所在的儲存格。若要移除整個系列，才使用 [IChartDataPointCollection.Clear](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/clear/)，因為它會刪除該系列的所有資料點。

## **控制空儲存格的顯示方式**

隱藏儲存格中包含的值屬於另一種情況，不同於空儲存格。若要包含或排除隱藏工作表列與欄的資料，請參考 [Include Data from Hidden Rows and Columns](/slides/zh-hant/net/chart-workbook/#include-data-from-hidden-rows-and-columns)。

空的工作簿儲存格代表缺失資料；而包含 `0` 的儲存格則代表已知的數值。將 [IChartDataCell.Value](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatacell/value/) 設為 `null` 即可將儲存格設為空白。數值零無論空儲存格設定如何，都仍保持為零。

使用 [IChart.DisplayBlanksAs](https://reference.aspose.com/slides/net/aspose.slides.charts/ichart/displayblanksas/) 來選擇圖表如何顯示空儲存格。此設定套用於整張圖表，會改變空白的繪製方式，但不會將空的工作簿儲存格填入零或插值。

以下獨立範例建立一個單系列折線圖，清除第 3 天的值，並以每種模式分別儲存相同的圖表。無需輸入檔案。[IChartDataWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/) 使用工作表 0，欄 0 為類別標籤，欄 1 為值；第 0 列存放系列名稱。最終資料為 `10, 20, empty, 30, 40`。

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.LineWithMarkers, 40, 40, 640, 400);
var chartData = chart.ChartData;
var workbook = chartData.ChartDataWorkbook;

chartData.Series.Clear();
chartData.Categories.Clear();

var seriesNameCell = workbook.GetCell(0, 0, 1, "Measurements");
var series = chartData.Series.Add(seriesNameCell, chart.Type);
var values = new[] { 10, 20, 25, 30, 40 };

for (var i = 0; i < values.Length; i++)
{
    var categoryCell = workbook.GetCell(0, i + 1, 0, $"Day {i + 1}");
    chartData.Categories.Add(categoryCell);
    var valueCell = workbook.GetCell(0, i + 1, 1, values[i]);
    series.DataPoints.AddDataPointForLineSeries(valueCell);
}

// 讓第 3 天真正保持空白，同時保留其類別和資料點。
workbook.GetCell(0, 3, 1).Value = null;

var modes = new[] { DisplayBlanksAsType.Gap, DisplayBlanksAsType.Zero, DisplayBlanksAsType.Span };
foreach (var mode in modes)
{
    chart.DisplayBlanksAs = mode;
    presentation.Save($"empty_cells_{mode}.pptx", SaveFormat.Pptx);
}
```

每個輸出檔案會在儲存前記錄使用的模式：`empty_cells_Gap.pptx`、`empty_cells_Zero.pptx` 與 `empty_cells_Span.pptx`。若只需一個版本，請設定所需模式後僅儲存一次簡報，而非遍歷所有模式。

下方比較顯示三個檔案的相同資料。第 3 天在工作簿中皆為空白：

![Line charts with identical data: Gap breaks the line at Day 3, Zero drops the line to zero, and Span connects Day 2 to Day 4.](display_blanks_as.png)

可見效果取決於圖表類型。折線圖能清楚比較三種模式。長條與直條圖沒有連接線可跨過缺失的類別，所以 `Span` 無法產生上圖所示的連接段；缺失的欄與零高度的欄看起來也可能相似。同樣，僅有標記的散佈圖也不會有連接線。不要期待每種圖表類型都會呈現三種明顯不同的結果，請針對您使用的類型檢查輸出。

## **設定系列間距寬度**

間距寬度是相鄰條狀或直條叢集之間的空間，表示為條狀或直條寬度的百分比。與重疊度相同，它屬於父系列群組而非單一系列。請一次為群組設定 [IChartSeriesGroup.GapWidth](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/gapwidth/)。較大的數值會在叢集之間產生更大的間距，較小的數值會使叢集更緊密。

以下範例變更間距寬度，並僅儲存最終的簡報：

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;
const int gapWidthPercent = 30;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

var chart = slide.Shapes.AddChart(ChartType.StackedColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
series.ParentSeriesGroup.GapWidth = gapWidthPercent;

presentation.Save("gap_width_30.pptx", SaveFormat.Pptx);
```

結果：

![The gap width](gap_width.png)

## **顯示或隱藏系列線條**

系列線條在圖表中視覺上連接相關的部分。使用 [IChartSeriesGroup.HasSeriesLines](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/hasserieslines/) 可在支援的堆疊長條和 Pie of Pie 圖表中顯示或隱藏它們。在二維堆疊長條與直條圖中，它們會連接跨類別的對應堆疊邊界；在 Pie of Pie 與 Bar of Pie 圖表中，則連接主圖與次圖。此設定並非用於其他圖表類型的通用連接線。

請透過 [IChartSeries.ParentSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentseriesgroup/) 存取群組。設定會套用至該群組的每個系列。[IChartSeries.HasSeriesLines](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/hasserieslines/) 為唯讀，會反映父群組的設定；若要變更，請修改群組屬性。

以下範例建立一個使用預設資料的 [PieOfPie](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) 圖表，分別儲存開啟與關閉系列線條的兩個簡報以作比較。

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var chart = slide.Shapes.AddChart(ChartType.PieOfPie, 50, 50, 600, 400);
var series = chart.ChartData.Series[0];
var seriesGroup = series.ParentSeriesGroup;

seriesGroup.HasSeriesLines = true;
presentation.Save("series_lines_enabled.pptx", SaveFormat.Pptx);

seriesGroup.HasSeriesLines = false;
presentation.Save("series_lines_disabled.pptx", SaveFormat.Pptx);
```

| 系列線條開啟 | 系列線條關閉 |
| --- | --- |
| ![Pie of Pie chart with series lines enabled](series_lines_enabled.png) | ![Pie of Pie chart with series lines disabled](series_lines_disabled.png) |
| 兩條線條連接主圓形與次圓形。 | 兩個圓形仍可見，但連接線已隱藏。 |

系列線條不同於資料標籤引導線（連接標籤與資料點）、格線（標示軸上的間隔）以及折線圖中的線條（代表資料值）。此設定不會控制上述元素。

## **常見問題集**

**哪些圖表類型支援資料系列？**

所有由 [ChartType](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) 列舉的圖表類型皆使用圖表資料，但其系列並非全部擁有相同的值結構或設定。例如，類別圖使用類別與值，散佈圖使用 X 與 Y 值，氣泡圖則額外使用氣泡大小。請使用與系列類型相符的資料點建立方法。重疊度與間距寬度等選項僅適用於相容的長條或直條群組。

**什麼是圖表系列群組？**

[IChartSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/) 包含共享群組層級繪製設定的相容系列。組合圖可能包含多個群組，因此透過某一系列取得的群組設定未必會影響圖表中所有系列。

**新建立的圖表是否包含預設資料？**

是的。預設情況下，[IShapeCollection.AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) 會建立示範系列、類別與值。您可以編輯這些儲存格，或在加入完全自訂的資料集之前，先清除系列與類別集合。亦有重載可建立不含預設資料的圖表。

**圖表物件如何與工作簿儲存格連結？**

系列名稱、類別標籤與資料點值皆參照 [IChartDataWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/) 中的儲存格。變更被參照的儲存格會更新對應的圖表元素。建立自訂資料時，請確保類別列與系列值列對齊，使每個資料點皆繪製於正確的類別下。

**如何只清除單一資料點而非整個系列？**

將相關的值儲存格設為 `null`，即可保留該點的類別位置作為空白點。僅在需要移除所有資料點時，才使用 [IChartDataPointCollection.Clear](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/clear/)，因為它會移除該系列的全部資料點。若同時移除類別，請同步更新所有系列，使其值仍與類別集合保持對齊。

**空白點會如何顯示？**

結果取決於圖表類型與 [IChart.DisplayBlanksAs](https://reference.aspose.com/slides/net/aspose.slides.charts/ichart/displayblanksas/)。支援的圖表可將空白顯示為間隙、零值或連接相鄰點。選擇與簡報中缺失資料意義相符的設定。請參閱 [Control the Display of Empty Cells](#control-the-display-of-empty-cells) 取得完整範例與視覺比較。

**負值的格式如何設定？**

對於支援的長條、直條與氣泡系列，啟用 [IChartSeries.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertifnegative/) 並設定 [IChartSeries.InvertedSolidFillColor](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertedsolidfillcolor/) 即可。您亦可使用 [IChartDataPoint.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/invertifnegative/) 為單一資料點覆寫此行為。這些屬性僅影響格式，並不會改變儲存的數值。

**當系列與資料點同時設定格式時，哪個會生效？**

明確的資料點格式會優先套用於該點。其他資料點仍會使用明確的系列格式，或在系列未定義格式時使用自動的圖表樣式與佈景主題。群組屬性（如重疊度、間距寬度）僅控制版面配置，並不屬於點層級的格式覆寫。

**圖表能容納的系列數量有上限嗎？**

Aspose.Slides 本身沒有固定的系列數量上限。實務上，簡報檔案的限制、可用記憶體、渲染時間與圖表可讀性會決定實際可接受的上限。

**當欄位過於接近或過於分散時，應該如何調整？**

在相應的父系列群組上設定 [IChartSeriesGroup.GapWidth](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/gapwidth/)。將值調高可擴大叢集之間的間距，調低則使叢集更緊湊。