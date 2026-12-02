---
title: Управление OLE‑объектами в презентациях на Python
linktitle: Управление OLE
type: docs
weight: 40
url: /ru/python-java/manage-ole/
keywords:
- OLE объект
- Связывание и встраивание объектов
- добавить OLE
- встроить OLE
- добавить объект
- встроить объект
- добавить файл
- встроить файл
- связанный объект
- связанный файл
- изменить OLE
- значок OLE
- заголовок OLE
- извлечь OLE
- извлечь объект
- извлечь файл
- PowerPoint
- презентация
- Python
- Java
- Aspose.Slides
description: "Встраивание файлов, связывание Excel‑книг, обновление превью OLE и извлечение встроенных файлов из презентаций PowerPoint с помощью Aspose.Slides for Python via Java."
---
## **Введение**

Object Linking and Embedding (OLE) позволяет слайду PowerPoint содержать объект, созданный в другом приложении, например, диаграмму из книги Excel. Встроенный объект хранит свои данные в презентации. Связанный объект ссылается на внешний файл.

PowerPoint может отображать объект в виде значка или показывать превью его содержимого. Двойной щелчок по объекту активирует его для редактирования, когда доступно связанное приложение. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) представляет как встроенные, так и связанные объекты в виде [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **Добавление OLE‑кадров объектов на слайды**

Чтобы встроить книгу Excel с диаграммой, передайте байты книги и расширение `xlsx` в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). Расширение определяет тип файла, чтобы PowerPoint мог выбрать соответствующее приложение. В этом примере [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) размещает книгу на первом слайде и задает размер кадра, покрывающего слайд.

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

### **Добавление связанных OLE Object Frames**

Связанная перегрузка [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) принимает идентификатор класса OLE и путь к исходному файлу. Здесь `Excel.Sheet.12` идентифицирует книгу Excel. В примере размещается кадр размером 200 × 150 пунктов на расстоянии 20 пунктов от верхнего и левого краев первого слайда. Книга должна оставаться доступной по сохранённому пути, чтобы PowerPoint мог её открыть.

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

## **Доступ к OLE Object Frames**

Используйте [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData), чтобы считать файл, хранящийся во встроенном OLE‑кадре. В этом примере проверяется первая фигура на первом слайде и выводятся расширение файла и количество байт, когда встроенные данные доступны.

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

### **Доступ к свойствам связанных OLE Object Frame**

Для связанного кадра [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) возвращает true, а [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) определяет исходный файл. Пример выводит сохранённый путь для первой фигуры на первом слайде. Презентация PPT также может хранить относительный путь, который пример считывает с помощью [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) и выводит, когда он доступен.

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

## **Изменение данных OLE Object**

{{% alert color="info" title="Note" %}}
В этом примере используется [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) для редактирования встроенной книги.
{{% /alert %}}

Пример ожидает встроенную книгу XLSX в первой фигуре на первом слайде. Он открывает книгу из памяти, записывает метку и три значения в ячейки E1:E4 первого листа и сохраняет книгу обратно в память в формате XLSX. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) заменяет данные, хранящиеся в кадре, чтобы отредактированные ячейки были доступны при открытии встроенной книги.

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

## **Встраивание других типов файлов в слайды**

Вы также можете встраивать HTML‑документы, PDF и ZIP‑архивы. В этом примере используется [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame), чтобы разместить HTML‑документ и ZIP‑архив в отдельных кадрах на первом слайде. Вызов [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) с `True` отображает каждый файл в виде значка, по которому пользователь может двойным щелчком открыть его в соответствующем приложении.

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

## **Установка типов файлов для встроенных объектов**

Расширение в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) описывает формат переданных байтов. Если первая фигура на первом слайде уже содержит ZIP‑архив с неверным расширением, используйте [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData), чтобы исправить тип. Пример выводит текущее расширение и сохраняет те же байты архива с расширением `zip`.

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

## **Установка изображений значков и заголовков для встроенных объектов**

Чтобы настроить значок для встроенного объекта, назначьте изображение из коллекции изображений презентации через формат рисунка, возвращаемый [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat), и задайте подпись с помощью [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). В примере используется PNG‑изображение для первой фигуры на первом слайде и вызывается [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) с `True`, чтобы отобразить значок и подпись.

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

## **Предотвращение изменения размера и перемещения OLE Object Frame**

Когда PowerPoint обновляет превью связанного объекта, кадр может перемещаться или менять размер. Вызовите [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) с `False`, чтобы запросить ручное обновление этой ссылки. Пример применяет эту настройку к первой фигуре на первом слайде, если она является связанным OLE‑кадром.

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

## **Извлечение встроенных файлов**

С помощью [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) считайте оригинальные байты, а [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) — получайте расширение для имени выходного файла. В этом примере просматриваются фигуры верхнего уровня на первом слайде, пропускаются связанные объекты и каждый встроенный файл записывается в текущий каталог. Индекс фигуры различает файлы с одинаковым расширением.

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

## **Список встроенных и связанных OLE объектов**

Метод [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) определяет тип OLE‑объекта, связанный с приложением. Например, `Word.Document.12` обозначает документ Word. Расширение встроенного файла — отдельное значение. Один только ProgID не может подтвердить формат или корректность хранимых данных.

В примере просматриваются все слайды в `sample.pptx` и с помощью [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) переходятся во вложенные группы. Для каждого [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) выводятся номер слайда, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) и оригинальный ProgID. Незнакомый ProgID отображается как сохранённый. Пустой ProgID оставляет последнюю колонку пустой. Пример читает только метаданные, не извлекая, не открывая и не активируя OLE‑содержание.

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

**Что отображается, когда я экспортирую OLE объект в PDF или изображение?**

Экспорт отображает значок или изображение превью, видимое на слайде. Чтобы контролировать его внешний вид, задайте пользовательское превью перед экспортом. Чтобы включить встроенный файл как вложение PDF, вызовите [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) с `True`. Эта опция по умолчанию отключена. См. [Preserve Embedded OLE Files as PDF Attachments](/slides/ru/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Как предотвратить случайные изменения OLE кадра в PowerPoint?**

Примените [shape-level locks](/slides/ru/python-java/applying-protection-to-presentation/), чтобы ограничить действия, такие как перемещение или изменение размера кадра.

**Почему связанный объект Excel перемещается или меняет размер при открытии презентации?**

PowerPoint может обновлять превью, используя размеры диапазона связанной таблицы. Чтобы сохранить размеры постоянными, подгоните кадр под диапазон или масштабируйте диапазон до фиксированного кадра и обеспечьте соответствующее превью. См. [Working Solution for Worksheet Resizing](/slides/ru/python-java/working-solution-for-worksheet-resizing/).

**Может ли презентация PPTX хранить относительный путь для связанного OLE объекта?**

Относительный путь доступен только в старом формате PPT. Для PPTX используйте полный путь, доступный получателям, или встроите файл в презентацию.