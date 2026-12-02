---
title: Verwalten von OLE-Objekten in Präsentationen mit Python
linktitle: OLE verwalten
type: docs
weight: 40
url: /de/python-net/manage-ole/
keywords:
- OLE-Objekt
- Objektverknüpfung & Einbettung
- OLE hinzufügen
- OLE einbetten
- Objekt hinzufügen
- Objekt einbetten
- Datei hinzufügen
- Datei einbetten
- verknüpftes Objekt
- verknüpfte Datei
- OLE ändern
- OLE-Symbol
- OLE-Titel
- OLE extrahieren
- Objekt extrahieren
- Datei extrahieren
- PowerPoint
- Präsentation
- Python
- Aspose.Slides
description: "Dateien einbetten, Excel-Arbeitsmappen verknüpfen, OLE-Vorschauen aktualisieren und eingebettete Dateien aus PowerPoint-Präsentationen mit Aspose.Slides für Python via .NET extrahieren."
---
## **Einleitung**

Object Linking and Embedding (OLE) lässt eine PowerPoint‑Folien ein Objekt enthalten, das in einer anderen Anwendung erstellt wurde, z. B. ein Diagramm aus einer Excel‑Arbeitsmappe. Ein eingebettetes Objekt speichert seine Daten in der Präsentation. Ein verknüpftes Objekt verweist auf eine externe Datei.

PowerPoint kann das Objekt als Symbol anzeigen oder eine Vorschau seines Inhalts zeigen. Durch Doppelklicken auf das Objekt wird es zur Bearbeitung aktiviert, sofern die zugehörige Anwendung verfügbar ist. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) stellt sowohl eingebettete als auch verknüpfte Objekte als ein [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) dar.

## **OLE-Object-Frames zu Folien hinzufügen**

Um eine Excel‑Arbeitsmappe mit einem Diagramm einzubetten, übergeben Sie die Arbeitsmappendaten und die `xlsx`‑Erweiterung an [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Die Erweiterung identifiziert den Dateityp, sodass PowerPoint die zugehörige Anwendung auswählen kann. In diesem Beispiel fügt [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) die Arbeitsmappe auf der ersten Folie ein und skaliert den Frame, sodass er die Folie abdeckt.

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

### **Verknüpfte OLE-Object-Frames hinzufügen**

Die verknüpfte Überladung von [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) akzeptiert einen OLE‑Klassenbezeichner und den Pfad zur Quelldatei. Hier identifiziert `Excel.Sheet.12` eine Excel‑Arbeitsmappe. Das Beispiel positioniert einen 200 × 150‑Punkt‑Frame 20 Punkte vom oberen und linken Rand der ersten Folie. Die Arbeitsmappe muss unter dem gespeicherten Pfad zugänglich bleiben, damit PowerPoint sie öffnen kann.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Zugriff auf OLE-Object-Frames**

Verwenden Sie [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/), um die in einem eingebetteten OLE‑Frame gespeicherte Datei zu lesen. Dieses Beispiel untersucht die erste Form auf der ersten Folie und gibt die Dateierweiterung sowie die Byte‑Anzahl aus, wenn eingebettete Daten verfügbar sind.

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

### **Zugriff auf Eigenschaften verknüpfter OLE-Object-Frames**

Bei einem verknüpften Frame ist [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) `True` und [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) gibt die Quelldatei an. Das Beispiel gibt den gespeicherten Pfad der ersten Form auf der ersten Folie aus. Eine PPT‑Präsentation kann außerdem einen relativen Pfad in [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/) speichern, den das Beispiel ausgibt, sofern er vorhanden ist.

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

## **OLE-Objektdaten ändern**

{{% alert color="info" title="Note" %}}
Dieses Beispiel verwendet [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/), um die eingebettete Arbeitsmappe zu bearbeiten.
{{% /alert %}}

Das Beispiel erwartet eine eingebettete XLSX‑Arbeitsmappe in der ersten Form auf der ersten Folie. Es öffnet die Arbeitsmappe aus dem Speicher, schreibt ein Etikett und drei Werte in die Zellen E1:E4 des ersten Arbeitsblatts und speichert die Arbeitsmappe wieder im Speicher im XLSX‑Format. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) ersetzt die im Frame gespeicherten Daten, sodass die bearbeiteten Zellen verfügbar sind, wenn die eingebettete Arbeitsmappe geöffnet wird.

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

## **Andere Dateitypen in Folien einbinden**

Sie können zudem HTML‑Dokumente, PDFs und ZIP‑Archive einbetten. Dieses Beispiel verwendet [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/), um ein HTML‑Dokument und ein ZIP‑Archiv in separaten Frames auf der ersten Folie zu platzieren. Durch Setzen von [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) auf `True` wird jede Datei als Symbol angezeigt, das der Leser durch Doppelklick in einer zugehörigen Anwendung öffnen kann.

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

## **Dateitypen für eingebettete Objekte festlegen**

Die Erweiterung in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) beschreibt das Format der bereitgestellten Bytes. Wenn die erste Form auf der ersten Folie bereits ein ZIP‑Archiv mit falscher Erweiterung enthält, verwenden Sie [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/), um den Typ zu korrigieren. Das Beispiel gibt die aktuelle Erweiterung aus und speichert dieselben Archiv‑Bytes mit der `zip`‑Erweiterung.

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

## **Symbolbilder und -titel für eingebettete Objekte festlegen**

Um das Symbol für ein eingebettetes Objekt anzupassen, weisen Sie ein Bild aus der Bildersammlung der Präsentation [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) zu und setzen Sie die Beschriftung mit [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Das Beispiel verwendet ein PNG‑Bild für die erste Form auf der ersten Folie und aktiviert [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/), um das Symbol und die Beschriftung anzuzeigen.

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

## **Verhindern, dass ein OLE-Object-Frame in Größe und Position geändert wird**

Wenn PowerPoint die Vorschau eines verknüpften Objekts aktualisiert, kann sich der Frame bewegen oder die Größe ändern. Setzen Sie [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) auf `False`, um manuelle Aktualisierungen für diesen Link anzufordern. Das Beispiel wendet diese Einstellung auf die erste Form auf der ersten Folie an, wenn es sich um einen verknüpften OLE‑Frame handelt.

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

## **Eingebettete Dateien extrahieren**

Lesen Sie [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/), um die ursprünglichen Bytes zu extrahieren, und [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/), um die Ausgabe zu benennen. Dieses Beispiel durchsucht die Formen der obersten Ebene auf der ersten Folie, überspringt verknüpfte Objekte und schreibt jede eingebettete Datei in das aktuelle Verzeichnis. Der Form‑Index unterscheidet Dateien mit derselben Erweiterung.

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

## **Eingebettete und verknüpfte OLE-Objekte auflisten**

Die Eigenschaft [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) identifiziert den OLE‑Objekttyp, der mit einer Anwendung verknüpft ist. Zum Beispiel identifiziert `Word.Document.12` ein Word‑Dokument. Die Erweiterung der eingebetteten Datei ist ein separater Wert. Die ProgID allein kann das Format oder die Gültigkeit der gespeicherten Daten nicht bestätigen.

Das Beispiel durchsucht jede Folie in `sample.pptx` und folgt [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) , um in verschachtelte Gruppen zu gelangen. Für jedes [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) gibt es die Foliennummer, den [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) und die originale ProgID aus. Eine unbekannte ProgID wird unverändert angezeigt. Eine leere ProgID lässt die letzte Spalte leer. Das Beispiel liest nur Metadaten, ohne den OLE‑Inhalt zu extrahieren, zu öffnen oder zu aktivieren.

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

**Was wird angezeigt, wenn ich ein OLE-Objekt in PDF oder ein Bild exportiere?**

Der Export zeigt das Symbol oder das Vorschau‑Bild, das auf der Folie sichtbar ist. Um das Erscheinungsbild zu steuern, legen Sie vor dem Export eine benutzerdefinierte Vorschau fest. Um die eingebettete Datei als PDF‑Anhang einzuschließen, aktivieren Sie [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Diese Option ist standardmäßig deaktiviert. Siehe [Preserve Embedded OLE Files as PDF Attachments](/slides/de/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Wie kann ich versehentliche Änderungen an einem OLE-Frame in PowerPoint verhindern?**

Wenden Sie [shape-level locks](/slides/de/python-net/applying-protection-to-presentation/) an, um Aktionen wie das Verschieben oder Ändern der Größe des Frames zu beschränken.

**Warum verschiebt sich ein verknüpftes Excel-Objekt oder ändert seine Größe, wenn ich die Präsentation öffne?**

PowerPoint kann die Vorschau anhand der Abmessungen des verknüpften Tabellenbereichs aktualisieren. Um die Abmessungen konsistent zu halten, passen Sie den Frame an den Bereich an oder skalieren Sie den Bereich auf einen festen Frame und stellen Sie eine passende Vorschau bereit. Siehe [Working Solution for Worksheet Resizing](/slides/de/python-net/working-solution-for-worksheet-resizing/).

**Kann eine PPTX-Präsentation einen relativen Pfad für ein verknüpftes OLE-Objekt speichern?**

Der relative Pfad ist nur im älteren PPT-Format verfügbar. Für PPTX verwenden Sie einen vollständigen Pfad, auf den Empfänger zugreifen können, oder betten Sie die Datei in die Präsentation ein.