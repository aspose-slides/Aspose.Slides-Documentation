---
title: Python में प्रस्तुतियों में चार्ट डेटा सीरीज़ प्रबंधित करें
linktitle: डेटा सीरीज़
type: docs
url: /hi/python-java/chart-series/
keywords:
- चार्ट सीरीज़
- सीरीज़ ओवरलैप
- सीरीज़ रंग
- सीरीज़ नाम
- डेटा बिंदु
- वर्कबुक सेल
- सीरीज़ गैप
- नकारात्मक मान
- PowerPoint
- प्रेज़ेंटेशन
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java के साथ प्रस्तुतियों में चार्ट सीरीज़, डेटा बिंदु, वर्कबुक सेल, फ़ॉर्मेटिंग, ओवरलैप, गैप चौड़ाई और नकारात्मक मानों को प्रबंधित करना सीखें।"
---
## **अवलोकन**

एक चार्ट अपने प्लॉट किए गए मानों को वर्कबुक कोशिकाओं में या सीधे संख्यात्मक लिटरल के रूप में संग्रहीत कर सकता है। एक [ChartSeries](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/) एक संबंधित मानों के सेट का प्रतिनिधित्व करता है, और हर [ChartDataPoint](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/) उस सीरीज़ में एक बिंदु का प्रतिनिधित्व करता है। [ChartCategory](https://reference.aspose.com/slides/python-java/aspose.slides/chartcategory/) वस्तुएँ लेबल या समूहिंग मान प्रदान करती हैं जो सीरीज़ द्वारा साझा किए जाते हैं। डिफ़ॉल्ट डेटा के साथ बनाए गए चार्ट में, सीरीज़ नाम, श्रेणियां, और बिंदु मान चार्ट वर्कबुक से [ChartDataCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatacell/) वस्तुओं का उपयोग करते हैं।

एक सामान्य श्रेणी चार्ट के लिए, डिफ़ॉल्ट वर्कबुक में पंक्ति 0 में सीरीज़ नाम, स्तम्भ 0 में श्रेणी नाम, और शेष कोशिकाएँ सीरीज़ मानों के लिए रखी जाती हैं। [ChartDataWorkbook.getCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCell) को पास किए गये कार्यपत्रक, पंक्ति और स्तम्भ अनुक्रमांक शून्य‑आधारित होते हैं। यह लेआउट तब उपयोगी होता है जब आप डिफ़ॉल्ट डेटा के साथ चार्ट बनाते हैं, लेकिन यह मान न रखें कि हर मौजूदा चार्ट इसे उपयोग करता है। लोड किए गए प्रेज़ेंटेशन के लिए, सीरीज़, श्रेणियों और डेटा बिंदुओं द्वारा संदर्भित कोशिकाओं को बदलने से पहले जाँचें।

चार्ट सेटिंग्स के तीन विभिन्न स्तर होते हैं:

- सीरीज़‑स्तर की सेटिंग्स, जैसे [ChartSeries.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getFormat), एक सीरीज़ में सभी बिंदुओं के लिए डिफ़ॉल्ट रूप प्रदान करती हैं।
- डेटा‑बिंदु सेटिंग्स, जैसे [ChartDataPoint.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getFormat), एक बिंदु के लिए सीरीज़ रूप को ओवरराइड करती हैं।
- ग्रुप सेटिंग्स उन संगत सीरियों पर लागू होती हैं जो एक ही [ChartSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/) से संबंधित हैं। जब आपको ओवरलैप या गैप चौड़ाई जैसे विकल्प सेट करने की आवश्यकता हो, तो [ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getParentSeriesGroup) के माध्यम से ग्रुप तक पहुँचें।

जब कोई स्पष्ट बिंदु या सीरीज़ फ़िल नहीं सेट किया जाता है, तो चार्ट शैली और थीम स्वचालित रूप से रूप निर्धारित करती हैं। जब दोनों सीरीज़ और बिंदु फ़ॉर्मेटिंग मौजूद होते हैं, तो बिंदु फ़ॉर्मेटिंग उस बिंदु के लिए प्राथमिकता लेती है।

![चार्ट-सीरीज़-पावरपॉइंट](chart-series-powerpoint.png)

क्लस्टर्ड सिलिंडर चार्ट के लिए, देखें कि कैसे [3डी सीरीज़ प्रकार या बार आकार बदलना](/slides/hi/python-java/3d-chart/#change-the-3d-series-type-and-bar-shape) पहली सीरीज़ को प्रभावित करता है।

## **संख्यात्मक लिटरल का उपयोग करके सीरीज़ मान सेट करें**

जब सीरीज़ मान एप्लिकेशन डेटा या गणनाओं से आते हैं और उन्हें कार्यपत्रक सेल संदर्भों की आवश्यकता नहीं होती, तो संख्यात्मक लिटरल का उपयोग करें। प्रत्येक बिंदु के [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getValue) परिणाम को [setAsLiteralDouble](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#setAsLiteralDouble) के माध्यम से सौंपने से पहले [setDataSourceTypeForValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues) को [DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/python-java/aspose.slides/datasourcetype/#DoubleLiterals) के साथ कॉल करें।

कलेक्शन सेटिंग उस सीरीज़ में सभी बिंदु मानों के स्रोत प्रकार को नियंत्रित करती है। प्रत्येक बिंदु मान की [getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/basechartvalue/#getDataSourceType) विधि चयनित प्रकार की रिपोर्ट देती है; इसे कलेक्शन सेटिंग के द्वारा बदलें। `Worksheet` के साथ, संदर्भित सेल तक पहुँचने के लिए [getAsCell](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#getAsCell) का प्रयोग करें। `DoubleLiterals` के साथ, संख्या को सीधे पढ़ने या लिखने के लिए [getAsLiteralDouble](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) या `setAsLiteralDouble` का उपयोग करें।

निम्न उदाहरण एक कॉलम चार्ट बनाता है जिसमें डिफ़ॉल्ट सीरीज़ और श्रेणियां होती हैं, फिर पहले सीरीज़ के मौजूदा बिंदुओं को गणना किए गए 10, 20, … मान असाइन करता है। यह प्रेज़ेंटेशन को सहेजता है, पुनः खोलता है, और संग्रहित मानों को प्रिंट करता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, DataSourceType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 300)
    series = chart.getChartData().getSeries().get_Item(0)

    series.getDataPoints().setDataSourceTypeForValues(DataSourceType.DoubleLiterals)
    for i in range(series.getDataPoints().size()):
        series.getDataPoints().get_Item(i).getValue().setAsLiteralDouble((i + 1) * 10)

    presentation.save("numeric_literals.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()

reopened_presentation = Presentation("numeric_literals.pptx")
try:
    reopened_slide = reopened_presentation.getSlides().get_Item(0)
    reopened_chart = reopened_slide.getShapes().get_Item(0)
    reopened_series = reopened_chart.getChartData().getSeries().get_Item(0)
    for point in reopened_series.getDataPoints():
        print(point.getValue().getAsLiteralDouble())
finally:
    reopened_presentation.dispose()
```

बिंदु मान स्रोत प्रकार [ChartData.getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#getDataSourceType) से अलग है, जो चार्ट की आंतरिक या बाहरी वर्कबुक कॉन्फ़िगरेशन की पहचान करता है। संख्यात्मक लिटरल का उपयोग स्वयं एम्बेडेड वर्कबुक को नहीं हटाता। इस उदाहरण में, वर्कबुक श्रेणी लेबल, सीरीज़ नाम, और अन्य सीरियों के लिए उपलब्ध रहता है। वर्कबुक प्रबंधन के लिए देखें [Chart Workbook](/slides/hi/python-java/chart-workbook/)।

स्कैटर और बबल चार्ट के लिए, क्रमशः [setDataSourceTypeForXValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) और [setDataSourceTypeForYValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) का उपयोग करके [getXValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getXValue) और [getYValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getYValue) के स्रोत चुनें। बबल चार्ट additionally [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) को [getBubbleSize](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getBubbleSize) के लिए उपयोग करता है। प्रत्येक लागू स्रोत को `DoubleLiterals` पर सेट करें, फिर उस मान के `setAsLiteralDouble` द्वारा संख्याएँ असाइन करें।

## **चार्ट सीरीज़ ओवरलैप सेट करें**

[ChartSeries.getOverlap](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getOverlap) रिपोर्ट करता है कि 2D चार्ट में बार या कॉलम कितने प्रतिशत तक ओवरलैप होते हैं, -100 से 100 प्रतिशत तक। यह पैरेंट सीरीज़ ग्रुप की सेटिंग का केवल‑पढ़ने‑योग्य प्रोजेक्शन है। सभी संगत सीरीज़ को अपडेट करने के लिए [ChartSeriesGroup.setOverlap](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setOverlap) का प्रयोग करें। यह विकल्प उन चार्ट प्रकारों पर लागू होता है जो समूहित बार या कॉलम प्रदर्शित करते हैं; संयोजन चार्ट में असंबंधित सीरीज़ ग्रुप पर इसका कोई प्रभाव नहीं पड़ता।

निम्न उदाहरण ग्रुप के ओवरलैप को सेट करता है जिसमें पहला सीरीज़ शामिल है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

first_slide_index = 0
first_series_index = 0
overlap_percent = 30

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    # नया चार्ट नमूना सीरीज़, श्रेणियां और मान शामिल करता है।
    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    series.getParentSeriesGroup().setOverlap(overlap_percent)

    presentation.save("series_overlap.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

परिणाम:

![सीरीज़ ओवरलैप](series_overlap.png)

## **सीरीज़ फ़िल रंग बदलें**

पूरे सीरीज़ के लिए डिफ़ॉल्ट फ़िल सेट करने हेतु [ChartSeries.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getFormat) का उपयोग करें। यदि कोई बिंदु पहले से स्पष्ट फ़िल रखता है, तो उसका [ChartDataPoint.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getFormat) सेटिंग उस बिंदु के लिए सीरीज़ फ़िल को ओवरराइड करती है।

निम्न उदाहरण पहले सीरीज़ पर ठोस नीला फ़िल लागू करता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, FillType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

first_slide_index = 0
first_series_index = 0

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    series.getFormat().getFill().setFillType(FillType.Solid)
    series.getFormat().getFill().getSolidFillColor().setColor(Color.BLUE)

    presentation.save("series_color.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

परिणाम:

![सीरीज़ रंग](series_color.png)

## **सीरीज़ नाम बदलें**

एक सीरीज़ नाम चार्ट डेटा वर्कबुक में संग्रहीत होता है और सामान्यतः लीजन में प्रदर्शित होता है। क्लस्टर्ड कॉलम चार्ट के डिफ़ॉल्ट वर्कबुक में, सेल B1 पंक्ति 0, स्तम्भ 1 पर स्थित होता है और पहला सीरीज़ नाम रखता है। नीचे दिए गये उदाहरण में नामित चर इस संरचना को स्पष्ट करते हैं:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

first_slide_index = 0
worksheet_index = 0
series_name_row_index = 0
first_series_column_index = 1

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    workbook = chart.getChartData().getChartDataWorkbook()
    series_name_cell = workbook.getCell(worksheet_index, series_name_row_index, first_series_column_index)
    series_name_cell.setValue("Revenue")

    presentation.save("series_name.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

आप [ChartSeries.getName](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getName) द्वारा पहले से संदर्भित सेल को भी अपडेट कर सकते हैं। यह तरीका मौजूदा चार्ट में किसी विशिष्ट पंक्ति और स्तम्भ को मानने से बचता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

first_slide_index = 0
first_series_index = 0
first_name_cell_index = 0

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    series_name_cell = series.getName().getAsCells().get_Item(first_name_cell_index)
    series_name_cell.setValue("Revenue")

    presentation.save("series_name.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

परिणाम:

![सीरीज़ नाम](series_name.png)

### **कई कोशिकाओं से बना नाम रखने वाली सीरीज़ बनाएं**

जब उत्पाद नाम और रिपोर्टिंग अवधि अलग-अलग वर्कबुक कोशिकाओं में संग्रहीत हों, तब संयुक्त सीरीज़ नाम उपयोगी होता है। उदाहरण के लिये, आप `Product A` को B1 और `2026` को C1 में रख कर इन दोनों को एक ही सीरीज़ नाम में जोड़ सकते हैं, जबकि दोनों भाग अपने स्रोत कोशिकाओं से जुड़े रहें।

[ChartDataWorkbook.getCellCollection](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCellCollection) का उपयोग करके नाम रेंज प्राप्त करें, फिर उस संग्रह को [ChartSeriesCollection.add](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriescollection/#add) को पास करें। `skipHiddenCells` तर्क यह नियंत्रित करता है कि छिपी हुई कोशिकाएँ शामिल हों या नहीं: `True` उन्हें छोड़ देता है, जबकि `False` शामिल करता है। यह उदाहरण `False` का उपयोग करके नाम रेंज की प्रत्येक कोशिका को शामिल करता है।

निम्न उदाहरण एक प्रेज़ेंटेशन बनाता है जिसमें एक सीरीज़ और दो डेटा बिंदु होते हैं। कोशिकाएँ B1:C1 केवल सीरीज़ नाम प्रदान करती हैं; A2:A3 श्रेणी लेबल देती हैं, और B2:B3 संख्यात्मक मान देती हैं।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 50, 50, 620, 180)

    chart.getChartData().getSeries().clear()
    chart.getChartData().getCategories().clear()
    chart.setLegend(True)

    workbook = chart.getChartData().getChartDataWorkbook()
    workbook.clear(0)

    # ये दो कोशिकाएँ सीरीज़ नाम प्रदान करती हैं।
    workbook.getCell(0, 0, 1, "Product A")
    workbook.getCell(0, 0, 2, "2026")
    name_cells = workbook.getCellCollection("Sheet1!$B$1:$C$1", False)
    series = chart.getChartData().getSeries().add(name_cells, ChartType.ClusteredColumn)

    # अलग-अलग कोशिकाएँ श्रेणियां और संख्यात्मक डेटा बिंदु प्रदान करती हैं।
    north_category = workbook.getCell(0, 1, 0, "North")
    south_category = workbook.getCell(0, 2, 0, "South")
    chart.getChartData().getCategories().add(north_category)
    chart.getChartData().getCategories().add(south_category)
    north_value = workbook.getCell(0, 1, 1, jpype.JInt(120))
    south_value = workbook.getCell(0, 2, 1, jpype.JInt(150))
    series.getDataPoints().addDataPointForBarSeries(north_value)
    series.getDataPoints().addDataPointForBarSeries(south_value)

    presentation.save("composite_series_name.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

परिणामी सीरीज़ नाम `Product A 2026` है, दो सेल मानों के बीच एक स्पेस के साथ। लीजन इसे दोनों कॉलम के एक एकल प्रविष्टि के रूप में दिखाता है। नीचे चित्र परिणाम दर्शाता है:

![उत्पाद A 2026 संकलित सीरीज़ नाम के साथ उत्तरी और दक्षिणी मानों के साथ कॉलम चार्ट](composite_series_name.png)

### **सीरीज़ नामों के स्रोत कोशिकाएँ प्राप्त करें**

सीरीज़ नाम कहाँ से आया है जानने के लिये, [ChartSeries.getName](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getName) पढ़ें और उसके [getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/basechartvalue/#getDataSourceType) को जांचें। `Worksheet` के लिये, [getCellsAddressInWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) उन कोशिकाओं का पता लौटाता है जो नाम सप्लाई करती हैं। यह पता सीरीज़ के संख्यात्मक मानों को बाहर रखता है और चार्ट के सम्पूर्ण डेटा रेंज का प्रतिनिधित्व नहीं करता।

अन्य स्रोत प्रकारों के लिये, विधि एक खाली स्ट्रिंग लौटाती है। किसी सीरीज़ का नाम अभी भी हो सकता है, जैसे एक स्ट्रिंग लिटरल, भले ही कार्यपत्रक पता उपलब्ध न हो।

निम्न उदाहरण मानता है कि `sample.pptx` के पहले स्लाइड पर पहला शेप एक चार्ट है। कुछ सीरीज़ नाम कार्यपत्रक कोशिकाओं से आते हैं, और एक स्ट्रिंग लिटरल है। उदाहरण प्रत्येक नाम, उसका स्रोत प्रकार, और उपलब्ध होने पर उसका कार्यपत्रक पता प्रिंट करता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Chart, DataSourceType, Presentation

presentation = Presentation("sample.pptx")
try:
    chart = presentation.getSlides().get_Item(0).getShapes().get_Item(0)

    if isinstance(chart, Chart):
        for series in chart.getChartData().getSeries():
            name = series.getName()
            address = name.getCellsAddressInWorkbook()
            source_type = name.getDataSourceType()
            source = "Worksheet" if source_type == DataSourceType.Worksheet else "StringLiterals"

            print(f"Series name: {name}")
            print(f"Data source: {source}")
            print(f"Worksheet address: {address}" if address else "No worksheet address is available for this source type.")
    else:
        print("The first shape is not a chart.")
finally:
    presentation.dispose()
```

## **स्वचालित सीरीज़ फ़िल रंग प्राप्त करें**

[ChartSeries.getAutomaticSeriesColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getAutomaticSeriesColor) सीरीज़ अनुक्रमांक और चार्ट शैली से गणना किया गया रंग लौटाता है। यह वही रंग है जो तब उपयोग होता है जब सीरीज़ फ़िल स्पष्ट रूप से परिभाषित नहीं हो। इस विधि को कॉल करने से गणना किया गया रंग पढ़ा जाता है; यह नया फ़िल असाइन नहीं करता।

निम्न उदाहरण प्रत्येक डिफ़ॉल्ट सीरीज़ का स्वचालित रंग प्रिंट करता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation

first_slide_index = 0

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series_count = chart.getChartData().getSeries().size()
    for series_index in range(series_count):
        series = chart.getChartData().getSeries().get_Item(series_index)
        automatic_color = series.getAutomaticSeriesColor()
        print(f"Series {series_index}: {automatic_color}")
finally:
    presentation.dispose()
```

डिफ़ॉल्ट चार्ट शैली के लिए उदाहरण आउटपुट:

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

सटीक रंग चार्ट शैली और थीम पर निर्भर करते हैं।

## **एक चार्ट सीरीज़ के लिए इनवर्ट फ़िल रंग सेट करें**

बार, कॉलम और बबल सीरीज़ के लिये, [ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setInvertIfNegative) नकारात्मक मानों को अलग फ़िल के साथ दिखा सकता है। नियमित सीरीज़ फ़िल को ठोस सेट करें, उलट को सक्रिय करें, और नकारात्मक‑मान रंग को [ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getInvertedSolidFillColor) के माध्यम से असाइन करें। नकारात्मक संख्याएँ कार्यपत्रक में अपरिवर्तित रहती हैं; केवल उनके प्रदर्शन रंग बदलता है।

निम्न उदाहरण डिफ़ॉल्ट चार्ट डेटा को एक सीरीज़ से बदलता है। कार्यपत्रक पंक्ति 0 में सीरीज़ नाम, स्तम्भ 0 में श्रेणी नाम, और स्तम्भ 1 में मान होते हैं:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, FillType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

first_slide_index = 0
worksheet_index = 0
header_row_index = 0
category_column_index = 0
first_series_column_index = 1
first_data_row_index = 1

category_names = ["Category 1", "Category 2", "Category 3"]
series_values = [-20, 50, -30]

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)
    chart_data = chart.getChartData()
    workbook = chart_data.getChartDataWorkbook()

    chart_data.getSeries().clear()
    chart_data.getCategories().clear()

    series_name_cell = workbook.getCell(worksheet_index, header_row_index, first_series_column_index, "Series 1")
    chart_type = chart.getType()
    series = chart_data.getSeries().add(series_name_cell, chart_type)

    for category_index in range(len(category_names)):
        data_row_index = first_data_row_index + category_index
        category_name = category_names[category_index]
        series_value = series_values[category_index]

        category_cell = workbook.getCell(worksheet_index, data_row_index, category_column_index, category_name)
        chart_data.getCategories().add(category_cell)

        value_cell = workbook.getCell(worksheet_index, data_row_index, first_series_column_index, series_value)
        series.getDataPoints().addDataPointForBarSeries(value_cell)

    automatic_series_color = series.getAutomaticSeriesColor()
    series.getFormat().getFill().setFillType(FillType.Solid)
    series.getFormat().getFill().getSolidFillColor().setColor(automatic_series_color)
    series.setInvertIfNegative(True)
    series.getInvertedSolidFillColor().setColor(Color.RED)

    presentation.save("inverted_solid_fill_color.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

परिणाम:

![इनवर्टेड सॉलिड फ़िल रंग](inverted_solid_fill_color.png)

आप एक बिंदु के लिये उलट को [ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#setInvertIfNegative) के द्वारा सक्षम कर सकते हैं। अगले उदाहरण में, सीरीज़ के लिये उलट निष्क्रिय है और केवल चयनित बिंदु के लिये सक्षम किया गया है। इस बिंदु को भी नकारात्मक मान असाइन किया गया है ताकि प्रभाव दिखाई दे:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, FillType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

first_slide_index = 0
first_series_index = 0
target_data_point_index = 2
negative_value = -30

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    automatic_series_color = series.getAutomaticSeriesColor()
    series.getFormat().getFill().setFillType(FillType.Solid)
    series.getFormat().getFill().getSolidFillColor().setColor(automatic_series_color)
    series.getInvertedSolidFillColor().setColor(Color.RED)
    series.setInvertIfNegative(False)

    data_point = series.getDataPoints().get_Item(target_data_point_index)
    data_point.getValue().getAsCell().setValue(negative_value)
    data_point.setInvertIfNegative(True)

    presentation.save("data_point_invert_color_if_negative.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **एक विशिष्ट डेटा बिंदु मान साफ़ करें**

एक बिंदु को खाली करने के लिये, अन्य बिंदुओं को हटाए बिना, उसकी आधारभूत कार्यपत्रक कोशिका को `None` सेट करें। कॉलम चार्ट के लिये, प्लॉट किया गया मान [ChartDataPoint.getValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getValue) के द्वारा उपलब्ध होता है। डेटा बिंदु वही श्रेणी स्थिति में रहता है, पर चार्ट उसके मान को ब्लैंक मान सेटिंग्स के अनुसार खाली मानता है।

निम्न उदाहरण पहले सीरीज़ के केवल दूसरे बिंदु को साफ़ करता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

first_slide_index = 0
first_series_index = 0
target_data_point_index = 1

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    data_point = series.getDataPoints().get_Item(target_data_point_index)
    data_point.getValue().getAsCell().setValue(None)

    presentation.save("clear_data_point_value.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

स्कैटर चार्ट अलग‑अलग X और Y कोशिकाओं का प्रयोग करते हैं, और बबल चार्ट additionally एक आकार कोशिका का उपयोग करता है। केवल उस कोशिका को साफ़ करें जो आप हटाना चाहते हैं। जब आप अन्य बिंदुओं को रखना चाहते हैं, तो [ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#clear) को न कॉल करें, क्योंकि यह विधि पूरे कलेक्शन को हटा देती है।

## **खाली कोशिकाओं के प्रदर्शित होने को नियंत्रित करें**

छिपी हुई कोशिकाएं जो मान रखती हैं, वे खाली कोशिकाओं से अलग मामला हैं। छिपी हुई पंक्तियों और स्तम्भों से डेटा को शामिल या बाहर रखने के लिये देखें [Include Data from Hidden Rows and Columns](/slides/hi/python-java/chart-workbook/#include-data-from-hidden-rows-and-columns)।

एक खाली कार्यपत्रक कोशिका अनुपस्थित डेटा दर्शाती है; `0` वाला कोशिका ज्ञात संख्यात्मक मान दर्शाता है। किसी कोशिका को खाली करने के लिये [ChartDataCell.setValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatacell/#setValue) को `None` के साथ कॉल करें। संख्या शून्य खाली‑कोशिका सेटिंग के बावजूद शून्य बना रहता है।

खाली कोशिकाओं के प्रदर्शित होने को चुनने के लिये [Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setDisplayBlanksAs) का उपयोग करें। यह सेटिंग पूरे चार्ट पर लागू होती है और ब्लैंक्स को कैसे प्लॉट किया जायेगा, इसे बदलती है, बिना खाली कार्यपत्रक कोशिका को शून्य या इंटरपोलेटेड मान से भरने के।

निम्न स्व-निहित उदाहरण एक लाइन चार्ट बनाता है जिसमें एक सीरीज़ है, दिन 3 का मान साफ़ करता है, और प्रत्येक मोड के साथ समान चार्ट को सहेजता है। कोई इनपुट फ़ाइल आवश्यक नहीं है। [ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/) कार्यपत्रक 0, स्तम्भ 0 को श्रेणी लेबल के लिये, और स्तम्भ 1 को मानों के लिये उपयोग करता है; पंक्ति 0 में सीरीज़ नाम रखता है। अंतिम डेटा `10, 20, empty, 30, 40` है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, DisplayBlanksAsType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.LineWithMarkers, 40, 40, 640, 400)
    chart_data = chart.getChartData()
    workbook = chart_data.getChartDataWorkbook()

    chart_data.getSeries().clear()
    chart_data.getCategories().clear()

    series_name_cell = workbook.getCell(0, 0, 1, "Measurements")
    series = chart_data.getSeries().add(series_name_cell, chart.getType())
    values = [10, 20, 25, 30, 40]

    for i, value in enumerate(values):
        category_cell = workbook.getCell(0, i + 1, 0, f"Day {i + 1}")
        chart_data.getCategories().add(category_cell)
        value_cell = workbook.getCell(0, i + 1, 1, jpype.JInt(value))
        series.getDataPoints().addDataPointForLineSeries(value_cell)

    # Day 3 को वास्तव में खाली छोड़ें, जबकि उसकी श्रेणी और डेटा बिंदु को बनाए रखें।
    workbook.getCell(0, 3, 1).setValue(None)

    modes = [DisplayBlanksAsType.Gap, DisplayBlanksAsType.Zero, DisplayBlanksAsType.Span]
    mode_names = ["Gap", "Zero", "Span"]
    for mode, mode_name in zip(modes, mode_names):
        chart.setDisplayBlanksAs(mode)
        presentation.save(f"empty_cells_{mode_name}.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

प्रत्येक आउटपुट फ़ाइल उस मोड को सहेजती है जो सहेजने से पहले असाइन किया गया था: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx`, और `empty_cells_Span.pptx`। केवल एक संस्करण सहेजने के लिये, वांछित मोड असाइन करें और प्रेज़ेंटेशन को एक बार सहेजें, मोडों पर इटरशन न करें।

नीचे तुलना दिखाती है कि सभी तीन फ़ाइलों में समान डेटा कैसे दिखता है। दिन 3 सभी मामलों में कार्यपत्रक में खाली है:

![लाइन चार्ट में समान डेटा: गैप दिन 3 पर लाइन को तोड़ता है, ज़ीरो लाइन को शून्य पर ड्रॉप करता है, और स्पैन दिन 2 को दिन 4 से जोड़ता है।](display_blanks_as.png)

दृश्य प्रभाव चार्ट प्रकार पर निर्भर करता है। लाइन चार्ट सभी तीन मोड्स की तुलना आसान बनाता है। बार और कॉलम चार्ट में कोई लाइन नहीं होती जो अनुपलब्ध श्रेणी के उपर जुड़ सके, इसलिए `Span` उपर्युक्त कनेक्टिंग सेगमेंट नहीं बना सकता; एक गायब कॉलम और शून्य‑ऊँचाई वाला कॉलम भी समान दिख सकते हैं। इसी प्रकार, केवल मार्कर वाले स्कैटर चार्ट में कोई कनेक्टिंग लाइन नहीं होती। हर चार्ट प्रकार के लिये तीन अलग‑अलग परिणाम की उम्मीद न रखें; अपने उपयोग के प्रकार के लिये आउटपुट जाँचें।

## **सीरीज़ गैप चौड़ाई सेट करें**

गैप चौड़ाई पड़ोसी बार या कॉलम क्लस्टर के बीच की जगह है, जो बार या कॉलम चौड़ाई के प्रतिशत के रूप में व्यक्त की जाती है। ओवरलैप की तरह, यह पैरेंट सीरीज़ ग्रुप से संबंधित होती है, न कि एकल सीरीज़ से। समूह के लिये एक बार [ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setGapWidth) कॉल करें। बड़ा मान क्लस्टर के बीच अधिक जगह बनाता है; छोटा मान उन्हें घना बनाता है।

निम्न उदाहरण गैप चौड़ाई बदलता है और केवल अंतिम प्रेज़ेंटेशन को सहेजता है:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

first_slide_index = 0
first_series_index = 0
gap_width_percent = 30

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(first_slide_index)

    chart = slide.getShapes().addChart(ChartType.StackedColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    series.getParentSeriesGroup().setGapWidth(gap_width_percent)

    presentation.save("gap_width_30.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

परिणाम:

![गैप चौड़ाई](gap_width.png)

## **सीरीज़ लाइनों को दिखाएँ या छिपाएँ**

सीरीज़ लाइनों का कार्य चार्ट के संबंधित भागों को दृश्य रूप से जोड़ना है। समर्थित स्टैक्ड बार और OfPie चार्ट में इन्हें दिखाने या छिपाने के लिये [ChartSeriesGroup.setSeriesLines](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setSeriesLines) का प्रयोग करें। दो‑आयामी स्टैक्ड बार और कॉलम चार्ट में, ये श्रेणियों के पार संबंधित स्टैक सीमाओं को जोड़ती हैं। Pie of Pie और Bar of Pie चार्ट में, ये मुख्य प्लॉट को द्वितीयक प्लॉट से जोड़ती हैं। यह सेटिंग अन्य चार्ट प्रकारों के लिये सामान्य कनेक्टर नहीं है।

[ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getParentSeriesGroup) के माध्यम से समूह तक पहुँचें। यह सेटिंग उस समूह की हर सीरीज़ पर लागू होती है। [ChartSeries.hasSeriesLines](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#hasSeriesLines) केवल‑पढ़ने‑योग्य है और पैरेंट समूह की सेटिंग को दर्शाता है; इसे अपडेट करने के लिये समूह के setter को कॉल करें।

निम्न उदाहरण एक [PieOfPie](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/#PieOfPie) चार्ट बनाता है जिसमें डिफ़ॉल्ट डेटा है। यह वही चार्ट दो प्रेज़ेंटेशन में सहेजता है—एक में सीरीज़ लाइनों को सक्षम किया गया और दूसरे में निष्क्रिय, तुलना के लिये दो फ़ाइलें बनती हैं।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ChartType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    chart = slide.getShapes().addChart(ChartType.PieOfPie, 50, 50, 600, 400)
    series = chart.getChartData().getSeries().get_Item(0)
    series_group = series.getParentSeriesGroup()

    series_group.setSeriesLines(True)
    presentation.save("series_lines_enabled.pptx", SaveFormat.Pptx)

    series_group.setSeriesLines(False)
    presentation.save("series_lines_disabled.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| सीरीज़ लाइनों को सक्षम | सीरीज़ लाइनों को निष्क्रिय |
| --- | --- |
| ![सीरीज़ लाइन सहित पाई ऑफ़ पाई चार्ट](series_lines_enabled.png) | ![सीरीज़ लाइन बिना पाई ऑफ़ पाई चार्ट](series_lines_disabled.png) |
| दो लाइनों से मुख्य पाई को द्वितीयक पाई से जोड़ा जाता है। | दोनों पाई दृश्यमान रहते हैं, पर कनेक्टिंग लाइनों को छिपा दिया गया है। |

सीरीज़ लाइनों का अंतर डेटा लेबल लीडर लाइनों, ग्रिडलाइन, और लाइन चार्ट की लाइनों से अलग है। यह सेटिंग उन तत्वों को नियंत्रित नहीं करती।

## **FAQ**

**कौन‑से चार्ट प्रकार डेटा सीरीज़ का समर्थन करते हैं?**

[ChartType](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/) enumeration द्वारा दर्शाए गये सभी चार्ट प्रकार डेटा का उपयोग करते हैं, पर उनकी सीरीज़ सबको समान मान संरचना या सेटिंग नहीं मिलती। उदाहरण के लिये, श्रेणी चार्ट श्रेणियों और मानों का उपयोग करते हैं, स्कैटर चार्ट X और Y मानों का, और बबल चार्ट बबल आकार जोड़ते हैं। सीरीज़ प्रकार के अनुसार डेटा‑बिंदु निर्माण विधि चुनें। ओवरलैप और गैप चौड़ाई जैसी विकल्प केवल संगत बार या कॉलम समूहों पर लागू होते हैं।

**एक चार्ट सीरीज़ ग्रुप क्या है?**

एक [ChartSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/) में संगत सीरीज़ होते हैं जो ग्रुप‑स्तर की प्लॉट सेटिंग्स साझा करते हैं। संयोजन चार्ट में एक से अधिक समूह हो सकते हैं, इसलिए एक सीरीज़ के माध्यम से पहुँचा गया ग्रुप बदलना हमेशा सभी सीरीज़ को प्रभावित नहीं करता।

**क्या नया बनाया गया चार्ट डिफ़ॉल्ट डेटा रखता है?**

हाँ। डिफ़ॉल्ट रूप से, [ShapeCollection.addChart](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addChart) नमूना सीरीज़, श्रेणियां, और मान बनाता है। आप उन कोशिकाओं को संपादित कर सकते हैं या पूरी तरह कस्टम डेटा सेट जोड़ने से पहले दोनों सीरीज़ और श्रेणी कलेक्शन को साफ़ कर सकते हैं। एक ओवरलोड भी डिफ़ॉल्ट डेटा के बिना चार्ट बना सकता है।

**चार्ट ऑब्जेक्ट वर्कबुक कोशिकाओं से कैसे जुड़ते हैं?**

सीरीज़ नाम, श्रेणी लेबल, और डेटा‑बिंदु मान [ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/) की कोशिकाओं को संदर्भित करते हैं। संदर्भित कोशिका को बदलने से संबंधित चार्ट तत्व अपडेट हो जाता है। जब आप कस्टम डेटा बनाते हैं, तो श्रेणी पंक्तियों और सीरीज़‑मान पंक्तियों को इस प्रकार संरेखित रखें कि हर बिंदु इच्छित श्रेणी के अंतर्गत प्लॉट हो।

**मैं पूरी सीरीज़ के बजाय केवल एक बिंदु कैसे साफ़ करूँ?**

संबंधित मूल्य कोशिका को `None` सेट करें ताकि बिंदु की श्रेणी स्थिति एक खाली बिंदु के रूप में बनी रहे। केवल उस बिंदु को हटाने के लिये [ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#clear) न कॉल करें, क्योंकि यह विधि उस सीरीज़ के सभी बिंदुओं को हटा देती है।

**खाली बिंदु कैसे प्रदर्शित होते हैं?**

परिणाम चार्ट प्रकार और [Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setDisplayBlanksAs) द्वारा कॉन्फ़िगर किए गये मान पर निर्भर करता है। समर्थित चार्ट ब्लैंक्स को गैप, शून्य मान, या पारस्परिक बिंदुओं को जोड़ कर दिखा सकते हैं। अपनी प्रस्तुति में अनुपलब्ध डेटा के अर्थ के अनुसार उपयुक्त सेटिंग चुनें। पूर्ण उदाहरण और दृश्य तुलना के लिये देखें [Control the Display of Empty Cells](#control-the-display-of-empty-cells)।

**नकारात्मक मानों का फॉर्मेट क्या है?**

समर्थित बार, कॉलम और बबल सीरियों के लिये, [ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setInvertIfNegative) को कॉल करें और [ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getInvertedSolidFillColor) द्वारा लौटाए गये रंग को सेट करें। आप एक व्यक्तिगत बिंदु के लिये [ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#setInvertIfNegative) से व्यवहार को ओवरराइड कर सकते हैं। ये विधियां फॉर्मेटिंग को प्रभावित करती हैं, न कि संग्रहीत संख्यात्मक मानों को।

**जब दोनों सीरीज़ और बिंदु फॉर्मेटेड हों तो कौन‑सी सेटिंग जीतती है?**

विशिष्ट बिंदु के लिये स्पष्ट डेटा‑बिंदु फॉर्मेटिंग प्राथमिकता लेती है। अन्य बिंदु स्पष्ट सीरीज़ फॉर्मेट या, यदि सीरीज़ फॉर्मेट परिभाषित नहीं है, तो स्वचालित चार्ट शैली और थीम का उपयोग जारी रखते हैं। ओवरलैप और गैप चौड़ाई जैसी ग्रुप सेटिंग्स लेआउट को नियंत्रित करती हैं और बिंदु‑स्तर के फॉर्मेटिंग ओवरराइड नहीं हैं।

**क्या चार्ट में सीरीज़ की संख्या पर कोई सीमा है?**

Aspose.Slides कोई अलग‑से‑निर्धारित सीरीज़‑गणना सीमा नहीं लगाता। व्यवहारिक रूप से, प्रस्तुति फ़ाइल सीमाएँ, उपलब्ध स्मृति, रेंडरिंग समय, और चार्ट की पठनीयता उपयोगी सीमा तय करती हैं।

**जब कॉलम बहुत निकट या बहुत दूर हों, तो क्या बदलना चाहिए?**

उचित पैरेंट सीरीज़ ग्रुप पर [ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setGapWidth) को कॉल करें। मान बढ़ाकर क्लस्टर के बीच की जगह बढ़ाएँ, या घटाकर क्लस्टर को करीब लाएँ।