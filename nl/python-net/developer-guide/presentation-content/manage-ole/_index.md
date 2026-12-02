---
title: Beheer OLE-objecten in presentaties met Python
linktitle: Beheer OLE
type: docs
weight: 40
url: /nl/python-net/manage-ole/
keywords:
- OLE-object
- Objectkoppeling en -insluiting
- OLE toevoegen
- OLE insluiten
- object toevoegen
- object insluiten
- bestand toevoegen
- bestand insluiten
- gelinkt object
- gelinkt bestand
- OLE wijzigen
- OLE-pictogram
- OLE-titel
- OLE extraheren
- object extraheren
- bestand extraheren
- PowerPoint
- presentatie
- Python
- Aspose.Slides
description: "Bestanden insluiten, Excel-werkbladen koppelen, OLE-voorbeelden bijwerken en ingesloten bestanden extraheren uit PowerPoint-presentaties met Aspose.Slides voor Python via .NET."
---
## **Inleiding**

Object Linking and Embedding (OLE) maakt het mogelijk dat een PowerPoint‑dia een object bevat dat in een andere toepassing is aangemaakt, bijvoorbeeld een grafiek uit een Excel‑werkmap. Een ingesloten object slaat zijn gegevens op in de presentatie. Een gelinkt object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud tonen. Door dubbel te klikken op het object wordt het geactiveerd voor bewerking wanneer de bijbehorende toepassing beschikbaar is. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) vertegenwoordigt zowel ingesloten als gelinkte objecten als een [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **OLE‑objectframes toevoegen aan dia's**

Om een Excel‑werkmap met een grafiek in te sluiten, geef je de byte‑array van de werkmap en de extensie `xlsx` door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de juiste toepassing kan kiezen. In dit voorbeeld plaatst [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) de werkmap op de eerste dia en past de afmetingen van het frame aan zodat het de dia bedekt.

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

### **Gelinkte OLE‑objectframes toevoegen**

De gelinkte overload van [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) neemt een OLE‑klasse‑identifier en het pad naar het bronbestand. Hier identificeert `Excel.Sheet.12` een Excel‑werkmap. Het voorbeeld plaatst een frame van 200 × 150 punten 20 punten van de boven‑ en linkerrand van de eerste dia. De werkmap moet toegankelijk blijven op het opgegeven pad zodat PowerPoint hem kan openen.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Toegang tot OLE‑objectframes**

Gebruik [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) om het bestand te lezen dat in een ingesloten OLE‑frame is opgeslagen. Dit voorbeeld onderzoekt de eerste vorm op de eerste dia en geeft de bestandsextensie en het aantal bytes weer wanneer ingesloten gegevens beschikbaar zijn.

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

### **Toegang tot eigenschappen van gelinkte OLE‑objectframes**

Voor een gelinkt frame is [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) `True` en geeft [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) het bronbestand aan. Het voorbeeld drukt het opgeslagen pad af voor de eerste vorm op de eerste dia. Een PPT‑presentatie kan ook een relatief pad opslaan in [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), dat het voorbeeld toont wanneer het beschikbaar is.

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

## **OLE‑objectgegevens wijzigen**

{{% alert color="info" title="Opmerking" %}}

Dit voorbeeld gebruikt [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) om de ingesloten werkmap te bewerken.

{{% /alert %}}

Het voorbeeld verwacht een ingesloten XLSX‑werkmap in de eerste vorm op de eerste dia. Het opent de werkmap vanuit het geheugen, schrijft een label en drie waarden naar de cellen E1:E4 op het eerste werkblad, en slaat de werkmap terug op in het geheugen in XLSX‑formaat. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) vervangt de gegevens die in het frame zijn opgeslagen zodat de bewerkte cellen beschikbaar zijn wanneer de ingesloten werkmap wordt geopend.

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

## **Andere bestandstypen insluiten in dia's**

U kunt ook HTML‑documenten, PDF‑bestanden en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) om een HTML‑document en een ZIP‑archief in afzonderlijke frames op de eerste dia te plaatsen. Door [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) op `True` te zetten, wordt elk bestand weergegeven als een pictogram dat de lezer kan dubbelklikken om te openen in de bijbehorende toepassing.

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

## **Bestandstypen instellen voor ingesloten objecten**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) geeft het formaat van de aangeleverde bytes aan. Als de eerste vorm op de eerste dia al een ZIP‑archief bevat met een onjuiste extensie, gebruik dan [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) om het type te corrigeren. Het voorbeeld drukt de huidige extensie af en slaat dezelfde archiefbytes opnieuw op met de extensie `zip`.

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

## **Pictogramafbeeldingen en titels instellen voor ingesloten objecten**

Om het pictogram van een ingesloten object aan te passen, wijs je een afbeelding uit de afbeeldingscollectie van de presentatie toe aan [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) en stel je de titel in met [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en schakelt [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) in om het pictogram en de titel weer te geven.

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

## **Voorkomen dat een OLE‑objectframe wordt aangepast in grootte of positie**

Wanneer PowerPoint het voorbeeld van een gelinkt object ververst, kan het frame verplaatsen of van grootte veranderen. Stel [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) in op `False` om handmatige updates voor die koppeling te eisen. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gelinkt OLE‑frame is.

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

## **Ingesloten bestanden extraheren**

Lees [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) om de oorspronkelijke bytes te extraheren en gebruik [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) om de uitvoer een naam te geven. Dit voorbeeld scant de vormen op het hoogste niveau van de eerste dia, slaat gelinkte objecten over en schrijft elk ingesloten bestand naar de huidige map. De vorm‑index onderscheidt bestanden met dezelfde extensie.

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

## **Ingesloten en gelinkte OLE‑objecten opsommen**

De eigenschap [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) identificeert het OLE‑objecttype dat aan een toepassing is gekoppeld. Bijvoorbeeld identificeert `Word.Document.12` een Word‑document. De extensie van het ingesloten bestand is een aparte waarde. Alleen de ProgID kan het formaat of de geldigheid van de opgeslagen gegevens niet bevestigen.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) naar geneste groepen. Voor elke [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) drukt het het slidennummer, de [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) en de oorspronkelijke ProgID af. Een onbekende ProgID wordt weergegeven zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metadata, zonder de OLE‑inhoud te extraheren, openen of activeren.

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

**Wat wordt er getoond wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**

De export toont het pictogram of de voorbeeldafbeelding die op de dia zichtbaar is. Om het uiterlijk te bepalen, stel een aangepast voorbeeld in vóór het exporteren. Om het ingesloten bestand als een PDF‑bijlage op te nemen, activeer [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Deze optie is standaard uitgeschakeld. Zie [Preserve Embedded OLE Files as PDF Attachments](/slides/nl/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik voorkomen dat een OLE‑frame per ongeluk wordt gewijzigd in PowerPoint?**

Pas [shape‑level locks](/slides/nl/python-net/applying-protection-to-presentation/) toe om acties zoals verplaatsen of van grootte wijzigen van het frame te beperken.

**Waarom verplaatst of verandert een gelinkte Excel‑object van grootte wanneer ik de presentatie open?**

PowerPoint kan het voorbeeld verversen met de afmetingen van het gelinkte werkbladbereik. Om de afmetingen consistent te houden, pas het frame aan op het bereik of schaal het bereik naar een vast frame en lever een passend voorbeeld. Zie [Working Solution for Worksheet Resizing](/slides/nl/python-net/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad opslaan voor een gelinkt OLE‑object?**

Het relatieve pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX moet u een volledig pad gebruiken dat ontvangers kunnen bereiken, of het bestand in de presentatie insluiten.