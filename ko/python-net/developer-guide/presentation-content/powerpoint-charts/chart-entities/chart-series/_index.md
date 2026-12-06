---
title: 프레젠테이션에서 파이썬으로 차트 데이터 시리즈 관리
linktitle: 데이터 시리즈
type: docs
url: /ko/python-net/chart-series/
keywords:
- 차트 시리즈
- 시리즈 겹침
- 시리즈 색상
- 카테고리 색상
- 시리즈 이름
- 데이터 포인트
- 시리즈 간격
- PowerPoint
- 프레젠테이션
- Python
- Aspose.Slides
description: "프레젠테이션에서 파이썬을 사용하여 차트 시리즈, 데이터 포인트, 워크북 셀, 서식, 겹침, 간격 너비 및 음수 값을 관리하는 방법을 알아봅니다."
---
## **개요**

차트는 플롯된 값을 워크북 셀에 저장하거나 직접 숫자 리터럴로 저장할 수 있습니다. **[ChartSeries](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/)** 은 관련된 값들의 한 집합을 나타내며, 각 **[ChartDataPoint](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/)** 은 해당 시리즈의 한 점을 나타냅니다. **[ChartCategory](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartcategory/)** 객체는 시리즈가 공유하는 레이블 또는 그룹화 값을 제공합니다. 기본 데이터로 만든 차트에서는 시리즈 이름, 카테고리 및 점 값이 차트 워크북의 **[ChartDataCell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatacell/)** 객체를 사용합니다.

일반적인 카테고리 차트의 경우, 기본 워크북은 행 0을 시리즈 이름에, 열 0을 카테고리 이름에, 나머지 셀을 시리즈 값에 사용합니다. **[ChartDataWorkbook.get_cell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/get_cell/)** 에 전달되는 워크시트, 행 및 열 인덱스는 0부터 시작합니다. 이 레이아웃은 기본 데이터로 차트를 만들 때 유용하지만, 모든 기존 차트가 이를 사용한다고 가정하지 마세요. 로드된 프레젠테이션의 경우, 워크북 값을 변경하기 전에 시리즈, 카테고리 및 데이터 포인트가 참조하는 셀을 확인하십시오.

차트 설정에는 세 가지 범위가 있습니다:

- 시리즈 수준 설정, 예: **[ChartSeries.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/format/)** 은 하나의 시리즈에 속한 모든 점에 대한 기본 모양을 제공합니다.
- 데이터 포인트 설정, 예: **[ChartDataPoint.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/format/)** 은 한 점에 대해 시리즈 모양을 재정의합니다.
- 그룹 설정은 동일한 **[ChartSeriesGroup](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/)** 에 속하는 호환 시리즈에 적용됩니다. **[ChartSeries.parent_series_group](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_series_group/)** 를 통해 그룹에 접근하여 겹침(overlap)이나 간격(gap width)과 같은 옵션을 설정합니다.

명시적인 점 또는 시리즈 채우기가 지정되지 않은 경우, 차트 스타일과 테마가 자동 외관을 결정합니다. 시리즈와 점 서식이 모두 존재하면, 해당 점에 대해 점 서식이 우선합니다.

![차트 시리즈 파워포인트](chart-series-powerpoint.png)

클러스터드 실린더 차트의 경우, **[3D 시리즈 유형 또는 막대 모양 변경](/slides/ko/python-net/3d-chart/#change-the-3d-series-type-and-bar-shape)** 이 첫 번째 시리즈에 어떻게 영향을 미치는지 확인하십시오.

## **숫자 리터럴을 사용하여 시리즈 값 설정**

시리즈 값이 애플리케이션 데이터나 계산에서 나와 워크시트 셀 참조가 필요하지 않을 때 숫자 리터럴을 사용합니다. 각 점의 **[value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/value/)** 에 할당하기 전에 **[data_source_type_for_values](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_values/)** 를 **[DataSourceType.DOUBLE_LITERALS](https://reference.aspose.com/slides/python-net/aspose.slides.charts/datasourcetype/)** 로 설정하십시오. 이는 **[as_literal_double](https://reference.aspose.com/slides/python-net/aspose.slides.charts/doublechartvalue/as_literal_double/)** 를 통해 수행됩니다.

컬렉션 설정은 해당 시리즈의 모든 점 값의 소스 유형을 제어합니다. 각 점의 **[value.data_source_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/basechartvalue/data_source_type/)** 은 선택된 유형을 보고하며, 컬렉션 설정을 통해 변경할 수 있습니다. `WORKSHEET` 인 경우 **[as_cell](https://reference.aspose.com/slides/python-net/aspose.slides.charts/doublechartvalue/as_cell/)** 을 사용하여 참조된 셀에 접근합니다. `DOUBLE_LITERALS` 인 경우 `as_literal_double` 을 사용해 숫자를 직접 읽거나 씁니다.

다음 예제는 기본 시리즈와 카테고리를 가진 열 차트를 만든 뒤, 첫 번째 시리즈의 기존 점에 10, 20, … 과 같이 계산된 값을 할당합니다. 프레젠테이션을 저장하고 다시 열어 저장된 값을 출력합니다.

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

점 값 소스 유형은 **[ChartData.data_source_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdata/data_source_type/)** 와 별개이며, 이는 차트의 내부 또는 외부 워크북 구성을 식별합니다. 숫자 리터럴을 사용한다고 해서 워크북 자체가 제거되는 것은 아닙니다. 이 예제에서는 워크북이 카테고리 레이블, 시리즈 이름 및 다른 시리즈에 대해 계속 사용됩니다. 워크북 관리에 대해서는 **[Chart Workbook](/slides/ko/python-net/chart-workbook/)** 를 참고하십시오.

산점도 및 버블 차트의 경우, **[data_source_type_for_x_values](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_x_values/)** 와 **[data_source_type_for_y_values](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_y_values/)** 를 설정하여 **[x_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/x_value/)** 와 **[y_value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/y_value/)** 의 소스를 선택합니다. 버블 차트는 **[data_source_type_for_bubble_sizes](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/data_source_type_for_bubble_sizes/)** 도 사용하여 **[bubble_size](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/bubble_size/)** 의 소스를 지정합니다. 각 해당 소스를 `DOUBLE_LITERALS` 로 설정한 뒤, 해당 값의 `as_literal_double` 속성을 통해 숫자를 할당하십시오.

## **차트 시리즈 겹침 설정**

**[ChartSeries.overlap](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/overlap/)** 은 2D 차트에서 막대 또는 열이 겹치는 비율을 -100%부터 100%까지 보고합니다. 이는 부모 시리즈 그룹에 대한 설정의 읽기 전용 투영입니다. **[ChartSeriesGroup.overlap](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/overlap/)** 을 설정하면 해당 그룹의 모든 호환 시리즈에 적용됩니다. 이 옵션은 그룹화된 막대 또는 열을 표시하는 차트 유형에만 적용되며, 결합 차트의 관련 없는 시리즈 그룹에는 영향을 주지 않습니다.

다음 예제는 첫 번째 시리즈를 포함하는 그룹의 겹침을 설정합니다.

```py
import aspose.slides as slides
import aspose.slides.charts as charts

first_slide_index = 0
first_series_index = 0
overlap_percent = 30

with slides.Presentation() as presentation:
    slide = presentation.slides[first_slide_index]

    # 새 차트에는 샘플 시리즈, 카테고리 및 값이 포함됩니다.
    chart = slide.shapes.add_chart(charts.ChartType.CLUSTERED_COLUMN, 20, 20, 500, 200)

    series = chart.chart_data.series[first_series_index]
    series.parent_series_group.overlap = overlap_percent

    presentation.save("series_overlap.pptx", slides.export.SaveFormat.PPTX)
```

결과:

![시리즈 겹침](series_overlap.png)

## **시리즈 채우기 색상 변경**

**[ChartSeries.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/format/)** 을 사용하여 전체 시리즈에 대한 기본 채우기를 설정합니다. 점에 명시적인 채우기가 이미 지정된 경우, 해당 점의 **[ChartDataPoint.format](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/format/)** 설정이 시리즈 채우기를 재정의합니다.

다음 예제는 첫 번째 시리즈에 단색 파란색 채우기를 적용합니다.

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

결과:

![시리즈 색상](series_color.png)

## **시리즈 이름 변경**

시리즈 이름은 차트 데이터 워크북에 저장되며 일반적으로 범례에 표시됩니다. 클러스터드 열 차트의 기본 워크북에서는 셀 **B1**(행 0, 열 1)에 첫 번째 시리즈 이름이 들어 있습니다. 아래 예제의 명명된 상수는 이러한 구조를 명시적으로 보여줍니다.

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

또한 **[ChartSeries.name](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/name/)** 이 이미 참조하는 셀을 업데이트할 수 있습니다. 이 방법은 기존 차트에서 특정 행과 열을 가정하지 않으므로 안전합니다.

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

결과:

![시리즈 이름](series_name.png)

### **여러 셀에서 이름을 구성하여 시리즈 만들기**

제품 이름과 보고 기간이 별도 워크북 셀에 저장된 경우 복합 시리즈 이름을 사용할 수 있습니다. 예를 들어 셀 **B1**에 `Product A`, **C1**에 `2026`이 있을 때 두 셀을 연결하여 하나의 시리즈 이름으로 만들면서 두 부분이 각각의 원본 셀에 연결된 상태를 유지할 수 있습니다.

**[ChartDataWorkbook.get_cell_collection](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/get_cell_collection/)** 을 사용해 이름 범위를 가져온 뒤, 해당 컬렉션을 **[ChartSeriesCollection.add](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriescollection/add/)** 에 전달합니다. `skip_hidden_cells` 매개변수는 숨겨진 셀을 제외할지 여부를 제어합니다: `True`이면 제외하고, `False`이면 포함합니다. 이번 예제에서는 `False` 를 사용해 이름 범위의 모든 셀을 포함합니다.

다음 예제는 하나의 시리즈와 두 개의 데이터 포인트를 가진 프레젠테이션을 생성합니다. 셀 **B1:C1** 은 시리즈 이름만 제공하고, **A2:A3** 은 카테고리 레이블, **B2:B3** 은 숫자 값을 제공합니다.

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

    # 이 두 셀은 시리즈 이름을 제공합니다.
    workbook.get_cell(0, 0, 1, "Product A")
    workbook.get_cell(0, 0, 2, "2026")
    name_cells = workbook.get_cell_collection("Sheet1!$B$1:$C$1", False)
    series = chart.chart_data.series.add(name_cells, charts.ChartType.CLUSTERED_COLUMN)

    # 별도의 셀들이 카테고리와 숫자 데이터 포인트를 제공합니다.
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

결과 시리즈 이름은 `Product A 2026`이며, 두 셀 값 사이에 공백이 포함됩니다. 범례에는 두 열이 하나의 항목으로 표시됩니다. 아래 이미지는 저장된 프레젠테이션을 렌더링한 결과입니다.

![North와 South 값이 포함된 열 차트 및 범례에 복합 시리즈 이름 Product A 2026이 표시된 이미지](composite_series_name.png)

### **시리즈 이름의 원본 셀 가져오기**

시리즈 이름이 어디서 오는지 확인하려면 **[ChartSeries.name](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/name/)** 를 읽고 **[data_source_type](https://reference.aspose.com/slides/python-net/aspose.slides.charts/basechartvalue/data_source_type/)** 을 확인합니다. `WORKSHEET` 인 경우 **[get_cells_address_in_workbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/stringchartvalue/get_cells_address_in_workbook/)** 가 이름을 제공하는 셀들의 주소를 반환합니다. 이 주소에는 시리즈의 숫자 값은 포함되지 않으며 차트 전체 데이터 범위를 나타내지 않습니다.

다른 소스 유형의 경우 메서드는 빈 문자열을 반환합니다. 워크시트 주소가 없더라도 문자열 리터럴과 같은 이름을 가질 수 있습니다.

다음 예제는 `sample.pptx` 의 첫 번째 슬라이드에 있는 첫 번째 도형이 차트라고 가정합니다. 일부 시리즈 이름은 워크시트 셀에서 오고, 하나는 문자열 리터럴입니다. 각 이름, 소스 유형 및 사용 가능한 경우 워크시트 주소를 출력합니다.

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

## **자동 시리즈 채우기 색상 가져오기**

**[ChartSeries.get_automatic_series_color](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/get_automatic_series_color/)** 은 시리즈 인덱스와 차트 스타일을 기반으로 계산된 색상을 반환합니다. 이는 시리즈 채우기가 명시적으로 정의되지 않았을 때 사용되는 색상입니다. 메서드를 호출하면 계산된 색상이 반환되며, 새로운 채우기가 할당되지 않습니다.

다음 예제는 각 기본 시리즈의 자동 색상을 출력합니다.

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

기본 차트 스타일에 대한 예시 출력:

```text
Series 0: ff4f81bd
Series 1: ffc0504d
Series 2: ff9bbb59
```

정확한 색상은 차트 스타일 및 테마에 따라 달라집니다.

## **시리즈에 대해 부정값 색상 반전 설정**

막대, 열 및 버블 시리즈의 경우, **[ChartSeries.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/invert_if_negative/)** 을 사용하면 부정값을 다른 채우기로 표시할 수 있습니다. 일반 시리즈 채우기를 단색으로 설정하고, 반전을 활성화한 뒤, **[ChartSeries.inverted_solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/inverted_solid_fill_color/)** 로 부정값 색상을 지정합니다. 워크북에 있는 부정값 자체는 변경되지 않으며, 표시 색상만 바뀝니다.

다음 예제는 기본 차트 데이터를 하나의 시리즈로 교체합니다. 워크시트 행 0에 시리즈 이름, 열 0에 카테고리 이름, 열 1에 값을 배치합니다.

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

결과:

![반전된 단색 채우기 색상](inverted_solid_fill_color.png)

점 단위로 반전을 활성화하려면 **[ChartDataPoint.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/invert_if_negative/)** 을 사용하십시오. 아래 예제에서는 시리즈 전체에 대한 반전을 비활성화하고, 선택한 점에만 활성화합니다. 해당 점에는 부정값도 할당되어 효과를 확인할 수 있습니다.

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

## **특정 데이터 포인트 값 지우기**

다른 포인트는 유지하면서 한 포인트를 비워두려면 해당 워크북 셀을 `None` 으로 설정합니다. 열 차트의 경우, 플롯된 값은 **[ChartDataPoint.value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/value/)** 로 접근할 수 있습니다. 데이터 포인트는 동일한 카테고리 위치에 남아 있지만, 차트는 해당 값을 빈값으로 처리합니다.

다음 예제는 첫 번째 시리즈의 두 번째 포인트만 지웁니다.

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

산점도는 X와 Y 셀이 별도이며, 버블 차트는 크기 셀도 별도입니다. 삭제하려는 값에 해당하는 셀만 비우십시오. **[ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/clear/)** 은 모든 포인트를 제거하므로, 다른 포인트를 유지하려면 사용하지 마세요.

## **빈 셀 표시 제어**

값이 들어 있는 숨겨진 셀은 빈 셀과 별개입니다. 숨겨진 워크시트 행·열의 데이터를 포함하거나 제외하려면 **[숨겨진 행·열 데이터 포함](/slides/ko/python-net/chart-workbook/#include-data-from-hidden-rows-and-columns)** 을 참고하십시오.

빈 워크북 셀은 누락된 데이터를 나타내고, `0` 값이 들어 있는 셀은 알려진 숫자 값을 의미합니다. **[ChartDataCell.value](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatacell/value/)** 를 `None` 으로 설정하면 셀을 비울 수 있습니다. 숫자 0은 빈 셀 설정에 관계없이 0 그대로 유지됩니다.

**[Chart.display_blanks_as](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/display_blanks_as/)** 를 사용해 차트가 빈 셀을 어떻게 표시할지 선택합니다. 이 설정은 차트 전체에 적용되며, 빈 셀을 0이나 보간값으로 채우지 않고 표시 방식을 변경합니다.

다음 자체 포함 예제는 하나의 시리즈를 가진 선형 차트를 만들고, Day 3 값을 비운 뒤 각 모드별로 차트를 저장합니다. 입력 파일이 필요하지 않습니다. **[ChartDataWorkbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/)** 은 워크시트 0, 열 0을 카테고리 레이블로, 열 1을 값으로 사용하며, 행 0에 시리즈 이름을 둡니다. 최종 데이터는 `10, 20, empty, 30, 40` 입니다.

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

    # Day 3을 실제로 비워두고 카테고리와 데이터 포인트는 유지합니다.
    workbook.get_cell(0, 3, 1).value = None

    modes = [("Gap", charts.DisplayBlanksAsType.GAP), ("Zero", charts.DisplayBlanksAsType.ZERO), ("Span", charts.DisplayBlanksAsType.SPAN)]
    for mode_name, mode in modes:
        chart.display_blanks_as = mode
        presentation.save(f"empty_cells_{mode_name}.pptx", slides.export.SaveFormat.PPTX)
```

각 출력 파일은 저장 전에 지정한 모드 이름을 포함합니다: `empty_cells_Gap.pptx`, `empty_cells_Zero.pptx`, `empty_cells_Span.pptx`. 하나의 버전만 저장하려면 원하는 모드를 지정하고 프레젠테이션을 한 번만 저장하면 됩니다.

아래 비교는 세 파일 모두에서 동일한 데이터를 보여줍니다. Day 3 은 모든 경우 워크북에서 비어 있습니다:

![선 차트에서 동일한 데이터: Gap 은 Day 3 에서 선을 끊고, Zero 은 선을 0 으로 떨어뜨리며, Span 은 Day 2 와 Day 4 를 연결합니다.](display_blanks_as.png)

보이는 효과는 차트 유형에 따라 다릅니다. 선 차트는 세 모드를 모두 쉽게 비교할 수 있지만, 막대·열 차트는 누락된 카테고리를 연결할 선이 없어 `SPAN` 이 해당 구간을 연결하지 못합니다. 누락된 열과 0 높이 열은 비슷해 보일 수 있으며, 마커만 있는 산점도 역시 연결 선이 없습니다. 모든 차트 유형에 대해 세 가지 뚜렷한 결과가 나오지는 않으니 사용 중인 차트 유형에 대해 출력 결과를 확인하십시오.

## **시리즈 간격 너비 설정**

간격 너비는 인접한 막대·열 클러스터 사이의 공간을 막대·열 너비의 백분율로 나타낸 것입니다. 겹침과 마찬가지로 이는 개별 시리즈가 아니라 부모 시리즈 그룹에 속합니다. 그룹에 대해 **[ChartSeriesGroup.gap_width](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/gap_width/)** 을 한 번 설정하면 적용됩니다. 값이 클수록 클러스터 사이의 공간이 넓어지고, 값이 작을수록 밀집됩니다.

다음 예제는 간격 너비를 변경하고 최종 프레젠테이션만 저장합니다.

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

결과:

![간격 너비](gap_width.png)

## **시리즈 라인 표시/숨기기**

시리즈 라인은 차트의 관련 부분을 시각적으로 연결합니다. 지원되는 스택드 막대 및 **OfPie** 차트에서 **[ChartSeriesGroup.has_series_lines](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/has_series_lines/)** 를 사용해 표시하거나 숨길 수 있습니다. 2D 스택드 막대·열 차트에서는 카테고리 간에 해당 스택 경계를 연결하고, **Pie of Pie** 및 **Bar of Pie** 차트에서는 메인 플롯과 보조 플롯을 연결합니다. 이 설정은 다른 차트 유형에 대한 일반적인 연결 기능이 아닙니다.

그룹은 **[ChartSeries.parent_series_group](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/parent_series_group/)** 로 접근합니다. 설정은 해당 그룹의 모든 시리즈에 적용됩니다. **[ChartSeries.has_series_lines](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/has_series_lines/)** 은 읽기 전용이며 부모 그룹 설정을 반영하므로, 그룹 속성을 변경해야 업데이트됩니다.

다음 예제는 기본 데이터를 가진 **[ChartType.PIE_OF_PIE](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/)** 차트를 하나 만들고, 시리즈 라인을 활성화한 뒤 비활성화하여 두 개의 프레젠테이션을 생성합니다.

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

| 시리즈 라인 활성화 | 시리즈 라인 비활성화 |
| --- | --- |
| ![시리즈 라인이 활성화된 Pie of Pie 차트](series_lines_enabled.png) | ![시리즈 라인이 비활성화된 Pie of Pie 차트](series_lines_disabled.png) |
| 두 선은 메인 파이와 보조 파이를 연결합니다. | 두 파이는 그대로 표시되지만 연결 선이 숨겨집니다. |

시리즈 라인은 데이터 레이블 리더 라인(레이블을 데이터 포인트에 연결), 격자선(축을 따라 간격 표시), 선 차트의 선(데이터 값을 나타냄)과 다릅니다. 이 설정은 이러한 요소들을 제어하지 않습니다.

## **FAQ**

**어떤 차트 유형이 데이터 시리즈를 지원합니까?**

**[ChartType](https://reference.aspose.com/slides/python-net/aspose.slides.charts/charttype/)** 열거형에 포함된 모든 차트 유형이 차트 데이터를 사용하지만, 시리즈마다 값 구조나 설정이 동일하지는 않습니다. 예를 들어 카테고리 차트는 카테고리와 값을 사용하고, 산점도는 X·Y 값을 사용하며, 버블 차트는 버블 크기를 추가합니다. 시리즈 유형에 맞는 데이터 포인트 생성 방법을 사용하십시오. 겹침(overlap) 및 간격(gap width)과 같은 옵션은 호환되는 막대·열 그룹에만 적용됩니다.

**차트 시리즈 그룹이란 무엇입니까?**

**[ChartSeriesGroup](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/)** 은 그룹 수준 플로팅 설정을 공유하는 호환 시리즈를 포함합니다. 결합 차트는 여러 그룹을 가질 수 있으므로, 한 시리즈를 통해 접근한 그룹을 변경해도 차트의 모든 시리즈가 변경되는 것은 아닙니다.

**새로 만든 차트에 기본 데이터가 포함되어 있습니까?**

예. 기본적으로 **[ShapeCollection.add_chart](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_chart/)** 은 샘플 시리즈, 카테고리 및 값을 생성합니다. 해당 셀을 편집하거나 시리즈·카테고리 컬렉션을 모두 비워 완전히 사용자 정의된 데이터 세트를 추가할 수 있습니다. 오버로드를 사용하면 기본 데이터 없이 차트를 만들 수도 있습니다.

**차트 객체는 워크북 셀과 어떻게 연결됩니까?**

시리즈 이름, 카테고리 레이블 및 데이터 포인트 값은 **[ChartDataWorkbook](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdataworkbook/)** 의 셀을 참조합니다. 참조된 셀을 변경하면 해당 차트 요소가 업데이트됩니다. 사용자 정의 데이터를 만들 때는 각 포인트가 의도한 카테고리 아래에 플롯되도록 카테고리 행과 시리즈 값 행을 정렬하십시오.

**시리즈 전체가 아닌 한 포인트만 어떻게 지우나요?**

해당 값 셀을 `None` 으로 설정하면 포인트의 카테고리 위치는 유지되면서 빈 포인트가 됩니다. **[ChartDataPointCollection.clear](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapointcollection/clear/)** 은 해당 시리즈의 모든 포인트를 제거하므로, 다른 포인트를 유지하려면 사용하지 마세요. 카테고리를 함께 제거하는 경우, 모든 시리즈가 카테고리 컬렉션과 정렬되도록 업데이트해야 합니다.

**빈 포인트는 어떻게 표시됩니까?**

결과는 차트 유형 및 **[Chart.display_blanks_as](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chart/display_blanks_as/)** 설정에 따라 다릅니다. 지원되는 차트는 빈 값을 간격, 0 값 또는 이웃 포인트 연결 방식으로 표시할 수 있습니다. 프레젠테이션에서 누락된 데이터의 의미에 맞는 설정을 선택하십시오. 전체 예제와 시각적 비교는 **[빈 셀 표시 제어](#control-the-display-of-empty-cells)** 를 참조하십시오.

**음수 값은 어떻게 서식이 지정됩니까?**

지원되는 막대·열·버블 시리즈의 경우 **[ChartSeries.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/invert_if_negative/)** 를 활성화하고 **[ChartSeries.inverted_solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseries/inverted_solid_fill_color/)** 로 부정값 색상을 지정합니다. 개별 포인트에 대해서는 **[ChartDataPoint.invert_if_negative](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartdatapoint/invert_if_negative/)** 로 동작을 재정의할 수 있습니다. 이러한 속성은 서식에 영향을 주며 저장된 숫자 값 자체는 변경하지 않습니다.

**시리즈와 포인트 둘 다 서식이 지정된 경우 어느 것이 우선합니까?**

명시적인 데이터 포인트 서식이 해당 포인트에 대해 우선합니다. 다른 포인트는 명시적인 시리즈 서식 또는 시리즈 서식이 정의되지 않은 경우 자동 차트 스타일 및 테마를 사용합니다. 겹침 및 간격과 같은 그룹 속성은 레이아웃을 제어하며 포인트 수준 서식에 영향을 주지 않습니다.

**차트에 포함될 수 있는 시리즈 수에 제한이 있습니까?**

Aspose.Slides 에는 별도의 고정 시리즈 수 제한이 없습니다. 실제로는 프레젠테이션 파일 제한, 메모리 가용성, 렌더링 시간 및 차트 가독성이 실용적인 제한을 결정합니다.

**열이 너무 가깝거나 너무 멀리 떨어져 있을 때 어떻게 수정합니까?**

적절한 부모 시리즈 그룹에서 **[ChartSeriesGroup.gap_width](https://reference.aspose.com/slides/python-net/aspose.slides.charts/chartseriesgroup/gap_width/)** 을 설정하십시오. 값을 높이면 클러스터 사이의 공간이 넓어지고, 값을 낮추면 클러스터가 더 가까워집니다.