---
title: Python을 사용하여 프레젠테이션에서 OLE 개체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/python-net/manage-ole/
keywords:
- OLE 개체
- 객체 연결 및 포함
- OLE 추가
- OLE 삽입
- 개체 추가
- 개체 삽입
- 파일 추가
- 파일 삽입
- 연결된 개체
- 연결된 파일
- OLE 변경
- OLE 아이콘
- OLE 제목
- OLE 추출
- 개체 추출
- 파일 추출
- PowerPoint
- 프레젠테이션
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET를 사용하여 PowerPoint 프레젠테이션에서 파일을 삽입하고, Excel 통합 문서를 연결하며, OLE 미리보기를 업데이트하고, 삽입된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE)은 PowerPoint 슬라이드에 Excel 통합 문서의 차트와 같은 다른 응용 프로그램에서 만든 개체를 포함할 수 있게 합니다. 삽입된 개체는 데이터를 프레젠테이션에 저장합니다. 연결된 개체는 외부 파일을 참조합니다.

PowerPoint은 개체를 아이콘으로 표시하거나 내용 미리보기를 보여줄 수 있습니다. 개체를 두 번 클릭하면 연결된 응용 프로그램이 있는 경우 편집을 위해 활성화됩니다. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/)은 삽입 및 연결된 개체를 모두 [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/)으로 표현합니다.

## **슬라이드에 OLE 개체 프레임 추가**

차트가 포함된 Excel 통합 문서를 삽입하려면 통합 문서 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/)에 전달합니다. 확장자는 파일 유형을 식별하여 PowerPoint가 해당 응용 프로그램을 선택하도록 합니다. 이 예제에서는 [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/)이 첫 번째 슬라이드에 통합 문서를 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    slide_size = presentation.slide_size.size

    file_bytes = Path("book.xlsx").read_bytes()
    data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "xlsx")
    slide.shapes.add_ole_object_frame(0, 0, slide_size.width, slide_size.height, data)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

### **연결된 OLE 개체 프레임 추가**

[add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/)의 연결된 오버로드는 OLE 클래스 식별자와 원본 파일 경로를 입력받습니다. 여기서 `Excel.Sheet.12`는 Excel 통합 문서를 식별합니다. 예제에서는 첫 번째 슬라이드의 상단 및 왼쪽 가장자리에서 20 포인트 떨어진 위치에 200 × 150 포인트 프레임을 배치합니다. PowerPoint가 열 수 있도록 통합 문서는 저장된 경로에서 계속 접근 가능해야 합니다.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **OLE 개체 프레임에 액세스**

삽입된 OLE 프레임에 저장된 파일을 읽으려면 [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/)를 사용합니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 검사하고 삽입된 데이터가 있을 때 파일 확장자와 바이트 수를 출력합니다.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Embedded file extension: {data.embedded_file_extension}, size: {len(file_bytes)} bytes.")
```

### **연결된 OLE 개체 프레임 속성에 액세스**

연결된 프레임의 경우 [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/)은 `True`이며 [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/)은 원본 파일을 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 대한 저장된 경로를 출력합니다. PPT 프레젠테이션은 또한 [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/)에 상대 경로를 저장할 수 있으며, 예제는 사용 가능한 경우 이를 출력합니다.

```python
import aspose.slides as slides

with slides.Presentation("sample.ppt") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        print(f"Linked file: {frame.link_path_long}")
        if frame.link_path_relative:
            print(f"Relative path: {frame.link_path_relative}")
```

## **OLE 개체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 삽입된 통합 문서를 편집하기 위해 [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/)를 사용합니다.
{{% /alert %}}

이 예제는 첫 번째 슬라이드의 첫 번째 도형에 삽입된 XLSX 통합 문서가 있다고 가정합니다. 메모리에서 통합 문서를 열고 첫 번째 워크시트의 셀 E1:E4에 레이블과 세 값을 기록한 뒤, 통합 문서를 XLSX 형식으로 다시 메모리에 저장합니다. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/)은 프레임에 저장된 데이터를 교체하여 삽입된 통합 문서를 열 때 편집된 셀을 사용할 수 있게 합니다.

```python
from io import BytesIO

import aspose.cells as cells
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        elif (data.embedded_file_extension or "").lstrip(".").lower() != "xlsx":
            print("The embedded file is not an XLSX workbook.")
        else:
            workbook = cells.Workbook(BytesIO(file_bytes))
            worksheet_cells = workbook.worksheets[0].cells
            worksheet_cells.get("E1").put_value("E")
            worksheet_cells.get("E2").put_value(12)
            worksheet_cells.get("E3").put_value(14)
            worksheet_cells.get("E4").put_value(15)

            output = BytesIO()
            workbook.save(output, cells.SaveFormat.XLSX)
            updated_bytes = output.getvalue()
            updated_data = slides.dom.ole.OleEmbeddedDataInfo(updated_bytes, "xlsx")
            frame.set_embedded_data(updated_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **슬라이드에 다른 파일 형식 삽입**

HTML 문서, PDF 및 ZIP 압축 파일도 삽입할 수 있습니다. 이 예제는 [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/)을 사용하여 첫 번째 슬라이드에 HTML 문서와 ZIP 압축 파일을 별개의 프레임에 배치합니다. [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/)을 `True`로 설정하면 각 파일이 아이콘으로 표시되며, 사용자는 아이콘을 두 번 클릭하여 연결된 응용 프로그램에서 열 수 있습니다.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    html_bytes = Path("sample.html").read_bytes()
    html_data = slides.dom.ole.OleEmbeddedDataInfo(html_bytes, "html")
    html_frame = slide.shapes.add_ole_object_frame(150, 120, 50, 50, html_data)
    html_frame.is_object_icon = True

    zip_bytes = Path("sample.zip").read_bytes()
    zip_data = slides.dom.ole.OleEmbeddedDataInfo(zip_bytes, "zip")
    zip_frame = slide.shapes.add_ole_object_frame(150, 220, 50, 50, zip_data)
    zip_frame.is_object_icon = True

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **삽입된 개체의 파일 형식 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/)의 확장자는 제공된 바이트의 형식을 설명합니다. 첫 번째 슬라이드의 첫 번째 도형에 이미 잘못된 확장자를 가진 ZIP 압축 파일이 포함된 경우, [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/)을 사용하여 형식을 수정합니다. 예제는 현재 확장자를 출력하고 동일한 압축 파일 바이트를 `zip` 확장자로 저장합니다.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Current embedded file extension: {data.embedded_file_extension}")
            archive_data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "zip")
            frame.set_embedded_data(archive_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **삽입된 개체에 대한 아이콘 이미지 및 제목 설정**

삽입된 개체의 아이콘을 사용자 정의하려면 프레젠테이션 이미지 컬렉션의 이미지를 [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/)에 할당하고 [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/)으로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고 [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/)을 활성화하여 아이콘과 캡션을 표시합니다.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        image_bytes = Path("image.png").read_bytes()
        icon_image = presentation.images.add_image(image_bytes)
        frame.is_object_icon = True
        frame.substitute_picture_format.picture.image = icon_image
        frame.substitute_picture_title = "Embedded workbook"

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **OLE 개체 프레임이 크기 조정 및 위치 이동되는 것을 방지**

PowerPoint가 연결된 개체의 미리보기를 새로 고치면 프레임이 이동하거나 크기가 변경될 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/)을 `False`로 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형이 연결된 OLE 프레임인 경우 이 설정을 적용합니다.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        frame.update_automatic = False

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **삽입된 파일 가져오기**

[embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/)를 읽어 원본 바이트를 추출하고 [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/)을 사용해 출력 파일 이름을 지정합니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 검사하고, 연결된 개체는 건너뛰며, 각 삽입된 파일을 현재 디렉터리에 기록합니다. 도형 인덱스는 동일한 확장자를 가진 파일을 구분합니다.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes

    extracted = 0
    for index, frame in enumerate(shapes):
        if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
            continue

        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = (data.embedded_file_extension or "").lstrip(".")
        filename = f"OLE_object_{index}.{extension}" if extension else f"OLE_object_{index}"
        Path(filename).write_bytes(file_bytes)
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
```

## **삽입 및 연결된 OLE 개체 목록**

[object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) 속성은 응용 프로그램과 연결된 OLE 개체 유형을 식별합니다. 예를 들어 `Word.Document.12`는 Word 문서를 나타냅니다. 삽입된 파일 확장자는 별도의 값입니다. ProgID만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx`의 모든 슬라이드를 검사하고 [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/)를 따라 중첩 그룹을 탐색합니다. 각 [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/)에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), 원본 ProgID를 출력합니다. 익숙하지 않은 ProgID는 저장된 그대로 표시됩니다. 빈 ProgID는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며 OLE 내용을 추출, 열기 또는 활성화하지 않습니다.

```python
import aspose.slides as slides


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, slides.OleObjectFrame):
            print(f"{slide_number} | {shape.name} | {shape.is_object_link} | {shape.object_prog_id or ''}")
        elif isinstance(shape, slides.GroupShape):
            report_objects(shape.shapes, slide_number)


with slides.Presentation("sample.pptx") as presentation:
    print("Slide | Shape | is_object_link | object_prog_id")
    for slide in presentation.slides:
        report_objects(slide.shapes, slide.slide_number)
```

## **FAQ**

**OLE 개체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보내기에서는 슬라이드에 표시되는 아이콘 또는 미리보기 이미지가 표시됩니다. 표시 방식을 제어하려면 내보내기 전에 사용자 지정 미리보기를 설정하십시오. 삽입된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/)를 활성화합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)를 참조하십시오.

**PowerPoint에서 OLE 프레임의 실수로 인한 변경을 어떻게 방지할 수 있습니까?**

[shape-level locks](/slides/ko/python-net/applying-protection-to-presentation/)를 적용하여 프레임 이동 또는 크기 조정과 같은 동작을 제한합니다.

**프레젠테이션을 열 때 연결된 Excel 개체가 이동하거나 크기가 변경되는 이유는 무엇입니까?**

PowerPoint는 연결된 워크시트 범위의 크기를 사용하여 미리보기를 새로 고칠 수 있습니다. 크기를 일관되게 유지하려면 프레임을 범위에 맞추거나 범위를 고정 프레임에 맞게 스케일링하고 일치하는 미리보기를 제공하십시오. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/python-net/working-solution-for-worksheet-resizing/)를 참조하십시오.

**PPTX 프레젠테이션이 연결된 OLE 개체에 대해 상대 경로를 저장할 수 있습니까?**

상대 경로는 오래된 PPT 형식에서만 사용할 수 있습니다. PPTX에서는 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 삽입하십시오.