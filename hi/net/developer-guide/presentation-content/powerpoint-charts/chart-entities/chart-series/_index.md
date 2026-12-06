---
title: .NET में प्रस्तुतियों में चार्ट डेटा श्रृंखला प्रबंधित करें
linktitle: डेटा श्रृंखला
type: docs
url: /hi/net/chart-series/
keywords:
- चार्ट श्रृंखला
- श्रृंखला ओवरलैप
- श्रृंखला रंग
- श्रेणी रंग
- श्रृंखला नाम
- डेटा बिंदु
- श्रृंखला गैप
- PowerPoint
- प्रस्तुति
- .NET
- C#
- Aspose.Slides
description: "C# के साथ प्रस्तुतियों में चार्ट श्रृंखलाएँ, डेटा बिंदु, वर्कबुक सेल्स, फ़ॉर्मेटिंग, ओवरलैप, गैप चौड़ाई और नकारात्मक मानों को कैसे प्रबंधित करें।"
---
## **अवलोकन**

एक चार्ट अपने प्लॉट किए गए मानों को वर्कबुक सेल्स में या सीधे संख्यात्मक लिटरल के रूप में संग्रहीत कर सकता है। एक [IChartSeries](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/) एक संबंधित मानों के सेट का प्रतिनिधित्व करता है, और प्रत्येक [IChartDataPoint](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/) उस श्रृंखला में एक बिंदु का प्रतिनिधित्व करता है। [IChartCategory](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartcategory/) ऑब्जेक्ट्स लेबल या समूहित मान प्रदान करते हैं जो श्रृंखलाओं द्वारा साझा किए जाते हैं। डिफ़ॉल्ट डेटा के साथ बनाई गई चार्ट्स में, श्रृंखला नाम, श्रेणियां और बिंदु मान चार्ट वर्कबुक के [IChartDataCell](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatacell/) ऑब्जेक्ट्स का उपयोग करते हैं।

एक सामान्य श्रेणी चार्ट के लिए, डिफ़ॉल्ट वर्कबुक में श्रृंखला नामों के लिए पंक्ति 0, श्रेणी नामों के लिए स्तंभ 0, और शेष सेल्स में श्रृंखला मान रखे जाते हैं। [IChartDataWorkbook.GetCell](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/getcell/) को पास किए गए वर्कशीट, पंक्ति और स्तंभ अनुक्रमणिका शून्य‑आधारित हैं। यह लेआउट तब उपयोगी होता है जब आप डिफ़ॉल्ट डेटा के साथ चार्ट बनाते हैं, लेकिन यह नहीं मान लेना चाहिए कि हर मौजूदा चार्ट इसका उपयोग करता है। लोड किए गए प्रेजेंटेशन के लिए, वर्कबुक मान बदलने से पहले श्रृंखलाओं, श्रेणियों और डेटा पॉइंट्स द्वारा संदर्भित सेल्स की जांच करें।

चार्ट सेटिंग्स के तीन अलग‑अलग स्कोप होते हैं:

- श्रृंखला‑स्तर की सेटिंग्स, जैसे [IChartSeries.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/format/), एक श्रृंखला के सभी बिंदुओं के लिए डिफ़ॉल्ट रूप प्रदान करती हैं।
- डेटा‑पॉइंट सेटिंग्स, जैसे [IChartDataPoint.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/format/), एक बिंदु के लिए श्रृंखला रूप को ओवरराइड करती हैं।
- समूह सेटिंग्स संगत श्रृंखलाओं पर लागू होती हैं जो समान [IChartSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/) से संबंधित हैं। जब आपको ओवरलैप या गैप विथ जैसी विकल्प सेट करने की आवश्यकता हो तो [IChartSeries.ParentSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentseriesgroup/) के माध्यम से समूह तक पहुँचें।

जब कोई स्पष्ट बिंदु या श्रृंखला फ़िल सेट नहीं किया गया हो, तो चार्ट शैली और थीम स्वत: रूप निर्धारित करती हैं। जब दोनों, श्रृंखला और बिंदु फ़ॉर्मैटिंग मौजूद हों, तो बिंदु फ़ॉर्मैटिंग उस बिंदु के लिए प्रधान होती है।

![चार्ट‑श्रृंखला‑पावरपॉइंट](chart-series-powerpoint.png)

क्लस्टरड सिलेंडर चार्ट के लिए देखें कि कैसे [changing the 3D series type or bar shape](/slides/hi/net/3d-chart/#change-the-3d-series-type-and-bar-shape) पहला श्रृंखला प्रभावित करता है।

## **संख्यात्मक लिटरल का उपयोग करके श्रृंखला मान सेट करें**

जब श्रृंखला मान एप्लिकेशन डेटा या गणनाओं से आते हैं और वर्कशीट सेल रेफ़रेंसेज़ की आवश्यकता नहीं होती, तो संख्यात्मक लिटरल का प्रयोग करें। प्रत्येक बिंदु के [Value](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/value/) को असाइन करने से पहले [DataSourceTypeForValues](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforvalues/) को [DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/net/aspose.slides.charts/datasourcetype/) पर सेट करें, फिर [AsLiteralDouble](https://reference.aspose.com/slides/net/aspose.slides.charts/idoublechartvalue/asliteraldouble/) के माध्यम से मान असाइन करें।

यह संग्रह सेटिंग उस श्रृंखला के सभी बिंदु मानों के स्रोत प्रकार को नियंत्रित करती है। प्रत्येक बिंदु का [Value.DataSourceType](https://reference.aspose.com/slides/net/aspose.slides.charts/ibasechartvalue/datasourcetype/) चुना गया प्रकार दर्शाता है; इसे संग्रह सेटिंग के माध्यम से बदलें। `Worksheet` के साथ, संदर्भित सेल तक पहुँचने के लिये [AsCell](https://reference.aspose.com/slides/net/aspose.slides.charts/isinglecellchartvalue/ascell/) का उपयोग करें। `DoubleLiterals` के साथ, संख्या सीधे पढ़ने या लिखने के लिये `AsLiteralDouble` का प्रयोग करें।

निम्न उदाहरण डिफ़ॉल्ट श्रेणियों और श्रृंखला के साथ एक कॉलम चार्ट बनाता है, फिर उसकी पहली श्रृंखला के मौजूदा बिंदुओं को क्रमशः 10, 20, … के गणना किए हुए मान असाइन करता है। यह प्रेजेंटेशन को सहेजता है, पुनः खोलता है, और संग्रहीत मानों को प्रिंट करता है।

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

बिंदु मान स्रोत प्रकार [IChartData.DataSourceType](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdata/datasourcetype/) से अलग है, जो चार्ट के आंतरिक या बाहरी वर्कबुक कॉन्फ़िगरेशन को दर्शाता है। संख्यात्मक लिटरल का उपयोग करने से स्वाभाविक रूप से एम्बेडेड वर्कबुक नहीं हटता। इस उदाहरण में, वर्कबुक श्रेणी लेबल, श्रृंखला नाम और अन्य श्रृंखलाओं के लिये उपलब्ध रहता है। वर्कबुक प्रबंधन के लिये देखें [Chart Workbook](/slides/hi/net/chart-workbook/)।

स्कैटर और बबल चार्ट के लिये, [DataSourceTypeForXValues](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforxvalues/) और [DataSourceTypeForYValues](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforyvalues/) को सेट करके क्रमशः [XValue](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/xvalue/) और [YValue](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/yvalue/) के स्रोत चुनें। बबल चार्ट additionally [DataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/datasourcetypeforbubblesizes/) को [BubbleSize](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/bubblesize/) के लिये उपयोग करता है। प्रत्येक लागू स्रोत को `DoubleLiterals` पर सेट करें और फिर उस मान की `AsLiteralDouble` प्रॉपर्टी के माध्यम से संख्या असाइन करें।

## **चार्ट श्रृंखला ओवरलैप सेट करें**

[IChartSeries.Overlap](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/overlap/) रिपोर्ट करता है कि 2D चार्ट में बार या कॉलम कितने प्रतिशत तक ओवरलैप होते हैं, -100 से 100 परसेंट तक। यह पैरेंट श्रृंखला समूह पर सेटिंग का रीड‑ओनली प्रोजेक्शन है। सभी संगत श्रृंखलाओं को अपडेट करने के लिये [IChartSeriesGroup.Overlap](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/overlap/) सेट करें। यह विकल्प समूहित बार या कॉलम वाले चार्ट प्रकारों पर लागू होता है; संयोजन चार्ट में असंबंधित श्रृंखला समूहों को प्रभावित नहीं करता।

निम्न उदाहरण पहले श्रृंखला को सम्मिलित समूह के लिये ओवरलैप सेट करता है:

```cs
using Aspose.Slides;
using Aspose.Slides.Charts;
using Aspose.Slides.Export;

const int firstSlideIndex = 0;
const int firstSeriesIndex = 0;
const sbyte overlapPercent = 30;

using var presentation = new Presentation();
var slide = presentation.Slides[firstSlideIndex];

// नया चार्ट नमूना श्रृंखलाएँ, श्रेणियाँ और मान रखता है।
var chart = slide.Shapes.AddChart(ChartType.ClusteredColumn, 20, 20, 500, 200);

var series = chart.ChartData.Series[firstSeriesIndex];
series.ParentSeriesGroup.Overlap = overlapPercent;

presentation.Save("series_overlap.pptx", SaveFormat.Pptx);
```

परिणाम:

![श्रृंखला ओवरलैप](series_overlap.png)

## **श्रृंखला फ़िल रंग बदलें**

पूरे श्रृंखला के लिये डिफ़ॉल्ट फ़िल सेट करने हेतु [IChartSeries.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/format/) का उपयोग करें। यदि बिंदु के पास पहले से स्पष्ट फ़िल है, तो उसका [IChartDataPoint.Format](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/format/) सेटिंग उस बिंदु के लिये श्रृंखला फ़िल को ओवरराइड करती है।

निम्न उदाहरण पहली श्रृंखला पर ठोस नीला फ़िल लागू करता है:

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

परिणाम:

![श्रृंखला रंग](series_color.png)

## **श्रृंखला नाम बदलें**

श्रृंखला नाम चार्ट डेटा वर्कबुक में संग्रहीत होता है और सामान्यतः लिजेंड में दिखाया जाता है। क्लस्टर्ड कॉलम चार्ट के डिफ़ॉल्ट वर्कबुक में, सेल B1 पंक्ति 0, स्तंभ 1 पर स्थित है और पहली श्रृंखला का नाम रखता है। नीचे के उदाहरण में नामांकित कॉन्स्टैंट्स इस संरचना को स्पष्ट करते हैं:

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

आप [IChartSeries.Name](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/name/) द्वारा पहले से संदर्भित सेल को भी अपडेट कर सकते हैं। यह तरीका मौजूदा चार्ट में किसी विशिष्ट पंक्ति या स्तंभ को मानने से बचाता है:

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

परिणाम:

![श्रृंखला नाम](series_name.png)

### **कई सेल्स से नाम वाली श्रृंखला बनाएं**

जब उत्पाद नाम और रिपोर्टिंग अवधि अलग‑अलग वर्कबुक सेल्स में संग्रहीत हों, तो सम्मिलित श्रृंखला नाम उपयोगी होता है। उदाहरण के लिये, आप B1 में `Product A` और C1 में `2026` को एक ही श्रृंखला नाम में संयोजित कर सकते हैं, जबकि दोनों भाग स्रोत सेल्स से जुड़े रहें।

[IChartDataWorkbook.GetCellCollection](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/getcellcollection/) का उपयोग करके नाम रेंज प्राप्त करें, फिर उसे [IChartSeriesCollection.Add](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriescollection/add/) में पास करें। `skipHiddenCells` पैरामीटर नियंत्रित करता है कि छिपे हुए सेल्स शामिल हों या नहीं: `true` उन्हें बाहर रखता है, `false` शामिल करता है। यह उदाहरण `false` का प्रयोग करके नाम रेंज के सभी सेल्स को शामिल करता है।

निम्न उदाहरण एक प्रेजेंटेशन बनाता है जिसमें एक श्रृंखला और दो डेटा पॉइंट्स हैं। सेल B1:C1 केवल श्रृंखला नाम देता है; A2:A3 श्रेणी लेबल; B2:B3 संख्यात्मक मान।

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

// ये दो सेल्स श्रृंखला का नाम प्रदान करती हैं।
workbook.GetCell(0, 0, 1, "Product A");
workbook.GetCell(0, 0, 2, "2026");
var nameCells = workbook.GetCellCollection("Sheet1!$B$1:$C$1", skipHiddenCells: false);
var series = chart.ChartData.Series.Add(nameCells, ChartType.ClusteredColumn);

// अलग-अलग सेल्स श्रेणियां और संख्यात्मक डेटा पॉइंट्स प्रदान करती हैं।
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

परिणामी श्रृंखला नाम `Product A 2026` है, दो सेल मानों के बीच एक स्पेस के साथ। लिजेंड इसे दो कॉलम के लिये एक ही एंट्री के रूप में दिखाता है। नीचे का चित्र सहेजे गए प्रेजेंटेशन से रेंडर किया गया है:

![North और South मानों वाले कॉलम चार्ट और लिजेंड में सम्मिलित श्रृंखला नाम Product A 2026](composite_series_name.png)

### **श्रृंखला नामों के स्रोत सेल्स प्राप्त करें**

किसी श्रृंखला नाम के स्रोत को जानने के लिये, [IChartSeries.Name](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/name/) पढ़ें और उसका [DataSourceType](https://reference.aspose.com/slides/net/aspose.slides.charts/ibasechartvalue/datasourcetype/) जांचें। `Worksheet` के लिये, [GetCellsAddressInWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/istringchartvalue/getcellsaddressinworkbook/) नाम प्रदान करने वाले सेल्स का पता लौटाता है। यह पता श्रृंखला के संख्यात्मक मानों को छोड़ देता है और चार्ट के पूर्ण डेटा रेंज का प्रतिनिधित्व नहीं करता।

अन्य स्रोत प्रकारों के लिये यह मेथड खाली स्ट्रिंग लौटाता है। किसी श्रृंखला के पास फिर भी नाम (जैसे स्ट्रिंग लिटरल) हो सकता है, भले ही कोई वर्कशीट पता उपलब्ध न हो।

निम्न उदाहरण मानता है कि `sample.pptx` की पहली स्लाइड पर पहला आकार एक चार्ट है। कुछ श्रृंखला नाम वर्कशीट सेल्स से आते हैं, और एक स्ट्रिंग लिटरल है। उदाहरण प्रत्येक नाम, उसका स्रोत प्रकार, और उपलब्ध होने पर कार्यपत्रक पता प्रिंट करता है:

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

## **स्वचालित श्रृंखला फ़िल रंग प्राप्त करें**

[IChartSeries.GetAutomaticSeriesColor](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/getautomaticseriescolor/) श्रृंखला इंडेक्स और चार्ट शैली से गणना किया गया रंग लौटाता है। यह वह रंग है जो तब उपयोग होता है जब श्रृंखला फ़िल स्पष्ट रूप से निर्धारित नहीं किया गया हो। मेथड को कॉल करने से गणना किया गया रंग पढ़ा जाता है; यह नया फ़िल असाइन नहीं करता।

निम्न उदाहरण प्रत्येक डिफ़ॉल्ट श्रृंखला का स्वचालित रंग प्रिंट करता है:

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

डिफ़ॉल्ट चार्ट शैली के लिये उदाहरण आउटपुट:

```text
Series 0: ff4f81bd
Series 1: ffc0504d
Series 2: ff9bbb59
```

सटीक रंग चार्ट शैली और थीम पर निर्भर करते हैं।

## **एक चार्ट श्रृंखला के लिये इनवर्ट फ़िल रंग सेट करें**

बार, कॉलम और बबल श्रृंखलाओं के लिये, [IChartSeries.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertifnegative/) नकारात्मक मानों को अलग फ़िल के साथ दिखा सकता है। नियमित श्रृंखला फ़िल को ठोस सेट करें, इनवर्ज़न सक्षम करें, और नकारात्मक‑मान रंग को [IChartSeries.InvertedSolidFillColor](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertedsolidfillcolor/) के माध्यम से असाइन करें। नकारात्मक संख्याएँ वर्कबुक में अपरिवर्तित रहती हैं; केवल उनका प्रदर्शन रंग बदलता है।

निम्न उदाहरण डिफ़ॉल्ट चार्ट डेटा को एक श्रृंखला से बदलता है। वर्कशीट पंक्ति 0 में श्रृंखला नाम, स्तंभ 0 में श्रेणी नाम, और स्तंभ 1 में मान होते हैं:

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

परिणाम:

![इनवर्टेड ठोस फ़िल रंग](inverted_solid_fill_color.png)

आप एक बिंदु के लिये [IChartDataPoint.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/invertifnegative/) के माध्यम से इनवर्ज़न सक्षम कर सकते हैं। नीचे के उदाहरण में श्रृंखला के लिये इनवर्ज़न अक्षम है और केवल चयनित बिंदु के लिये सक्षम है। बिंदु को नकारात्मक मान भी असाइन किया गया है ताकि प्रभाव दिख सके:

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

## **एक विशिष्ट डेटा पॉइंट मान को साफ़ करें**

एक बिंदु को खाली करने के लिये, जबकि अन्य बिंदु बना रहे, उसका बैकिंग वर्कबुक सेल `null` सेट करें। कॉलम चार्ट के लिये, प्लॉट किया गया मान [IChartDataPoint.YValue](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/yvalue/) के माध्यम से उपलब्ध है। डेटा पॉइंट उसी श्रेणी स्थिति पर रहता है, पर चार्ट उसकी मान को ब्लैंक मान सेटिंग्स के अनुसार खाली मान लेता है।

निम्न उदाहरण पहली श्रृंखला के दूसरे बिंदु को ही साफ़ करता है:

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

स्कैटर चार्ट अलग‑अलग X और Y सेल्स का उपयोग करते हैं, और बबल चार्ट एक आकार सेल भी उपयोग करता है। केवल उस सेल को साफ़ करें जो आप हटाना चाहते हैं। सभी बिंदुओं को हटाने हेतु [IChartDataPointCollection.Clear](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/clear/) का प्रयोग न करें, क्योंकि यह मेथड पूरी श्रृंखला के डेटा पॉइंट्स को हटा देता है।

## **खाली सेल्स के प्रदर्शन को नियंत्रित करें**

छिपे हुए सेल्स जिनमें मान होते हैं, वे खाली सेल्स से अलग होते हैं। छिपी हुई पंक्तियों और स्तंभों से डेटा शामिल या बाहर करने के लिये देखें [Include Data from Hidden Rows and Columns](/slides/hi/net/chart-workbook/#include-data-from-hidden-rows-and-columns)।

एक खाली वर्कबुक सेल अनुपलब्ध डेटा दर्शाता है; `0` वाला सेल ज्ञात संख्यात्मक मान दर्शाता है। एक सेल को खाली बनाने के लिये [IChartDataCell.Value](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatacell/value/) को `null` सेट करें। संख्यात्मक शून्य शून्य ही रहता है, चाहे ब्लैंक‑सेल सेटिंग कुछ भी हो।

खाली सेल्स को चार्ट कैसे दिखाए, यह चुनने के लिये [IChart.DisplayBlanksAs](https://reference.aspose.com/slides/net/aspose.slides.charts/ichart/displayblanksas/) का उपयोग करें। यह सेटिंग पूरे चार्ट पर लागू होती है। यह ब्लैंक्स के प्लॉट को बदलती है, बिना खाली वर्कबुक सेल को शून्य या इंटरपोलेटेड मान से भरते हुए।

निम्न स्वावलंबी उदाहरण एक लाइन चार्ट बनाता है जिसमें एक श्रृंखला है, दिन 3 का मान साफ़ करता है, और प्रत्येक मोड के साथ वही चार्ट सहेजता है। कोई इनपुट फ़ाइल आवश्यक नहीं है। [IChartDataWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/) वर्कशीट 0, स्तंभ 0 को श्रेणी लेबल के लिये, और स्तंभ 1 को मानों के लिये उपयोग करता है; पंक्ति 0 में श्रृंखला नाम रहता है। अंतिम डेटा `10, 20, empty, 30, 40` है।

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

// Leave Day 3 genuinely empty, while retaining its category and data point.
workbook.GetCell(0, 3, 1).Value = null;

var modes = new[] { DisplayBlanksAsType.Gap, DisplayBlanksAsType.Zero, DisplayBlanksAsType.Span };
foreach (var mode in modes)
{
    chart.DisplayBlanksAs = mode;
    presentation.Save($"empty_cells_{mode}.pptx", SaveFormat.Pptx);
}
```

प्रत्येक आउटपुट फ़ाइल सहेजने से पहले असाइन किया गया मोड दर्शाती है: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx`, और `empty_cells_Span.pptx`। केवल एक संस्करण सहेजने के लिये, वांछित मोड असाइन करें और प्रेजेंटेशन को एक बार सहेजें, सभी मोड पर इटरेट न करें।

नीचे की तुलना सभी तीन फ़ाइलों में समान डेटा दिखाती है। प्रत्येक केस में दिन 3 वर्कबुक में खाली है:

![एक ही डेटा वाले लाइन चार्ट: Gap दिन 3 पर लाइन को तोड़ता है, Zero लाइन को शून्य पर गिराता है, और Span दिन 2 को दिन 4 से जोड़ता है।](display_blanks_as.png)

दृश्य प्रभाव चार्ट प्रकार पर निर्भर करता है। लाइन चार्ट सभी तीन मोड की आसान तुलना संभव बनाता है। बार और कॉलम चार्ट में अनुपलब्ध श्रेणी के ऊपर जोड़ने के लिये कोई लाइन नहीं होती, इसलिए `Span` ऊपर दिखाया गया कनेक्टिंग सेगमेंट उत्पन्न नहीं कर सकता; एक लापता कॉलम और शून्य‑ऊँचाई वाला कॉलम भी समान दिख सकते हैं। इसी तरह, केवल मार्कर वाले स्कैटर चार्ट में कोई कनेक्टिंग लाइन नहीं होती। सभी चार्ट प्रकारों में तीन अलग‑अलग परिणामों की अपेक्षा न करें; अपने उपयोग वाले प्रकार के लिये आउटपुट जाँचें।

## **श्रृंखला गैप विथ सेट करें**

गैप विथ आसन्न बार या कॉलम क्लस्टर के बीच का अंतर है, जिसे बार या कॉलम की चौड़ाई के प्रतिशत में व्यक्त किया जाता है। ओवरलैप की तरह, यह पैरेंट श्रृंखला समूह से संबंधित है, न कि किसी एकल श्रृंखला से। समूह के लिये एक बार [IChartSeriesGroup.GapWidth](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/gapwidth/) सेट करें। बड़ी वैल्यू क्लस्टर के बीच अधिक अंतर बनाती है; छोटी वैल्यू उन्हें घना करती है।

निम्न उदाहरण गैप विथ बदलता है और केवल अंतिम प्रेजेंटेशन को सहेजता है:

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

परिणाम:

![गैप विथ](gap_width.png)

## **श्रृंखला लाइनों को दिखाएँ या छुपाएँ**

श्रृंखला लाइनों से चार्ट के संबंधित भाग दृश्य रूप से जुड़े रहते हैं। समर्थित स्टैक्ड बार और OfPie चार्ट में उन्हें दिखाने या छुपाने के लिये [IChartSeriesGroup.HasSeriesLines](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/hasserieslines/) का प्रयोग करें। दो‑आयामी स्टैक्ड बार और कॉलम चार्ट में, वे श्रेणियों के पार संबंधित स्टैक सीमाओं को जोड़ते हैं। Pie of Pie और Bar of Pie चार्ट में, वे मुख्य प्लॉट को द्वितीयक प्लॉट से जोड़ते हैं। यह सेटिंग अन्य चार्ट प्रकारों के लिये सामान्य कनेक्टर नहीं है।

[IChartSeries.ParentSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/parentseriesgroup/) के माध्यम से समूह तक पहुँचें। यह सेटिंग समूह की प्रत्येक श्रृंखला पर लागू होती है। [IChartSeries.HasSeriesLines](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/hasserieslines/) केवल पढ़ने योग्य है और पैरेंट समूह की सेटिंग को प्रतिबिंबित करती है; इसे अपडेट करने के लिये समूह प्रॉपर्टी बदलें।

निम्न उदाहरण डिफ़ॉल्ट डेटा के साथ एक [PieOfPie](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) चार्ट बनाता है। यह श्रृंखला लाइनों को सक्षम और फिर अक्षम करके दो प्रेजेंटेशन सहेजता है, तुलना के लिये।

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

| श्रृंखला लाइनों को सक्षम | श्रृंखला लाइनों को अक्षम |
| --- | --- |
| ![शृंखला लाइनों के साथ Pie of Pie चार्ट](series_lines_enabled.png) | ![शृंखला लाइनों के बिना Pie of Pie चार्ट](series_lines_disabled.png) |
| दोनों लाइनें मुख्य पाई को द्वितीयक पाई से जोड़ती हैं। | दोनों पाई दिखाई देते हैं, पर कनेक्टिंग लाइने छुपी होती हैं। |

श्रृंखला लाइनों को डेटा लेबल लीडर लाइनों से अलग किया जाता है, जो लेबल को डेटा पॉइंट से जोड़ती हैं; ग्रिडलाइन, जो चार्ट अक्षों के साथ अंतराल दर्शाती हैं; और लाइन चार्ट की लाइने, जो डेटा मानों को दर्शाती हैं। यह सेटिंग इन तत्वों को नियंत्रित नहीं करती।

## **अक्सर पूछे जाने वाले प्रश्न**

**कौन‑से चार्ट प्रकार डेटा श्रृंखला का समर्थन करते हैं?**

[ChartType](https://reference.aspose.com/slides/net/aspose.slides.charts/charttype/) एन्‍युमरेशन द्वारा प्रतिनिधित्व किए गये सभी चार्ट प्रकार डेटा का उपयोग करते हैं, पर उनकी श्रृंखलाओं की वैल्यू संरचना या सेटिंग्स समान नहीं होती। उदाहरण के लिये, श्रेणी चार्ट में श्रेणियां और मान होते हैं, स्कैटर में X और Y मान, और बबल में बबल आकार जोड़ते हैं। श्रृंखला प्रकार से मेल खाती डेटा‑पॉइंट निर्माण विधि का उपयोग करें। ओवरलैप और गैप विथ जैसे विकल्प केवल संगत बार या कॉलम समूहों पर लागू होते हैं।

**चार्ट श्रृंखला समूह क्या है?**

[IChartSeriesGroup](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/) संगत श्रृंखलाओं को समेटता है जो समूह‑स्तर की प्लॉटिंग सेटिंग साझा करती हैं। एक संयोजन चार्ट में एक से अधिक समूह हो सकते हैं, इसलिए एक श्रृंखला के माध्यम से पहुँचा गया समूह सभी श्रृंखलाओं को आवश्यक नहीं कि बदल दे।

**क्या नए बनाए गए चार्ट में डिफ़ॉल्ट डेटा होता है?**

हां। डिफ़ॉल्ट रूप से, [IShapeCollection.AddChart](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addchart/) नमूना श्रृंखलाओं, श्रेणियों और मानों को बनाता है। आप उन सेल्स को संपादित कर सकते हैं या पूरी तरह कस्टम डेटा सेट जोड़ने से पहले श्रृंखला और श्रेणी संग्रह दोनों को साफ़ कर सकते हैं। एक ओवरलोड भी डिफ़ॉल्ट डेटा के बिना चार्ट बना सकता है।

**चार्ट ऑब्जेक्ट वर्कबुक सेल्स से कैसे जुड़े होते हैं?**

श्रृंखला नाम, श्रेणी लेबल और डेटा‑पॉइंट मान [IChartDataWorkbook](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdataworkbook/) में सेल्स को संदर्भित करते हैं। संदर्भित सेल को बदलने से संबंधित चार्ट घटक अपडेट हो जाता है। कस्टम डेटा बनाते समय, श्रेणी पंक्तियों और श्रृंखला‑मान पंक्तियों को इस प्रकार संरेखित रखें कि प्रत्येक बिंदु इच्छित श्रेणी के नीचे प्लॉट हो।

**मैं पूरी श्रृंखला को नहीं, बल्कि एक बिंदु को कैसे साफ़ करूँ?**

संबंधित मान सेल को `null` सेट करें ताकि बिंदु का श्रेणी स्थिति बना रहे, लेकिन उसका मान ब्लैंक माना जाए। [IChartDataPointCollection.Clear](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapointcollection/clear/) केवल तब प्रयोग करें जब आप पूरी श्रृंखला के सभी बिंदु हटाना चाहते हों, क्योंकि यह मेथड संग्रह से सभी डेटा पॉइंट्स को हटा देता है।

**खाली बिंदु कैसे दिखाए जाते हैं?**

परिणाम चार्ट प्रकार और [IChart.DisplayBlanksAs](https://reference.aspose.com/slides/net/aspose.slides.charts/ichart/displayblanksas/) पर निर्भर करता है। समर्थित चार्ट ब्लैंक्स को गैप, शून्य मान या पड़ोसी बिंदुओं को जोड़कर दिखा सकते हैं। अपने प्रेजेंटेशन में गायब डेटा के अर्थ के अनुसार सेटिंग चुनें। पूर्ण उदाहरण और दृश्य तुलना के लिये देखें [Control the Display of Empty Cells](#control-the-display-of-empty-cells)।

**नकारात्मक मान कैसे फ़ॉर्मेट होते हैं?**

समर्थित बार, कॉलम और बबल श्रृंखलाओं के लिये, [IChartSeries.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertifnegative/) सक्षम करें और [IChartSeries.InvertedSolidFillColor](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseries/invertedsolidfillcolor/) से नकारात्मक‑मान रंग असाइन करें। आप एक व्यक्तिगत बिंदु के लिये [IChartDataPoint.InvertIfNegative](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartdatapoint/invertifnegative/) के माध्यम से व्यवहार को ओवरराइड कर सकते हैं। ये प्रॉपर्टीज़ फ़ॉर्मेटिंग को प्रभावित करती हैं, संग्रहीत संख्यात्मक मानों को नहीं।

**जब श्रृंखला और बिंदु दोनों फ़ॉर्मेटेड हों, तो कौन‑सा फ़ॉर्मेट जीतता है?**

स्पष्ट बिंदु फ़ॉर्मेटिंग उस बिंदु के लिये प्रधान होती है। अन्य बिंदु स्पष्ट श्रृंखला फ़ॉर्मेट या, यदि श्रृंखला फ़ॉर्मेट परिभाषित नहीं है, तो ऑटोमैटिक चार्ट शैली और थीम का उपयोग जारी रखते हैं। समूह प्रॉपर्टीज़ जैसे ओवरलैप और गैप विथ लेआउट को नियंत्रित करती हैं और बिंदु‑स्तर की फ़ॉर्मेटिंग ओवरराइड नहीं करतीं।

**एक चार्ट अधिकतम कितनी श्रृंखला रख सकता है?**

Aspose.Slides कोई अलग‑अलग निर्धारित श्रृंखला‑गणना सीमा नहीं लगाता। व्यावहारिक रूप से, प्रस्तुति फ़ाइल की सीमाएँ, उपलब्ध मेमोरी, रेंडरिंग समय और चार्ट की पठनीयता उपयोगी सीमा तय करती हैं।

**जब कॉलम बहुत नज़दीक या बहुत दूर हों, तो मुझे क्या बदलना चाहिए?**

उपयुक्त पैरेंट श्रृंखला समूह पर [IChartSeriesGroup.GapWidth](https://reference.aspose.com/slides/net/aspose.slides.charts/ichartseriesgroup/gapwidth/) सेट करें। मान बढ़ाकर क्लस्टर के बीच स्थान बढ़ाएँ, या घटाकर क्लस्टर को निकट लाएँ।