---
title: Zarządzanie obiektami OLE w prezentacjach przy użyciu Pythona
linktitle: Zarządzaj OLE
type: docs
weight: 40
url: /pl/python-net/manage-ole/
keywords:
- obiekt OLE
- Łączenie i osadzanie obiektów
- dodaj OLE
- osadź OLE
- dodaj obiekt
- osadź obiekt
- dodaj plik
- osadź plik
- połączony obiekt
- połączony plik
- zmień OLE
- ikona OLE
- tytuł OLE
- wyodrębnij OLE
- wyodrębnij obiekt
- wyodrębnij plik
- PowerPoint
- prezentacja
- Python
- Aspose.Slides
description: "Osadzaj pliki, łącz skoroszyty Excel, aktualizuj podglądy OLE i wyodrębniaj osadzone pliki z prezentacji PowerPoint przy użyciu Aspose.Slides dla Pythona via .NET."
---
## **Wprowadzenie**

Łączenie i osadzanie obiektów (OLE) pozwala slajdowi programu PowerPoint zawierać obiekt utworzony w innej aplikacji, na przykład wykres z skoroszytu programu Excel. Obiekt osadzony przechowuje swoje dane w prezentacji. Obiekt połączony odnosi się do zewnętrznego pliku.

PowerPoint może wyświetlać obiekt jako ikonę lub pokazać podgląd jego zawartości. Dwukrotne kliknięcie obiektu aktywuje go do edycji, gdy dostępna jest powiązana aplikacja. [Aspose.Slides dla Pythona via .NET](https://products.aspose.com/slides/python-net/) reprezentuje zarówno osadzone, jak i połączone obiekty jako [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Dodawanie ramek obiektów OLE do slajdów**

Aby osadzić skoroszyt programu Excel z wykresem, przekaż bajty skoroszytu i rozszerzenie `xlsx` do [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Rozszerzenie identyfikuje typ pliku, aby PowerPoint mógł wybrać powiązaną aplikację. W tym przykładzie [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) umieszcza skoroszyt na pierwszym slajdzie i dopasowuje rozmiar ramki, aby pokryła slajd.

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

### **Dodawanie połączonych ramek obiektów OLE**

Połączona wersja przeciążenia [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) przyjmuje identyfikator klasy OLE oraz ścieżkę do pliku źródłowego. Tutaj `Excel.Sheet.12` identyfikuje skoroszyt programu Excel. Przykład umieszcza ramkę o wymiarach 200 × 150 punktów w odległości 20 punktów od górnej i lewej krawędzi pierwszego slajdu. Skoroszyt musi pozostać dostępny pod zapisaną ścieżką, aby PowerPoint mógł go otworzyć.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Uzyskiwanie dostępu do ramek obiektów OLE**

Użyj [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) aby odczytać plik przechowywany w osadzonej ramce OLE. Ten przykład sprawdza pierwszy kształt na pierwszym slajdzie i wypisuje rozszerzenie pliku oraz liczbę bajtów, gdy dostępne są osadzone dane.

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

### **Uzyskiwanie właściwości połączonej ramki obiektu OLE**

Dla połączonej ramki, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) jest `True`, a [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) identyfikuje plik źródłowy. Przykład wypisuje zapisaną ścieżkę dla pierwszego kształtu na pierwszym slajdzie. Prezentacja PPT może także przechowywać względną ścieżkę w [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), którą przykład wypisuje, jeśli jest dostępna.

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

## **Zmienianie danych obiektu OLE**

{{% alert color="info" title="Note" %}}
Ten przykład używa [Aspose.Cells dla Pythona via .NET](https://docs.aspose.com/cells/python-net/) do edycji osadzonego skoroszytu.
{{% /alert %}}

Przykład zakłada, że w pierwszym kształcie na pierwszym slajdzie znajduje się osadzony skoroszyt XLSX. Otwiera skoroszyt z pamięci, zapisuje etykietę i trzy wartości w komórkach E1:E4 pierwszego arkusza, a następnie zapisuje skoroszyt z powrotem do pamięci w formacie XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) zastępuje dane przechowywane w ramce, tak aby edytowane komórki były dostępne po otwarciu osadzonego skoroszytu.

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

## **Osadzanie innych typów plików na slajdach**

Możesz także osadzać dokumenty HTML, pliki PDF i archiwa ZIP. Ten przykład używa [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) do umieszczenia dokumentu HTML i archiwum ZIP w osobnych ramkach na pierwszym slajdzie. Ustawienie [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) na `True` wyświetla każdy plik jako ikonę, którą czytelnik może dwukrotnie kliknąć, aby otworzyć w powiązanej aplikacji.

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

## **Ustawianie typów plików dla osadzonych obiektów**

Rozszerzenie w [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) opisuje format dostarczonych bajtów. Jeśli pierwszy kształt na pierwszym slajdzie już zawiera archiwum ZIP z nieprawidłowym rozszerzeniem, użyj [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) aby skorygować jego typ. Przykład wypisuje bieżące rozszerzenie i zapisuje te same bajty archiwum z rozszerzeniem `zip`.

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

## **Ustawianie obrazów ikon i tytułów dla osadzonych obiektów**

Aby dostosować ikonę osadzonego obiektu, przypisz obraz z kolekcji obrazów prezentacji do [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) i ustaw podpis za pomocą [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Przykład używa obrazu PNG dla pierwszego kształtu na pierwszym slajdzie i włącza [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) aby wyświetlić ikonę i podpis.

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

## **Zapobieganie zmianie rozmiaru i położenia ramki obiektu OLE**

Gdy PowerPoint odświeża podgląd połączonego obiektu, ramka może się przemieścić lub zmienić rozmiar. Ustaw [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) na `False`, aby żądać ręcznych aktualizacji tego łącza. Przykład stosuje to ustawienie do pierwszego kształtu na pierwszym slajdzie, gdy jest to połączona ramka OLE.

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

## **Ekstrahowanie osadzonych plików**

Odczytaj [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) aby wyodrębnić oryginalne bajty oraz [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) aby nazwać wynikowy plik. Ten przykład przegląda kształty najwyższego poziomu na pierwszym slajdzie, pomija obiekty połączone i zapisuje każdy osadzony plik do bieżącego katalogu. Indeks kształtu rozróżnia pliki o tym samym rozszerzeniu.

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

## **Lista osadzonych i połączonych obiektów OLE**

Właściwość [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) identyfikuje typ obiektu OLE powiązany z aplikacją. Na przykład `Word.Document.12` identyfikuje dokument Word. Rozszerzenie pliku osadzonego jest wartością oddzielną. Sam ProgID nie może potwierdzić formatu ani poprawności przechowywanych danych.

Przykład przegląda każdy slajd w `sample.pptx` i podąża za [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) w głąb zagnieżdżonych grup. Dla każdego [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) wypisuje numer slajdu, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) oraz oryginalny ProgID. Nieznany ProgID pojawia się tak, jak jest zapisany. Pusty ProgID pozostawia ostatnią kolumnę pustą. Przykład odczytuje jedynie metadane, bez wyodrębniania, otwierania czy aktywowania treści OLE.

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

**Co pojawia się przy eksporcie obiektu OLE do PDF lub obrazu?**

Eksport wyświetla ikonę lub podgląd obrazu widoczny na slajdzie. Aby kontrolować jego wygląd, ustaw niestandardowy podgląd przed eksportem. Aby dołączyć osadzony plik jako załącznik PDF, włącz [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Opcja jest domyślnie wyłączona. Zobacz [Zachowanie osadzonych plików OLE jako załączników PDF](/slides/pl/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mogę zapobiec przypadkowym zmianom ramki OLE w PowerPoint?**

Zastosuj [blokady na poziomie kształtu](/slides/pl/python-net/applying-protection-to-presentation/), aby ograniczyć działania takie jak przemieszczanie lub zmiana rozmiaru ramki.

**Dlaczego połączony obiekt Excel przemieszcza się lub zmienia rozmiar po otwarciu prezentacji?**

PowerPoint może odświeżać podgląd używając wymiarów połączonego zakresu arkusza. Aby zachować spójność wymiarów, dopasuj ramkę do zakresu lub skaluj zakres do stałej ramki i zapewnij pasujący podgląd. Zobacz [Rozwiązanie działające przy zmianie rozmiaru arkusza](/slides/pl/python-net/working-solution-for-worksheet-resizing/).

**Czy prezentacja PPTX może przechowywać względną ścieżkę dla połączonego obiektu OLE?**

Względna ścieżka jest dostępna tylko w starszym formacie PPT. Dla PPTX użyj pełnej ścieżki, do której odbiorcy mają dostęp, lub osadź plik w prezentacji.