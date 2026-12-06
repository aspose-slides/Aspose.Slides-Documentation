---
title: مدیریت مجموعه داده‌های نمودار در ارائه‌ها با Python
linktitle: سری داده‌ها
type: docs
url: /fa/python-net/chart-series/
keywords:
- سری نمودار
- همپوشانی سری
- رنگ سری
- رنگ دسته
- نام سری
- نقطه داده
- فاصله سری
- PowerPoint
- ارائه
- Python
- Aspose.Slides
description: "چگونه مجموعه‌های نمودار، نقاط داده، سلول‌های کتاب کار، قالب‌بندی، همپوشانی، عرض فاصله و مقادیر منفی را در ارائه‌ها با Python مدیریت کنیم."
---
## **بررسی کلی**

یک نمودار می‌تواند مقادیر ترسیم شده خود را در سلول‌های کتاب کار یا به‌صورت مستقیم به‌صورت مقادیر عددی ذخیره کند. یک [ChartSeries](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/) نمایانگر یک مجموعه از مقادیر مرتبط است و هر [ChartDataPoint](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/) یک نقطه در آن مجموعه را نشان می‌دهد. اشیاء [ChartCategory](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartcategory/) برچسب‌ها یا مقادیر گروه‌بندی مشترک توسط مجموعه‌ها را ارائه می‌دهند. در نمودارهایی که با داده‌های پیش‌فرض ایجاد می‌شوند، نام‌های مجموعه‌ها، دسته‌ها و مقادیر نقاط از اشیاء [ChartDataCell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatacell/) کتاب کار نمودار استفاده می‌کنند.

در یک نمودار دسته‌ای معمولی، کتاب کار پیش‌فرض ردیف ۰ را برای نام‌های مجموعه‌ها، ستون ۰ را برای نام‌های دسته‌ها و بقیه سلول‌ها را برای مقادیر مجموعه‌ها استفاده می‌کند. اندیس‌های کاربرگ، ردیف و ستون که به ‎[ChartDataWorkbook.get_cell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/get_cell/)‎ پاس می‌شوند، صفر‑مبنا هستند. این چیدمان زمانی مفید است که نموداری با داده‌های پیش‌فرض ایجاد می‌کنید، اما فرض نکنید هر نمودار موجود از آن استفاده می‌کند. برای یک ارائه بارگذاری‌شده، قبل از تغییر مقادیر کتاب کار، سلول‌های مرجع توسط مجموعه‌ها، دسته‌ها و نقاط داده را بررسی کنید.

تنظیمات نمودار در سه حوزه مختلف وجود دارد:

- تنظیمات سطح‑مجموعه، مانند ‎[ChartSeries.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/format/)‎، ظاهر پیش‌فرض تمام نقاط یک مجموعه را فراهم می‌کند.
- تنظیمات نقطه‑داده، مانند ‎[ChartDataPoint.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/format/)‎، ظاهر مجموعه را برای یک نقطه بازنویسی می‌کند.
- تنظیمات گروهی برای مجموعه‌های سازگاری که به یک ‎[ChartSeriesGroup](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/)‎ تعلق دارند اعمال می‌شود. برای تنظیم گزینه‌هایی مانند همپوشانی یا عرض فاصله، از ‎[ChartSeries.parent_series_group](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_series_group/)‎ استفاده کنید.

زمانی که پرشدن نقطه یا مجموعه به‌صورت صریح تنظیم نشده باشد، سبک و تم نمودار ظاهر خودکار را تعیین می‌کند. وقتی هم تنظیمات مجموعه و هم نقطه موجود باشد، تنظیمات نقطه برای آن نقطه اولویت دارد.

![نمودار‑سری‑پاورپوینت](chart-series-powerpoint.png)

برای یک نمودار استوانه‌ای خوشه‌ای، نحوهٔ تأثیر ‎[changing the 3D series type or bar shape](/slides/fa/python-net/3d-chart/#change-the-3d-series-type-and-bar-shape)‎ را بر اولین مجموعه مشاهده کنید.

## **تنظیم مقادیر مجموعه با استفاده از مقادیر عددی ثابت**

هنگامی که مقادیر مجموعه از داده‌های برنامه یا محاسبه‌ها می‌آیند و نیازی به ارجاع به سلول‌های کاربرگ ندارند، از مقادیر عددی ثابت استفاده کنید. قبل از اختصاص هر ‎[value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/value/)‎ به نقطه، ‎[data_source_type_for_values](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_values/)‎ را به ‎[DataSourceType.DOUBLE_LITERALS](https://reference.aspose.com/slides/python-net/aspose.slides.charts/datasourcetype/)‎ تنظیم کنید و سپس از ‎[as_literal_double](https://reference.aspose.com/slides/python-net/aspose.slides.charts/doublechartvalue/as_literal_double/)‎ استفاده کنید.

این تنظیم مجموعه، نوع منبع تمام مقادیر نقاط در آن مجموعه را کنترل می‌کند. هر نقطه ‎[value.data_source_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/basechartvalue/data_source_type/)‎ نوع انتخاب‌شده را گزارش می‌دهد؛ با تنظیم مجموعه آن را تغییر دهید. با ‎`WORKSHEET`‎، از ‎[as_cell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/doublechartvalue/as_cell/)‎ برای دسترسی به سلول مرجع استفاده کنید. با ‎`DOUBLE_LITERALS`‎، از ‎`as_literal_double`‎ برای خواندن یا نوشتن مستقیم عدد استفاده کنید.

مثال زیر یک نمودار ستونی با مجموعه‌ها و دسته‌های پیش‌فرض ایجاد می‌کند، سپس مقادیر محاسبه‌شده 10، 20 و غیره را به نقاط موجود مجموعهٔ اول تخصیص می‌دهد. سپس ارائه را ذخیره، باز می‌کند و مقادیر ذخیره‌شده را چاپ می‌کند.

```py
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 300)
    series = chart.chart_data.series[0]

    series.data_points.data_source_type_for_values = charts.DataSourceType.DOUBLE_LITERALS
    for i in range(len(series.data_points)):
        series.data_points[i].value.as_literal_double = (i + 1) * 10

    presentation.save("numeric_literals.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("numeric_literals.pptx") as reopened_presentation:
    reopened_slide = reopened_presentation.slides[0]
    reopened_chart = reopened_slide.shapes[0]
    reopened_series = reopened_chart.chart_data.series[0]
    for point in reopened_series.data_points:
        print(point.value.as_literal_double)
```

نوع منبع مقدار نقطه جدا از ‎[ChartData.data_source_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/data_source_type/)‎ است که پیکربندی کتاب کار داخلی یا خارجی نمودار را شناسایی می‌کند. استفاده از مقادیر عددی ثابت به‌تنهایی کتاب کار توکار را حذف نمی‌کند. در این مثال، کتاب کار برای برچسب‌های دسته، نام‌های مجموعه و سایر مجموعه‌ها در دسترس باقی می‌ماند. برای مدیریت کتاب کار به ‎[Chart Workbook](/slides/fa/python-net/chart-workbook/)‎ مراجعه کنید.

برای نمودارهای پراکندگی و حبابی، ‎[data_source_type_for_x_values](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_x_values/)‎ و ‎[data_source_type_for_y_values](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_y_values/)‎ را تنظیم کنید تا منابع ‎[x_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/x_value/)‎ و ‎[y_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/y_value/)‎ انتخاب شوند. نمودارهای حبابی همچنین از ‎[data_source_type_for_bubble_sizes](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_bubble_sizes/)‎ برای ‎[bubble_size](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/bubble_size/)‎ استفاده می‌کنند. هر منبع مربوطه را قبل از اختصاص اعداد به خصوصیت ‎`as_literal_double`‎ به ‎`DOUBLE_LITERALS`‎ تنظیم کنید.

## **تنظیم همپوشانی مجموعه‌های نمودار**

‎[ChartSeries.overlap](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/overlap/)‎ گزارش می‌دهد که میله‌ها یا ستون‌ها در یک نمودار دو‑بعدی تا چه میزان از‑دیگر همپوشانی دارند، از ‎‑100‎ تا ‎100‎ درصد. این یک پیش‌بینی فقط‑خواندنی از تنظیمات گروه والد است. برای به‌روزرسانی همه مجموعه‌های سازگار در آن گروه، ‎[ChartSeriesGroup.overlap](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/overlap/)‎ را تنظیم کنید. این گزینه برای انواع نموداری که میله‌ها یا ستون‌های گروهی نمایش می‌دهند اعمال می‌شود؛ بر گروه‌های مجموعهٔ نامرتبط در یک نمودار ترکیبی تأثیر نمی‌گذارد.

مثال زیر همپوشانی گروهی که شامل اولین مجموعه است را تنظیم می‌کند:

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0
overlap_percent = 30

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    # نمودار جدید شامل مجموعه‌های نمونه، دسته‌ها و مقادیر است.
    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    series.parent_series_group.overlap = overlap_percent

    presentation.save("series_overlap.pptx", slides.export.SaveFormat.PPTX)
```

نتیجه:

![همپوشانی مجموعه‌ها](series_overlap.png)

## **تغییر رنگ پر کردن مجموعه**

از ‎[ChartSeries.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/format/)‎ برای تنظیم پر کردن پیش‌فرض یک مجموعه کامل استفاده کنید. اگر برای یک نقطه پر کردن صریحی تعریف شده باشد، تنظیم ‎[ChartDataPoint.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/format/)‎ آن، پر کردن مجموعه را برای همان نقطه بازنویسی می‌کند.

مثال زیر پر کردن آبی ثابت را برای اولین مجموعه اعمال می‌کند:

```py
import aspose.pydrawing as drawing
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    series.format.fill.fill_type = slides.FillType.SOLID
    series.format.fill.solid_fill_color.color = drawing.Color.blue

    presentation.save("series_color.pptx", slides.export.SaveFormat.PPTX)
```

نتیجه:

![رنگ مجموعه](series_color.png)

## **تغییر نام مجموعه**

نام یک مجموعه در کتاب کار دادهٔ نمودار ذخیره می‌شود و به‌طور معمول در افسانه نمایش داده می‌شود. در کتاب کار پیش‌فرض‌ای که برای یک نمودار ستونی خوشه‌ای ایجاد می‌شود، سلول ‎B1‎ (ردیف 0، ستون 1) شامل نام اولین مجموعه است. ثابت‌های نام‌گذاری در مثال زیر این ساختار را صریح می‌کنند:

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
worksheet_index = 0
series_name_row_index = 0
first_series_column_index = 1

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    workbook = chart.chart_data.chart_data_workbook
    series_name_cell = workbook.get_cell(worksheet_index, series_name_row_index, first_series_column_index)
    series_name_cell.value = "Revenue"

    presentation.save("series_name.pptx", slides.export.SaveFormat.PPTX)
```

همچنین می‌توانید مستقیماً سلولی را که توسط ‎[ChartSeries.name](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/name/)‎ مرجع شده است، به‌روزرسانی کنید. این روش از فرض ردیف و ستون خاصی در یک نمودار موجود جلوگیری می‌کند:

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0
first_name_cell_index = 0

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    series_name_cell = series.name.as_cells[first_name_cell_index]
    series_name_cell.value = "Revenue"

    presentation.save("series_name.pptx", slides.export.SaveFormat.PPTX)
```

نتیجه:

![نام مجموعه](series_name.png)

### **ایجاد مجموعه‌ای با نام از چندین سلول**

یک نام مجموعهٔ ترکیبی زمانی مفید است که نام محصول و دورهٔ گزارش در سلول‌های جداگانهٔ کتاب کار ذخیره شوند. به‌عنوان مثال می‌توانید `Product A` در ‎B1‎ و `2026` در ‎C1‎ را به‌صورت یک نام مجموعه ترکیب کنید در حالی که هر دو بخش به سلول‌های منبع خود لینک‌دار باشند.

از ‎[ChartDataWorkbook.get_cell_collection](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/get_cell_collection/)‎ برای دریافت محدوده نام استفاده کنید، سپس آن مجموعه را به ‎[ChartSeriesCollection.add](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriescollection/add/)‎ پاس دهید. آرگومان ‎`skip_hidden_cells`‎ تعیین می‌کند سلول‌های پنهان شامل شوند یا نه: ‎`True`‎ آنها را حذف می‌کند، ‎`False`‎ شامل می‌شود. این مثال از ‎`False`‎ برای شامل کردن تمام سلول‌های محدودهٔ نام استفاده می‌کند.

مثال زیر یک ارائه با یک مجموعه و دو نقطه داده ایجاد می‌کند. سلول‌های ‎B1:C1‎ فقط نام مجموعه را تأمین می‌کنند؛ ‎A2:A3‎ برچسب‌های دسته را، و ‎B2:B3‎ مقادیر عددی را.

```py
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 50, 50, 620, 180)

    chart.chart_data.series.clear()
    chart.chart_data.categories.clear()
    chart.has_legend = True

    workbook = chart.chart_data.chart_data_workbook
    workbook.clear(0)

    # این دو سلول نام مجموعه را فراهم می‌کنند.
    workbook.get_cell(0, 0, 1, "Product A")
    workbook.get_cell(0, 0, 2, "2026")
    name_cells = workbook.get_cell_collection("Sheet1!$B$1:$C$1", False)
    series = chart.chart_data.series.add(name_cells, charts.ChartType.CLUSTERED_COLUMN)

    # سلول‌های جداگانه دسته‌ها و نقاط داده عددی را فراهم می‌کنند.
    north_category = workbook.get_cell(0, 1, 0, "North")
    south_category = workbook.get_cell(0, 2, 0, "South")
    chart.chart_data.categories.add(north_category)
    chart.chart_data.categories.add(south_category)
    north_value = workbook.get_cell(0, 1, 1, 120)
    south_value = workbook.get_cell(0, 2, 1, 150)
    series.data_points.add_data_point_for_bar_series(north_value)
    series.data_points.add_data_point_for_bar_series(south_value)

    presentation.save("composite_series_name.pptx", slides.export.SaveFormat.PPTX)
```

نام مجموعهٔ نتیجه‌احصل `Product A 2026` است، که بین دو مقدار سلولی یک فاصله دارد. افسانه این را به‌عنوان یک ورودی برای هر دو ستون نمایش می‌دهد. تصویر زیر از ارائهٔ ذخیره‌شده رندر شده است:

![نمودار ستونی با مقادیر شمال و جنوب و نام ترکیبی مجموعه Product A 2026 در افسانه](composite_series_name.png)

### **دریافت سلول‌های منبع نام‌های مجموعه**

برای فهمیدن منبع یک نام مجموعه، ‎[ChartSeries.name](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/name/)‎ را بخوانید و ‎[data_source_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/basechartvalue/data_source_type/)‎ آن را بررسی کنید. برای ‎`WORKSHEET`‎، ‎[get_cells_address_in_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/stringchartvalue/get_cells_address_in_workbook/)‎ آدرس سلول‌هایی را که نام را تأمین می‌کنند برمی‌گرداند. این آدرس مقادیر عددی مجموعه را شامل نمی‌شود و بازهٔ کامل دادهٔ نمودار را نشان نمی‌دهد.

برای انواع دیگر منبع، این متد رشتهٔ خالی برمی‌گرداند. حتی زمانی که آدرس کاربرگ در دسترس نیست، مجموعه می‌تواند دارای نامی باشد، مانند یک رشتهٔ ثابت.

مثال زیر فرض می‌کند اولین شکل در اولین اسلاید ‎`sample.pptx`‎ یک نمودار است. برخی نام‌های مجموعه از سلول‌های کاربرگ می‌آیند و یکی از یک رشتهٔ ثابت است. این مثال هر نام، نوع منبع آن و آدرس کاربرگ (در صورت موجود بودن) را چاپ می‌کند.

```py
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    chart = presentation.slides[0].shapes[0]

    for series in chart.chart_data.series:
        name = series.name
        address = name.get_cells_address_in_workbook()

        print(f"Series name: {name}")
        print(f"Data source: {name.data_source_type.name}")
        print(f"Worksheet address: {address}" if address else "No worksheet address is available for this source type.")
```

## **دریافت رنگ پر کردن خودکار مجموعه**

‎[ChartSeries.get_automatic_series_color](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/get_automatic_series_color/)‎ رنگی را برمی‌گرداند که بر اساس شاخص مجموعه و سبک نمودار محاسبه می‌شود. این همان رنگی است که وقتی پر کردن مجموعه به‌صورت صریح تعریف نشده باشد، استفاده می‌شود. فراخوانی این متد فقط رنگ محاسبه‌شده را می‌خواند؛ پر شدن جدیدی تعریف نمی‌کند.

مثال زیر رنگ خودکار هر یک از مجموعه‌های پیش‌فرض را چاپ می‌کند:

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series_count = len(chart.chart_data.series)
    for series_index in range(series_count):
        series = chart.chart_data.series[series_index]
        automatic_color = series.get_automatic_series_color()
        print(f"Series {series_index}: {automatic_color.name}")
```

خروجی نمونه برای سبک پیش‌فرض نمودار:

```text
Series 0: ff4f81bd
Series 1: ffc0504d
Series 2: ff9bbb59
```

رنگ‌های دقیق به سبک و تم نمودار بستگی دارند.

## **تنظیم رنگ پر کردن معکوس برای یک مجموعه نمودار**

برای مجموعه‌های میله، ستون و حباب، ‎[ChartSeries.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/invert_if_negative/)‎ می‌تواند مقادیر منفی را با پر کردن متفاوتی نشان دهد. پر کردن معمولی مجموعه را به حالت ثابت تنظیم کنید، معکوس‌سازی را فعال کنید و رنگ مقدار منفی را از طریق ‎[ChartSeries.inverted_solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/inverted_solid_fill_color/)‎ اختصاص دهید. اعداد منفی در کتاب کار تغییر نمی‌کنند؛ فقط رنگ نمایششان تغییر می‌یابد.

مثال زیر داده‌های پیش‌فرض نمودار را با یک مجموعه جایگزین می‌کند. ردیف ۰ کاربرگ نام مجموعه را، ستون ۰ نام‌های دسته‌ها و ستون ۱ مقادیر را دربرمی‌گیرد:

```py
import aspose.pydrawing as drawing
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
worksheet_index = 0
header_row_index = 0
category_column_index = 0
first_series_column_index = 1
first_data_row_index = 1

category_names = ["Category 1", "Category 2", "Category 3"]
series_values = [-20, 50, -30]

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)
    chart_data = chart.chart_data
    workbook = chart_data.chart_data_workbook

    chart_data.series.clear()
    chart_data.categories.clear()

    series_name_cell = workbook.get_cell(worksheet_index, header_row_index, first_series_column_index, "Series 1")
    series = chart_data.series.add(series_name_cell, chart.type)

    category_count = len(category_names)
    for category_index in range(category_count):
        data_row_index = first_data_row_index + category_index
        category_name = category_names[category_index]
        series_value = series_values[category_index]

        category_cell = workbook.get_cell(worksheet_index, data_row_index, category_column_index, category_name)
        chart_data.categories.add(category_cell)

        value_cell = workbook.get_cell(worksheet_index, data_row_index, first_series_column_index, series_value)
        series.data_points.add_data_point_for_bar_series(value_cell)

    automatic_series_color = series.get_automatic_series_color()
    series.format.fill.fill_type = slides.FillType.SOLID
    series.format.fill.solid_fill_color.color = automatic_series_color
    series.invert_if_negative = True
    series.inverted_solid_fill_color.color = drawing.Color.red

    presentation.save("inverted_solid_fill_color.pptx", slides.export.SaveFormat.PPTX)
```

نتیجه:

![رنگ پر کردن ثابت معکوس](inverted_solid_fill_color.png)

می‌توانید برای یک نقطه منفرد از ‎[ChartDataPoint.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/invert_if_negative/)‎ استفاده کنید. در مثال زیر معکوس‌سازی برای مجموعه غیرفعال و تنها برای نقطهٔ انتخاب‌شده فعال است. نقطه نیز مقدار منفی دارد تا اثر قابل مشاهده باشد:

```py
import aspose.pydrawing as drawing
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0
target_data_point_index = 2
negative_value = -30

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    automatic_series_color = series.get_automatic_series_color()
    series.format.fill.fill_type = slides.FillType.SOLID
    series.format.fill.solid_fill_color.color = automatic_series_color
    series.inverted_solid_fill_color.color = drawing.Color.red
    series.invert_if_negative = False

    data_point = series.data_points[target_data_point_index]
    data_point.value.as_cell.value = negative_value
    data_point.invert_if_negative = True

    presentation.save("data_point_invert_color_if_negative.pptx", slides.export.SaveFormat.PPTX)
```

## **پاک کردن مقدار نقطهٔ دادهٔ خاص**

برای خالی‌کردن یک نقطه بدون حذف دیگر نقاط، سلول کتاب کار پشتیبان آن را به ‎`None`‎ تنظیم کنید. در یک نمودار ستونی، مقدار ترسیم‌شده از طریق ‎[ChartDataPoint.value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/value/)‎ در دسترس است. نقطه در همان موقعیت دسته باقی می‌ماند، اما نمودار مقدار آن را به‌عنوان خالی بر اساس تنظیمات خالی‑مقدار نمودار در نظر می‌گیرد.

مثال زیر تنها نقطه دوم اولین مجموعه را پاک می‌کند:

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0
target_data_point_index = 1

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    data_point = series.data_points[target_data_point_index]
    data_point.value.as_cell.value = None

    presentation.save("clear_data_point_value.pptx", slides.export.SaveFormat.PPTX)
```

نمودارهای پراکندگی از سلول‌های جداگانهٔ X و Y استفاده می‌کنند و نمودارهای حبابی نیز از سلول اندازه بهره می‌برند. فقط سلولی را که نمایانگر مقداری است که می‌خواهید حذف کنید، پاک کنید. وقتی می‌خواهید دیگر نقاط را نگه دارید، از ‎[ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/clear/)‎ استفاده نکنید، زیرا این متد تمام نقاط مجموعه را حذف می‌کند.

## **کنترل نمایش سلول‌های خالی**

سلول‌های پنهانی که دارای مقدار هستند، موردی متفاوت از سلول‌های خالی هستند. برای شامل یا حذف داده‌ها از ردیف‌ها و ستون‌های پنهان کاربرگ، به ‎[Include Data from Hidden Rows and Columns](/slides/fa/python-net/chart-workbook/#include-data-from-hidden-rows-and-columns)‎ مراجعه کنید.

یک سلول خالی کتاب کار نشان‌دهندهٔ دادهٔ گمشده است؛ یک سلول حاوی ‎`0`‎ نشان‌دهندهٔ مقدار عددی شناخته‌شده است. برای خالی‌کردن یک سلول، ‎[ChartDataCell.value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatacell/value/)‎ را به ‎`None`‎ تنظیم کنید. مقدار عددی صفر بدون توجه به تنظیم خالی‑سلول همچنان صفر می‌ماند.

از ‎[Chart.display_blanks_as](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/display_blanks_as/)‎ برای انتخاب نحوهٔ نمایش سلول‌های خالی استفاده کنید. این تنظیم برای تمام نمودار اعمال می‌شود و نحوهٔ ترسیم خالی‌ها را بدون پر کردن سلول خالی با صفر یا مقدار انتروپوله‌شده تغییر می‌دهد.

مثال خودکفا زیر یک نمودار خطی با یک مجموعه ایجاد می‌کند، مقدار روز ۳ را پاک می‌کند و همان نمودار را با هر حالت ذخیره می‌کند. نیازی به فایل ورودی نیست. ‎[ChartDataWorkbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/)‎ از کاربرگ ۰، ستون ۰ برای برچسب‌های دسته و ستون ۱ برای مقادیر استفاده می‌کند؛ ردیف ۰ نام مجموعه را در خود دارد. دادهٔ نهایی ‎`10, 20, empty, 30, 40`‎ است.

```py
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.LINE_WITH_MARKERS, 40, 40, 640, 400)
    chart_data = chart.chart_data
    workbook = chart_data.chart_data_workbook

    chart_data.series.clear()
    chart_data.categories.clear()

    series_name_cell = workbook.get_cell(0, 0, 1, "Measurements")
    series = chart_data.series.add(series_name_cell, chart.type)
    values = [10, 20, 25, 30, 40]

    for i, value in enumerate(values):
        category_cell = workbook.get_cell(0, i + 1, 0, f"Day {i + 1}")
        chart_data.categories.add(category_cell)
        value_cell = workbook.get_cell(0, i + 1, 1, value)
        series.data_points.add_data_point_for_line_series(value_cell)

    # روز ۳ را واقعاً خالی بگذارید، در حالی که دسته و نقطه داده آن را نگه دارید.
    workbook.get_cell(0, 3, 1).value = None

    modes = [("Gap", charts.DisplayBlanksAsType.GAP), ("Zero", charts.DisplayBlanksAsType.ZERO), ("Span", charts.DisplayBlanksAsType.SPAN)]
    for mode_name, mode in modes:
        chart.display_blanks_as = mode
        presentation.save(f"empty_cells_{mode_name}.pptx", slides.export.SaveFormat.PPTX)
```

هر فایل خروجی حالت اختصاص‌یافته قبل از ذخیره‌سازی را نشان می‌دهد: ‎`empty_cells_Gap.pptx`‎، ‎`empty_cells_Zero.pptx`‎ و ‎`empty_cells_Span.pptx`‎. برای ذخیرهٔ تنها یک نسخه، حالت موردنظر را تنظیم کنید و یک بار ارائه را ذخیره کنید به‌جای تکرار بر روی حالت‌ها.

مقایسهٔ زیر همان داده‌ها را در هر سه فایل نشان می‌دهد. روز ۳ در هر حالت در کتاب کار خالی است:

![نمودارهای خطی با دادهٔ یکسان: Gap خط را در روز ۳ قطع می‌کند، Zero خط را به صفر می‌برد و Span روز ۲ را به روز ۴ وصل می‌کند.](display_blanks_as.png)

اثر قابل مشاهده به نوع نمودار وابسته است. یک نمودار خطی امکان مقایسهٔ سه حالت را به راحتی فراهم می‌کند. نمودارهای میله‌ای و ستونی خطی برای وصل کردن بین دسته‌های گمشده ندارند، بنابراین ‎`SPAN`‎ نمی‌تواند بخش متصل نشان‌داده‌شده در بالا را ایجاد کند؛ یک ستون گمشده و یک ستون با ارتفاع صفر نیز می‌توانند مشابه به‌نظر برسند. به‌طور مشابه، یک نمودار پراکندگی تنها با نشانگرها خط اتصال ندارد. انتظار نتایج متفاوت برای هر نوع نمودار را نداشته باشید؛ خروجی را برای نوع مورد استفاده‌تان بررسی کنید.

## **تنظیم عرض فاصله مجموعه‌ها**

عرض فاصله فضا بین خوشه‌های میله یا ستونی مجاور است و به‌صورت درصدی از عرض میله یا ستون بیان می‌شود. مشابه همپوشانی، این ویژگی متعلق به گروه والد مجموعه است نه به یک مجموعهٔ منفرد. برای گروه یک‌بار ‎[ChartSeriesGroup.gap_width](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/gap_width/)‎ را تنظیم کنید. مقدار بزرگتر فضا بین خوشه‌ها را بیشتر می‌کند؛ مقدار کوچک‌تر آن‌ها را متراکم‌تر می‌کند.

مثال زیر عرض فاصله را تغییر می‌دهد و فقط ارائهٔ نهایی را ذخیره می‌کند:

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0
gap_width_percent = 30

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    chart = slide.shapes.add_chart(charts.ChartType.STACKED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    series.parent_series_group.gap_width = gap_width_percent

    presentation.save("gap_width_30.pptx", slides.export.SaveFormat.PPTX)
```

نتیجه:

![عرض فاصله](gap_width.png)

## **نمایش یا مخفی‌کردن خطوط مجموعه**

خطوط مجموعه به‌صورت بصری قسمت‌های مرتبط یک نمودار را به‑هم متصل می‌کنند. از ‎[ChartSeriesGroup.has_series_lines](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/has_series_lines/)‎ برای نمایش یا مخفی‌کردن آن‌ها در نمودارهای میلهٔ پشته‌ای پشتیبانی‌شده و OfPie استفاده کنید. در نمودارهای میله و ستون پشته‌ای دو‑بعدی، این خطوط مرزهای پشتهٔ متناظر را در میان دسته‌ها متصل می‌کنند. در نمودارهای Pie of Pie و Bar of Pie، این خطوط نمودار اصلی را به نمودار ثانوی متصل می‌سازند. این تنظیم یک کانکتور عمومی برای سایر انواع نمودارها نیست.

گروه را از طریق ‎[ChartSeries.parent_series_group](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_series_group/)‎ دسترسی پیدا کنید. تنظیم برای هر مجموعهٔ آن گروه اعمال می‌شود. ‎[ChartSeries.has_series_lines](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/has_series_lines/)‎ فقط‑خواندنی است و تنظیمات گروه والد را منعکس می‌کند؛ برای به‌روزرسانی، ویژگی گروه را تغییر دهید.

مثال زیر یک نمودار ‎[ChartType.PIE_OF_PIE](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/)‎ با داده‌های پیش‌فرض ایجاد می‌کند. سپس همان نمودار را با خطوط مجموعه فعال و سپس غیرفعال ذخیره می‌کند تا دو ارائه برای مقایسه تولید شود.

```py
import aspose.slides as slides
import aspose.slides.charts as charts

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    chart = slide.shapes.add_chart(charts.ChartType.PIE_OF_PIE, 50, 50, 600, 400)
    series = chart.chart_data.series[0]
    series_group = series.parent_series_group

    series_group.has_series_lines = True
    presentation.save("series_lines_enabled.pptx", slides.export.SaveFormat.PPTX)

    series_group.has_series_lines = False
    presentation.save("series_lines_disabled.pptx", slides.export.SaveFormat.PPTX)
```

| خطوط مجموعه فعال | خطوط مجموعه غیرفعال |
| --- | --- |
| ![نمودار Pie of Pie با خطوط مجموعه فعال](series_lines_enabled.png) | ![نمودار Pie of Pie با خطوط مجموعه غیرفعال](series_lines_disabled.png) |
| دو خط اصلی پای را به پای ثانوی متصل می‌کنند. | هر دو پای قابل مشاهده هستند، اما خطوط اتصال مخفی شده‌اند. |

خطوط مجموعه متفاوت از خطوط راهنمای برچسب داده‌ها هستند که برچسب‌ها را به نقاط داده متصل می‌کنند؛ خطوط شبکه که فواصل را روی محورها نشان می‌دهند؛ و خطوط در یک نمودار خطی که مقادیر داده را نشان می‌دهند. این تنظیم آن عناصر را کنترل نمی‌کند.

## **سؤالات متدوال**

**کدام انواع نمودار از مجموعه داده پشتیبانی می‌کنند؟**

تمام انواع نموداری که توسط ‎[ChartType](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/)‎ معرفی می‌شوند از داده‌های نمودار استفاده می‌کنند، ولی مجموعه‌های آن‌ها همواره ساختار یا تنظیمات مقدار یکسانی ندارند. برای مثال، نمودارهای دسته‌ای از دسته‌ها و مقادیر استفاده می‌کنند، نمودارهای پراکندگی از مقادیر X و Y، و نمودارهای حبابی علاوه بر آن اندازه حباب را نیز دارند. از متد ایجاد نقطه‑داده‌ای استفاده کنید که با نوع مجموعه سازگار باشد. گزینه‌هایی مانند همپوشانی و عرض فاصله فقط برای گروه‌های میله یا ستون سازگار اعمال می‌شوند.

**یک گروه مجموعه نمودار چیست؟**

یک ‎[ChartSeriesGroup](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/)‎ شامل مجموعه‌های سازگاری است که تنظیمات رسم سطح‑گروه را به‌اشتراک می‌گذارند. یک نمودار ترکیبی می‌تواند بیش از یک گروه داشته باشد، بنابراین تغییر گروه دسترسی‌پذیر از طریق یک مجموعه لزوماً تمام مجموعه‌های موجود در نمودار را تغییر نمی‌دهد.

**آیا یک نمودار تازه‌ساخته شامل داده‌های پیش‌فرض است؟**

بله. به‌طور پیش‌فرض، ‎[ShapeCollection.add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/)‎ مجموعه‌ها، دسته‌ها و مقادیر نمونه را می‌سازد. می‌توانید این سلول‌ها را ویرایش کنید یا قبل از افزودن مجموعه داده‌ای کاملاً سفارشی، هر دو مجموعه و دسته را پاک کنید. یک overload نیز می‌تواند نموداری بدون داده‌های پیش‌فرض ایجاد کند.

**اشیاء نمودار چگونه به سلول‌های کتاب کار متصل می‌شوند؟**

نام‌های مجموعه، برچسب‌های دسته و مقادیر نقطه‑داده به سلول‌های یک ‎[ChartDataWorkbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/)‎ ارجاع می‌دهند. تغییر یک سلول مرجع، عنصر مربوطهٔ نمودار را به‌روز می‌کند. هنگام ساخت داده‌های سفارشی، ردیف‌های دسته و ردیف‌های مقادیر مجموعه را طوری تنظیم کنید که هر نقطه زیر دستهٔ موردنظر رسم شود.

**چگونه یک نقطه را به‌جای کل مجموعه پاک کنم؟**

سلول مقدار مربوطه را به ‎`None`‎ تنظیم کنید تا موقعیت دستهٔ نقطه به‌عنوان نقطهٔ خالی باقی بماند. ‎[ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/clear/)‎ را فقط زمانی به‌کار ببرید که قصد حذف تمام نقاط آن مجموعه را داشته باشید، زیرا این متد تمام نقاط مجموعه را حذف می‌کند.

**نقاط خالی چگونه نمایش داده می‌شوند؟**

نتیجه بستگی به نوع نمودار و ‎[Chart.display_blanks_as](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/display_blanks_as/)‎ دارد. نمودارهای پشتیبانی‌شده می‌توانند خالی‌ها را به‌صورت شکاف، مقدار صفر یا با اتصال نقاط همسایه نمایش دهند. تنظیمی را انتخاب کنید که با معنای داده‌های گمشده در ارائهٔ شما مطابقت داشته باشد. برای مثال کامل و مقایسهٔ بصری، به ‎[Control the Display of Empty Cells](#control-the-display-of-empty-cells)‎ مراجعه کنید.

**مقادیر منفی چگونه قالب‌بندی می‌شوند؟**

برای مجموعه‌های میله، ستون و حباب پشتیبانی‌شده، ‎[ChartSeries.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/invert_if_negative/)‎ را فعال کنید و ‎[ChartSeries.inverted_solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/inverted_solid_fill_color/)‎ را تنظیم کنید. می‌توانید رفتار را برای یک نقطهٔ منفرد با ‎[ChartDataPoint.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/invert_if_negative/)‎ بازنویسی کنید. این خصوصیات قالب‌بندی را تحت تأثیر قرار می‌دهند، نه مقادیر عددی ذخیره‌شده.

**وقتی هم مجموعه و هم نقطه قالب‌بندی شوند، کدام یک برتری دارد؟**

قالب‌بندی صریح نقطه‑داده برای همان نقطه اولویت دارد. سایر نقاط به استفاده از قالب صریح مجموعه یا، وقتی قالب مجموعه تعریف نشده باشد، به سبک و تم خودکار نمودار ادامه می‌دهند. ویژگی‌های گروهی مانند همپوشانی و عرض فاصله، چیدمان را کنترل می‌کنند و بازنویسی قالب‌بندی در سطح نقطه نیستند.

**آیا محدودیتی برای تعداد مجموعه‌های یک نمودار وجود دارد؟**

Aspose.Slides محدودیتی ثابت برای تعداد مجموعه‌ها اعمال نمی‌کند. در عمل، محدودیت‌های فایل ارائه، حافظه در دسترس، زمان رندر و خوانایی نمودار تعیین‌کنندهٔ حد مفید هستند.

**چه کاری باید انجام دهم وقتی ستون‌ها بیش از حد به‑یکدیگر نزدیک یا دور هستند؟**

‎[ChartSeriesGroup.gap_width](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/gap_width/)‎ را در گروه والد مناسب تنظیم کنید. مقدار را برای باز کردن فضای بین خوشه‌ها افزایش دهید یا برای نزدیک کردن خوشه‌ها کاهش دهید.