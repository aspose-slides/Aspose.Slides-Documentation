---
title: Python에서 프레젠테이션의 OLE 개체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/python-java/manage-ole/
keywords:
- OLE 개체
- 객체 연결 및 임베드
- OLE 추가
- OLE 임베드
- 개체 추가
- 개체 임베드
- 파일 추가
- 파일 임베드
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
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java를 사용하여 파일을 임베드하고, Excel 통합 문서를 연결하며, OLE 미리보기를 업데이트하고, PowerPoint 프레젠테이션에서 임베드된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE)은 PowerPoint 슬라이드에 Excel 통합 문서의 차트와 같이 다른 응용 프로그램에서 만든 개체를 포함할 수 있게 합니다. 임베드된 개체는 데이터를 프레젠테이션에 저장합니다. 연결된 개체는 외부 파일을 참조합니다.

PowerPoint은 개체를 아이콘으로 표시하거나 내용 미리보기를 보여줄 수 있습니다. 개체를 두 번 클릭하면 연결된 응용 프로그램이 있을 경우 편집을 위해 활성화됩니다. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/)는 임베드 및 링크된 개체를 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)으로 나타냅니다.

## **슬라이드에 OLE 개체 프레임 추가**

차트가 포함된 Excel 통합 문서를 임베드하려면 통합 문서 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/)에 전달합니다. 확장자는 파일 유형을 식별하여 PowerPoint가 해당 응용 프로그램을 선택하도록 합니다. 이 예제에서는 [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame)이 통합 문서를 첫 번째 슬라이드에 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide_size = presentation.getSlideSize().getSize()

    file_data = Path("book.xlsx").read_bytes()
    file_data = jpype.JArray(jpype.JByte)(file_data)
    data_info = OleEmbeddedDataInfo(file_data, "xlsx")
    frame_width = jpype.JFloat(slide_size.getWidth())
    frame_height = jpype.JFloat(slide_size.getHeight())
    slide.getShapes().addOleObjectFrame(0, 0, frame_width, frame_height, data_info)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **링크된 OLE 개체 프레임 추가**

링크된 오버로드인 [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame)은 OLE 클래스 식별자와 소스 파일 경로를 입력받습니다. 여기서 `Excel.Sheet.12`는 Excel 통합 문서를 식별합니다. 예제는 첫 번째 슬라이드의 상단 및 왼쪽 가장자리에서 20포인트 떨어진 위치에 200 × 150 포인트 프레임을 배치합니다. PowerPoint가 열 수 있도록 통합 문서는 저장된 경로에서 계속 접근 가능해야 합니다.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    workbook_path = str(Path("book.xlsx").resolve())
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **OLE 개체 프레임 접근**

[getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData)를 사용하여 임베드된 OLE 프레임에 저장된 파일을 읽습니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 검사하고, 임베드된 데이터가 있을 경우 파일 확장자와 바이트 수를 출력합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def describe_embedded_file(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Embedded file extension: {data.getEmbeddedFileExtension()}, size: {len(file_data)} bytes.")


presentation = Presentation("sample.pptx")
try:
    describe_embedded_file(presentation)
finally:
    presentation.dispose()
```

### **링크된 OLE 개체 프레임 속성 접근**

링크된 프레임의 경우 [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink)은 true를 반환하고 [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong)는 소스 파일을 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 저장된 경로를 출력합니다. PPT 프레젠테이션은 상대 경로도 저장할 수 있으며, 예제는 이를 [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative)로 읽어 사용 가능한 경우 출력합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def print_link_paths(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    print(f"Linked file: {frame.getLinkPathLong()}")
    relative_path = frame.getLinkPathRelative()
    if relative_path:
        print(f"Relative path: {relative_path}")


presentation = Presentation("sample.ppt")
try:
    print_link_paths(presentation)
finally:
    presentation.dispose()
```

## **OLE 개체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/)를 사용하여 임베드된 통합 문서를 편집합니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 도형에 임베드된 XLSX 통합 문서가 있다고 가정합니다. 메모리에서 통합 문서를 열고 첫 번째 워크시트의 셀 E1:E4에 레이블과 세 값을 씁니다. 그런 다음 통합 문서를 XLSX 형식으로 다시 메모리에 저장합니다. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData)는 프레임에 저장된 데이터를 교체하여 임베드된 통합 문서를 열 때 편집된 셀을 사용할 수 있게 합니다.

```python
import jpype
import asposeslides
import asposecells

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat
from asposecells.api import Workbook
from asposecells.api import SaveFormat as CellsSaveFormat
from java.io import ByteArrayInputStream, ByteArrayOutputStream


def update_workbook(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    extension = data.getEmbeddedFileExtension()
    if str(extension).lower() not in ("xlsx", ".xlsx"):
        print("The embedded file is not an XLSX workbook.")
        return

    input_stream = ByteArrayInputStream(file_data)
    workbook = Workbook(input_stream)
    try:
        cells = workbook.getWorksheets().get(0).getCells()
        cells.get("E1").putValue("E")
        cells.get("E2").putValue(jpype.JInt(12))
        cells.get("E3").putValue(jpype.JInt(14))
        cells.get("E4").putValue(jpype.JInt(15))

        output_stream = ByteArrayOutputStream()
        workbook.save(output_stream, CellsSaveFormat.XLSX)
        updated_bytes = output_stream.toByteArray()
        updated_data = OleEmbeddedDataInfo(updated_bytes, "xlsx")
        frame.setEmbeddedData(updated_data)
    finally:
        workbook.dispose()

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    update_workbook(presentation)
finally:
    presentation.dispose()
```

## **슬라이드에 다른 파일 형식 임베드**

HTML 문서, PDF 및 ZIP 압축 파일도 임베드할 수 있습니다. 이 예제는 [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame)을 사용하여 첫 번째 슬라이드에 HTML 문서와 ZIP 압축 파일을 별개의 프레임에 배치합니다. `True`와 함께 [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon)을 호출하면 각 파일이 아이콘으로 표시되어 사용자가 두 번 클릭하면 연결된 응용 프로그램에서 열 수 있습니다.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    html_data = Path("sample.html").read_bytes()
    html_data = jpype.JArray(jpype.JByte)(html_data)
    html_data_info = OleEmbeddedDataInfo(html_data, "html")
    html_frame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, html_data_info)
    html_frame.setObjectIcon(True)

    zip_data = Path("sample.zip").read_bytes()
    zip_data = jpype.JArray(jpype.JByte)(zip_data)
    zip_data_info = OleEmbeddedDataInfo(zip_data, "zip")
    zip_frame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zip_data_info)
    zip_frame.setObjectIcon(True)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **임베드된 개체의 파일 유형 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/)의 확장자는 제공된 바이트의 형식을 나타냅니다. 첫 번째 슬라이드의 첫 번째 도형에 잘못된 확장자를 가진 ZIP 압축 파일이 이미 포함된 경우 [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData)를 사용하여 유형을 수정합니다. 예제는 현재 확장자를 출력하고 동일한 압축 파일 바이트를 `zip` 확장자로 저장합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat


def correct_archive_extension(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Current embedded file extension: {data.getEmbeddedFileExtension()}")
    archive_data = OleEmbeddedDataInfo(file_data, "zip")
    frame.setEmbeddedData(archive_data)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    correct_archive_extension(presentation)
finally:
    presentation.dispose()
```

## **임베드된 개체에 아이콘 이미지 및 제목 설정**

임베드된 개체의 아이콘을 사용자 지정하려면 [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat)에서 반환된 그림 형식을 통해 프레젠테이션 이미지 컬렉션에서 이미지를 할당하고, [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle)로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고 `True`와 함께 [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon)를 호출하여 아이콘과 캡션을 표시합니다.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_workbook_icon(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    image_data = Path("image.png").read_bytes()
    image_bytes = jpype.JArray(jpype.JByte)(image_data)
    icon_image = presentation.getImages().addImage(image_bytes)
    frame.setObjectIcon(True)
    frame.getSubstitutePictureFormat().getPicture().setImage(icon_image)
    frame.setSubstitutePictureTitle("Embedded workbook")

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_workbook_icon(presentation)
finally:
    presentation.dispose()
```

## **OLE 개체 프레임이 크기 조정 및 위치 변경되지 않도록 방지**

PowerPoint가 링크된 개체의 미리보기를 새로 고칠 때 프레임이 이동하거나 크기가 변할 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 `False`와 함께 [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic)를 호출합니다. 예제는 이것이 링크된 OLE 프레임인 경우 첫 번째 슬라이드의 첫 번째 도형에 이 설정을 적용합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_manual_updates(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    frame.setUpdateAutomatic(False)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_manual_updates(presentation)
finally:
    presentation.dispose()
```

## **임베드된 파일 추출**

[getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData)를 읽어 원본 바이트를 추출하고, [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension)를 사용해 출력 파일명을 지정합니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 스캔하고, 링크된 개체는 건너뛰며 각 임베드된 파일을 현재 디렉터리에 저장합니다. 도형 인덱스는 동일한 확장자를 가진 파일을 구분합니다.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation

presentation = Presentation("sample.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    extracted = 0
    for index in range(shapes.size()):
        frame = shapes.get_Item(index)
        if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
            continue

        data = frame.getEmbeddedData()
        file_data = data.getEmbeddedFileData() if data is not None else None
        if file_data is None or len(file_data) == 0:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = data.getEmbeddedFileExtension()
        suffix = str(extension or "").lstrip(".")
        file_name = f"OLE_object_{index}" + (f".{suffix}" if suffix else "")
        Path(file_name).write_bytes(bytes(file_data))
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
finally:
    presentation.dispose()
```

## **임베드 및 링크된 OLE 개체 목록**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) 메서드는 응용 프로그램과 연관된 OLE 개체 유형을 식별합니다. 예를 들어 `Word.Document.12`는 Word 문서를 나타냅니다. 임베드된 파일 확장자는 별도의 값입니다. ProgID만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx`의 모든 슬라이드를 스캔하고 [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes)를 따라 중첩 그룹을 탐색합니다. 각 [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) 및 원본 ProgID를 출력합니다. 익숙하지 않은 ProgID는 저장된 그대로 표시됩니다. 빈 ProgID는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며 OLE 내용을 추출, 열거나 활성화하지 않습니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GroupShape, OleObjectFrame, Presentation


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, OleObjectFrame):
            prog_id = shape.getObjectProgId()
            print(f"{slide_number} | {shape.getName()} | {shape.isObjectLink()} | {prog_id or ''}")
        elif isinstance(shape, GroupShape):
            report_objects(shape.getShapes(), slide_number)


presentation = Presentation("sample.pptx")
try:
    print("Slide | Shape | IsObjectLink | ObjectProgId")
    for slide in presentation.getSlides():
        report_objects(slide.getShapes(), slide.getSlideNumber())
finally:
    presentation.dispose()
```

## **FAQ**

**OLE 개체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보내기 시 슬라이드에 보이는 아이콘이나 미리보기 이미지가 표시됩니다. 표시 방식을 제어하려면 내보내기 전에 사용자 지정 미리보기를 설정하십시오. 임베드된 파일을 PDF 첨부 파일로 포함하려면 `True`와 함께 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData)를 호출합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)를 참조하십시오.

**PowerPoint에서 OLE 프레임이 실수로 변경되는 것을 어떻게 방지할 수 있나요?**

프레임을 이동하거나 크기 조정하는 등의 동작을 제한하려면 [shape-level locks](/slides/ko/python-java/applying-protection-to-presentation/)을 적용하십시오.

**프레젠테이션을 열 때 링크된 Excel 개체가 움직이거나 크기가 변하는 이유는 무엇인가요?**

PowerPoint는 링크된 워크시트 범위의 크기를 사용해 미리보기를 새로 고칠 수 있습니다. 크기를 일관되게 유지하려면 프레임을 범위에 맞추거나 범위를 고정된 프레임에 맞게 스케일링하고 일치하는 미리보기를 제공하십시오. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/python-java/working-solution-for-worksheet-resizing/)를 참조하십시오.

**PPTX 프레젠테이션이 링크된 OLE 개체에 대해 상대 경로를 저장할 수 있나요?**

상대 경로는 이전 PPT 형식에서만 사용할 수 있습니다. PPTX에서는 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 임베드하십시오.