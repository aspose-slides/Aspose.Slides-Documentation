---
title: จัดการชุดข้อมูลแผนภูมิในงานนำเสนอด้วย PHP
linktitle: ชุดข้อมูล
type: docs
url: /th/php-java/chart-series/
keywords:
- ชุดข้อมูลแผนภูมิ
- การทับของชุด
- สีของชุด
- ชื่อชุด
- จุดข้อมูล
- เซลล์สมุดงาน
- ช่องว่างของชุด
- ค่าติดลบ
- PowerPoint
- งานนำเสนอ
- PHP
- Aspose.Slides
description: "เรียนรู้วิธีจัดการชุดข้อมูลแผนภูมิ, จุดข้อมูล, เซลล์สมุดงาน, การจัดรูปแบบ, การทับ, ความกว้างช่องว่าง, และค่าติดลบในงานนำเสนอด้วย PHP."
---
## **ภาพรวม**

แผนภูมิสามารถจัดเก็บค่าที่วางกราฟไว้ในเซลล์ของสมุดงานหรือเป็นค่าตัวเลขโดยตรง [ChartSeries](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/) แสดงชุดค่าที่เกี่ยวข้องหนึ่งชุด และแต่ละ [ChartDataPoint](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/) แสดงจุดหนึ่งในชุดนั้น [ChartCategory](https://reference.aspose.com/slides/php-java/aspose.slides/chartcategory/) ให้ป้ายหรือค่ากลุ่มที่ใช้ร่วมกันระหว่างชุดต่าง ๆ ในแผนภูมิที่สร้างด้วยข้อมูลเริ่มต้น ชื่อชุด categories และค่าจุดใช้วัตถุ [ChartDataCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/) จากสมุดงานของแผนภูมิ

สำหรับแผนภูมิแบบประเภท category แบบทั่วไป สมุดงานเริ่มต้นใช้แถว 0 สำหรับชื่อชุด column 0 สำหรับชื่อประเภท และเซลล์ที่เหลือสำหรับค่าชุด ดัชนีแผ่นงาน แถว และคอลัมน์ที่ส่งให้ [ChartDataWorkbook::getCell](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCell) เป็นฐานศูนย์ เลย์เอาต์นี้เป็นประโยชน์เมื่อคุณสร้างแผนภูมิด้วยข้อมูลเริ่มต้น แต่ไม่ควรสันนิษฐานว่าทุกแผนภูมิที่มีอยู่ใช้รูปแบบนี้ สำหรับการนำเสนอที่โหลดมาแล้ว ควรตรวจสอบเซลล์ที่ชุด categories และจุดข้อมูลอ้างอิงก่อนเปลี่ยนค่าในสมุดงาน

การตั้งค่าแผนภูมิมีสามระดับ:

- การตั้งค่าระดับชุด เช่น [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat) ให้รูปแบบเริ่มต้นสำหรับทุกจุดในชุดเดียว
- การตั้งค่าระดับจุด เช่น [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat) เขียนทับรูปแบบชุดสำหรับจุดนั้น
- การตั้งค่าระดับกลุ่ม นำไปใช้กับชุดที่เข้ากันได้ซึ่งอยู่ใน [ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) เข้าถึงกลุ่มผ่าน [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) เมื่อคุณต้องการตั้งค่าตัวอย่างเช่น overlap หรือ gap width

เมื่อไม่มีการกำหนดการเติมจุดหรือชุดโดยชัดเจน สไตล์และธีมของแผนภูมิจะกำหนดลักษณะอัตโนมัติ เมื่อทั้งชุดและจุดมีการจัดรูปแบบ จุดจะเป็นผู้มีอำนาจเหนือชุดสำหรับจุดนั้น

![chart-series-powerpoint](chart-series-powerpoint.png)

สำหรับแผนภูมิ cylinder แบบกลุ่ม ดูว่าการ [changing the 3D series type or bar shape](/slides/th/php-java/3d-chart/#change-the-3d-series-type-and-bar-shape) ส่งผลต่อชุดแรกอย่างไร

## **ตั้งค่าค่าชุดโดยใช้ค่าตัวเลขตรง**

ใช้ค่าตัวเลขตรงเมื่อค่าชุดมาจากข้อมูลแอปพลิเคชันหรือการคำนวณและไม่ต้องอ้างอิงเซลล์ของแผ่นงาน เรียก [setDataSourceTypeForValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForValues) พร้อมกับ [DataSourceType::DoubleLiterals](https://reference.aspose.com/slides/php-java/aspose.slides/datasourcetype/) ก่อนกำหนดผลลัพธ์ของ [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) ของแต่ละจุดผ่าน [setAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#setAsLiteralDouble)

การตั้งค่าในคอลเลกชันควบคุมประเภทแหล่งที่มาของค่าจุดทั้งหมดในชุด แต่ละค่าจะแจ้งประเภท [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/) ที่เลือก เปลี่ยนได้ผ่านการตั้งค่าคอลเลกชัน เมื่อใช้ Worksheet ให้ใช้ [getAsCell](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsCell) เพื่อเข้าถึงเซลล์ที่อ้างอิง เมื่อใช้ DoubleLiterals ให้ใช้ [getAsLiteralDouble](https://reference.aspose.com/slides/php-java/aspose.slides/doublechartvalue/#getAsLiteralDouble) หรือ setAsLiteralDouble เพื่ออ่านหรือเขียนหมายเลขโดยตรง

ตัวอย่างต่อไปนี้สร้างแผนภูมิ column ด้วยชุดและประเภทค่าเริ่มต้น แล้วกำหนดค่าที่คำนวณ 10, 20 และต่อไปให้กับจุดที่มีอยู่ของชุดแรก บันทึกการนำเสนอ เปิดใหม่อีกครั้ง และพิมพ์ค่าที่เก็บไว้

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

ประเภทแหล่งที่มาของค่าจุดแยกจาก [ChartData::getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/chartdata/#getDataSourceType) ซึ่งบ่งบอกการกำหนดค่าภายในหรือภายนอกของสมุดงาน การใช้ค่าตัวเลขตรงไม่ได้ลบสมุดงานที่ฝังอยู่ ในตัวอย่างนี้ สมุดงานยังคงใช้สำหรับป้ายประเภท category ชื่อชุด และชุดอื่น ๆ ดู [Chart Workbook](/slides/th/php-java/chart-workbook/) สำหรับการจัดการสมุดงาน

สำหรับแผนภูมิ scatter และ bubble ให้ใช้ [setDataSourceTypeForXValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForXValues) และ [setDataSourceTypeForYValues](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForYValues) เพื่อเลือกแหล่งที่มาสำหรับ [getXValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getXValue) และ [getYValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getYValue) แผนภูมิ bubble ยังใช้ [setDataSourceTypeForBubbleSizes](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#setDataSourceTypeForBubbleSizes) สำหรับ [getBubbleSize](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getBubbleSize) ตั้งแต่แหล่งที่มาที่เกี่ยวข้องเป็น DoubleLiterals ก่อนกำหนดตัวเลขผ่าน setAsLiteralDouble ของค่าที่เกี่ยวข้อง

## **ตั้งค่า Overlap ของชุดแผนภูมิ**

[ChartSeries::getOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getOverlap) แสดงเปอร์เซ็นต์การทับของแถบหรือคอลัมน์ในแผนภูมิ 2D จาก -100 ถึง 100 เปอร์เซ็นต์ เป็นการแสดงผลแบบอ่านอย่างเดียวของการตั้งค่าในกลุ่มชุดแม่ ใช้ [ChartSeriesGroup::setOverlap](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setOverlap) เพื่ออัปเดตทุกชุดที่เข้ากันได้ในกลุ่มนั้น ตัวเลือกนี้ใช้กับประเภทแผนภูมิที่แสดงแถบหรือคอลัมน์เป็นกลุ่ม ไม่กระทบกลุ่มชุดอื่นในแผนภูมิผสม

ตัวอย่างต่อไปนี้ตั้งค่า overlap สำหรับกลุ่มที่มีชุดแรก

```php
$firstSlideIndex = 0;
$firstSeriesIndex = 0;
$overlapPercent = 30;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item($firstSlideIndex);

    // แผนภูมิใหม่ประกอบด้วยชุดตัวอย่าง, ประเภท, และค่า.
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

ผลลัพธ์:

![The series overlap](series_overlap.png)

## **เปลี่ยนสีเติมของชุด**

ใช้ [ChartSeries::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getFormat) เพื่อกำหนดการเติมเริ่มต้นสำหรับชุดทั้งหมด หากจุดมีการเติมที่กำหนดไว้แล้ว การตั้งค่า [ChartDataPoint::getFormat](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getFormat) จะเขียนทับการเติมของชุดสำหรับจุดนั้น

ตัวอย่างต่อไปนี้ใช้การเติมสีฟ้าแบบทึบกับชุดแรก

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

ผลลัพธ์:

![The color of the series](series_color.png)

## **เปลี่ยนชื่อชุด**

ชื่อชุดถูกจัดเก็บในสมุดงานของแผนภูมิและโดยปกติจะแสดงใน legend ในสมุดงานเริ่มต้นสำหรับ clustered column แผนภูมิ เซลล์ B1 คือแถว 0 คอลัมน์ 1 และบรรจุชื่อของชุดแรก ตัวแปรที่ตั้งชื่อในตัวอย่างต่อไปนี้ทำให้โครงสร้างนี้ชัดเจน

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

คุณยังสามารถอัปเดตเซลล์ที่ [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) อ้างอิงอยู่ วิธีนี้หลีกเลี่ยงการสันนิษฐานแถวและคอลัมน์เฉพาะในแผนภูมิที่มีอยู่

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

ผลลัพธ์:

![The series name](series_name.png)

### **สร้างชุดโดยใช้ชื่อจากหลายเซลล์**

ชื่อชุดแบบผสมมีประโยชน์เมื่อชื่อผลิตภัณฑ์และช่วงเวลาการรายงานเก็บในเซลล์สมุดงานแยกกัน เช่น `Product A` ใน B1 และ `2026` ใน C1 สามารถรวมเป็นชื่อชุดเดียวขณะยังคงเชื่อมโยงกับเซลล์ต้นทางทั้งสอง

ใช้ [ChartDataWorkbook::getCellCollection](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/#getCellCollection) เพื่อดึงช่วงชื่อ แล้วส่งคอลเลกชันนั้นให้ [ChartSeriesCollection::add](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriescollection/#add) อาร์กิวเมนต์ skipHiddenCells กำหนดว่าจะรวมเซลล์ซ่อนหรือไม่ `true` ยกเว้น `false` รวม ในตัวอย่างนี้ใช้ false เพื่อรวมทุกเซลล์ในช่วงชื่อ

ตัวอย่างต่อไปนี้สร้างการนำเสนอที่มีชุดหนึ่งและจุดข้อมูลสองจุด เซลล์ B1:C1 ให้เฉพาะชื่อชุด A2:A3 ให้ป้ายประเภท และ B2:B3 ให้ค่าตัวเลข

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

    // เซลล์สองนี้ให้ชื่อชุด.
    $workbook->getCell(0, 0, 1, "Product A");
    $workbook->getCell(0, 0, 2, "2026");
    $nameCells = $workbook->getCellCollection('Sheet1!$B$1:$C$1', false);
    $series = $chart->getChartData()->getSeries()->add($nameCells, ChartType::ClusteredColumn);

    // เซลล์แยกต่างหากให้ประเภทและจุดข้อมูลเชิงตัวเลข.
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

ชื่อชุดที่ได้คือ `Product A 2026` โดยมีช่องว่างคั่นระหว่างค่าจากสองเซลล์ legend แสดงเป็นรายการเดียวสำหรับคอลัมน์ทั้งสอง ภาพด้านล่างแสดงผลลัพธ์

![Column chart with North and South values and the composite series name Product A 2026 in the legend](composite_series_name.png)

### **รับเซลล์ต้นทางของชื่อชุด**

เพื่อทราบว่าชื่อชุดมาจากที่ไหน อ่าน [ChartSeries::getName](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getName) และตรวจสอบ [getDataSourceType](https://reference.aspose.com/slides/php-java/aspose.slides/basechartvalue/#getDataSourceType) สำหรับ Worksheet  [getCellsAddressInWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/stringchartvalue/#getCellsAddressInWorkbook) จะคืนที่อยู่ของเซลล์ที่ให้ชื่อ ที่อยู่นี้ไม่รวมค่าตัวเลขของชุดและไม่แสดงช่วงข้อมูลเต็มของแผนภูมิ

สำหรับประเภทแหล่งที่มารูปแบบอื่น เมธอดจะคืนสตริงว่าง ชุดยังคงมีชื่อได้ เช่น สตริงลิเทรัล แม้ไม่มีที่อยู่ของแผ่นงาน

ตัวอย่างต่อไปนี้สันนิษฐานว่า shape แรกบนสไลด์แรกของ `sample.pptx` เป็นแผนภูมิ บางชื่อชุดมาจากเซลล์แผ่นงานและหนึ่งชื่อเป็นสตริงลิเทรัล ตัวอย่างพิมพ์แต่ละชื่อ ประเภทแหล่งที่มา และที่อยู่แผ่นงานเมื่อมี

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

## **รับสีเติมอัตโนมัติของชุด**

[ChartSeries::getAutomaticSeriesColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getAutomaticSeriesColor) คืนสีที่คำนวณจากดัชนีชุดและสไตล์แผนภูมิ เป็นสีที่ใช้เมื่อการเติมของชุดไม่ได้กำหนดโดยชัดเจน การเรียกเมธอดนี้เพียงอ่านสีที่คำนวณ ไม่ได้กำหนดการเติมใหม่

ตัวอย่างต่อไปนี้พิมพ์สีอัตโนมัติของแต่ละชุดเริ่มต้น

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

ผลลัพธ์ตัวอย่างสำหรับสไตล์แผนภูมิเบื้องต้น

```text
Series 0: java.awt.Color[r=79,g=129,b=189]
Series 1: java.awt.Color[r=192,g=80,b=77]
Series 2: java.awt.Color[r=155,g=187,b=89]
```

สีที่ได้ขึ้นกับสไตล์และธีมของแผนภูมิ

## **ตั้งค่าการกลับสีเติมเมื่อค่าติดลบสำหรับชุดแผนภูมิ**

สำหรับชุด bar, column และ bubble [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) สามารถแสดงค่าติดลบด้วยสีเติมที่ต่างออกไป ตั้งค่าการเติมปกติเป็นสีทึบ เปิดการกลับสี และกำหนดสีค่าติดลบผ่าน [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) ตัวเลขในสมุดงานไม่เปลี่ยน เพียงสีแสดงที่เปลี่ยน

ตัวอย่างต่อไปนี้แทนข้อมูลแผนภูมิเริ่มต้นด้วยชุดหนึ่ง แถว 0 ของแผ่นงานมีชื่อชุด คอลัมน์ 0 มีชื่อประเภท คอลัมน์ 1 มีค่าต่าง ๆ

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

ผลลัพธ์:

![The inverted solid fill color](inverted_solid_fill_color.png)

คุณสามารถเปิดการกลับสีสำหรับจุดเดียวผ่าน [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) ในตัวอย่างต่อไปนี้ การกลับสีถูกปิดสำหรับชุดและเปิดเฉพาะจุดที่เลือก จุดนั้นยังได้รับค่าติดลบเพื่อให้เห็นผล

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

## **ล้างค่าจุดข้อมูลเฉพาะ**

เพื่อทำให้จุดหนึ่งว่างโดยไม่ลบจุดอื่น ตั้งค่าเซลล์สมุดงานที่เป็นฐานของจุดนั้นเป็น null สำหรับแผนภูมิ column ค่าที่วางกราฟสามารถเข้าถึงได้ผ่าน [ChartDataPoint::getValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#getValue) จุดข้อมูลยังคงอยู่ในตำแหน่งประเภทเดียวกัน แต่แผนภูมิจะถือค่านั้นเป็นค่าว่างตามการตั้งค่าค่าว่างของแผนภูมิ

ตัวอย่างต่อไปนี้ล้างจุดที่สองของชุดแรกเท่านั้น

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

แผนภูมิ scatter ใช้เซลล์ X และ Y แยกกัน และแผนภูมิ bubble ยังใช้เซลล์ขนาด ล้างเฉพาะเซลล์ที่เป็นค่าที่คุณต้องการลบ อย่าเรียก [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear) เมื่อคุณต้องการเก็บจุดอื่น ๆ เนื่องจากเมธอดนี้จะลบทุกจุดจากคอลเลกชัน

## **ควบคุมการแสดงผลของเซลล์ว่าง**

เซลล์ที่ซ่อนไว้แต่มีค่าถือเป็นกรณีแยกจากเซลล์ว่าง เพื่อรวมหรือแยกข้อมูลจากแถวและคอลัมน์แผ่นงานที่ซ่อนอยู่ ดู [Include Data from Hidden Rows and Columns](/slides/th/php-java/chart-workbook/#include-data-from-hidden-rows-and-columns)

เซลล์สมุดงานว่างแทนข้อมูลที่หายไป เซลล์ที่มี 0 แทนค่าตัวเลขที่รู้จัก เรียก [ChartDataCell::setValue](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatacell/#setValue) พร้อม null เพื่อทำให้เซลล์เป็นค่าว่าง ศูนย์ตัวเลขยังคงเป็นศูนย์ไม่ว่าเซลล์ว่างจะตั้งค่าอย่างไร

ใช้ [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) เพื่อเลือกวิธีที่แผนภูมิแสดงเซลล์ว่าง การตั้งค้านี้ใช้กับแผนภูมิทั้งหมด จะเปลี่ยนวิธีที่ช่องว่างถูกวางกราฟโดยไม่เติมค่า ศูนย์ หรือค่าที่ประมาณ

ตัวอย่างต่อไปนี้เป็นตัวอย่างอิสระสร้างแผนภูมิ line ด้วยชุดหนึ่ง ลบค่าของ Day 3 และบันทึกแผนภูมิเดียวกันสามแบบ ไม่ต้องมีไฟล์อินพุต [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) ใช้แผ่นงาน 0 คอลัมน์ 0 สำหรับป้ายประเภท และคอลัมน์ 1 สำหรับค่า แถว 0 เก็บชื่อชุด ข้อมูลสุดท้ายคือ `10, 20, empty, 30, 40`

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

    // ทำให้วัน 3 ว่างจริง ๆ แต่ยังคงประเภทและจุดข้อมูลไว้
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

แต่ละไฟล์ผลลัพธ์เก็บโหมดที่กำหนดก่อนบันทึก: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx`, และ `empty_cells_Span.pptx` เพื่อบันทึกเวอร์ชันเดียวให้กำหนดโหมดที่ต้องการและบันทึกการนำเสนอหนึ่งครั้งแทนการวนลูปโหมด

การเปรียบเทียบด้านล่างแสดงข้อมูลเดียวกันในสามไฟล์ Day 3 เป็นค่าว่างในสมุดงานทุกกรณี:

![Line charts with identical data: Gap breaks the line at Day 3, Zero drops the line to zero, and Span connects Day 2 to Day 4.](display_blanks_as.png)

ผลกระทบที่มองเห็นขึ้นกับประเภทแผนภูมิ แผนภูมิ line ทำให้เปรียบเทียบสามโหมดง่าย แผนภูมิ bar และ column ไม่มีเส้นเชื่อมต่อผ่านประเภทที่หายไป ดังนั้น Span ไม่สามารถสร้างส่วนเชื่อมต่อได้ คอลัมน์ที่หายไปและคอลัมน์ศูนย์อาจดูคล้ายกัน เช่นเดียวกับแผนภูมิ scatter ที่มีเพียงเครื่องหมาย ไม่มีเส้นเชื่อมต่อ อย่าคาดหวังผลลัพธ์ที่แตกต่างสามแบบสำหรับทุกประเภท ตรวจสอบผลลัพธ์สำหรับประเภทที่คุณใช้

## **ตั้งค่า Gap Width ของชุด**

Gap width คือช่องว่างระหว่างกลุ่มแถบหรือคอลัมน์ที่อยู่ติดกัน แสดงเป็นเปอร์เซ็นต์ของความกว้างแถบหรือคอลัมน์ เช่น overlap เป็นของกลุ่มชุดแม่ เรียก [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) ครั้งเดียวสำหรับกลุ่ม ค่ามากสร้างช่องว่างมากขึ้น ค่าต่ำทำให้กลุ่มแออัดขึ้น

ตัวอย่างต่อไปนี้เปลี่ยน gap width และบันทึกการนำเสนอสุดท้ายเท่านั้น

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

ผลลัพธ์:

![The gap width](gap_width.png)

## **แสดงหรือซ่อนเส้นเชื่อมชุด**

เส้นเชื่อมชุดเชื่อมต่อส่วนที่เกี่ยวข้องของแผนภูมิ ใช้ [ChartSeriesGroup::setSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setSeriesLines) เพื่อแสดงหรือซ่อนในแผนภูมิ stacked bar และ OfPie ที่รองรับ ในแผนภูมิ stacked bar และ column สองมิติ เส้นเหล่านี้เชื่อมขอบสแตกที่สอดคล้องกันข้ามประเภท ใน Pie of Pie และ Bar of Pie เส้นเชื่อมส่วนหลักกับส่วนรอง การตั้งค่านี้ไม่ใช่ตัวเชื่อมทั่วไปสำหรับประเภทแผนภูมิอื่น

เข้าถึงกลุ่มผ่าน [ChartSeries::getParentSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getParentSeriesGroup) การตั้งค่านี้ใช้กับทุกชุดในกลุ่ม [ChartSeries::hasSeriesLines](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#hasSeriesLines) เป็นอ่านอย่างเดียวและสะท้อนการตั้งค่ากลุ่มแม่ เรียกตัวตั้งค่าของกลุ่มเพื่ออัปเดต

ตัวอย่างต่อไปนี้สร้างแผนภูมิ [ChartType::PieOfPie](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) หนึ่งด้วยข้อมูลเริ่มต้น บันทึกแผนภูมิเดียวกันโดยเปิดและปิดเส้นเชื่อมชุด ได้สองการนำเสนอสำหรับเปรียบเทียบ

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
| The two lines connect the main pie to the secondary pie. | Both pies remain visible, but the connecting lines are hidden. |

เส้นเชื่อมชุดแตกต่างจากเส้นเชื่อมป้ายข้อมูล ซึ่งเชื่อมป้ายกับจุดข้อมูล; เส้นกริด ซึ่งทำเครื่องหมายช่วงบนแกนแผนภูมิ; และเส้นใน line chart ซึ่งแสดงค่าข้อมูล การตั้งค่านี้ไม่ควบคุมองค์ประกอบเหล่านั้น

## **FAQ**

**ประเภทแผนภูมิใดสนับสนุนชุดข้อมูล?**

ทุกประเภทแผนภูมิที่แสดงโดย [ChartType](https://reference.aspose.com/slides/php-java/aspose.slides/charttype/) ใช้ข้อมูลแผนภูมิ แต่ชุดของพวกมันไม่ได้มีโครงสร้างหรือการตั้งค่าเดียวกัน เช่น category charts ใช้ categories และ values, scatter charts ใช้ X และ Y values, bubble charts เพิ่ม bubble sizes ใช้วิธีสร้างจุดข้อมูลที่สอดคล้องกับประเภทชุด ตัวเลือกเช่น overlap และ gap width ใช้ได้กับกลุ่มแถบหรือคอลัมน์ที่เข้ากันได้เท่านั้น

**ChartSeriesGroup คืออะไร?**

[ChartSeriesGroup](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/) ประกอบด้วยชุดที่เข้ากันได้ซึ่งแชร์การตั้งค่าการวาดระดับกลุ่ม แผนภูมิผสมสามารถมีหลายกลุ่มได้ ดังนั้นการเปลี่ยนกลุ่มผ่านหนึ่งชุดอาจไม่เปลี่ยนทุกชุดในแผนภูมิ

**แผนภูมิที่สร้างใหม่มีข้อมูลเริ่มต้นหรือไม่?**

มี โดยค่าเริ่มต้น [ShapeCollection::addChart](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addChart) สร้างชุด sample, categories และ values คุณสามารถแก้ไขเซลล์เหล่านั้นหรือลบทั้งชุดและประเภทก่อนเพิ่มชุดข้อมูลที่กำหนดเอง โอเวอร์โหลดบางตัวยังสามารถสร้างแผนภูมิโดยไม่มีข้อมูลเริ่มต้นได้

**แผนภูมิเชื่อมกับเซลล์สมุดงานอย่างไร?**

ชื่อชุด, ป้ายประเภท และค่าจุดข้อมูลอ้างอิงเซลล์ใน [ChartDataWorkbook](https://reference.aspose.com/slides/php-java/aspose.slides/chartdataworkbook/) การเปลี่ยนเซลล์ที่อ้างอิงอัปเดตองค์ประกอบแผนภูมิที่สอดคล้อง เมื่อคุณสร้างข้อมูลกำหนดเอง ให้จัดแถวประเภทและแถวค่าชุดให้สอดคล้องกันเพื่อให้แต่ละจุดวางกราฟภายใต้ประเภทที่ต้องการ

**จะลบจุดเดียวแทนการลบทั้งชุดอย่างไร?**

ตั้งค่าเซลล์ค่าที่เกี่ยวข้องเป็น null เพื่อรักษาตำแหน่งประเภทของจุดให้เป็นจุดว่าง ใช้ [ChartDataPointCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapointcollection/#clear) เฉพาะเมื่อต้องการลบทุกจุดจากชุดนั้น หากคุณลบประเภทด้วย ให้อัปเดตทุกชุดเพื่อให้ค่าของพวกมันยังคงสอดคล้องกับคอลเลกชันประเภท

**จุดว่างแสดงอย่างไร?**

ผลลัพธ์ขึ้นกับประเภทแผนภูมิและค่าที่ตั้งผ่าน [Chart::setDisplayBlanksAs](https://reference.aspose.com/slides/php-java/aspose.slides/chart/#setDisplayBlanksAs) แผนภูมิที่รองรับสามารถแสดงช่องว่างเป็น gap, zero หรือ span เลือกการตั้งค่าที่สอดคล้องกับความหมายของข้อมูลที่หายไปในงานนำเสนอของคุณ ดู [Control the Display of Empty Cells](#control-the-display-of-empty-cells) สำหรับตัวอย่างครบและการเปรียบเทียบภาพ

**ค่าติดลบถูกจัดรูปแบบอย่างไร?**

สำหรับชุด bar, column และ bubble ที่รองรับ ให้เรียก [ChartSeries::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#setInvertIfNegative) และตั้งค่าสีจาก [ChartSeries::getInvertedSolidFillColor](https://reference.aspose.com/slides/php-java/aspose.slides/chartseries/#getInvertedSolidFillColor) คุณสามารถเขียนทับพฤติกรรมสำหรับจุดเดียวด้วย [ChartDataPoint::setInvertIfNegative](https://reference.aspose.com/slides/php-java/aspose.slides/chartdatapoint/#setInvertIfNegative) เมธอดเหล่านี้ส่งผลต่อการจัดรูปแบบ ไม่ใช่ค่าตัวเลขที่เก็บ

**เมื่อทั้งชุดและจุดถูกจัดรูปแบบ ผลลัพธ์ใดชนะ?**

การจัดรูปแบบจุดที่กำหนดอย่างชัดเจนมีอำนาจเหนือชุดสำหรับจุดนั้น จุดอื่น ๆ ยังคงใช้รูปแบบชุดที่กำหนดหรือหากไม่มีการกำหนดชุด ใช้สไตล์และธีมอัตโนมัติของแผนภูมิ การตั้งค่ากลุ่มเช่น overlap และ gap width ควบคุมการจัดวางและไม่ใช่การเขียนทับระดับจุด

**มีขีดจำกัดจำนวนชุดในแผนภูมิหรือไม่?**

Aspose.Slides ไม่กำหนดขีดจำกัดจำนวนชุดแยก ในทางปฏิบัติ ข้อจำกัดจะมาจากข้อจำกัดของไฟล์นำเสนอ, หน่วยความจำที่ใช้, เวลาเรนเดอร์และความอ่านง่ายของแผนภูมิ

**ควรทำอย่างไรเมื่อคอลัมน์ใกล้กันเกินหรือต่างกันเกินไป?**

เรียก [ChartSeriesGroup::setGapWidth](https://reference.aspose.com/slides/php-java/aspose.slides/chartseriesgroup/#setGapWidth) บนกลุ่มชุดแม่ที่เหมาะสม เพิ่มค่เพื่อขยายช่องว่างระหว่างกลุ่ม หรือ ลดค่าเพื่อทำให้กลุ่มใกล้กันขึ้น.