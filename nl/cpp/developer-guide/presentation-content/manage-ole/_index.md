---
title: Beheer OLE-objecten in presentaties in C++
linktitle: Beheer OLE
type: docs
weight: 40
url: /nl/cpp/manage-ole/
keywords:
- OLE-object
- Objectkoppeling en insluiting
- OLE toevoegen
- OLE insluiten
- Object toevoegen
- Object insluiten
- Bestand toevoegen
- Bestand insluiten
- Gekoppeld object
- Gekoppeld bestand
- OLE wijzigen
- OLE-pictogram
- OLE-titel
- OLE extraheren
- Object extraheren
- Bestand extraheren
- PowerPoint
- presentatie
- C++
- Aspose.Slides
description: "Bestanden insluiten, Excel-werkmappen koppelen, OLE-voorbeelden bijwerken en ingebedde bestanden extraheren uit PowerPoint-presentaties met Aspose.Slides voor C++."
---
## **Introductie**

Object Linking and Embedding (OLE) laat een PowerPoint‑dia een object bevatten dat in een andere applicatie is aangemaakt, bijvoorbeeld een grafiek uit een Excel‑werkmap. Een ingebed object slaat zijn gegevens op in de presentatie. Een gekoppeld object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud tonen. Door dubbel te klikken op het object wordt het geactiveerd voor bewerken wanneer de bijbehorende applicatie beschikbaar is. [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) vertegenwoordigt zowel ingebedde als gekoppelde objecten als een [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/).

## **OLE‑objectframes toevoegen aan dia's**

Om een Excel‑werkmap met een grafiek in te sluiten, geef je de bytes van de werkmap en de extensie `xlsx` door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de bijbehorende applicatie kan selecteren. In dit voorbeeld plaatst [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) de werkmap op de eerste dia en schaalt het frame zodat het de dia bedekt.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <drawing/size_f.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slideSize = presentation->get_SlideSize()->get_Size();
auto slide = presentation->get_Slide(0);

auto fileData = File::ReadAllBytes(u"book.xlsx");
auto dataInfo = MakeObject<OleEmbeddedDataInfo>(fileData, u"xlsx");
slide->get_Shapes()->AddOleObjectFrame(0, 0, slideSize.get_Width(), slideSize.get_Height(), dataInfo);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

### **Gekoppelde OLE‑objectframes toevoegen**

De gekoppelde overload van [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) accepteert een OLE‑klasse‑identificatie en het pad naar het bronbestand. Hier identificeert `Excel.Sheet.12` een Excel‑werkmap. Het voorbeeld plaatst een frame van 200 × 150 punt 20 punt vanaf de boven‑ en linkerranden van de eerste dia. De werkmap moet toegankelijk blijven op het opgeslagen pad zodat PowerPoint deze kan openen.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto workbookPath = Path::GetFullPath(u"book.xlsx");
slide->get_Shapes()->AddOleObjectFrame(20, 20, 200, 150, u"Excel.Sheet.12", workbookPath);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **OLE‑objectframes benaderen**

Gebruik [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) om het bestand te lezen dat in een ingebed OLE‑frame is opgeslagen. Dit voorbeeld inspecteert de eerste vorm op de eerste dia en drukt de bestandsextensie en het aantal bytes af wanneer ingebedde gegevens beschikbaar zijn.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Embedded file extension: " << data->get_EmbeddedFileExtension() << L", size: " << bytes->get_Length() << L" bytes." << std::endl;
```

### **Eigenschappen van gekoppelde OLE‑objectframes benaderen**

Voor een gekoppeld frame geeft [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) `true` terug en identificeert [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) het bronbestand. Het voorbeeld drukt het opgeslagen pad af voor de eerste vorm op de eerste dia. Een PPT‑presentatie kan ook een relatief pad opslaan in [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/), dat het voorbeeld afdrukt wanneer beschikbaar.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.ppt");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

std::wcout << L"Linked file: " << frame->get_LinkPathLong() << std::endl;
if (!String::IsNullOrEmpty(frame->get_LinkPathRelative()))
{
    std::wcout << L"Relative path: " << frame->get_LinkPathRelative() << std::endl;
}
```

## **OLE‑objectgegevens wijzigen**

{{% alert color="info" title="Opmerking" %}}
Dit voorbeeld gebruikt [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) om de ingebedde werkmap te bewerken.
{{% /alert %}}

Het voorbeeld verwacht een ingebedde XLSX‑werkmap in de eerste vorm op de eerste dia. Het opent de werkmap vanuit het geheugen, schrijft een label en drie waarden naar de cellen E1:E4 op het eerste werkblad, en slaat de werkmap weer op in het geheugen in XLSX‑formaat. [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) vervangt de gegevens die in het frame zijn opgeslagen zodat de bewerkte cellen beschikbaar zijn wanneer de ingebedde werkmap wordt geopend.

```cpp
#include "Aspose.Cells/Cell.h"
#include "Aspose.Cells/Cells.h"
#include "Aspose.Cells/Initializer.h"
#include "Aspose.Cells/OoxmlSaveOptions.h"
#include "Aspose.Cells/SaveFormat.h"
#include "Aspose.Cells/U16String.h"
#include "Aspose.Cells/Vector.h"
#include "Aspose.Cells/Workbook.h"
#include "Aspose.Cells/Worksheet.h"
#include "Aspose.Cells/WorksheetCollection.h"
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <vector>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
if (!extension.Equals(u"xlsx", StringComparison::OrdinalIgnoreCase))
{
    std::cout << "The embedded file is not an XLSX workbook." << std::endl;
    return;
}

Aspose::Cells::Startup();
{
    Aspose::Cells::Vector<uint8_t> input(bytes->data().data(), bytes->get_Length());
    Aspose::Cells::Workbook workbook(input);
    auto cells = workbook.GetWorksheets().Get(0).GetCells();
    cells.Get(0, 4).PutValue(Aspose::Cells::U16String("E"));
    cells.Get(1, 4).PutValue(12);
    cells.Get(2, 4).PutValue(14);
    cells.Get(3, 4).PutValue(15);

    Aspose::Cells::OoxmlSaveOptions options(Aspose::Cells::SaveFormat::Xlsx);
    auto output = workbook.Save(options);
    auto updatedBytes = MakeArray<uint8_t>(std::vector<uint8_t>(output.GetData(), output.GetData() + output.GetLength()));
    auto updatedData = MakeObject<OleEmbeddedDataInfo>(updatedBytes, u"xlsx");
    frame->SetEmbeddedData(updatedData);
}
Aspose::Cells::Cleanup();

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Andere bestandstypen insluiten in dia's**

Je kunt ook HTML‑documenten, PDF‑bestanden en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) om een HTML‑document en een ZIP‑archief in aparte frames op de eerste dia te plaatsen. Het aanroepen van [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) met `true` toont elk bestand als een pictogram dat de lezer door dubbel te klikken kan openen in een bijbehorende applicatie.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto htmlData = File::ReadAllBytes(u"sample.html");
auto htmlDataInfo = MakeObject<OleEmbeddedDataInfo>(htmlData, u"html");
auto htmlOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 120, 50, 50, htmlDataInfo);
htmlOleFrame->set_IsObjectIcon(true);

auto zipData = File::ReadAllBytes(u"sample.zip");
auto zipDataInfo = MakeObject<OleEmbeddedDataInfo>(zipData, u"zip");
auto zipOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 220, 50, 50, zipDataInfo);
zipOleFrame->set_IsObjectIcon(true);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Bestandstypen instellen voor ingebedde objecten**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) beschrijft het formaat van de geleverde bytes. Als de eerste vorm op de eerste dia al een ZIP‑archief bevat met een onjuiste extensie, gebruik dan [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) om het type te corrigeren. Het voorbeeld drukt de huidige extensie af en slaat dezelfde archiefbytes op met de extensie `zip`.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Current embedded file extension: " << data->get_EmbeddedFileExtension() << std::endl;
auto archiveData = MakeObject<OleEmbeddedDataInfo>(bytes, u"zip");
frame->SetEmbeddedData(archiveData);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Pictogramafbeeldingen en titels instellen voor ingebedde objecten**

Om het pictogram voor een ingebed object aan te passen, wijs je een afbeelding uit de afbeeldingscollectie van de presentatie toe aan de afbeelding die wordt geretourneerd door [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) en stel je het bijschrift in met [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en roept [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) aan met `true` om het pictogram en het bijschrift weer te geven.

```cpp
#include <DOM/IImageCollection.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IPictureFillFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlidesPicture.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto imageBytes = File::ReadAllBytes(u"image.png");
auto iconImage = presentation->get_Images()->AddImage(imageBytes);
frame->set_IsObjectIcon(true);
frame->get_SubstitutePictureFormat()->get_Picture()->set_Image(iconImage);
frame->set_SubstitutePictureTitle(u"Embedded workbook");

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Voorkomen dat een OLE‑objectframe wordt geschaald of verplaatst**

Wanneer PowerPoint een voorbeeld van een gekoppeld object ververst, kan het frame verplaatsen of van grootte veranderen. Roep [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) aan met `false` om handmatige updates voor die koppeling te vragen. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gekoppeld OLE‑frame is.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

frame->set_UpdateAutomatic(false);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Ingebedde bestanden extraheren**

Lees [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) om de oorspronkelijke bytes te extraheren en [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) om de uitvoer een naam te geven. Dit voorbeeld scant de vormen op het hoogste niveau op de eerste dia, slaat gekoppelde objecten over, en schrijft elk ingebed bestand naar de huidige map. De vormindex onderscheidt bestanden met dezelfde extensie.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/io/file.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto extracted = 0;
for (auto index = 0; index < shapes->get_Count(); ++index)
{
    auto frame = AsCast<IOleObjectFrame>(shapes->idx_get(index));
    if (!frame || frame->get_IsObjectLink())
        continue;

    auto data = frame->get_EmbeddedData();
    auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
    if (!bytes || bytes->get_Length() == 0)
    {
        std::cout << "Shape " << index << " contains no embedded file data." << std::endl;
        continue;
    }

    auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
    auto path = Path::ChangeExtension(String::Format(u"OLE_object_{0}", index), extension);
    File::WriteAllBytes(path, bytes);
    ++extracted;
}

std::cout << "Extracted " << extracted << " embedded files." << std::endl;
```

## **Lijst van ingebedde en gekoppelde OLE‑objecten**

De methode [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) identificeert het OLE‑objecttype dat aan een applicatie is gekoppeld. Bijvoorbeeld, `Word.Document.12` identificeert een Word‑document. De ingebedde bestandsextensie is een aparte waarde. De ProgID alleen kan het formaat of de geldigheid van de opgeslagen gegevens niet bevestigen.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) naar geneste groepen. Voor elke [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/) drukt het het diapositienummer, de [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/), [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) en de oorspronkelijke ProgID af. Een onbekende ProgID verschijnt zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metadata, zonder de OLE‑inhoud te extraheren, openen of activeren.

```cpp
#include <DOM/IGroupShape.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

auto reportObjects = [](const auto& self, const SharedPtr<IShapeCollection>& shapes, int slideNumber) -> void
{
    for (auto index = 0; index < shapes->get_Count(); ++index)
    {
        auto shape = shapes->idx_get(index);
        if (auto frame = AsCast<IOleObjectFrame>(shape))
        {
            std::wcout << slideNumber << L" | " << shape->get_Name() << L" | " << std::boolalpha << frame->get_IsObjectLink() << L" | " << frame->get_ObjectProgId() << std::endl;
        }
        else if (auto group = AsCast<IGroupShape>(shape))
        {
            self(self, group->get_Shapes(), slideNumber);
        }
    }
};

std::wcout << L"Slide | Shape | IsObjectLink | ObjectProgId" << std::endl;
for (auto index = 0; index < presentation->get_Slides()->get_Count(); ++index)
{
    auto slide = presentation->get_Slide(index);
    reportObjects(reportObjects, slide->get_Shapes(), slide->get_SlideNumber());
}
```

## **FAQ**

**Wat wordt er weergegeven wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**

De export toont het pictogram of voorbeeldbeeld dat op de dia zichtbaar is. Om het uiterlijk te regelen, stel je vóór het exporteren een aangepast voorbeeld in. Om het ingebedde bestand als PDF‑bijlage op te nemen, roep je [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) aan met `true`. Deze optie is standaard uitgeschakeld. Zie [Bewaar ingebedde OLE‑bestanden als PDF‑bijlagen](/slides/nl/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik per ongeluk wijzigingen aan een OLE‑frame in PowerPoint voorkomen?**

Pas [vergrendelingen op vormniveau](/slides/nl/cpp/applying-protection-to-presentation/) toe om acties zoals verplaatsen of schalen van het frame te beperken.

**Waarom verplaatst of verandert een gekoppeld Excel‑object van grootte wanneer ik de presentatie open?**

PowerPoint kan het voorbeeld verversen met de afmetingen van het gekoppelde werkbladbereik. Om de afmetingen consistent te houden, past u het frame aan op het bereik of schaalt u het bereik naar een vast frame en levert u een passend voorbeeld. Zie [Werkende oplossing voor werkbladschaling](/slides/nl/cpp/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad opslaan voor een gekoppeld OLE‑object?**

Het relatieve pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX moet u een volledig pad gebruiken dat door ontvangers toegankelijk is of het bestand in de presentatie embedden.