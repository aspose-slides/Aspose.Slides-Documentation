---
title: إدارة سلاسل بيانات المخطط في العروض التقديمية باستخدام Python
linktitle: سلسلة البيانات
type: docs
url: /ar/python-java/chart-series/
keywords:
- سلسلة مخطط
- تداخل السلسلة
- لون السلسلة
- اسم السلسلة
- نقطة البيانات
- خلية دفتر العمل
- فجوة السلسلة
- قيمة سلبية
- PowerPoint
- عرض تقديمي
- Python
- Java
- Aspose.Slides
description: "تعلم كيفية إدارة سلاسل المخطط، نقاط البيانات، خلايا دفتر العمل، التنسيق، التداخل، عرض الفجوة، والقيم السلبية في العروض التقديمية باستخدام Aspose.Slides لPython عبر Java."
---
## **نظرة عامة**

يمكن للمخطط تخزين القيم المرسومة إما في خلايا دفتر العمل أو مباشرة كقيم عددية ثابتة. يمثل **[ChartSeries](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/)** مجموعة واحدة من القيم المرتبطة، ويمثل كل **[ChartDataPoint](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/)** نقطةً في تلك السلسلة. توفر كائنات **[ChartCategory](https://reference.aspose.com/slides/python-java/aspose.slides/chartcategory/)** التسميات أو قيم التجميع المشتركة بين السلاسل. في المخططات التي تُنشأ ببيانات افتراضية، تُستخدم أسماء السلاسل والفئات وقيم النقاط كائنات **[ChartDataCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatacell/)** من دفتر عمل المخطط.

بالنسبة لمخطط الفئات النموذجي، يستخدم دفتر العمل الافتراضي الصف 0 لأسماء السلاسل، والعمود 0 لأسماء الفئات، وتُملأ الخلايا المتبقية بقيم السلاسل. الفهارس الخاصة بالورقة والصف والعمود التي تُمرَّر إلى **[ChartDataWorkbook.getCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCell)** هي فهارس صفرية. هذا التخطيط مفيد عندما تُنشئ مخططًا ببيانات افتراضية، لكن لا تفترض أن كل مخطط موجود يستخدمه. بالنسبة للعرض التقديمي المحمَّل، تحقق من الخلايا التي تُشير إليها السلاسل والفئات والنقاط قبل تعديل قيم دفتر العمل.

إعدادات المخطط لها ثلاث نطاقات مختلفة:

- إعدادات على مستوى السلسلة، مثل **[ChartSeries.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getFormat)**، تُحدد المظهر الافتراضي لكل النقاط في سلسلة واحدة.
- إعدادات على مستوى النقطة، مثل **[ChartDataPoint.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getFormat)**، تتجاوز مظهر السلسلة لنقطة واحدة.
- إعدادات المجموعة تُطبَّق على السلاسل المتوافقة التي تنتمي إلى نفس **[ChartSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/)**. يمكن الوصول إلى المجموعة عبر **[ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getParentSeriesGroup)** عندما تحتاج إلى ضبط خيارات مثل التداخل أو عرض الفجوة.

عند عدم تعيين تعبئة صريحة للنقطة أو السلسلة، يحدد نمط المخطط والموضوع المظهر التلقائي. عندما تكون كل من تنسيقات السلسلة والنقطة موجودة، تُعطى تنسيق النقطة الأولوية لتلك النقطة.

![chart-series-powerpoint](chart-series-powerpoint.png)

في مخطط الأسطوانة المتجمعة، شاهد كيف يؤثر **[changing the 3D series type or bar shape](/slides/ar/python-java/3d-chart/#change-the-3d-series-type-and-bar-shape)** على السلسلة الأولى.

## **تعيين قيم السلاسل باستخدام قيم عددية ثابتة**

استخدم القيم العددية الثابتة عندما تكون قيم السلسلة ناتجة عن بيانات التطبيق أو حسابات ولا تحتاج إلى مراجع خلايا ورقة العمل. استدعِ **[setDataSourceTypeForValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues)** مع **[DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/python-java/aspose.slides/datasourcetype/#DoubleLiterals)** قبل تعيين نتيجة **[getValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getValue)** لكل نقطة عبر **[setAsLiteralDouble](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#setAsLiteralDouble)**.

تتحكم إعدادات الجمع في نوع المصدر لجميع قيم النقاط في تلك السلسلة. تُظهر طريقة **[getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/basechartvalue/#getDataSourceType)** للبيان قيمة كل نقطة النوع المحدد؛ غيِّره عبر إعدادات الجمع. باستخدام **`Worksheet`**، استخدم **[getAsCell](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#getAsCell)** للوصول إلى الخلية المشار إليها. باستخدام **`DoubleLiterals`**، استخدم **[getAsLiteralDouble](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#getAsLiteralDouble)** أو **`setAsLiteralDouble`** لقراءة أو كتابة الرقم مباشرة.

المثال التالي يُنشئ مخطط أعمدة مع سلاسل وفئات افتراضية، ثم يُعيّن القيم المحسوبة 10، 20، إلخ إلى النقاط الموجودة في سلاسلها الأولى. بعد ذلك يُحفظ العرض التقديمي، يُعاد فتحه، ويُطبع القيم المخزَّنة.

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

نوع مصدر قيمة النقطة منفصل عن **[ChartData.getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#getDataSourceType)**، الذي يُحدِّد ما إذا كان دفتر العمل داخليًا أو خارجيًا. استخدام القيم العددية الثابتة لا يُزيل دفتر العمل المضمَّن بحد ذاته. في هذا المثال، يظل دفتر العمل متاحًا لتسميات الفئات، وأسماء السلاسل، والسلاسل الأخرى. انظر **[Chart Workbook](/slides/ar/python-java/chart-workbook/)** لإدارة دفتر العمل.

بالنسبة لمخططات التشتت والفقاعات، استخدم **[setDataSourceTypeForXValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues)** و**[setDataSourceTypeForYValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues)** لاختيار مصادر **[getXValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getXValue)** و**[getYValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getYValue)**. تستخدم مخططات الفقاعات أيضًا **[setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes)** لـ **[getBubbleSize](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getBubbleSize)**. اضبط كل مصدر مناسب إلى `DoubleLiterals` قبل تعيين الأرقام عبر طريقة **`setAsLiteralDouble`** الخاصة بتلك القيمة.

## **تعيين تداخل سلاسل المخطط**

تُظهر **[ChartSeries.getOverlap](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getOverlap)** مقدار تداخل الأعمدة أو الأشرطة في مخطط ثنائي الأبعاد، من -100 إلى 100 بالمئة. إنها إسقاط للقراءة فقط للإعداد على مجموعة السلاسل الأصلية. استخدم **[ChartSeriesGroup.setOverlap](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setOverlap)** لتحديث كل السلاسل المتوافقة في تلك المجموعة. يُطبَّق هذا الخيار على أنواع المخططات التي تعرض أشرطة أو أعمدة مجمَّعة؛ ولا يؤثر على مجموعات السلاسل غير المرتبطة في مخطط مركب.

المثال التالي يعيّن التداخل للمجموعة التي تحتوي السلسلة الأولى:

```python
import jpile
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

    # المخطط الجديد يحتوي على سلاسل عينة وفئات وقيم.
    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    series.getParentSeriesGroup().setOverlap(overlap_percent)

    presentation.save("series_overlap.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

النتيجة:

![تداخل السلاسل](series_overlap.png)

## **تغيير لون تعبئة السلسلة**

استخدم **[ChartSeries.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getFormat)** لتعيين التعبئة الافتراضية لسلسلة كاملة. إذا كان للنقطة تعبئة صريحة، فإن إعداد **[ChartDataPoint.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getFormat)** يتجاوز تعبئة السلسلة لتلك النقطة.

المثال التالي يطبِّق تعبئة صلبة زرقاء على السلسلة الأولى:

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

النتيجة:

![لون السلسلة](series_color.png)

## **تغيير اسم السلسلة**

يُخزَّن اسم السلسلة في دفتر عمل بيانات المخطط ويُعرض عادةً في وسيلة الإيضاح. في دفتر العمل الافتراضي المُنشأ لمخطط أعمدة متجمع، تكون الخلية **B1** في الصف 0، العمود 1 وتحتوي على اسم السلسلة الأولى. المتغيّرات المُسماة في المثال التالي توضح تلك البنية:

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

يمكنك أيضًا تحديث الخلية التي يُشير إليها **[ChartSeries.getName](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getName)**. يَتفادى هذا الأسلوب الافتراض بوجود صف وعمود معينين في مخطط موجود:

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

النتيجة:

![اسم السلسلة](series_name.png)

### **إنشاء سلسلة باسم مُشتق من عدة خلايا**

يكون اسم السلسلة المركَّب مفيدًا عندما يُخزَّن اسم المنتج وفترة التقرير في خلايا دفتر عمل منفصلة. على سبيل المثال، يمكن دمج `Product A` في **B1** و`2026` في **C1** إلى اسم سلسلة واحد مع الحفاظ على ربط كلا الجزأين بخلايا المصدر.

استخدم **[ChartDataWorkbook.getCellCollection](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCellCollection)** لاسترداد نطاق الاسم، ثم مرّر ذلك الجمع إلى **[ChartSeriesCollection.add](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriescollection/#add)**. يتحكم المتغيّر **skipHiddenCells** فيما إذا كانت الخلايا المخفية تُضمَّن: `True` تُستثنِيها، بينما `False` تُضمِّنها. يستخدم هذا المثال `False` لتضمين كل الخلايا في نطاق الاسم.

المثال التالي يُنشئ عرضًا تقديميًا بسلسلة واحدة ونقطتي بيانات. تُزوِّد الخلايا **B1:C1** اسم السلسلة فقط؛ وتُزوِّد الخلايا **A2:A3** تسميات الفئات، وتُزوِّد **B2:B3** القيم العددية.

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

    # هاتان الخليتان تزويدان اسم السلسلة.
    workbook.getCell(0, 0, 1, "Product A")
    workbook.getCell(0, 0, 2, "2026")
    name_cells = workbook.getCellCollection("Sheet1!$B$1:$C$1", False)
    series = chart.getChartData().getSeries().add(name_cells, ChartType.ClusteredColumn)

    # خلايا منفصلة تزويد الفئات ونقاط البيانات العددية.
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

اسم السلسلة الناتج هو `Product A 2026`، مع مسافة بين القيمتين. تُظهر وسيلة الإيضاح ذلك كإدخال واحد للعمودين. تُظهر الصورة أدناه النتيجة:

![مخطط أعمدة مع قيم شمال وجنوب واسم سلسلة مركّب Product A 2026 في وسيلة الإيضاح](composite_series_name.png)

### **الحصول على خلايا المصدر لأسماء السلاسل**

لمعرفة مصدر اسم السلسلة، اقرأ **[ChartSeries.getName](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getName)** وتفقد **[getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/basechartvalue/#getDataSourceType)** الخاص به. بالنسبة إلى **Worksheet**، تُعيد **[getCellsAddressInWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook)** عنوان الخلايا التي تُوفر الاسم. يستثني هذا العنوان القيم العددية للسلسلة ولا يمثل النطاق الكامل لبيانات المخطط.

بالنسبة لأنواع المصادر الأخرى، تُعيد الطريقة سلسلة فارغة. لا تزال السلسلة تستطيع أن يكون لها اسم، مثل سلسلة حرفية، حتى عندما لا يتوفر عنوان ورقة عمل.

المثال التالي يفترض أن الشكل الأول على الشريحة الأولى في **sample.pptx** هو مخطط. بعض أسماء السلاسل تأتي من خلايا ورقة العمل، وإحدى الأسماء هي سلسلة حرفية. يطبع المثال كل اسم، ونوع مصدره، وعنوان ورقة العمل عندما يتوفر.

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

## **الحصول على لون التعبئة التلقائي للسلسلة**

تُعيد **[ChartSeries.getAutomaticSeriesColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getAutomaticSeriesColor)** اللون المحسوب من فهرس السلسلة ونمط المخطط. هذا هو اللون المستخدم عندما لا تُحدَّد تعبئة السلسلة صراحة. قراءة الطريقة تُعيد اللون المحسوب؛ لا تُعيّن تعبئة جديدة.

المثال التالي يطبع اللون التلقائي لكل سلسلة افتراضية:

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

نموذج مخرجات لنمط المخطط الافتراضي:

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

تعتمد الألوان الدقيقة على نمط المخطط والموضوع.

## **تعيين لون التعبئة العكسية لسلسلة المخطط**

بالنسبة لسلاسل الأعمدة، الأشرطة، والفقاعات، يمكن لـ **[ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setInvertIfNegative)** عرض القيم السالبة بتعبئة مختلفة. اضبط تعبئة السلسلة العادية إلى صلبة، فعَّل الانعكاس، وعين لون القيم السالبة عبر **[ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getInvertedSolidFillColor)**. تظل الأرقام السالبة دون تغيير في دفتر العمل؛ يتغيّر لون عرضها فقط.

المثال التالي يستبدل بيانات المخطط الافتراضية بسلسلة واحدة. يحتوي الصف 0 على اسم السلسلة، العمود 0 على أسماء الفئات، والعمود 1 على القيم:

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

النتيجة:

![لون التعبئة الصلب العكسي](inverted_solid_fill_color.png)

يمكنك تمكين الانعكاس لنقطة واحدة عبر **[ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#setInvertIfNegative)**. في المثال التالي يُعطَّل الانعكاس للسلسلة ويُفعَّل فقط للنقطة المحددة. تُعيّن النقطة أيضًا قيمة سالبة لتوضيح التأثير:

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

## **مسح قيمة نقطة بيانات محددة**

لجعل نقطة واحدة فارغة دون إزالة النقاط الأخرى، ضع خلية دفتر العمل الداعمة لها إلى `None`. في مخطط الأعمدة، تُتاح القيمة المرسومة عبر **[ChartDataPoint.getValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getValue)**. تبقى نقطة البيانات في نفس موضع الفئة، لكن المخطط يتعامل مع قيمتها كفارغة وفقًا لإعدادات القيم الفارغة في المخطط.

المثال التالي يمسح فقط النقطة الثانية في السلسلة الأولى:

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

تستخدم مخططات التشتت خلايا X وY منفصلة، وتستخدم مخططات الفقاعات أيضًا خلية حجم. امسح فقط الخلية التي تمثل القيمة التي ترغب في إزالتها. لا تستدعِ **[ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#clear)** عندما تريد الاحتفاظ بالنقاط الأخرى، لأن هذه الطريقة تُزيل كل نقاط البيانات من التجميع.

## **التحكم في عرض الخلايا الفارغة**

الخلايا المخفية التي تحتوي على قيم تُعد حالة منفصلة عن الخلايا الفارغة. لتضمين أو استبعاد البيانات من صفوف وأعمدة ورقة العمل المخفية، انظر **[Include Data from Hidden Rows and Columns](/slides/ar/python-java/chart-workbook/#include-data-from-hidden-rows-and-columns)**.

تمثل الخلية الفارغة في دفتر العمل بيانات مفقودة؛ والخلية التي تحتوي على `0` تمثل قيمة عددية معروفة. استدعِ **[ChartDataCell.setValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatacell/#setValue)** مع `None` لجعل الخلية فارغة. يبقى الصفر الرقمي صفرًا بغض النظر عن إعداد الخلية الفارغة.

استخدم **[Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setDisplayBlanksAs)** لاختيار طريقة عرض الخلايا الفارغة في المخطط. يُطبَّق هذا الإعداد على المخطط بأكمله. يغيّر كيفية رسم الفراغات دون ملء الخلية الفارغة بالصفر أو قيمة مُستنتجة.

المثال التالي المستقل يُنشئ مخططًا خطيًا بسلسلة واحدة، يمسح قيمة اليوم 3، ويُحفظ المخطط نفسه بكل وضع. لا يُطلَب ملف إدخال. يستخدم **[ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/)** ورقة 0، العمود 0 لتسميات الفئات، والعمود 1 للقيم؛ الصف 0 يحمل اسم السلسلة. البيانات النهائية هي `10, 20, empty, 30, 40`.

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

    # اترك اليوم 3 فارغًا فعليًا، مع الاحتفاظ بفئته ونقطة البيانات.
    workbook.getCell(0, 3, 1).setValue(None)

    modes = [DisplayBlanksAsType.Gap, DisplayBlanksAsType.Zero, DisplayBlanksAsType.Span]
    mode_names = ["Gap", "Zero", "Span"]
    for mode, mode_name in zip(modes, mode_names):
        chart.setDisplayBlanksAs(mode)
        presentation.save(f"empty_cells_{mode_name}.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

كل ملف ناتج يُخزّن الوضع المُعيّن قبل الحفظ: `empty_cells_Gap.pptx`، `empty_cells_Zero.pptx`، و`empty_cells_Span.pptx`. لحفظ نسخة واحدة فقط، عيّن الوضع المطلوب واحفظ العرض التقديمي مرة واحدة بدلاً من التكرار على جميع الأوضاع.

المقارنة أدناه تُظهر نفس البيانات في جميع الملفات الثلاثة. اليوم 3 فارغ في دفتر العمل في كل الحالات:

![مخططات خطية ببيانات متطابقة: Gap يقطع الخط عند اليوم 3، Zero يُحوِّل الخط إلى الصفر، وSpan يربط اليوم 2 باليوم 4.](display_blanks_as.png)

يعتمد التأثير المرئي على نوع المخطط. يجعل المخطط الخطي الثلاثة أوضاع سهلة المقارنة. المخططات الشريطية والعمودية لا تملك خطًا للربط عبر فئة مفقودة، لذا لا يستطيع وضع **Span** إنتاج الجزء المتصل الموضح أعلاه؛ قد تبدو العمود المفقود والعمود صفر الارتفاع متشابهين. بالمثل، مخطط التشتت مع العلامات فقط لا يحتوي على خط ربط. لا تتوقع ثلاثة نتائج متميزة لكل نوع مخطط؛ تحقق من المخرجات للنوع الذي تستخدمه.

## **تعيين عرض الفجوة بين السلاسل**

عرض الفجوة هو المسافة بين مجموعات الأشرطة أو الأعمدة المتجاورة، يُعبر عنها كنسبة مئوية من عرض الشريط أو العمود. مثل التداخل، ينتمي إلى مجموعة السلسلة الأصلية وليس إلى سلسلة واحدة. استدعِ **[ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setGapWidth)** مرة واحدة للمجموعة. القيمة الأكبر تُنشئ مساحة أكبر بين المجموعات؛ القيمة الأصغر تجعلها أكثر كثافة.

المثال التالي يُغيّر عرض الفجوة ويحفظ العرض التقديمي النهائي فقط:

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

النتيجة:

![عرض الفجوة](gap_width.png)

## **إظهار أو إخفاء خطوط السلسلة**

خطوط السلسلة تُربط بصريًا أجزاء المخطط المرتبطة. استخدم **[ChartSeriesGroup.setSeriesLines](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setSeriesLines)** لإظهارها أو إخفائها في المخططات المدعومة من أشرطة ومخططات **Pie of Pie**. في المخططات الشريطية والعمودية المتراصة ذات الأبعاد الثنائية، تُربط حدود المكدس المقابلة عبر الفئات. في مخططات **Pie of Pie** و**Bar of Pie**، تُربط المخطط الرئيسي بالمخطط الثانوي. هذا الإعداد ليس موصِّلًا عامًا لأنواع مخططات أخرى.

الوصول إلى المجموعة يتم عبر **[ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getParentSeriesGroup)**. يُطبَّق الإعداد على كل سلسلة في تلك المجموعة. **[ChartSeries.hasSeriesLines](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#hasSeriesLines)** للقراءة فقط ويعكس إعداد المجموعة الأصلية؛ استدعِ المُعيّن للمجموعة لتحديثه.

المثال التالي يُنشئ مخطط **[PieOfPie](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/#PieOfPie)** واحد ببيانات افتراضية. يحفظ المخطط نفسه مع تمكين خطوط السلسلة ثم تعطيلها، منتجًا عرضين تقديميين للمقارنة.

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

| تمكين خطوط السلسلة | تعطيل خطوط السلسلة |
| --- | --- |
| ![مخطط Pie of Pie مع تمكين خطوط السلسلة](series_lines_enabled.png) | ![مخطط Pie of Pie مع تعطيل خطوط السلسلة](series_lines_disabled.png) |
| الخطان يربطان الفطيرة الرئيسية بالفطيرة الثانوية. | تظل الفطائرتان مرئيتين، لكن الخطوط الوصلية مخفية. |

تختلف خطوط السلسلة عن خطوط القادة لعلامات البيانات، والتي تربط العلامات بنقاط البيانات؛ عن خطوط الشبكة التي تُظهر الفواصل على محاور المخطط؛ وعن الخطوط في مخطط الخط الذي يُمثل القيم. هذا الإعداد لا يتحكم في تلك العناصر.

## **الأسئلة المتكررة**

**ما أنواع المخططات التي تدعم سلاسل البيانات؟**

جميع أنواع المخططات الممثَّلة في تعداد **[ChartType](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/)** تستخدم بيانات المخطط، لكن سلاسِلها لا تشترك دائمًا في هيكل القيم أو الإعدادات. على سبيل المثال، تستخدم المخططات الفئوية فئات وقيم، وتستخدم مخططات التشتت قيم X وY، وتضيف مخططات الفقاعات أحجام الفقاعات. استخدم طريقة إنشاء نقطة البيانات التي تتطابق مع نوع السلسلة. تنطبق خيارات مثل التداخل وعرض الفجوة فقط على مجموعات الأشرطة أو الأعمدة المتوافقة.

**ما هي مجموعة سلاسل المخطط؟**

تحتوي **[ChartSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/)** على سلاسل متوافقة تشترك في إعدادات الرسم على مستوى المجموعة. يمكن أن يحتوي مخطط مركب على أكثر من مجموعة، لذا تغيير المجموعة عبر سلسلة واحدة لا يغيّر بالضرورة كل السلاسل في المخطط.

**هل يحتوي المخطط الذي يُنشأ حديثًا على بيانات افتراضية؟**

نعم. بشكل افتراضي، تُنشئ **[ShapeCollection.addChart](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addChart)** سلاسل، وفئات، وقيم عينة. يمكنك تعديل تلك الخلايا أو مسح كل من تجميعات السلاسل والفئات قبل إضافة مجموعة بيانات مخصصة تمامًا. يمكن أيضًا وجود نسخة تحميل تُنشئ مخططًا بدون بيانات افتراضية.

**كيف تُربط كائنات المخطط بخلايا دفتر العمل؟**

تشير أسماء السلاسل، وتسميات الفئات، وقيم نقاط البيانات إلى خلايا في **[ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/)**. تعديل خلية مشار إليها يُحدِّث العنصر المقابل في المخطط. عند بناء بيانات مخصصة، احرص على محاذاة صفوف الفئات وصفوف قيم السلاسل بحيث يتم رسم كل نقطة تحت الفئة المقصودة.

**كيف يمكن مسح نقطة واحدة بدلاً من مسح السلسلة بأكملها؟**

اضبط خلية القيمة المعنية إلى `None` للاحتفاظ بموضع الفئة للنقطة كقيمة فارغة. استخدم **[ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#clear)** فقط عندما تريد إزالة جميع النقاط من السلسلة، لأن هذه الطريقة تُزيل كل نقاط البيانات من التجميع.

**كيف تُعرَض النقاط الفارغة؟**

يعتمد النتيجة على نوع المخطط والقيمة المُكوَّنة عبر **[Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setDisplayBlanksAs)**. يمكن للمخططات المدعومة عرض الفارغات كفجوات، أو كقيم صفرية، أو بربط النقاط المجاورة. اختر الإعداد الذي يتماشى مع معنى البيانات المفقودة في عرضك التقديمي. اطلع على **[Control the Display of Empty Cells](#control-the-display-of-empty-cells)** للحصول على مثال كامل ومقارنة بصرية.

**كيف يتم تنسيق القيم السالبة؟**

بالنسبة للسلاسل الشريطية، العمودية، والفقاعية المدعومة، استدعِ **[ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setInvertIfNegative)** وقم بتعيين اللون العائد من **[ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getInvertedSolidFillColor)**. يمكنك تجاوز السلوك لنقطة فردية باستخدام **[ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#setInvertIfNegative)**. هذه الطرق تؤثر على التنسيق فقط، ولا تُغيّر القيم الرقمية المخزَّنة.

**أي تنسيق ينتصر عندما يتم تنسيق كل من السلسلة والنقطة؟**

يتفوق تنسيق نقطة البيانات الصريح على النقطة المعنية. تستمر النقاط الأخرى في استخدام تنسيق السلسلة الصريح أو، إذا لم يُحدَّد تنسيق السلسلة، نمط المخطط والموضوع التلقائي. تُتحكم إعدادات المجموعة مثل التداخل وعرض الفجوة في التخطيط ولا تُعدّ تجاوزات تنسيق على مستوى النقطة.

**هل هناك حد لعدد السلاسل التي يمكن أن يحتويها المخطط؟**

لا تفرض Aspose.Slides حدًا ثابتًا منفصلًا لعدد السلاسل. في الواقع، تحدد قيود ملف العرض التقديمي، والذاكرة المتاحة، ووقت العرض، وقابلية قراءة المخطط حدًا عمليًا.

**ماذا أفعل عندما تكون الأعمدة قريبة جدًا من بعضها أو متباعدة كثيرًا؟**

استدعِ **[ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setGapWidth)** على مجموعة السلسلة الأصلية المناسبة. زد القيمة لتوسيع المسافة بين المجموعات، أو قللها لتقريبها أكثر.