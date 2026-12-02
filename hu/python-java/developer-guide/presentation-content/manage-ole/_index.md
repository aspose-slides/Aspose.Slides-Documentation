---
title: OLE objektumok kezelése prezentációkban Pythonban
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/python-java/manage-ole/
keywords:
- OLE objektum
- Objektumkapcsolás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- objektum hozzáadása
- objektum beágyazása
- fájl hozzáadása
- fájl beágyazása
- kapcsolt objektum
- kapcsolt fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- objektum kinyerése
- fájl kinyerése
- PowerPoint
- prezentáció
- Python
- Java
- Aspose.Slides
description: "Fájlok beágyazása, Excel munkafüzetek összekapcsolása, OLE előnézetek frissítése és beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for Python via Java segítségével."
---
## **Bevezetés**

Az Objektumkapcsolás és Beágyazás (OLE) lehetővé teszi, hogy egy PowerPoint dia olyan objektumot tartalmazzon, amelyet egy másik alkalmazás hozott létre, például egy Excel munkafüzetből származó diagramot. Egy beágyazott objektum az adatokat a bemutatóban tárolja. Egy kapcsolt objektum egy külső fájlra hivatkozik.

A PowerPoint megjelenítheti az objektumot ikonként vagy megmutathatja a tartalom előnézetét. Az objektum duplakattintásra szerkesztésre aktiválódik, ha a kapcsolódó alkalmazás elérhető. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) beágyazott és kapcsolt objektumokat egyaránt egy [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) formájában ábrázolja.

## **OLE Objektumkeretek Hozzáadása a Diákhoz**

Egy diagrammal rendelkező Excel munkafüzet beágyazásához adja át a munkafüzet bájtjait és a `xlsx` kiterjesztést a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) metódusnak. A kiterjesztés azonosítja a fájltípust, így a PowerPoint kiválaszthatja a megfelelő alkalmazást. Ebben a példában a [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) a munkafüzetet az első diára helyezi, és a keretet úgy méretezi, hogy lefedje a diát.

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

### **Kapcsolt OLE Objektumkeretek Hozzáadása**

A [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) kapcsolt változata egy OLE osztályazonosítót és a forrásfájl útvonalát várja. Itt a `Excel.Sheet.12` egy Excel munkafüzettet azonosít. A példa egy 200 × 150 pont méretű keretet helyez el, amely 20 ponttal van távol a felső és bal szélétől az első dián. A munkafüzettel elérhetőnek kell maradnia a tárolt útvonalon, hogy a PowerPoint megnyithassa.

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

## **OLE Objektumkeretek Hozzáférése**

Használja a [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) metódust egy beágyazott OLE keretben tárolt fájl beolvasásához. Ez a példa megvizsgálja az első dián az első alakzatot, és kiírja a fájl kiterjesztését és bájtméretét, ha beágyazott adat elérhető.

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

### **Kapcsolt OLE Objektumkeret Tulajdonságainak Hozzáférése**

Egy kapcsolt keret esetén a [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) true értéket ad vissza, és a [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) azonosítja a forrásfájlt. A példa kiírja az első dián az első alakzat tárolt útvonalát. Egy PPT bemutató relatív útvonalat is tárolhat, amit a példa a [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) segítségével olvas be, és elérhető esetben kiír.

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

## **OLE Objektum Adatának Módosítása**

{{% alert color="info" title="Megjegyzés" %}}
Ez a példa a [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) segítségével szerkeszti a beágyazott munkafüzetet.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dián az első alakzatban. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír az E1:E4 cellákra az első munkalapon, majd visszaírja a munkafüzetet memóriába XLSX formátumban. A [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) lecseréli a keretben tárolt adatot, így a szerkesztett cellák elérhetők, amikor a beágyazott munkafüzetet megnyitják.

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

## **Más Fájltípusok Beágyazása a Diákba**

HTML dokumentumokat, PDF‑eket és ZIP archívumokat is beágyazhat. Ez a példa a [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) segítségével egy HTML dokumentumot és egy ZIP archívumot helyez el külön keretekben az első dián. A [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) `True` értékkel való meghívása minden fájlt ikonként jelenít meg, amelyet a felhasználó duplakattintással megnyithat a kapcsolódó alkalmazásban.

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

## **Beágyazott Objektumok Fájltípusának Beállítása**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) kiterjesztése leírja a megadott bájtok formátumát. Ha az első dián az első alakzat már egy ZIP archívumot tartalmaz helytelen kiterjesztéssel, használja a [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) metódust a típus javításához. A példa kiírja a jelenlegi kiterjesztést, és ugyanazokat a archívumbájtokat a `zip` kiterjesztéssel menti.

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

## **Beágyazott Objektumok Ikonképeinek és Címeinek Beállítása**

Egy beágyazott objektum ikonjának testreszabásához rendelje hozzá a prezentáció képgyűjteményéből származó képet a [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) által visszaadott képpformátumon keresztül, és állítsa be a feliratot a [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) metódussal. A példa egy PNG képet használ az első dián az első alakzathoz, és a [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) `True` értékkel hívja meg az ikon és felirat megjelenítéséhez.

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

## **Megakadályozni, hogy egy OLE Objektumkeret Mérete és Pozíciója Megváltozzon**

Amikor a PowerPoint frissíti egy kapcsolt objektum előnézetét, a keret elmozdulhat vagy mérete változhat. Hívja a [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) metódust `False` értékkel, hogy manuális frissítést kérjen az adott linkhez. A példa ezt a beállítást alkalmazza az első dián az első alakzatra, ha az egy kapcsolt OLE keret.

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

## **Beágyazott Fájlok Kinyerése**

Olvassa a [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) metódust az eredeti bájtok kinyeréséhez, és a [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) metódust a kimenet nevének meghatározásához. Ez a példa az első dián a legfelső szintű alakzatokat vizsgálja, kihagyja a kapcsolt objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat indexe megkülönbözteti az azonos kiterjesztésű fájlokat.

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

## **Beágyazott és Kapcsolt OLE Objektumok Listázása**

A [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) metódus azonosítja az OLE objektum típusát, amely egy alkalmazáshoz tartozik. Például a `Word.Document.12` egy Word dokumentumot azonosít. A beágyazott fájl kiterjesztése külön érték. A ProgID önmagában nem tudja megerősíteni a tárolt adatok formátumát vagy érvényességét.

A példa minden diát beolvassa a `sample.pptx` fájlból, és a [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) segítségével bejárja a belső csoportokat. Minden [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) esetén kiírja a dia számát, a [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName) (alakzat nevét), az [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) értékét és az eredeti ProgID-t. Egy ismeretlen ProgID úgy jelenik meg, ahogy tárolva van. Egy üres ProgID esetén az utolsó oszlop üres marad. A példa csak metaadatokat olvas, anélkül, hogy kinyerné, megnyitná vagy aktiválná az OLE tartalmat.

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

## **GYIK**

**Mi jelenik meg, amikor egy OLE objektumot PDF‑be vagy képre exportálok?**

Az exportálás az ikon vagy a diaon látható előnézeti képet jeleníti meg. A megjelenés szabályozásához állítson be egy egyéni előnézetet exportálás előtt. A beágyazott fájl PDF mellékletként való belefoglalásához hívja a [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) metódust `True` értékkel. Ez a beállítás alapértelmezés szerint le van tiltva. Lásd a [Preserve Embedded OLE Files as PDF Attachments](/slides/hu/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) oldalt.

**Hogyan akadályozhatom meg a véletlen módosításokat egy OLE kereten a PowerPointban?**

Alkalmazza a [shape-level locks](/slides/hu/python-java/applying-protection-to-presentation/) beállítást, hogy korlátozza a keret mozgását vagy átméretezését.

**Miért mozdul el vagy változik mérete egy kapcsolt Excel objektumnak, amikor megnyitom a bemutatót?**

A PowerPoint a kapcsolt munkalap tartomány méreteit használhatja az előnézet frissítéséhez. A méretek konzisztenciájának megőrzéséhez illessze a keretet a tartományhoz, vagy méretezze át a tartományt egy rögzített keretre, és biztosítson megfelelő előnézetet. Lásd a [Working Solution for Worksheet Resizing](/slides/hu/python-java/working-solution-for-worksheet-resizing/) oldalt.

**Tárolhat-e egy PPTX bemutató relatív útvonalat egy kapcsolt OLE objektumhoz?**

A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén használjon teljes útvonalat, amelyhez a címzettek hozzáférhetnek, vagy ágyazza be a fájlt a bemutatóba.