---
title: Hantera OLE-objekt i presentationer i Python
linktitle: Hantera OLE
type: docs
weight: 40
url: /sv/python-java/manage-ole/
keywords:
- OLE-objekt
- Objektlänkning & inbäddning
- lägg till OLE
- bädda in OLE
- lägg till objekt
- bädda in objekt
- lägg till fil
- bädda in fil
- länkat objekt
- länkad fil
- ändra OLE
- OLE-ikon
- OLE-titel
- extrahera OLE
- extrahera objekt
- extrahera fil
- PowerPoint
- presentation
- Python
- Java
- Aspose.Slides
description: "Bädda in filer, länka Excel-arbetsböcker, uppdatera OLE-förhandsgranskningar och extrahera inbäddade filer från PowerPoint-presentationer med Aspose.Slides för Python via Java."
---
## **Introduktion**

Object Linking and Embedding (OLE) låter en PowerPoint‑bild innehålla ett objekt skapat i ett annat program, till exempel ett diagram från en Excel‑arbetskarta. Ett inbäddat objekt lagrar sina data i presentationen. Ett länkat objekt refererar till en extern fil.

PowerPoint kan visa objektet som en ikon eller visa en förhandsgranskning av dess innehåll. Att dubbelklicka på objektet aktiverar det för redigering när den associerade applikationen är tillgänglig. [Aspose.Slides för Python via Java](https://products.aspose.com/slides/python-java/) representerar både inbäddade och länkade objekt som en [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **Lägg till OLE‑objektramar i bilder**

För att bädda in en Excel‑arbetsbok med ett diagram, skicka arbetsbokens bytes och `xlsx`‑filändelsen till [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). Filändelsen identifierar filtypen så PowerPoint kan välja den associerade applikationen. I det här exemplet placerar [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) arbetsboken på den första bilden och anpassar ramen så den täcker bilden.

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

### **Lägg till länkade OLE‑objektramar**

Den länkade överlagringen av [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) tar en OLE‑klassidentifierare och sökvägen till källfilen. Här identifierar `Excel.Sheet.12` en Excel‑arbetsbok. Exemplet placerar en ram på 200 × 150 punkter 20 punkter från bildens övre och vänstra kant. Arbetsboken måste förbli åtkomlig på den lagrade sökvägen för att PowerPoint ska kunna öppna den.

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

## **Åtkomst till OLE‑objektramar**

Använd [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) för att läsa filen som lagras i en inbäddad OLE‑ram. Detta exempel granskar den första formen på den första bilden och skriver ut filändelsen samt byte‑antalet när inbäddade data finns tillgängliga.

```python
import jpype
import asposeslides

if not jpime.isJVMStarted():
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

### **Åtkomst till egenskaper för länkad OLE‑objektram**

För en länkad ram returnerar [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) true och [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifierar källfilen. Exemplet skriver ut den lagrade sökvägen för den första formen på den första bilden. En PPT‑presentation kan också lagra en relativ sökväg, som exemplet läser med [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) och skriver ut när den finns tillgänglig.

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

## **Ändra OLE‑objektdata**

{{% alert color="info" title="Note" %}}
Detta exempel använder [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) för att redigera den inbäddade arbetsboken.
{{% /alert %}}

Exemplet förväntar sig en inbäddad XLSX‑arbetsbok i den första formen på den första bilden. Det öppnar arbetsboken från minnet, skriver en etikett och tre värden till cellerna E1:E4 på det första kalkylbladet och sparar arbetsboken tillbaka till minnet i XLSX-format. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) ersätter de data som lagras i ramen så att de redigerade cellerna är tillgängliga när den inbäddade arbetsboken öppnas.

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

## **Bädda in andra filtyper i bilder**

Du kan också bädda in HTML‑dokument, PDF‑filer och ZIP‑arkiv. Detta exempel använder [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) för att placera ett HTML‑dokument och ett ZIP‑arkiv i separata ramar på den första bilden. Att anropa [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) med `True` visar varje fil som en ikon som läsaren kan dubbelklicka på för att öppna i en associerad applikation.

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

## **Ange filtyper för inbäddade objekt**

Filändelsen i [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) beskriver formatet för de levererade bytena. Om den första formen på den första bilden redan innehåller ett ZIP‑arkiv med fel filändelse, använd [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) för att korrigera dess typ. Exemplet skriver ut den aktuella filändelsen och sparar samma arkivbytes med `zip`‑filändelsen.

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

## **Ange ikonbilder och titlar för inbäddade objekt**

För att anpassa ikonen för ett inbäddat objekt, tilldela en bild från presentationens bildsamling via bildformatet som returneras av [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) och ange rubriken med [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Exemplet använder en PNG‑bild för den första formen på den första bilden och anropar [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) med `True` för att visa ikonen och rubriken.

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

## **Förhindra att en OLE‑objektram skalas om eller flyttas**

När PowerPoint uppdaterar en länkad objektsförhandsgranskning kan ramen flyttas eller förändras i storlek. Anropa [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) med `False` för att begära manuella uppdateringar för den länken. Exemplet tillämpar denna inställning på den första formen på den första bilden när den är en länkad OLE‑ram.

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

## **Extrahera inbäddade filer**

Läs [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) för att extrahera de ursprungliga bytena och [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) för att namnge utdata. Detta exempel skannar top‑nivå‑formerna på den första bilden, hoppar över länkade objekt och skriver varje inbäddad fil till den aktuella katalogen. Formindexet skiljer filer med samma filändelse.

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

## **Lista inbäddade och länkade OLE‑objekt**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId)-metoden identifierar OLE‑objekttypen som är associerad med en applikation. Till exempel identifierar `Word.Document.12` ett Word‑dokument. Den inbäddade filändelsen är ett separat värde. ProgID‑en ensam kan inte bekräfta formatet eller giltigheten för de lagrade data.

Exemplet skannar varje bild i `sample.pptx` och följer [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) in i nästlade grupper. För varje [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) skriver det ut bildnumret, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) och den ursprungliga ProgID‑en. En okänd ProgID visas som lagrad. En tom ProgID lämnar den sista kolumnen tom. Exemplet läser endast metadata, utan att extrahera, öppna eller aktivera OLE‑innehållet.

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

## **Vanliga frågor**

**Vad visas när jag exporterar ett OLE‑objekt till PDF eller en bild?**

Exporten visar den ikon eller förhandsgranskningsbild som är synlig på bilden. För att styra dess utseende, ange en anpassad förhandsgranskning innan export. För att inkludera den inbäddade filen som en PDF‑bilaga, anropa [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) med `True`. Detta alternativ är inaktiverat som standard. Se [Preserve Embedded OLE Files as PDF Attachments](/slides/sv/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hur kan jag förhindra oavsiktliga ändringar av en OLE‑ram i PowerPoint?**

Applicera [shape-level locks](/slides/sv/python-java/applying-protection-to-presentation/) för att begränsa åtgärder som att flytta eller ändra storlek på ramen.

**Varför flyttar eller ändrar ett länkat Excel‑objekt storlek när jag öppnar presentationen?**

PowerPoint kan uppdatera förhandsgranskningen med hjälp av dimensionerna för det länkade kalkylbladsintervallet. För att hålla dimensionerna konsekventa, anpassa ramen till intervallet eller skala intervallet till en fast ram och tillhandahåll en matchande förhandsgranskning. Se [Working Solution for Worksheet Resizing](/slides/sv/python-java/working-solution-for-worksheet-resizing/).

**Kan en PPTX‑presentation lagra en relativ sökväg för ett länkat OLE‑objekt?**

Den relativa sökvägen är endast tillgänglig i det äldre PPT‑formatet. För PPTX, använd en fullständig sökväg som mottagare kan komma åt eller bädda in filen i presentationen.