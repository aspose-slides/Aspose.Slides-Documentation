---
title: Správa OLE objektů v prezentacích pomocí Pythonu
linktitle: Správa OLE
type: docs
weight: 40
url: /cs/python-net/manage-ole/
keywords:
- OLE objekt
- Propojení a vkládání objektů
- přidat OLE
- vložit OLE
- přidat objekt
- vložit objekt
- přidat soubor
- vložit soubor
- odkazovaný objekt
- odkazovaný soubor
- změnit OLE
- OLE ikona
- OLE titulek
- extrahovat OLE
- extrahovat objekt
- extrahovat soubor
- PowerPoint
- prezentace
- Python
- Aspose.Slides
description: "Vkládejte soubory, propojujte sešity Excel, aktualizujte náhledy OLE a extrahujte vložené soubory z PowerPoint prezentací s Aspose.Slides pro Python via .NET."
---
## **Úvod**

Objektové propojení a vkládání (OLE) umožňuje snímku PowerPointu obsahovat objekt vytvořený v jiné aplikaci, například graf z sešitu Excel. Vložený objekt ukládá svá data v prezentaci. Odkazovaný objekt odkazuje na externí soubor.

PowerPoint může zobrazit objekt jako ikonu nebo ukázat náhled jeho obsahu. Dvojklik na objekt jej aktivuje pro úpravy, pokud je k dispozici přidružená aplikace. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) představuje jak vložené, tak odkazované objekty jako [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Přidání OLE objektových rámců do snímků**

Aby bylo vloženo sešit Excel s grafem, předávejte bajty sešitu a příponu `xlsx` metodě [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Přípona identifikuje typ souboru, takže PowerPoint může vybrat přidruženou aplikaci. V tomto příkladu [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) umístí sešit na první snímek a velikost rámce nastaví tak, aby pokryl snímek.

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

### **Přidání odkazovaných OLE objektových rámců**

Přetížení odkazu funkce [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) přijímá identifikátor OLE třídy a cestu ke zdrojovému souboru. Zde `Excel.Sheet.12` identifikuje sešit Excel. Příklad umístí rámec o rozměrech 200 × 150 bodů 20 bodů od horního a levého okraje prvního snímku. Sešit musí zůstávat přístupný na uložené cestě, aby jej PowerPoint mohl otevřít.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Přístup k OLE objektovým rámcům**

Použijte [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) k načtení souboru uloženého v vloženém OLE rámci. Tento příklad zkoumá první tvar na prvním snímku a vypisuje příponu souboru a počet bajtů, pokud jsou vložená data k dispozici.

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

### **Přístup k vlastnostem odkazovaného OLE objektového rámce**

Pro odkazovaný rámec je [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) `True` a [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) určuje zdrojový soubor. Příklad vypisuje uloženou cestu pro první tvar na prvním snímku. Prezentace PPT může také uložit relativní cestu v [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), kterou příklad vypíše, pokud je k dispozici.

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

## **Změna dat OLE objektu**

{{% alert color="info" title="Note" %}}
Tento příklad používá [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) k úpravě vloženého sešitu.
{{% /alert %}}

Příklad očekává vložený XLSX sešit v prvním tvaru na prvním snímku. Otevírá sešit z paměti, zapisuje popisek a tři hodnoty do buněk E1:E4 na prvním listu a ukládá sešit zpět do paměti ve formátu XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) nahrazuje data uložená v rámci, aby byly upravené buňky k dispozici při otevření vloženého sešitu.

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

## **Vkládání dalších typů souborů do snímků**

Můžete také vložit HTML dokumenty, PDF soubory a ZIP archivy. Tento příklad používá [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) k umístění HTML dokumentu a ZIP archivu do samostatných rámců na prvním snímku. Nastavením [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) na `True` se každý soubor zobrazí jako ikona, na kterou může uživatel dvojkliknout a otevřít v přidružené aplikaci.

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

## **Nastavení typů souborů pro vložené objekty**

Přípona v [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) popisuje formát dodaných bajtů. Pokud první tvar na prvním snímku již obsahuje ZIP archiv s nesprávnou příponou, použijte [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) k opravení jeho typu. Příklad vypíše aktuální příponu a uloží stejné bajty archivu s příponou `zip`.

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

## **Nastavení obrázků ikon a titulků pro vložené objekty**

Pro přizpůsobení ikony vloženého objektu přiřaďte obrázek ze sbírky obrázků prezentace k [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) a nastavte titulek pomocí [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Příklad používá PNG obrázek pro první tvar na prvním snímku a povoluje [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) pro zobrazení ikony a titulku.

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

## **Zabránění změně velikosti a pozice OLE objektového rámce**

Když PowerPoint obnoví náhled odkazovaného objektu, může se rámec posunout nebo změnit velikost. Nastavte [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) na `False`, aby se požadovaly ruční aktualizace pro tento odkaz. Příklad použije toto nastavení na první tvar na prvním snímku, pokud se jedná o odkazovaný OLE rámec.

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

## **Extrahování vložených souborů**

Přečtěte [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) pro extrakci původních bajtů a [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) pro pojmenování výstupu. Tento příklad prochází tvary nejvyšší úrovně na prvním snímku, přeskočí odkazované objekty a zapíše každý vložený soubor do aktuálního adresáře. Index tvarů rozlišuje soubory se stejnou příponou.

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

## **Seznam vložených a odkazovaných OLE objektů**

Vlastnost [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) určuje typ OLE objektu spojený s aplikací. Například `Word.Document.12` identifikuje dokument Word. Přípona vloženého souboru je samostatná hodnota. Samotný ProgID nemůže potvrdit formát ani platnost uložených dat.

Příklad prochází každý snímek v `sample.pptx` a následuje [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) do vnořených skupin. Pro každý [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/), vypisuje číslo snímku, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), a původní ProgID. Neznámý ProgID se zobrazí tak, jak je uložen. Prázdný ProgID nechává poslední sloupec prázdný. Příklad čte pouze metadata, bez extrakce, otevírání nebo aktivace OLE obsahu.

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

## **Často kladené otázky**

**Co se zobrazí při exportu OLE objektu do PDF nebo obrázku?**

Export zobrazí ikonu nebo náhledový obrázek, který je viditelný na snímku. Pro kontrolu vzhledu nastavte vlastní náhled před exportem. Pro zahrnutí vloženého souboru jako PDF přílohy povolte [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Tato volba je ve výchozím nastavení vypnutá. Viz [Preserve Embedded OLE Files as PDF Attachments](/slides/cs/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mohu zabránit neúmyslným změnám OLE rámce v PowerPointu?**

Použijte [shape-level locks](/slides/cs/python-net/applying-protection-to-presentation/) k omezení akcí, jako je přesunutí nebo změna velikosti rámce.

**Proč se odkazovaný Excel objekt při otevření prezentace posune nebo změní velikost?**

PowerPoint může obnovit náhled pomocí rozměrů odkázaného rozsahu listu. Pro zachování konzistentních rozměrů přizpůsobte rámec rozsahu nebo škálujte rozsah na pevný rámec a poskytněte odpovídající náhled. Viz [Working Solution for Worksheet Resizing](/slides/cs/python-net/working-solution-for-worksheet-resizing/).

**Může prezentace PPTX uložit relativní cestu pro odkazovaný OLE objekt?**

Relativní cesta je dostupná jen ve starším formátu PPT. Pro PPTX použijte úplnou cestu, ke které mají příjemci přístup, nebo soubor vložte do prezentace.