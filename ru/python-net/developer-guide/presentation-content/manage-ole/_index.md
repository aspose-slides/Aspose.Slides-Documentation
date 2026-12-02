---
title: Управление OLE-объектами в презентациях с помощью Python
linktitle: Управление OLE
type: docs
weight: 40
url: /ru/python-net/manage-ole/
keywords:
- OLE-объект
- Связывание объектов и внедрение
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
- Aspose.Slides
description: "Встраивание файлов, связывание книг Excel, обновление предварительных просмотров OLE и извлечение встроенных файлов из презентаций PowerPoint с помощью Aspose.Slides for Python via .NET."
---
## **Введение**

Object Linking and Embedding (OLE) позволяет слайду PowerPoint содержать объект, созданный в другом приложении, например, диаграмму из книги Excel. Встроенный объект хранит свои данные в презентации. Связанный объект ссылается на внешний файл.

PowerPoint может отображать объект в виде значка или показывать предварительный просмотр его содержимого. Двойной щелчок по объекту активирует его для редактирования, когда доступно связанное приложение. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) представляет как встроенные, так и связанные объекты в виде [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Добавление OLE Object Frames в слайды**

Чтобы встроить книгу Excel с диаграммой, передайте байты книги и расширение `xlsx` в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Расширение определяет тип файла, чтобы PowerPoint мог выбрать соответствующее приложение. В этом примере [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) размещает книгу на первом слайде и задает размер фрейма, покрывающего слайд.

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

### **Добавление связанных OLE Object Frames**

Перегрузка для связанных объектов метода [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) принимает идентификатор класса OLE и путь к исходному файлу. Здесь `Excel.Sheet.12` идентифицирует книгу Excel. В примере размещается фрейм размером 200 × 150 пунктов, расположенный на 20 пунктов от верхнего и левого краев первого слайда. Книга должна оставаться доступной по сохранённому пути, чтобы PowerPoint мог её открыть.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Доступ к OLE Object Frames**

Используйте [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) , чтобы прочитать файл, хранящийся во встроенном OLE‑фрейме. Этот пример просматривает первую фигуру на первом слайде и выводит расширение файла и количество байт, когда встроенные данные доступны.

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

### **Доступ к свойствам связанных OLE Object Frame**

Для связанного фрейма [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) равно `True`, а [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) указывает исходный файл. Пример выводит сохранённый путь для первой фигуры на первом слайде. Презентация PPT также может хранить относительный путь в [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), который пример выводит, если он доступен.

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

## **Изменение данных OLE Object**

{{% alert color="info" title="Note" %}}
В этом примере используется [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) для редактирования встроенной книги.
{{% /alert %}}

Пример ожидает встроенную книгу XLSX в первой фигуре на первом слайде. Он открывает книгу из памяти, записывает метку и три значения в ячейки E1:E4 первого листа, затем сохраняет книгу обратно в память в формате XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) заменяет данные, хранящиеся в фрейме, чтобы отредактированные ячейки были доступны при открытии встроенной книги.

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

## **Встраивание других типов файлов в слайды**

Вы можете также встраивать HTML‑документы, PDF‑файлы и ZIP‑архивы. Этот пример использует [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) для размещения HTML‑документа и ZIP‑архива в отдельных фреймах на первом слайде. Установка [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) в `True` отображает каждый файл как значок, по которому пользователь может дважды щелкнуть, чтобы открыть его в соответствующем приложении.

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

## **Установка типов файлов для встроенных объектов**

Расширение в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) описывает формат переданных байтов. Если первая фигура на первом слайде уже содержит ZIP‑архив с неправильным расширением, используйте [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) для корректировки его типа. Пример выводит текущее расширение и сохраняет те же байты архива с расширением `zip`.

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

## **Установка изображений значков и заголовков для встроенных объектов**

Чтобы настроить значок для встроенного объекта, назначьте изображение из коллекции изображений презентации в [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) и задайте подпись с помощью [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Пример использует PNG‑изображение для первой фигуры на первом слайде и включает [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) для отображения значка и подписи.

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

## **Предотвратить изменение размера и перемещение OLE Object Frame**

Когда PowerPoint обновляет предварительный просмотр связанного объекта, фрейм может перемещаться или менять размер. Установите [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) в `False`, чтобы запросить ручные обновления для этой ссылки. Пример применяет эту настройку к первой фигуре на первом слайде, если это связанный OLE‑фрейм.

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

## **Извлечение встроенных файлов**

Прочитайте [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) , чтобы извлечь оригинальные байты, и [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) , чтобы задать имя выходного файла. Этот пример сканирует фигуры верхнего уровня на первом слайде, пропускает связанные объекты и записывает каждый встроенный файл в текущий каталог. Индекс фигуры различает файлы с одинаковым расширением.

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

## **Список встроенных и связанных OLE объектов**

Свойство [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) определяет тип OLE‑объекта, связанный с приложением. Например, `Word.Document.12` идентифицирует документ Word. Расширение встроенного файла — отдельное значение. Один лишь ProgID не может подтвердить формат или корректность хранимых данных.

Пример сканирует каждый слайд в `sample.pptx` и переходит к вложенным группам через [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/). Для каждого [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) он выводит номер слайда, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), и оригинальный ProgID. Незнакомый ProgID выводится как есть. Пустой ProgID оставляет последнюю колонку пустой. Пример читает только метаданные, без извлечения, открытия или активации OLE‑содержимого.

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

## **Часто задаваемые вопросы**

**Что отображается при экспорте OLE‑объекта в PDF или изображение?**

Экспорт показывает значок или предварительное изображение, видимое на слайде. Чтобы управлять его внешним видом, задайте пользовательский предварительный просмотр перед экспортом. Чтобы включить встроенный файл как вложение PDF, включите [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Эта опция отключена по умолчанию. См. [Сохранить встроенные OLE‑файлы как вложения PDF](/slides/ru/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Как предотвратить случайные изменения OLE‑фрейма в PowerPoint?**

Примените [блокировки уровня фигур](/slides/ru/python-net/applying-protection-to-presentation/), чтобы ограничить действия, такие как перемещение или изменение размера фрейма.

**Почему связанный объект Excel перемещается или изменяет размер при открытии презентации?**

PowerPoint может обновлять предварительный просмотр, используя размеры диапазона связанного листа. Чтобы сохранить размеры неизменными, подгоните фрейм под диапазон или масштабируйте диапазон до фиксированного фрейма и предоставьте соответствующий предварительный просмотр. См. [Рабочее решение для изменения размера листа](/slides/ru/python-net/working-solution-for-worksheet-resizing/).

**Может ли презентация PPTX хранить относительный путь для связанного OLE‑объекта?**

Относительный путь доступен только в старом формате PPT. Для PPTX используйте полный путь, к которому получатели имеют доступ, или встроите файл в презентацию.