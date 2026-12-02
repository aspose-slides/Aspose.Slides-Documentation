---
title: OLE objektumok kezelése prezentációkban Python használatával
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/python-net/manage-ole/
keywords:
- OLE objektum
- Objektumkapcsolás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- objektum hozzáadása
- objektum beágyazása
- fájl hozzáadása
- fájl beágyazása
- hivatkozott objektum
- hivatkozott fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- objektum kinyerése
- fájl kinyerése
- PowerPoint
- prezentáció
- Python
- Aspose.Slides
description: "Fájlok beágyazása, Excel munkafüzetek hivatkozása, OLE előnézetek frissítése, valamint beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for Python via .NET használatával."
---
## **Bevezetés**

Az Object Linking and Embedding (OLE) lehetővé teszi, hogy egy PowerPoint dia olyan objektumot tartalmazzon, amely egy másik alkalmazásban készült, például egy Excel munkafüzetből származó diagramot. A beágyazott objektum az adatokat a prezentációban tárolja. A hivatkozott objektum egy külső fájlra mutat.

A PowerPoint megjelenítheti az objektumot ikonként vagy mutathat egy előnézetet a tartalmáról. Az objektum duplán kattintva aktiválja a szerkesztést, ha a kapcsolódó alkalmazás elérhető. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) mind a beágyazott, mind a hivatkozott objektumokat egy [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) formájában ábrázolja.

## **OLE objektumkeretek hozzáadása a diákhoz**

Egy diagrammal ellátott Excel munkafüzet beágyazásához adja át a munkafüzet bájtjait és az `xlsx` kiterjesztést a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). A kiterjesztés azonosítja a fájltípust, így a PowerPoint kiválaszthatja a kapcsolódó alkalmazást. Ebben a példában a [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) elhelyezi a munkafüzetet az első dián, és a keretet úgy méretezi, hogy lefedje a diát.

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

### **Hivatkozott OLE objektumkeretek hozzáadása**

A [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) hivatkozott túlterhelése OLE osztályazonosítót és a forrásfájl elérési útját veszi. Itt a `Excel.Sheet.12` egy Excel munkafüzetet azonosít. A példa egy 200 × 150 pont méretű keretet helyez el 20 pont távolságra a felső és bal szélétől az első dián. A munkafüzetnek elérhetőnek kell maradnia a tárolt útvonalon, hogy a PowerPoint megnyithassa.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **OLE objektumkeretek elérése**

Használja a [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) függvényt a beágyazott OLE keretben tárolt fájl olvasásához. Ez a példa ellenőrzi az első alakzatot az első dián, és kiírja a fájl kiterjesztését és a bájtok számát, ha beágyazott adat érhető el.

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

### **Hivatkozott OLE objektumkeret tulajdonságainak elérése**

Egy hivatkozott keretnél a [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) `True` értékű, és a [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) azonosítja a forrásfájlt. A példa kiírja az első alakzat tárolt útvonalát az első dián. Egy PPT prezentáció a [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/) mezőben is tárolhat relatív útvonalat, amelyet a példa elérhető esetben kiír.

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

## **OLE objektum adatainak módosítása**

{{% alert color="info" title="Note" %}}
Ez a példa a [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) használja a beágyazott munkafüzet szerkesztéséhez.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első alakzatban az első dián. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír az E1:E4 cellákba az első munkalapon, majd visszaírja a munkafüzetet memóriába XLSX formátumban. A [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) felülírja a keretben tárolt adatot, így a szerkesztett cellák elérhetők a beágyazott munkafüzet megnyitásakor.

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

## **Egyéb fájltípusok beágyazása a diákba**

HTML dokumentumokat, PDF-eket és ZIP archívumokat is be lehet ágyazni. Ez a példa a [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) használatával helyez el egy HTML dokumentumot és egy ZIP archívumot külön keretekben az első dián. Az [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) `True` értékre állítása minden fájlt ikonként jelenít meg, amelyre a felhasználó duplán kattintva megnyithatja a kapcsolódó alkalmazásban.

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

## **Beágyazott objektumok fájltípusának beállítása**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) kiterjesztése leírja a megadott bájtok formátumát. Ha az első dián az első alakzat már egy ZIP archívumot tartalmaz helytelen kiterjesztéssel, használja a [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) függvényt a típus javításához. A példa kiírja a jelenlegi kiterjesztést, és ugyanazokat a archívumbájtokat a `zip` kiterjesztéssel menti.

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

## **Ikonképek és címek beállítása beágyazott objektumokhoz**

A beágyazott objektum ikonjának testreszabásához rendelje hozzá a prezentáció képgyűjteményéből származó képet a [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/)‑hez, és állítsa be a feliratot a [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/) segítségével. A példa egy PNG képet használ az első alakzatra az első dián, és engedélyezi az [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) beállítást az ikon és felirat megjelenítéséhez.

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

## **Megakadályozni, hogy egy OLE keret méreteződjön vagy áthelyeződjön**

Amikor a PowerPoint frissíti egy hivatkozott objektum előnézetét, a keret elmozdulhat vagy átméreteződhet. Állítsa a [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) `False` értékre, hogy manuális frissítést kérjen a hivatkozáshoz. A példa ezt a beállítást alkalmazza az első alakzatra az első dián, ha az egy hivatkozott OLE keret.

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

## **Beágyazott fájlok kinyerése**

Olvassa a [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) segítségével az eredeti bájtokat, és a [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/)‑et a kimenet nevéhez. Ez a példa átvizsgálja az első dián a felső szintű alakzatokat, kihagyja a hivatkozott objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat indexe megkülönbözteti a ugyanazt a kiterjesztést tartalmazó fájlokat.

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

## **Beágyazott és hivatkozott OLE objektumok listázása**

Az [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) tulajdonság azonosítja az alkalmazáshoz kapcsolódó OLE objektum típusát. Például a `Word.Document.12` egy Word dokumentumot jelöl. A beágyazott fájl kiterjesztése külön érték. A ProgID önmagában nem tudja megerősíteni a tárolt adatok formátumát vagy érvényességét.

A példa minden diát átvizsgál a `sample.pptx` fájlban, és a [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) segítségével bejárja a beágyazott csoportokat. Minden [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) esetén kiírja a diaszámot, a [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), a [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), valamint az eredeti ProgID‑t. Egy ismeretlen ProgID úgy jelenik meg, ahogy tárolva van. Egy üres ProgID az utolsó oszlopot üresen hagyja. A példa csak metaadatokat olvas, a OLE tartalmat nem vonja ki, nem nyitja meg és nem aktiválja.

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

## **GYIK**

**Mi jelenik meg, amikor egy OLE objektumot PDF-re vagy képre exportálok?**  
Az export az ikon vagy a dián látható előnézeti képet mutatja. A megjelenés szabályozásához exportálás előtt állítson be egy egyéni előnézetet. A beágyazott fájl PDF mellékletként történő felvételéhez engedélyezze a [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Ez a beállítás alapértelmezés szerint le van tiltva. Lásd a [Preserve Embedded OLE Files as PDF Attachments](/slides/hu/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) oldalt.

**Hogyan előzhetem meg a véletlen módosításokat egy OLE kereten a PowerPointban?**  
Alkalmazza a [shape-level locks](/slides/hu/python-net/applying-protection-to-presentation/) beállítást az olyan műveletek korlátozására, mint a keret mozgatása vagy méretezése.

**Miért mozdul el vagy változik mérete egy hivatkozott Excel objektumnak, amikor megnyitom a prezentációt?**  
A PowerPoint a hivatkozott munkalap tartományának méreteit használhatja az előnézet frissítéséhez. A méretek egységességének megőrzéséhez illessze a keretet a tartományra, vagy méretezze a tartományt egy rögzített keretre, és biztosítson megfelelő előnézetet. Lásd a [Working Solution for Worksheet Resizing](/slides/hu/python-net/working-solution-for-worksheet-resizing/) oldalt.

**Tárolhat egy PPTX prezentáció relatív útvonalat egy hivatkozott OLE objektumhoz?**  
A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén használjon teljes útvonalat, amelyet a címzettek elérhetnek, vagy ágyazza be a fájlt a prezentációba.