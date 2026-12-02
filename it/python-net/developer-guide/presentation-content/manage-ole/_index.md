---
title: Gestire gli oggetti OLE nelle presentazioni utilizzando Python
linktitle: Gestisci OLE
type: docs
weight: 40
url: /it/python-net/manage-ole/
keywords:
- oggetto OLE
- Collegamento e incorporamento di oggetti
- aggiungi OLE
- incorpora OLE
- aggiungi oggetto
- incorpora oggetto
- aggiungi file
- incorpora file
- oggetto collegato
- file collegato
- modifica OLE
- icona OLE
- titolo OLE
- estrai OLE
- estrai oggetto
- estrai file
- PowerPoint
- presentazione
- Python
- Aspose.Slides
description: "Incorpora file, collega cartelle di lavoro Excel, aggiorna le anteprime OLE e estrai i file incorporati dalle presentazioni PowerPoint con Aspose.Slides per Python via .NET."
---
## **Introduzione**

Object Linking and Embedding (OLE) consente a una diapositiva PowerPoint di contenere un oggetto creato in un'altra applicazione, ad esempio un grafico da una cartella di lavoro Excel. Un oggetto incorporato memorizza i suoi dati nella presentazione. Un oggetto collegato fa riferimento a un file esterno.

PowerPoint può visualizzare l'oggetto come icona o mostrare un'anteprima del suo contenuto. Il doppio clic sull'oggetto lo attiva per la modifica quando l'applicazione associata è disponibile. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) rappresenta sia gli oggetti incorporati che collegati come un [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Aggiungere i frame OLE alle diapositive**

Per incorporare una cartella di lavoro Excel con un grafico, passare i byte della cartella di lavoro e l'estensione `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). L'estensione identifica il tipo di file in modo che PowerPoint possa selezionare l'applicazione associata. In questo esempio, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) posiziona la cartella di lavoro sulla prima diapositiva e dimensiona il frame per coprire l'intera diapositiva.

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

### **Aggiungere frame OLE collegati**

La sovraccarico collegato di [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) accetta un identificatore di classe OLE e il percorso del file sorgente. Qui, `Excel.Sheet.12` identifica una cartella di lavoro Excel. L'esempio posiziona un frame di 200 × 150 punti a 20 punti dal bordo superiore e sinistro della prima diapositiva. La cartella di lavoro deve rimanere accessibile al percorso memorizzato affinché PowerPoint possa aprirla.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Accedere ai frame OLE**

Utilizzare [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) per leggere il file memorizzato in un frame OLE incorporato. Questo esempio esamina la prima forma della prima diapositiva e stampa l'estensione del file e il conteggio dei byte quando i dati incorporati sono disponibili.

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

### **Accedere alle proprietà dei frame OLE collegati**

Per un frame collegato, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) è `True` e [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) individua il file sorgente. L'esempio stampa il percorso memorizzato per la prima forma della prima diapositiva. Una presentazione PPT può anche memorizzare un percorso relativo in [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), che l'esempio stampa quando disponibile.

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

## **Modificare i dati dell'oggetto OLE**

{{% alert color="info" title="Note" %}}
Questo esempio utilizza [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) per modificare la cartella di lavoro incorporata.
{{% /alert %}}

L'esempio prevede una cartella di lavoro XLSX incorporata nella prima forma della prima diapositiva. Apre la cartella di lavoro dalla memoria, scrive un'etichetta e tre valori nelle celle E1:E4 del primo foglio di lavoro e salva nuovamente la cartella di lavoro in memoria in formato XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) sostituisce i dati memorizzati nel frame in modo che le celle modificate siano disponibili quando la cartella di lavoro incorporata viene aperta.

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

## **Incorporare altri tipi di file nelle diapositive**

È possibile incorporare anche documenti HTML, PDF e archivi ZIP. Questo esempio utilizza [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) per posizionare un documento HTML e un archivio ZIP in frame separati sulla prima diapositiva. Impostando [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) su `True` ogni file viene visualizzato come icona che il lettore può doppio-cliccare per aprire in un'applicazione associata.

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

## **Impostare i tipi di file per gli oggetti incorporati**

L'estensione in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) descrive il formato dei byte forniti. Se la prima forma della prima diapositiva contiene già un archivio ZIP con un'estensione errata, utilizzare [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) per correggere il suo tipo. L'esempio stampa l'estensione corrente e salva gli stessi byte dell'archivio con l'estensione `zip`.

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

## **Impostare immagini e titoli delle icone per gli oggetti incorporati**

Per personalizzare l'icona di un oggetto incorporato, assegnare un'immagine dalla collezione di immagini della presentazione a [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) e impostare la didascalia con [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). L'esempio utilizza un'immagine PNG per la prima forma della prima diapositiva e abilita [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) per visualizzare l'icona e la didascalia.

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

## **Impedire che un frame OLE venga ridimensionato e riposizionato**

Quando PowerPoint aggiorna l'anteprima di un oggetto collegato, il frame può spostarsi o cambiare dimensione. Impostare [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) su `False` per richiedere aggiornamenti manuali per quel collegamento. L'esempio applica questa impostazione alla prima forma della prima diapositiva quando è un frame OLE collegato.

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

## **Estrarre i file incorporati**

Leggere [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) per estrarre i byte originali e [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) per denominare l'output. Questo esempio analizza le forme di livello superiore della prima diapositiva, ignora gli oggetti collegati e scrive ogni file incorporato nella directory corrente. L'indice della forma distingue i file con la stessa estensione.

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

## **Elencare gli oggetti OLE incorporati e collegati**

La proprietà [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) identifica il tipo di oggetto OLE associato a un'applicazione. Ad esempio, `Word.Document.12` identifica un documento Word. L'estensione del file incorporato è un valore separato. Il solo ProgID non può confermare il formato o la validità dei dati memorizzati.

L'esempio analizza ogni diapositiva in `sample.pptx` e segue [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) nei gruppi annidati. Per ogni [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/), stampa il numero della diapositiva, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), e il ProgID originale. Un ProgID sconosciuto appare così com'è. Un ProgID vuoto lascia l'ultima colonna vuota. L'esempio legge solo i metadati, senza estrarre, aprire o attivare il contenuto OLE.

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

**Cosa appare quando esporto un oggetto OLE in PDF o immagine?**

L'esportazione mostra l'icona o l'immagine di anteprima visibile sulla diapositiva. Per controllarne l'aspetto, impostare un'anteprima personalizzata prima dell'esportazione. Per includere il file incorporato come allegato PDF, abilitare [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Questa opzione è disabilitata per impostazione predefinita. Vedere [Preserve Embedded OLE Files as PDF Attachments](/slides/it/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Come posso impedire modifiche accidentali a un frame OLE in PowerPoint?**

Applicare i [lock a livello di forma](/slides/it/python-net/applying-protection-to-presentation/) per limitare azioni come spostare o ridimensionare il frame.

**Perché un oggetto Excel collegato si sposta o cambia dimensione quando apro la presentazione?**

PowerPoint può aggiornare l'anteprima usando le dimensioni dell'intervallo del foglio di lavoro collegato. Per mantenere le dimensioni coerenti, adattare il frame all'intervallo o scalare l'intervallo a un frame fisso e fornire un'anteprima corrispondente. Vedere [Working Solution for Worksheet Resizing](/slides/it/python-net/working-solution-for-worksheet-resizing/).

**Una presentazione PPTX può memorizzare un percorso relativo per un oggetto OLE collegato?**

Il percorso relativo è disponibile solo nel formato PPT più vecchio. Per PPTX, utilizzare un percorso completo accessibile ai destinatari o incorporare il file nella presentazione.