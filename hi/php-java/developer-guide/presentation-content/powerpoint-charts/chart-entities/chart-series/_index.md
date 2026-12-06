---
title: PHP में प्रस्तुतियों में चार्ट डेटा श्रृंखला प्रबंधन करें
linktitle: डेटा श्रृंखला
type: docs
url: /hi/php-java/chart-series/
keywords:
- चार्ट श्रृंखला
- श्रृंखला ओवरलैप
- श्रृंखला रंग
- श्रृंखला नाम
- डेटा बिंदु
- वर्कबुक कोशिका
- श्रृंखला गैप
- नकारात्मक मान
- PowerPoint
- प्रस्तुति
- PHP
- Aspose.Slides
description: "PHP के साथ प्रस्तुतियों में चार्ट श्रृंखला, डेटा बिंदु, वर्कबुक कोशिकाएँ, फॉर्मेटिंग, ओवरलैप, गैप चौड़ाई और नकारात्मक मानों को कैसे प्रबंधित करें, सीखें।"
---
## **सारांश**

एक चार्ट अपने प्लॉटेड मानों को वर्कबुक कोशिकाओं में या सीधे संख्यात्मक लिटेरल के रूप में संग्रहीत कर सकता है। एक [ChartSeries](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/) एक संबंधित मानों के सेट का प्रतिनिधित्व करता है, और प्रत्येक [ChartDataPoint](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/) उस श्रृंखला में एक बिंदु को दर्शाता है। [ChartCategory](https://reference.aspose.com/slides/php-java/aspose.slides/chartcategory/) ऑब्जेक्ट्स लेबल या समूहित मान प्रदान करते हैं जो श्रृंखलाओं द्वारा साझा किए जाते हैं। डिफ़ॉल्ट डेटा के साथ बनाए गए चार्ट्स में, श्रृंखला नाम, श्रेणियां और बिंदु मान [ChartDataCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/) ऑब्जेक्ट्स का उपयोग करते हैं जो चार्ट वर्कबुक से आते हैं।

एक सामान्य श्रेणी चार्ट के लिए, डिफ़ॉल्ट वर्कबुक श्रृंखला नामों के लिए पंक्ति 0, श्रेणी नामों के लिए कॉलम 0 और शेष कोशिकाओं में श्रृंखला मानों का उपयोग करता है। [ChartDataWorkbook::getCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCell) को पास किए गए कार्यपत्रक, पंक्ति और कॉलम अनुक्रमणिकाएँ शून्य-आधारित होती हैं। यह लेआउट तब उपयोगी होता है जब आप डिफ़ॉल्ट डेटा के साथ एक चार्ट बनाते हैं, लेकिन यह मान लेना सही नहीं है कि हर मौजूदा चार्ट इसका उपयोग करता है। लोडेड प्रस्तुति के लिए, वर्कबुक मान बदलने से पहले श्रृंखला, श्रेणियां और डेटा बिंदुओं द्वारा संदर्भित कोशिकाओं की जाँच करें।

चार्ट सेटिंग्स के तीन अलग-अलग दायरे होते हैं:

- श्रृंखला‑स्तर की सेटिंग्स, जैसे [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat), एक श्रृंखला के सभी बिंदुओं के लिए डिफ़ॉल्ट रूप प्रदान करती हैं।
- डेटा‑बिंदु सेटिंग्स, जैसे [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat), एक बिंदु के लिए श्रृंखला रूप को अधिलेखित करती हैं।
- समूह सेटिंग्स उन संगत श्रृंखलाओं पर लागू होती हैं जो एक ही [ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) से संबंधित होती हैं। जब आपको ओवरलैप या गैप‑विथ जैसी विकल्प सेट करने हों, तो [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) के माध्यम से समूह तक पहुँचें।

जब कोई स्पष्ट बिंदु या श्रृंखला भराव सेट नहीं किया गया हो, तो चार्ट शैली और थीम स्वचालित रूप से उपस्थिति निर्धारित करती हैं। जब दोनों ही श्रृंखला और बिंदु फॉर्मेट मौजूद हों, तो बिंदु फॉर्मेट उस बिंदु के लिए प्राथमिकता लेता है।

![chart-series-powerpoint](chart-series-powerpoint.png)

क्लस्टर्ड सिलेंडर चार्ट के लिए, देखें कि कैसे [changing the 3D series type or bar shape](/slides/hi/php-java/3d-chart/#change-the-3d-series-type-and-bar-shape) पहली श्रृंखला को प्रभावित करता है।

## **सांख्यिकीय लिटेरल का उपयोग करके श्रृंखला मान सेट करें**

जब श्रृंखला मान एप्लिकेशन डेटा या गणनाओं से आते हैं और उन्हें कार्यपत्रक कोशिका संदर्भों की आवश्यकता नहीं होती, तो संख्यात्मक लिटेरल का उपयोग करें। प्रत्येक बिंदु के [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) परिणाम को [setAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#setAsLiteralDouble) के माध्यम से असाइन करने से पहले [setDataSourceTypeForValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues) को [DataSourceType::DoubleLiterals](https://reference.aspose.com/slides/php-java/aspose.slides/datasourcetype/) के साथ कॉल करें।

संग्रह सेटिंग उस श्रृंखला में सभी बिंदु मानों के स्रोत प्रकार को नियंत्रित करती है। प्रत्येक बिंदु मान की [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/) विधि चयनित प्रकार को दर्शाती है; इसे संग्रह सेटिंग के माध्यम से बदलें। `Worksheet` के साथ, संदर्भित कोशिका तक पहुँचने के लिए [getAsCell](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsCell) का उपयोग करें। `DoubleLiterals` के साथ, संख्या को सीधे पढ़ने या लिखने के लिए [getAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) या `setAsLiteralDouble` का प्रयोग करें।

निम्न उदाहरण डिफ़ॉल्ट श्रृंखला और श्रेणियों के साथ एक कॉलम चार्ट बनाता है, फिर पहले श्रृंखला के मौजूदा बिंदुओं को 10, 20 आदि गणना किए गए मान असाइन करता है। यह प्रस्तुति को सहेजता है, फिर से खोलता है, और संग्रहीत मानों को प्रिंट करता है।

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

बिंदु मान स्रोत प्रकार [ChartData::getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getDataSourceType) से अलग है, जो चार्ट की आंतरिक या बाहरी वर्कबुक कॉन्फ़िगरेशन को पहचानता है। संख्यात्मक लिटेरल का उपयोग करने से स्वयं एम्बेडेड वर्कबुक हटता नहीं है। इस उदाहरण में, वर्कबुक श्रेणी लेबल, श्रृंखला नाम और अन्य श्रृंखलाओं के लिए उपलब्ध रहती है। वर्कबुक प्रबंधन के लिए देखें [Chart Workbook](/slides/hi/php-java/chart-workbook/)।

स्कैटर और बबल चार्ट के लिए, क्रमशः [setDataSourceTypeForXValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) और [setDataSourceTypeForYValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) का उपयोग करके [getXValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getXValue) और [getYValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getYValue) के स्रोत चुनें। बबल चार्ट additionally [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) का उपयोग करके [getBubbleSize](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getBubbleSize) के स्रोत चुनते हैं। प्रत्येक लागू स्रोत को `DoubleLiterals` पर सेट करें, फिर उस मूल्य के `setAsLiteralDouble` के माध्यम से संख्याएँ असाइन करें।

## **चार्ट श्रृंखला ओवरलैप सेट करें**

[ChartSeries::getOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getOverlap) 2D चार्ट में बार या कॉलम के ओवरलैप की मात्रा को -100 से 100 प्रतिशत तक रिपोर्ट करता है। यह पैरेंट श्रृंखला समूह पर सेटिंग का केवल‑पढ़ने योग्य प्रतिबिंब है। उस समूह में सभी संगत श्रृंखलाओं को अपडेट करने के लिए [ChartSeriesGroup::setOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setOverlap) का उपयोग करें। यह विकल्प उन चार्ट प्रकारों पर लागू होता है जो समूहित बार या कॉलम दिखाते हैं; यह संयोजन चार्ट में असंबंधित श्रृंखला समूहों को प्रभावित नहीं करता।

निम्न उदाहरण वह समूह ओवरलैप सेट करता है जिसमें पहली श्रृंखला शामिल है:

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$overlapPercent = 30;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    // नया चार्ट नमूना श्रृंखलाएँ, श्रेणियाँ और मान शामिल करता है।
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

परिणाम:

![The series overlap](series_overlap.png)

## **श्रृंखला भराव रंग बदलें**

पूरी श्रृंखला के लिए डिफ़ॉल्ट भराव सेट करने के लिए [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat) का उपयोग करें। यदि किसी बिंदु के पास पहले से स्पष्ट भराव है, तो उसका [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat) सेटिंग उस बिंदु के लिए श्रृंखला भराव को अधिलेखित करती है।

निम्न उदाहरण पहली श्रृंखला पर सॉलिड नीला भराव लागू करता है:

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

परिणाम:

![The color of the series](series_color.png)

## **श्रृंखला नाम बदलें**

एक श्रृंखला नाम चार्ट डेटा वर्कबुक में संग्रहीत होता है और सामान्यतः लीजेंड में प्रदर्शित होता है। क्लस्टर्ड कॉलम चार्ट के लिए डिफ़ॉल्ट वर्कबुक में, कोशिका B1 (पंक्ति 0, कॉलम 1) में पहली श्रृंखला का नाम होता है। नीचे दिए गए उदाहरण में नामित चर इस संरचना को स्पष्ट करते हैं:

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

आप [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) द्वारा पहले से संदर्भित कोशिका को भी अपडेट कर सकते हैं। यह तरीका मौजूदा चार्ट में किसी विशेष पंक्ति या कॉलम मानने से बचता है:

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

परिणाम:

![The series name](series_name.png)

### **कई कोशिकाओं से नाम वाला श्रृंखला बनाएं**

जब उत्पाद नाम और रिपोर्टिंग अवधि अलग‑अलग वर्कबुक कोशिकाओं में संग्रहीत हों, तो संयुक्त श्रृंखला नाम उपयोगी रहता है। उदाहरण के लिए, आप B1 में `Product A` और C1 में `2026` को एकल श्रृंखला नाम में मिलाकर दोनों भागों को उनके स्रोत कोशिकाओं से लिंक रख सकते हैं।

नाम रेंज प्राप्त करने के लिए [ChartDataWorkbook::getCellCollection](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCellCollection) का उपयोग करें, फिर उस संग्रह को [ChartSeriesCollection::add](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriescollection/#add) को पास करें। `skipHiddenCells` तर्क यह नियंत्रित करता है कि छिपी हुई कोशिकाएँ शामिल होंगी या नहीं: `true` उन्हें बाहर रखता है, जबकि `false` शामिल करता है। यह उदाहरण `false` का उपयोग करके नाम रेंज में सभी कोशिकाएँ शामिल करता है।

निम्न उदाहरण एक प्रस्तुति बनाता है जिसमें एक श्रृंखला और दो डेटा बिंदु होते हैं। कोशिकाएँ B1:C1 केवल श्रृंखला नाम प्रदान करती हैं; A2:A3 श्रेणी लेबल देते हैं, और B2:B3 संख्यात्मक मान देते हैं।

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

    // इन दो कोशिकाएँ श्रृंखला नाम प्रदान करती हैं।
    $workbook->getCell(0, 0, 1, "Product A");
    $workbook->getCell(0, 0, 2, "2026");
    $nameCells = $workbook->getCellCollection('Sheet1!$B$1:$C$1', false);
    $series = $chart->getChartData()->getSeries()->add($nameCells, ChartType::ClusteredColumn);

    // अलग-अलग कोशिकाएँ श्रेणियाँ और संख्यात्मक डेटा बिंदु प्रदान करती हैं।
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

परिणामस्वरूप श्रृंखला नाम `Product A 2026` होगा, दो कोशिका मानों के बीच एक स्पेस के साथ। लीजेंड इसे दोनों स्तंभों के लिए एक प्रविष्टि के रूप में दिखाता है। नीचे छवि परिणाम दर्शाती है:

![Column chart with North and South values and the composite series name Product A 2026 in the legend](composite_series_name.png)

### **श्रृंखला नामों के स्रोत कोशिकाओं को प्राप्त करें**

किसी श्रृंखला नाम के स्रोत का पता लगाने के लिए, [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) पढ़ें और उसका [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/#getDataSourceType) जांचें। `Worksheet` के लिए, [getCellsAddressInWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) उन कोशिकाओं का पता लौटाता है जो नाम प्रदान करती हैं। यह पता श्रृंखला के संख्यात्मक मानों को बाहर रखता है और चार्ट के पूर्ण डेटा रेंज को दर्शाता नहीं है।

अन्य स्रोत प्रकारों के लिए, विधि एक खाली स्ट्रिंग लौटाती है। एक श्रृंखला अभी भी नाम रख सकती है, जैसे स्ट्रिंग लिटेरल, भले ही कोई कार्यपत्रक पता उपलब्ध न हो।

निम्न उदाहरण मानता है कि `sample.pptx` की पहली स्लाइड पर पहला आकार एक चार्ट है। कुछ श्रृंखला नाम कार्यपत्रक कोशिकाओं से आते हैं, और एक स्ट्रिंग लिटेरल है। उदाहरण प्रत्येक नाम, उसके स्रोत प्रकार, और उपलब्ध होने पर कार्यपत्रक पता प्रिंट करता है।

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

## **स्वचालित श्रृंखला भराव रंग प्राप्त करें**

[ChartSeries::getAutomaticSeriesColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getAutomaticSeriesColor) श्रृंखला अनुक्रमणिका और चार्ट शैली के आधार पर गणना किया गया रंग लौटाता है। यह वह रंग है जो तब उपयोग होता है जब श्रृंखला भराव स्पष्ट रूप से परिभाषित नहीं होता। यह विधि गणना किया गया रंग पढ़ती है; यह नया भराव असाइन नहीं करती।

निम्न उदाहरण प्रत्येक डिफ़ॉल्ट श्रृंखला का स्वचालित रंग प्रिंट करता है:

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

डिफ़ॉल्ट चार्ट शैली के लिए उदाहरण आउटपुट:

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

सटीक रंग चार्ट शैली और थीम पर निर्भर करते हैं।

## **एक चार्ट श्रृंखला के लिए इनवर्ट भराव रंग सेट करें**

बार, कॉलम और बबल श्रृंखलाओं के लिए, [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) नकारात्मक मानों को अलग भराव के साथ प्रदर्शित कर सकता है। नियमित श्रृंखला भराव को सॉलिड सेट करें, इनवर्शन सक्षम करें, और नकारात्मक‑मान रंग को [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) से असाइन करें। नकारात्मक संख्या वर्कबुक में अपरिवर्तित रहती है; केवल उसका प्रदर्शित रंग बदलता है।

निम्न उदाहरण डिफ़ॉल्ट चार्ट डेटा को एक श्रृंखला से बदलता है। कार्यपत्रक पंक्ति 0 में श्रृंखला नाम, कॉलम 0 में श्रेणी नाम, और कॉलम 1 में मान होते हैं:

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

परिणाम:

![The inverted solid fill color](inverted_solid_fill_color.png)

आप [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) के माध्यम से एक बिंदु के लिए इनवर्शन सक्षम कर सकते हैं। नीचे के उदाहरण में श्रृंखला के लिये इनवर्शन अक्षम किया गया है और केवल चयनित बिंदु के लिए सक्षम किया गया है। प्रभाव दिखाने के लिये बिंदु को नकारात्मक मान भी असाइन किया गया है:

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

## **विशिष्ट डेटा बिंदु मान साफ़ करें**

एक बिंदु को खाली करने के लिये, लेकिन अन्य बिंदुओं को नहीं हटाने के लिये, उसकी बैकिंग वर्कबुक कोशिका को `null` सेट करें। कॉलम चार्ट में, प्लॉटेड मान [ChartDataPoint::getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) के माध्यम से उपलब्ध होता है। डेटा बिंदु वही श्रेणी स्थिति बनाये रखता है, लेकिन चार्ट उसे खाली मान के रूप में मानता है, जैसा कि चार्ट की खाली‑मान सेटिंग्स में परिभाषित है।

निम्न उदाहरण पहली श्रृंखला के दूसरे बिंदु को ही साफ़ करता है:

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

स्कैटर चार्ट अलग‑अलग X और Y कोशिकाओं का उपयोग करते हैं, और बबल चार्ट में एक आकार कोशिका भी होती है। केवल उस कोशिका को साफ़ करें जो हटाए जाने वाले मान को दर्शाती है। जब आप अन्य बिंदुओं को बनाए रखना चाहते हैं, तो [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear) न कॉल करें, क्योंकि यह विधि श्रृंखला के सभी डेटा बिंदुओं को हटा देती है।

## **खाली कोशिकाओं के प्रदर्शन को नियंत्रित करें**

छुपी हुई कोशिकाएँ जिनमें मान होते हैं, वे खाली कोशिकाओं से अलग मामला है। छुपी हुई कार्यपत्रक पंक्तियों और स्तम्भों से डेटा को शामिल या बाहर करने के लिए देखें [Include Data from Hidden Rows and Columns](/slides/hi/php-java/chart-workbook/#include-data-from-hidden-rows-and-columns)।

एक खाली कार्यपत्रक कोशिका अनुपस्थित डेटा का प्रतिनिधित्व करती है; `0` वाला कोशिका ज्ञात संख्यात्मक मान दर्शाता है। किसी कोशिका को खाली करने के लिये [ChartDataCell::setValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/#setValue) को `null` के साथ कॉल करें। संख्यात्मक शून्य खाली‑कोशिका सेटिंग से अप्रभावित रहता है।

[Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) का उपयोग करके चुनें कि चार्ट खाली कोशिकाओं को कैसे दिखाता है। यह सेटिंग पूरे चार्ट पर लागू होती है। यह खाली मानों को प्लॉट करने के तरीके को बदलती है, बिना खाली कार्यपत्रक कोशिका को शून्य या इंटरपोलेटेड मान से भरने के।

निम्न स्वनिहित उदाहरण एक लाइन चार्ट बनाता है जिसमें एक श्रृंखला होती है, दिन 3 के मान को साफ़ करता है, और प्रत्येक मोड के साथ वही चार्ट सहेजता है। इनपुट फ़ाइल की आवश्यकता नहीं है। [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) कार्यपत्रक 0, कॉलम 0 को श्रेणी लेबल और कॉलम 1 को मान के लिये उपयोग करता है; पंक्ति 0 में श्रृंखला नाम रहता है। अंतिम डेटा `10, 20, empty, 30, 40` है।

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

    // Day 3 को वास्तव में खाली छोड़ें, जबकि उसकी श्रेणी और डेटा बिंदु को बरकरार रखें।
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

प्रत्येक आउटपुट फ़ाइल सहेजने से पहले असाइन किए गये मोड को संग्रहीत करती है: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx`, और `empty_cells_Span.pptx`। केवल एक संस्करण सहेजने के लिये, इच्छित मोड असाइन करें और प्रस्तुति को एक बार सहेजें, बजाय मोडों पर लूप चलाने के।

नीचे तुलना में तीनों फ़ाइलों में एक ही डेटा दिखाया गया है। दिन 3 प्रत्येक केस में कार्यपत्रक में खाली है:

![Line charts with identical data: Gap breaks the line at Day 3, Zero drops the line to zero, and Span connects Day 2 to Day 4.](display_blanks_as.png)

दृश्य प्रभाव चार्ट प्रकार पर निर्भर करता है। लाइन चार्ट में तीनों मोड आसानी से तुलना योग्य होते हैं। बार और कॉलम चार्ट में लाइनी नहीं होती, इसलिए `Span` ऊपर दिखाए गये जुड़ाव खंड को उत्पन्न नहीं कर सकता; एक गायब कॉलम और शून्य‑ऊँचाई वाला कॉलम भी समान दिख सकते हैं। इसी प्रकार, केवल मार्कर वाले स्कैटर चार्ट में कोई जुड़ाव लाइन नहीं होती। सभी चार्ट प्रकारों में तीन अलग परिणामों की उम्मीद न रखें; आप जिस प्रकार का उपयोग करते हैं, उसके आउटपुट को जाँचें।

## **श्रृंखला गैप‑विथ सेट करें**

गैप‑विथ ब adjacent बार या कॉलम क्लस्टर्स के बीच का स्थान है, जो बार या कॉलम की चौड़ाई के प्रतिशत में व्यक्त किया जाता है। ओवरलैप की तरह, यह पैरेंट श्रृंखला समूह से जुड़ा होता है, न कि व्यक्तिगत श्रृंखला से। समूह के लिये एक बार [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) कॉल करें। बड़ा मान क्लस्टर्स के बीच अधिक जगह बनाता है; छोटा मान उन्हें अधिक घना बनाता है।

निम्न उदाहरण गैप‑विथ बदलता है और केवल अंतिम प्रस्तुति को सहेजता है:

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

परिणाम:

![The gap width](gap_width.png)

## **श्रृंखला लाइनों को दिखाएँ या छिपाएँ**

श्रृंखला लाइनों से चार्ट के संबंधित भाग दृश्य रूप से जुड़े होते हैं। समर्थित स्टैक्ड बार और ऑफ‑पाई चार्ट में इन्हें दिखाने या छिपाने के लिये [ChartSeriesGroup::setSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setSeriesLines) का उपयोग करें। द्वि‑आयामी स्टैक्ड बार और कॉलम चार्ट में, वे श्रेणियों के बीच संबंधित स्टैक सीमाओं को जोड़ते हैं। पाई‑ऑफ़‑पाई और बार‑ऑफ़‑पाई चार्ट में, वे मुख्य प्लॉट को द्वितीयक प्लॉट से जोड़ते हैं। यह सेटिंग अन्य चार्ट प्रकारों के लिये सामान्य कनेक्टर नहीं है।

समूह तक पहुँचने के लिये [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) का प्रयोग करें। यह सेटिंग समूह की प्रत्येक श्रृंखला पर लागू होती है। [ChartSeries::hasSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#hasSeriesLines) केवल‑पढ़ने योग्य है और पैरेंट समूह की सेटिंग को दर्शाता है; इसे अपडेट करने के लिये समूह के setter को कॉल करें।

निम्न उदाहरण एक [ChartType::PieOfPie](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) चार्ट बनाता है जिसमें डिफ़ॉल्ट डेटा होता है। यह श्रृंखला लाइनों को सक्षम और फिर अक्षम करके दो प्रस्तुति सहेजता है, जिससे तुलना के लिये दो फ़ाइलें बनती हैं।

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
| दोनों लाइनों से मुख्य पाई द्वितीयक पाई से जुड़ती है। | दोनों पाई दृश्य रहते हैं, लेकिन कनेक्टिंग लाइनों को छिपाया गया है। |

श्रृंखला लाइनों का डेटा लेबल लीडर लाइनों, ग्रिडलाइन, या लाइन चार्ट की लाइनों से अलग अर्थ है। यह सेटिंग उन तत्वों को नियंत्रित नहीं करती।

## **अक्सर पूछे जाने वाले प्रश्न**

**कौन से चार्ट प्रकार डेटा श्रृंखला को सपोर्ट करते हैं?**

[ChartType](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) एन्‍यूमरेशन द्वारा प्रतिनिधित्व किए गये सभी चार्ट प्रकार डेटा का उपयोग करते हैं, लेकिन उनकी श्रृंखलाओं की संरचना या सेटिंग्स समान नहीं होती। उदाहरण के लिये, श्रेणी चार्ट में श्रेणियां और मान होते हैं, स्कैटर में X और Y मान, और बबल में बबल आकार होते हैं। श्रृंखला प्रकार से मेल खाने वाला डेटा‑बिंदु निर्माण विधि उपयोग करें। ओवरलैप और गैप‑विथ जैसे विकल्प केवल संगत बार या कॉलम समूहों पर लागू होते हैं।

**एक चार्ट श्रृंखला समूह क्या है?**

[ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) संगत श्रृंखलाओं को रखता है जो समूह‑स्तर के प्लॉटिंग सेटिंग्स साझा करती हैं। एक संयोजन चार्ट में एक से अधिक समूह हो सकते हैं, इसलिए एक श्रृंखला के माध्यम से पहुँचा गया समूह बदलने से जरूरी नहीं कि चार्ट की सभी श्रृंखलाएँ बदलें।

**क्या नई बनाई गई चार्ट में डिफ़ॉल्ट डेटा होता है?**

हाँ। डिफ़ॉल्ट रूप से, [ShapeCollection::addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) नमूना श्रृंखलाएँ, श्रेणियाँ और मान बनाता है। आप इन कोशिकाओं को संपादित कर सकते हैं या पूरी तरह कस्टम डेटा सेट जोड़ने से पहले श्रृंखला और श्रेणी संग्रह को साफ़ कर सकते हैं। एक ओवरलोड भी डिफ़ॉल्ट डेटा के बिना चार्ट बना सकता है।

**चार्ट ऑब्जेक्ट वर्कबुक कोशिकाओं से कैसे जुड़े होते हैं?**

श्रृंखला नाम, श्रेणी लेबल और डेटा‑बिंदु मान एक [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) में कोशिकाओं को संदर्भित करते हैं। किसी संदर्भित कोशिका को बदलने से संबंधित चार्ट तत्व अपडेट हो जाता है। जब आप कस्टम डेटा बनाते हैं, तो श्रेणी पंक्तियों और श्रृंखला‑मान पंक्तियों को इस प्रकार संरेखित रखें कि प्रत्येक बिंदु इच्छित श्रेणी के नीचे प्लॉट हो।

**कैसे मैं पूरी श्रृंखला की बजाय केवल एक बिंदु साफ़ करूँ?**

बिंदु को खाली रखने के लिये उसकी मान कोशिका को `null` सेट करें, ताकि उसकी श्रेणी स्थिति बनी रहे। जब आप सभी बिंदुओं को हटाना चाहते हैं तभी [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear) को कॉल करें, क्योंकि यह विधि पूरी श्रृंखला के सभी बिंदुओं को हटा देती है।

**खाली बिंदु कैसे प्रदर्शित होते हैं?**

परिणाम चार्ट प्रकार और [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) में सेट किए गये मान पर निर्भर करता है। समर्थित चार्ट खाली को गैप, शून्य मान या पड़ोसी बिंदुओं को जोड़कर दिखा सकते हैं। अपनी प्रस्तुति में अनुपस्थित डेटा के अर्थ के अनुसार सेटिंग चुनें। पूर्ण उदाहरण और दृश्य तुलना के लिये देखें [Control the Display of Empty Cells](#control-the-display-of-empty-cells)।

**नकारात्मक मानों को कैसे फॉर्मेट किया जाता है?**

समर्थित बार, कॉलम और बबल श्रृंखलाओं के लिये, [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) कॉल करें और [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) से प्राप्त रंग सेट करें। आप व्यक्तिगत बिंदु के लिये व्यवहार को [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) से अधिलेखित कर सकते हैं। ये विधियाँ फॉर्मेटिंग को प्रभावित करती हैं, न कि संग्रहित संख्यात्मक मानों को।

**जब श्रृंखला और बिंदु दोनों फॉर्मेट हों, तो कौन जीतेगा?**

स्पष्ट डेटा‑बिंदु फॉर्मेटिंग उस बिंदु के लिये प्राथमिकता लेती है। अन्य बिंदु स्पष्ट श्रृंखला फॉर्मेट या, जब श्रृंखला फॉर्मेट परिभाषित नहीं है, स्वचालित चार्ट शैली और थीम का उपयोग जारी रखते हैं। समूह सेटिंग्स जैसे ओवरलैप और गैप‑विथ लेआउट नियंत्रित करती हैं और बिंदु‑स्तर की फॉर्मेट ओवरराइड नहीं होती।

**क्या चार्ट में श्रृंखला की संख्या पर कोई सीमा है?**

Aspose.Slides कोई अलग‑अलग निश्चित श्रृंखला‑गणना सीमा नहीं रखता। व्यावहारिक रूप से, प्रस्तुति फ़ाइल की सीमाएँ, उपलब्ध मेमोरी, रेंडरिंग समय और चार्ट की पठनीयता एक उपयोगी सीमा निर्धारित करती हैं।

**जब कॉलम बहुत पास या बहुत दूर हों तो क्या बदलना चाहिए?**

उपयुक्त पैरेंट श्रृंखला समूह पर [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) कॉल करें। मान बढ़ाने से क्लस्टर्स के बीच की जगह बढ़ेगी, मान घटाने से वे करीब आएँगे।