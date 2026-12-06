---
title: จัดการ Series ข้อมูลแผนภูมิในงานนำเสนอด้วย Python
linktitle: Series ข้อมูล
type: docs
url: /th/python-java/chart-series/
keywords:
- ซีรีส์แผนภูมิ
- การทับซ้อนของซีรีส์
- สีของซีรีส์
- ชื่อซีรีส์
- จุดข้อมูล
- เซลล์ workbook
- ช่องว่างของซีรีส์
- ค่าติดลบ
- PowerPoint
- งานนำเสนอ
- Python
- Java
- Aspose.Slides
description: "เรียนรู้วิธีจัดการซีรีส์แผนภูมิ, จุดข้อมูล, เซลล์ workbook, การจัดรูปแบบ, การทับซ้อน, ความกว้างของช่องว่าง, และค่าติดลบในงานนำเสนอด้วย Aspose.Slides สำหรับ Python ผ่าน Java."
---
## **ภาพรวม**

แผนภูมิสามารถเก็บค่าที่แสดงบนแผนภูมิไว้ในเซลล์ของ workbook หรือโดยตรงเป็นค่าลิเทอรัลเชิงตัวเลขได้. A [ChartSeries](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/) แสดงชุดค่าที่เกี่ยวข้องหนึ่งชุด, และแต่ละ [ChartDataPoint](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/) แสดงจุดหนึ่งในชุดนั้น. อ็อบเจ็กต์ [ChartCategory](https://reference.aspose.com/slides/python-java/aspose.slides/chartcategory/) ให้ป้ายชื่อหรือค่าการจัดกลุ่มที่ใช้ร่วมกันโดย series. ในแผนภูมิที่สร้างด้วยข้อมูลเริ่มต้น, ชื่อ series, หมวดหมู่, และค่าจุดจะใช้วัตถุ [ChartDataCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatacell/) จาก chart workbook.

สำหรับแผนภูมิประเภทหมวดหมู่ทั่วไป, workbook เริ่มต้นจะใช้แถว 0 สำหรับชื่อ series, คอลัมน์ 0 สำหรับชื่อหมวดหมู่, และเซลล์ที่เหลือสำหรับค่าของ series. ดัชนี Worksheet, แถว, และคอลัมน์ที่ส่งไปยัง [ChartDataWorkbook.getCell](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCell) มีฐานเป็นศูนย์. การจัดวางนี้เป็นประโยชน์เมื่อคุณสร้างแผนภูมิด้วยข้อมูลเริ่มต้น, แต่ไม่ควรสันนิษฐานว่าทุกแผนภูมิที่มีอยู่ใช้รูปแบบนี้. สำหรับพรีเซนเทชันที่โหลดมา, ตรวจสอบเซลล์ที่ series, หมวดหมู่, และจุดข้อมูลอ้างอิงก่อนที่จะเปลี่ยนค่าใน workbook.

Chart settings มีสามระดับขอบเขตที่แตกต่างกัน:

- การตั้งค่าระดับ Series, เช่น [ChartSeries.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getFormat), ให้ลักษณะเริ่มต้นสำหรับทุกจุดใน series หนึ่ง.
- การตั้งค่าระดับ Data-point, เช่น [ChartDataPoint.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getFormat), จะเขียนทับลักษณะของ series สำหรับจุดหนึ่ง.
- การตั้งค่ากลุ่มจะใช้กับ series ที่เข้ากันได้และอยู่ใน [ChartSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/) เดียวกัน. เข้าถึงกลุ่มผ่าน [ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getParentSeriesGroup) เมื่อต้องการตั้งค่าตัวเลือกเช่น overlap หรือ gap width.

เมื่อไม่มีการกำหนดการเติม (fill) ที่ชัดเจนสำหรับจุดหรือ series, สไตล์และธีมของแผนภูมิจะกำหนดลักษณะอัตโนมัติ. เมื่อทั้งการฟอร์แมตของ series และของจุดมีอยู่, การฟอร์แมตของจุดจะมีลำดับความสำคัญสำหรับจุดนั้น.

![chart-series-powerpoint](chart-series-powerpoint.png)

สำหรับแผนภูมิแบบ cylinder แบบ clustered, ดูว่าการ [changing the 3D series type or bar shape](/slides/th/python-java/3d-chart/#change-the-3d-series-type-and-bar-shape) มีผลต่อ series แรกอย่างไร.

## **กำหนดค่า Series ด้วยค่าลิเทอรัลเชิงตัวเลข**

ใช้ค่าลิเทอรัลเชิงตัวเลขเมื่อค่าของ series มาจากข้อมูลหรือการคำนวณของแอปพลิเคชันและไม่ต้องการอ้างอิงเซลล์ใน worksheet. เรียก [setDataSourceTypeForValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues) พร้อมกับ [DataSourceType.DoubleLiterals](https://reference.aspose.com/slides/python-java/aspose.slides/datasourcetype/#DoubleLiterals) ก่อนกำหนดผลลัพธ์ของ [getValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getValue) ของแต่ละจุดผ่าน [setAsLiteralDouble](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#setAsLiteralDouble).

การตั้งค่าระดับ collection จะควบคุมประเภทแหล่งที่มาของค่าทั้งหมดใน series นั้น. วิธี [getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/basechartvalue/#getDataSourceType) ของค่าแต่ละจุดจะรายงานประเภทที่เลือก; เปลี่ยนได้ผ่านการตั้งค่าระดับ collection. ถ้าใช้ `Worksheet`, ใช้ [getAsCell](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#getAsCell) เพื่อเข้าถึงเซลล์ที่อ้างอิง. ถ้าใช้ `DoubleLiterals`, ใช้ [getAsLiteralDouble](https://reference.aspose.com/slides/python-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) หรือ `setAsLiteralDouble` เพื่ออ่านหรือเขียนตัวเลขโดยตรง.

ตัวอย่างต่อไปนี้สร้างแผนภูมิคอลัมน์ด้วย series และหมวดหมู่เริ่มต้น, จากนั้นกำหนดค่าที่คำนวณได้ 10, 20, ฯลฯ ให้กับจุดที่มีอยู่ของ series แรก. จากนั้นบันทึกพรีเซนเทชัน, เปิดใหม่, และพิมพ์ค่าที่เก็บไว้.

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

ประเภทแหล่งที่มาของค่าจุดแยกจาก [ChartData.getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/chartdata/#getDataSourceType), ซึ่งบ่งบอกการกำหนดค่า workbook ภายในหรือภายนอกของแผนภูมิ. การใช้ค่าลิเทอรัลเชิงตัวเลขไม่ได้ทำให้ workbook ฝังอยู่ถูกลบโดยอัตโนมัติ. ในตัวอย่างนี้, workbook ยังคงใช้สำหรับป้ายชื่อหมวดหมู่, ชื่อ series, และ series อื่น ๆ. ดู [Chart Workbook](/slides/th/python-java/chart-workbook/) สำหรับการจัดการ workbook.

สำหรับแผนภูมิ scatter และ bubble, ใช้ [setDataSourceTypeForXValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) และ [setDataSourceTypeForYValues](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) เพื่อเลือกแหล่งที่มาสำหรับ [getXValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getXValue) และ [getYValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getYValue). แผนภูมิ bubble ยังใช้ [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) สำหรับ [getBubbleSize](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getBubbleSize). กำหนดแต่ละแหล่งที่เหมาะสมเป็น `DoubleLiterals` ก่อนกำหนดตัวเลขผ่านเมธอด `setAsLiteralDouble` ของค่าดังกล่าว.

## **ตั้งค่า Overlap ของ Series**

[ChartSeries.getOverlap](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getOverlap) รายงานว่าบาร์หรือคอลัมน์ทับกันเท่าไรในแผนภูมิ 2D, ตั้งแต่ -100 ถึง 100 เปอร์เซ็นต์. มันเป็นการฉายภาพแบบอ่านอย่างเดียวของการตั้งค่าในกลุ่ม series พ่อแม่. ใช้ [ChartSeriesGroup.setOverlap](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setOverlap) เพื่ออัพเดตทุก series ที่เข้ากันได้ในกลุ่มนั้น. ตัวเลือกนี้ใช้กับประเภทแผนภูมิที่แสดงบาร์หรือคอลัมน์แบบกลุ่ม; ไม่ส่งผลต่อกลุ่ม series ที่ไม่เกี่ยวข้องในแผนภูมิแบบผสม.

ตัวอย่างต่อไปนี้ตั้งค่า overlap สำหรับกลุ่มที่ประกอบด้วย series แรก:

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

    # แผนภูมิใหม่ประกอบด้วย series ตัวอย่าง, หมวดหมู่, และค่า.
    chart = slide.getShapes().addChart(ChartType.ClusteredColumn, 20, 20, 500, 200)

    series = chart.getChartData().getSeries().get_Item(first_series_index)
    series.getParentSeriesGroup().setOverlap(overlap_percent)

    presentation.save("series_overlap.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

ผลลัพธ์:

![The series overlap](series_overlap.png)

## **เปลี่ยนสี Fill ของ Series**

ใช้ [ChartSeries.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getFormat) เพื่อกำหนดสี fill เริ่มต้นสำหรับทั้ง series. หากจุดหนึ่งมีการกำหนด fill อย่างชัดเจน, การตั้งค่า [ChartDataPoint.getFormat](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getFormat) จะเขียนทับสี fill ของ series สำหรับจุดนั้น.

ตัวอย่างต่อไปนี้ใช้สีเติมเต็มแบบโซลิดสีฟ้าให้กับ series แรก:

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

ผลลัพธ์:

![The color of the series](series_color.png)

## **เปลี่ยนชื่อ Series**

ชื่อ series ถูกเก็บใน chart data workbook และโดยปกติจะแสดงใน legend. ใน workbook เริ่มต้นที่สร้างสำหรับแผนภูมิ column แบบ clustered, เซลล์ B1 อยู่ที่แถว 0, คอลัมน์ 1 และมีชื่อของ series แรก. ตัวแปรที่ตั้งชื่อในตัวอย่างต่อไปนี้ทำให้โครงสร้างนี้ชัดเจน:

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

คุณยังสามารถอัพเดตเซลล์ที่ [ChartSeries.getName](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getName) อ้างอิงอยู่ได้. วิธีนี้ช่วยหลีกเลี่ยงการสันนิษฐานแถวและคอลัมน์ใด ๆ ในแผนภูมิที่มีอยู่:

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

ผลลัพธ์:

![The series name](series_name.png)

### **สร้าง Series ที่มีชื่อจากหลายเซลล์**

ชื่อ series แบบผสมเป็นประโยชน์เมื่อชื่อผลิตภัณฑ์และช่วงเวลารายงานถูกเก็บในเซลล์ workbook แยกกัน. ตัวอย่างเช่น, คุณสามารถรวม `Product A` ใน B1 และ `2026` ใน C1 ให้เป็นชื่อ series เดียวขณะยังคงเชื่อมโยงแต่ละส่วนกับเซลล์ต้นทาง.

ใช้ [ChartDataWorkbook.getCellCollection](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/#getCellCollection) เพื่อดึงช่วงชื่อ, แล้วส่ง collection นั้นให้กับ [ChartSeriesCollection.add](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriescollection/#add). พารามิเตอร์ `skipHiddenCells` ควบคุมว่าจะรวมเซลล์ที่ซ่อนไว้หรือไม่: `True` จะไม่รวม, `False` จะรวม. ตัวอย่างนี้ใช้ `False` เพื่อรวมทุกเซลล์ในช่วงชื่อ.

ตัวอย่างต่อไปนี้สร้างพรีเซนเทชันที่มี series หนึ่งและจุดข้อมูลสองจุด. เซลล์ B1:C1 มีเพียงชื่อ series; A2:A3 มีป้ายหมวดหมู่, และ B2:B3 มีค่าเชิงตัวเลข.

```python
import jpide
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

    # เซลล์สองนี้เป็นข้อมูลสำหรับชื่อ series.
    workbook.getCell(0, 0, 1, "Product A")
    workbook.getCell(0, 0, 2, "2026")
    name_cells = workbook.getCellCollection("Sheet1!$B$1:$C$1", False)
    series = chart.getChartData().getSeries().add(name_cells, ChartType.ClusteredColumn)

    # เซลล์แยกต่างหากเป็นข้อมูลสำหรับหมวดหมู่และจุดข้อมูลเชิงตัวเลข.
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

ชื่อ series ที่ได้คือ `Product A 2026`, มีช่องว่างระหว่างค่าจากสองเซลล์. legend แสดงเป็นรายการเดียวสำหรับทั้งสองคอลัมน์. ภาพด้านล่างแสดงผลลัพธ์:

![Column chart with North and South values and the composite series name Product A 2026 in the legend](composite_series_name.png)

### **รับเซลล์ต้นทางของชื่อ Series**

เพื่อหาว่าชื่อ series มาจากเซลล์ใด, อ่านค่า [ChartSeries.getName](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getName) แล้วตรวจสอบ [getDataSourceType](https://reference.aspose.com/slides/python-java/aspose.slides/basechartvalue/#getDataSourceType). สำหรับ `Worksheet`, [getCellsAddressInWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) จะคืนที่อยู่ของเซลล์ที่ให้ชื่อ. ที่อยู่นี้ไม่รวมค่าตัวเลขของ series และไม่แสดงช่วงข้อมูลเต็มของแผนภูมิ.

สำหรับประเภทแหล่งที่มาประเภทอื่น, เมธอดจะคืนสตริงว่าง. Series ยังสามารถมีชื่อได้, เช่น เป็นสตริงลิเทอรัล, แม้ไม่มีที่อยู่ worksheet ให้.

ตัวอย่างต่อไปนี้สมมติว่า shape แรกบนสไลด์แรกของ `sample.pptx` เป็นแผนภูมิ. ชื่อ series บางตัวมาจากเซลล์ worksheet, และหนึ่งตัวเป็นสตริงลิเทอรัล. ตัวอย่างพิมพ์ชื่อแต่ละอัน, ประเภทแหล่งที่มา, และที่อยู่ worksheet เมื่อมี.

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

## **รับสี Fill อัตโนมัติของ Series**

[ChartSeries.getAutomaticSeriesColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getAutomaticSeriesColor) คืนค่าสีที่คำนวณจากดัชนี series และสไตล์ของแผนภูมิ. นี่คือสีที่ใช้เมื่อการ fill ของ series ไม่ได้ถูกกำหนดอย่างชัดเจน. การเรียกเมธอดจะอ่านสีที่คำนวณได้; ไม่ได้กำหนด fill ใหม่.

ตัวอย่างต่อไปนี้พิมพ์สีอัตโนมัติของแต่ละ series เริ่มต้น:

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

ผลลัพธ์ตัวอย่างสำหรับสไตล์แผนภูมิเริ่มต้น:

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

สีที่ได้ขึ้นอยู่กับสไตล์และธีมของแผนภูมิ.

## **ตั้งค่าสี Fill กลับด้านสำหรับ Series**

สำหรับ series ประเภท bar, column, และ bubble, [ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setInvertIfNegative) สามารถแสดงค่าลบด้วยสี fill ที่แตกต่าง. ตั้งค่า fill ปกติเป็นโซลิด, เปิดการกลับด้าน, แล้วกำหนดสีค่าลบผ่าน [ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getInvertedSolidFillColor). ตัวเลขลบจะไม่ได้เปลี่ยนใน workbook; มีเฉพาะสีที่แสดงเปลี่ยน.

ตัวอย่างต่อไปนี้แทนที่ข้อมูลแผนภูมิเริ่มต้นด้วย series หนึ่ง. แถว 0 ของ worksheet มีชื่อ series, คอลัมน์ 0 มีชื่อหมวดหมู่, และคอลัมน์ 1 มีค่าต่าง ๆ:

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

ผลลัพธ์:

![The inverted solid fill color](inverted_solid_fill_color.png)

คุณสามารถเปิดการกลับด้านสำหรับจุดเดียวผ่าน [ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#setInvertIfNegative). ในตัวอย่างต่อไปนี้ การกลับด้านถูกปิดสำหรับ series ทั้งหมดและเปิดเฉพาะจุดที่เลือก. จุดนั้นยังถูกกำหนดค่าเป็นลบเพื่อให้เห็นผล:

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

## **ลบค่าของ Data Point เฉพาะ**

เพื่อทำให้จุดหนึ่งเป็นค่าว่างโดยไม่ลบจุดอื่น, ตั้งค่าเซลล์ workbook ที่รองรับเป็น `None`. สำหรับแผนภูมิ column, ค่าที่ plotted สามารถเข้าถึงได้ผ่าน [ChartDataPoint.getValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#getValue). จุดข้อมูลจะยังคงอยู่ในตำแหน่งหมวดหมู่เดิม, แต่แผนภูมิจะจัดการค่าดังกล่าวเป็นค่าว่างตามการตั้งค่าการแสดงค่าค่าว่างของแผนภูมิ.

ตัวอย่างต่อไปนี้ลบเฉพาะจุดที่สองใน series แรก:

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

แผนภูมิ scatter ใช้เซลล์ X และ Y แยกกัน, ส่วนแผนภูมิ bubble ยังใช้เซลล์ขนาด. ให้ลบเฉพาะเซลล์ที่แทนค่าที่คุณต้องการลบ. อย่าเรียก [ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#clear) เมื่อคุณต้องการเก็บจุดอื่นไว้, เนื่องจากเมธอดนี้จะลบทุกจุดจาก collection.

## **ควบคุมการแสดงผลของเซลล์ว่าง**

เซลล์ที่ซ่อนอยู่และมีค่าเป็นกรณีที่แยกจากเซลล์ว่าง. เพื่อรวมหรือแยกข้อมูลจากแถวและคอลัมน์ที่ซ่อนอยู่ใน worksheet, ดูที่ [Include Data from Hidden Rows and Columns](/slides/th/python-java/chart-workbook/#include-data-from-hidden-rows-and-columns).

เซลล์ workbook ที่ว่างหมายถึงข้อมูลหาย; เซลล์ที่มีค่า `0` หมายถึงค่าตัวเลขที่รู้จัก. เรียก [ChartDataCell.setValue](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatacell/#setValue) ด้วย `None` เพื่อทำให้เซลล์เป็นว่าง. ศูนย์เชิงตัวเลขจะยังคงเป็นศูนย์ไม่ว่าการตั้งค่าค่าว่างจะเป็นอย่างไร.

ใช้ [Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setDisplayBlanksAs) เพื่อเลือกวิธีที่แผนภูมิแสดงเซลล์ว่าง. การตั้งค่านี้ใช้กับแผนภูมิทั้งหมด. มันเปลี่ยนวิธีการ plot ค่าว่าง, โดยไม่เติมค่า `0` หรือค่าที่ประมาณลงในเซลล์ workbook ที่ว่าง.

ตัวอย่างต่อไปนี้เป็นตัวอย่างแบบ self-contained ที่สร้างแผนภูมิ line ด้วย series หนึ่ง, ลบค่าใน Day 3, และบันทึกแผนภูมิเดียวกันในแต่ละโหมด. ไม่ต้องใช้ไฟล์อินพุต. [ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/) ใช้ worksheet 0, คอลัมน์ 0 สำหรับป้ายหมวดหมู่, และคอลัมน์ 1 สำหรับค่; แถว 0 มีชื่อ series. ข้อมูลสุดท้ายคือ `10, 20, empty, 30, 40`.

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

    # ทำให้ Day 3 เป็นค่าว่างจริง ๆ แต่ยังคงหมวดหมู่และจุดข้อมูลไว้
    workbook.getCell(0, 3, 1).setValue(None)

    modes = [DisplayBlanksAsType.Gap, DisplayBlanksAsType.Zero, DisplayBlanksAsType.Span]
    mode_names = ["Gap", "Zero", "Span"]
    for mode, mode_name in zip(modes, mode_names):
        chart.setDisplayBlanksAs(mode)
        presentation.save(f"empty_cells_{mode_name}.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

แต่ละไฟล์ผลลัพธ์จะเก็บโหมดที่กำหนดก่อนบันทึก: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx`, และ `empty_cells_Span.pptx`. หากต้องการบันทึกเพียงเวอร์ชันเดียว, ตั้งค่าโหมดที่ต้องการและบันทึกพรีเซนเทชันเพียงครั้งเดียวแทนการวนลูปตามโหมด.

การเปรียบเทียบด้านล่างแสดงข้อมูลเดียวกันในทั้งสามไฟล์. Day 3 เป็นค่าว่างใน workbook ทุกกรณี:

![Line charts with identical data: Gap breaks the line at Day 3, Zero drops the line to zero, and Span connects Day 2 to Day 4.](display_blanks_as.png)

ผลกระทบที่มองเห็นได้ขึ้นอยู่กับประเภทแผนภูมิ. แผนภูมิ line ทำให้สามโหมดเปรียบเทียบได้ง่าย. แผนภูมิ bar และ column ไม่มีเส้นเชื่อมต่อผ่านหมวดหมู่ที่หายไป, ดังนั้น `Span` ไม่สามารถสร้างส่วนเชื่อมต่อได้; คอลัมน์ที่หายไปและคอลัมน์ที่สูงศูนย์อาจดูคล้ายกัน. เช่นเดียวกับแผนภูมิ scatter ที่แสดงเฉพาะ marker จะไม่มีเส้นเชื่อมต่อ. อย่าคาดหวังผลลัพธ์ที่แตกต่างกันสามแบบสำหรับทุกประเภทแผนภูมิ; ตรวจสอบผลลัพธ์สำหรับประเภทที่คุณใช้.

## **ตั้งค่าความกว้างของช่องว่างระหว่าง Series**

Gap width คือช่องว่างระหว่างคลัสเตอร์บาร์หรือคอลัมน์ที่อยู่ติดกัน, แสดงเป็นเปอร์เซ็นต์ของความกว้างบาร์หรือคอลัมน์. เช่นเดียวกับ overlap, มันเป็นของกลุ่ม series พ่อแม่ไม่ใช่ของ series เดียว. เรียก [ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setGapWidth) หนึ่งครั้งสำหรับกลุ่ม. ค่าที่ใหญ่กว่าจะทำให้มีพื้นที่ระหว่างคลัสเตอร์มากขึ้น; ค่าที่เล็กกว่าจะทำให้คลัสเตอร์ใกล้กันมากขึ้น.

ตัวอย่างต่อไปนี้เปลี่ยน gap width และบันทึกพรีเซนเทชันสุดท้ายเท่านั้น:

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

ผลลัพธ์:

![The gap width](gap_width.png)

## **แสดงหรือซ่อนเส้น Series**

เส้น Series เชื่อมต่อส่วนที่เกี่ยวข้องของแผนภูมิแบบเชิงภาพ. ใช้ [ChartSeriesGroup.setSeriesLines](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setSeriesLines) เพื่อแสดงหรือซ่อนเส้นเหล่านี้ในแผนภูมิ stacked bar และ OfPie ที่สนับสนุน. ในแผนภูมิ stacked bar และ column มิติสอง, เส้นเหล่านี้เชื่อมขอบสแตกที่สอดคล้องกันระหว่างหมวดหมู่. ในแผนภูมิ Pie of Pie และ Bar of Pie, เส้นเชื่อมพล็อตหลักกับพล็อตรอง. การตั้งค่านี้ไม่ใช่ตัวเชื่อมทั่วไปสำหรับแผนภูมิประเภทอื่น.

เข้าถึงกลุ่มผ่าน [ChartSeries.getParentSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getParentSeriesGroup). การตั้งค่านี้ใช้กับทุก series ในกลุ่มนั้น. [ChartSeries.hasSeriesLines](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#hasSeriesLines) เป็นแบบอ่านอย่างเดียวและสะท้อนการตั้งค่าของกลุ่มพ่อแม่; เรียกตัวตั้งค่าของกลุ่มเพื่ออัพเดต.

ตัวอย่างต่อไปนี้สร้างแผนภูมิ [PieOfPie](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/#PieOfPie) ด้วยข้อมูลเริ่มต้น. จากนั้นบันทึกแผนภูมิเดียวกันโดยเปิดใช้เส้น Series แล้วปิดเส้น Series, ผลลัพธ์เป็นพรีเซนเทชันสองไฟล์เพื่อเปรียบเทียบ.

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

| เส้น Series เปิด | เส้น Series ปิด |
| --- | --- |
| ![Pie of Pie chart with series lines enabled](series_lines_enabled.png) | ![Pie of Pie chart with series lines disabled](series_lines_disabled.png) |
| เส้นสองเส้นเชื่อมพายหลักกับพายรอง. | ทั้งสองพายยังคงมองเห็นได้, แต่เส้นเชื่อมถูกซ่อน. |

เส้น Series แตกต่างจาก leader line ของป้ายข้อมูล, gridlines, หรือเส้นในแผนภูมิ line ที่แสดงค่าข้อมูล. การตั้งค่านี้ไม่ได้ควบคุมองค์ประกอบเหล่านั้น.

## **คำถามที่พบบ่อย**

**ชนิดแผนภูมิใดบ้างที่รองรับ series ข้อมูล?**

ทุกชนิดแผนภูมิที่อยู่ใน enumeration [ChartType](https://reference.aspose.com/slides/python-java/aspose.slides/charttype/) ใช้ข้อมูลแผนภูมิ, แต่ series ของแต่ละชนิดไม่ได้มีโครงสร้างหรือการตั้งค่าเดียวกัน. ตัวอย่างเช่น, แผนภูมิประเภท category ใช้หมวดหมู่และค่, แผนภูมิ scatter ใช้ค่า X และ Y, และแผนภูมิ bubble เพิ่มขนาด bubble. ใช้วิธีการสร้าง data-point ที่ตรงกับประเภท series. ตัวเลือกเช่น overlap และ gap width ใช้ได้เฉพาะกับกลุ่มบาร์หรือคอลัมน์ที่เข้ากัน.

**Chart series group คืออะไร?**

[ChartSeriesGroup](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/) ประกอบด้วย series ที่เข้ากันได้และแชร์การตั้งค่าการพล็อตระดับกลุ่ม. แผนภูมิแบบผสมอาจมีมากกว่าหนึ่งกลุ่ม, ดังนั้นการเปลี่ยนแปลงกลุ่มที่เข้าถึงผ่าน series หนึ่งไม่จำเป็นต้องเปลี่ยนแปลงทุก series ในแผนภูมิ.

**แผนภูมิที่สร้างใหม่มีข้อมูลเริ่มต้นหรือไม่?**

ใช่. โดยปกติ, [ShapeCollection.addChart](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addChart) จะสร้าง series, categories, และ values ตัวอย่าง. คุณสามารถแก้ไขเซลล์เหล่านั้นหรือทำความสะอาด collection ของ series และ categories ก่อนเพิ่มชุดข้อมูลที่กำหนดเองอย่างเต็มที่. มี overload ที่สามารถสร้างแผนภูมิโดยไม่มีข้อมูลเริ่มต้นได้เช่นกัน.

**วัตถุแผนภูมิเชื่อมโยงกับเซลล์ workbook อย่างไร?**

ชื่อ series, ป้ายหมวดหมู่, และค่าจุดข้อมูลอ้างอิงเซลล์ใน [ChartDataWorkbook](https://reference.aspose.com/slides/python-java/aspose.slides/chartdataworkbook/). การเปลี่ยนแปลงเซลล์ที่อ้างอิงจะอัพเดตองค์ประกอบแผนภูมิที่สอดคล้อง. เมื่อตั้งค่าข้อมูลแบบกำหนดเอง, รักษาแถวหมวดหมู่และแถวค่าของ series ให้เรียงแนวกันเพื่อให้ทุกจุดถูกพล็อตภายใต้หมวดหมู่ที่ตั้งใจ.

**จะลบจุดเดียวโดยไม่ลบ series ทั้งหมดอย่างไร?**

ตั้งค่าเซลล์ค่าที่เกี่ยวข้องเป็น `None` เพื่อรักษาตำแหน่งหมวดหมู่ของจุดเป็นจุดว่าง. ใช้ [ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapointcollection/#clear) เฉพาะเมื่อคุณต้องการลบทุกจุดจาก series นั้น. หากคุณลบหมวดหมู่ด้วย, ให้อัพเดตทุก series เพื่อให้ค่าถูกจัดเรียงกับ collection ของหมวดหมู่.

**จุดว่างแสดงผลอย่างไร?**

ผลลัพธ์ขึ้นอยู่กับประเภทแผนภูมิและค่าที่กำหนดผ่าน [Chart.setDisplayBlanksAs](https://reference.aspose.com/slides/python-java/aspose.slides/chart/#setDisplayBlanksAs). แผนภูมิที่รองรับสามารถแสดงค่าว่างเป็นช่องว่าง, เป็นค่า 0, หรือโดยการเชื่อมจุดที่อยู่ใกล้เคียง. เลือกการตั้งค่าที่สอดคล้องกับความหมายของข้อมูลที่หายไปในพรีเซนเทชันของคุณ. ดูหัวข้อ [Control the Display of Empty Cells](#control-the-display-of-empty-cells) สำหรับตัวอย่างเต็มและเปรียบเทียบภาพ.

**ค่าติดลบจะถูกฟอร์แมตอย่างไร?**

สำหรับ series ประเภท bar, column, และ bubble ที่รองรับ, เรียก [ChartSeries.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#setInvertIfNegative) และกำหนดสีที่คืนค่าจาก [ChartSeries.getInvertedSolidFillColor](https://reference.aspose.com/slides/python-java/aspose.slides/chartseries/#getInvertedSolidFillColor). คุณสามารถเขียนทับพฤติกรรมสำหรับจุดเดียวโดยใช้ [ChartDataPoint.setInvertIfNegative](https://reference.aspose.com/slides/python-java/aspose.slides/chartdatapoint/#setInvertIfNegative). วิธีเหล่านี้ส่งผลต่อฟอร์แมตเท่านั้น, ไม่ใช่ค่าตัวเลขที่เก็บไว้.

**ฟอร์แมตใดชนะเมื่อทั้ง series และจุดถูกฟอร์แมต?**

การฟอร์แมตระดับ data-point ที่ชัดเจนจะมีลำดับความสำคัญสำหรับจุดนั้น. จุดอื่น ๆ จะใช้ฟอร์แมต series ที่ชัดเจนหรือเมื่อไม่มีการกำหนดฟอร์แมต series จะใช้สไตล์และธีมของแผนภูมิโดยอัตโนมัติ. การตั้งค่ากลุ่มเช่น overlap และ gap width ควบคุมการจัดวางและไม่ใช่การเขียนทับฟอร์แมตระดับจุด.

**แผนภูมิสามารถมี series ได้สูงสุดกี่ series?**

Aspose.Slides ไม่ได้กำหนดขีดจำกัดจำนวน series แบบคงที่. จริง ๆ แล้วข้อจำกัดมาจากขนาดไฟล์พรีเซนเทชัน, หน่วยความจำที่มี, เวลาเรนเดอร์, และความสามารถในการอ่านของแผนภูมิ.

**ควรเปลี่ยนอะไรเมื่อคอลัมน์อยู่ใกล้กันเกินไปหรือห่างกันเกินไป?**

เรียก [ChartSeriesGroup.setGapWidth](https://reference.aspose.com/slides/python-java/aspose.slides/chartseriesgroup/#setGapWidth) บนกลุ่ม series พ่อแม่ที่เหมาะสม. เพิ่มค่าจะทำให้ช่องว่างระหว่างคลัสเตอร์กว้างขึ้น, ลดค่าจะทำให้คลัสเตอร์เข้าใกล้กันมากขึ้น.