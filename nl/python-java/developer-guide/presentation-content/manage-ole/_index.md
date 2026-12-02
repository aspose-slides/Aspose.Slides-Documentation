---
title: Beheer OLE-objecten in presentaties in Python
linktitle: Beheer OLE
type: docs
weight: 40
url: /nl/python-java/manage-ole/
keywords:
- OLE-object
- Object koppelen & insluiten
- OLE toevoegen
- OLE insluiten
- object toevoegen
- object insluiten
- bestand toevoegen
- bestand insluiten
- gekoppeld object
- gekoppeld bestand
- OLE wijzigen
- OLE-pictogram
- OLE-titel
- OLE extraheren
- object extraheren
- bestand extraheren
- PowerPoint
- presentatie
- Python
- Java
- Aspose.Slides
description: "Bestanden insluiten, Excel-werkboeken koppelen, OLE-previews bijwerken en ingebedde bestanden extraheren uit PowerPoint-presentaties met Aspose.Slides voor Python via Java."
---
## **Inleiding**

Object Linking and Embedding (OLE) laat een PowerPoint-dia een object bevatten dat is gemaakt in een andere toepassing, zoals een diagram uit een Excel-werkmap. Een ingebed object slaat zijn gegevens op in de presentatie. Een gekoppeld object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud tonen. Door op het object te dubbelklikken wordt het geactiveerd voor bewerking wanneer de bijbehorende toepassing beschikbaar is. [Aspose.Slides voor Python via Java](https://products.aspose.com/slides/python-java/) vertegenwoordigt zowel ingebedde als gekoppelde objecten als een [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **OLE-objectframes toevoegen aan dia's**

Om een Excel-werkmap met een diagram in te sluiten, geef je de bytes van de werkmap en de extensie `xlsx` door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de bijbehorende toepassing kan selecteren. In dit voorbeeld plaatst [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) de werkmap op de eerste dia en past de grootte van het frame aan zodat het de dia bedekt.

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

### **Gekoppelde OLE-objectframes toevoegen**

De gekoppelde overload van [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) neemt een OLE-klasse‑identificatie en het pad naar het bronbestand. Hier identificeert `Excel.Sheet.12` een Excel-werkmap. Het voorbeeld plaatst een frame van 200 × 150 points, 20 points van de boven‑ en linkerrand van de eerste dia. De werkmap moet toegankelijk blijven op het opgeslagen pad zodat PowerPoint deze kan openen.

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

## **OLE-objectframes benaderen**

Gebruik [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) om het bestand te lezen dat is opgeslagen in een ingebed OLE‑frame. Dit voorbeeld inspecteert de eerste vorm op de eerste dia en drukt de bestandsextensie en byte‑aantal af wanneer ingebedde gegevens beschikbaar zijn.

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

### **Eigenschappen van gekoppelde OLE-objectframes benaderen**

Voor een gekoppeld frame geeft [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) true terug en identificeert [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) het bronbestand. Het voorbeeld drukt het opgeslagen pad af voor de eerste vorm op de eerste dia. Een PPT‑presentatie kan ook een relatief pad opslaan, dat het voorbeeld leest met [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) en afdrukt wanneer beschikbaar.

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

## **OLE-objectgegevens wijzigen**

{{% alert color="info" title="Note" %}}
Dit voorbeeld gebruikt [Aspose.Cells voor Python via Java](https://docs.aspose.com/cells/python-java/) om de ingebedde werkmap te bewerken.
{{% /alert %}}

Het voorbeeld verwacht een ingebedde XLSX‑werkmap in de eerste vorm op de eerste dia. Het opent de werkmap uit het geheugen, schrijft een label en drie waarden naar cellen E1:E4 op het eerste werkblad, en slaat de werkmap terug op in het geheugen in XLSX‑formaat. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) vervangt de gegevens die in het frame zijn opgeslagen zodat de bewerkte cellen beschikbaar zijn wanneer de ingebedde werkmap wordt geopend.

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

## **Andere bestandssoorten in dia's insluiten**

U kunt ook HTML‑documenten, PDF’s en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) om een HTML‑document en een ZIP‑archief in aparte frames op de eerste dia te plaatsen. Het aanroepen van [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) met `True` toont elk bestand als een pictogram dat de lezer kan dubbelklikken om te openen in een bijbehorende toepassing.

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

## **Bestandstypen instellen voor ingebedde objecten**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) beschrijft het formaat van de geleverde bytes. Als de eerste vorm op de eerste dia al een ZIP‑archief bevat met een onjuiste extensie, gebruik dan [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) om het type te corrigeren. Het voorbeeld drukt de huidige extensie af en slaat dezelfde archief‑bytes op met de extensie `zip`.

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

## **Pictogramafbeeldingen en titels instellen voor ingebedde objecten**

Om het pictogram voor een ingebed object aan te passen, wijs je een afbeelding uit de afbeeldingscollectie van de presentatie toe via het afbeeldingsformaat dat wordt geretourneerd door [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat), en stel je het bijschrift in met [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en roept [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) aan met `True` om het pictogram en het bijschrift weer te geven.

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

## **Voorkom dat een OLE-objectframe wordt verkleind en verplaatst**

Wanneer PowerPoint een preview van een gekoppeld object ververst, kan het frame verplaatsen of van grootte veranderen. Roep [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) aan met `False` om handmatige updates voor die koppeling te verzoeken. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gekoppeld OLE‑frame is.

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

## **Ingesloten bestanden extraheren**

Lees [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) om de oorspronkelijke bytes te extraheren en [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) om de uitvoer te benoemen. Dit voorbeeld scant de bovenliggende vormen op de eerste dia, slaat gekoppelde objecten over en schrijft elk ingebed bestand naar de huidige map. De vorm‑index onderscheidt bestanden met dezelfde extensie.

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

## **Lijst van ingebedde en gekoppelde OLE-objecten**

De methode [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) identificeert het OLE‑objecttype dat aan een toepassing is gekoppeld. Bijvoorbeeld, `Word.Document.12` identificeert een Word‑document. De extensie van het ingebedde bestand is een aparte waarde. Alleen de ProgID kan het formaat of de geldigheid van de opgeslagen gegevens niet bevestigen.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) naar geneste groepen. Voor elke [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) drukt het het slidenuurtje, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink), en de oorspronkelijke ProgID af. Een onbekende ProgID verschijnt zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metadata, zonder de OLE‑inhoud te extraheren, te openen of te activeren.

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

**Wat verschijnt er wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**

De export toont het pictogram of voorbeeldafbeelding die op de dia zichtbaar is. Om het uiterlijk te regelen, stel je een aangepast voorbeeld in vóór het exporteren. Om het ingebedde bestand als een PDF‑bijlage op te nemen, roep je [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) aan met `True`. Deze optie is standaard uitgeschakeld. Zie [Ingesloten OLE‑bestanden behouden als PDF‑bijlagen](/slides/nl/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik per ongeluk wijzigingen aan een OLE‑frame in PowerPoint voorkomen?**

Pas [vergrendelingen op vormniveau](/slides/nl/python-java/applying-protection-to-presentation/) toe om acties zoals het verplaatsen of verkleinen van het frame te beperken.

**Waarom verplaatst een gekoppeld Excel‑object zich of verandert van grootte wanneer ik de presentatie open?**

PowerPoint kan de preview vernieuwen met behulp van de afmetingen van het gekoppelde werkbladbereik. Om de afmetingen consistent te houden, pas je het frame aan op het bereik of schaalt je het bereik naar een vast frame en lever je een passende preview. Zie [Werkende oplossing voor het herschalen van werkbladen](/slides/nl/python-java/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad opslaan voor een gekoppeld OLE‑object?**

Het relatieve pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX gebruik je een volledig pad dat ontvangers kunnen benaderen of embed je het bestand in de presentatie.