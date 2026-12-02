---
title: OLE objektumok kezelése prezentációkban C++-ban
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/cpp/manage-ole/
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
- C++
- Aspose.Slides
description: "Fájlok beágyazása, Excel-munkafüzetek hivatkozása, OLE előnézetek frissítése, és beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for C++ segítségével."
---
## **Bevezetés**

Az Objektumkapcsolás és beágyazás (OLE) lehetővé teszi, hogy egy PowerPoint-dia olyan objektumot tartalmazzon, amelyet egy másik alkalmazásban hoztak létre, például egy Excel-munkafüzetből származó diagramot. A beágyazott objektum az adatokat a prezentációban tárolja. A hivatkozott objektum egy külső fájlra mutat.

A PowerPoint megjelenítheti az objektumot ikonként, vagy megmutathatja annak tartalmának előnézetét. Az objektumra duplán kattintva szerkeszthetővé válik, ha a társított alkalmazás elérhető. Az [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) a beágyazott és a hivatkozott objektumokat is egy [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/) formájában képviseli.

## **OLE objektumkeretek hozzáadása diákhoz**

Egy diagrammal rendelkező Excel-munkafüzet beágyazásához adja át a munkafüzet bájtjait és az `xlsx` kiterjesztést az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) metódusnak. A kiterjesztés azonosítja a fájltípust, hogy a PowerPoint kiválaszthassa a megfelelő alkalmazást. Ebben a példában az [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) a munkafüzetet az első diára helyezi, és a keretet úgy méretezi, hogy az átfedje a diát.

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

### **Hivatkozott OLE objektumkeretek hozzáadása**

A [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) hivatkozott változata egy OLE osztályazonosítót és a forrásfájl elérési útját veszi át. Itt a `Excel.Sheet.12` egy Excel-munkafüzetet azonosít. A példa egy 200 × 150-pontos keretet helyez el, amely 20 pont távolságra van a felső és bal szélétől az első diához. A munkafüzettel elérhetőnek kell maradnia a tárolt útvonalon ahhoz, hogy a PowerPoint megnyithassa.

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

## **OLE objektumkeretek elérése**

A [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) használatával elolvashatja egy beágyazott OLE keretben tárolt fájlt. Ez a példa az első dia első alakzatát vizsgálja, és kiírja a fájl kiterjesztését és a bájtok számát, ha beágyazott adat érhető el.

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

### **Hivatkozott OLE objektumkeret tulajdonságainak elérése**

Egy hivatkozott keret esetén a [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) `true` értéket ad vissza, és a [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) azonosítja a forrásfájlt. A példa kiírja az első dia első alakzatához tárolt útvonalat. Egy PPT-prezentáció tárolhat relatív útvonalat is a [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/) segítségével, amelyet a példa elérhető esetén kiír.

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

## **OLE objektum adatok módosítása**

{{% alert color="info" title="Note" %}}
Ez a példa a [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) használatával szerkeszti a beágyazott munkafüzetet.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dia első alakzatában. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír az E1:E4 cellákba az első munkalapon, majd a munkafüzetet visszaírja a memóriába XLSX formátumban. A [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) lecseréli a keretben tárolt adatokat, így a szerkesztett cellák elérhetők a beágyazott munkafüzet megnyitásakor.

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

## **Más fájltípusok beágyazása diákba**

HTML-dokumentumokat, PDF-eket és ZIP-archívumokat is beágyazhat. Ez a példa a [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) használatával egy HTML-dokumentumot és egy ZIP-archívumot helyez el külön keretekben az első diához. A [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) `true` értékkel való meghívása minden fájlt ikonként jelenít meg, amelyre a néző duplán kattintva megnyithatja a társított alkalmazásban.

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

## **Beágyazott objektumok fájltípusainak beállítása**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) kiterjesztése leírja a megadott bájtok formátumát. Ha az első dia első alakzata már egy ZIP-archívumot tartalmaz rossz kiterjesztéssel, a [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) használatával javítható a típus. A példa kiírja a jelenlegi kiterjesztést, és ugyanazt az archívumot a `zip` kiterjesztéssel menti.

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

## **Ikonképek és címek beállítása beágyazott objektumokhoz**

Az beágyazott objektum ikonjának testreszabásához rendelje hozzá a prezentáció képgyűjteményéből származó képet a [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) által visszaadott formátumú képre, és állítsa be a feliratot a [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/) segítségével. A példa egy PNG képet használ az első dia első alakzatához, és a [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) `true` értékkel hívja meg az ikon és felirat megjelenítéséhez.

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

## **Megakadályozni, hogy egy OLE keret méreteződjön vagy áthelyeződjön**

Amikor a PowerPoint frissíti egy hivatkozott objektum előnézetét, a keret elmozdulhat vagy mérete megváltozhat. A [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) `false` értékkel való meghívása manuális frissítést kér az adott hivatkozáshoz. A példa ezt a beállítást alkalmazza az első dia első alakzatára, ha az egy hivatkozott OLE keret.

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

## **Beágyazott fájlok kinyerése**

A [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) segítségével olvassa ki az eredeti bájtokat, a [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) pedig a kimenet nevét adja meg. Ez a példa az első dia felső szintű alakzatait vizsgálja, kihagyja a hivatkozott objektumokat, és minden beágyazott fájlt az aktuális könyvtárba ír. Az alakzat indexe megkülönbözteti a ugyanazt a kiterjesztést használó fájlokat.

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

## **Beágyazott és hivatkozott OLE objektumok listázása**

A [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) metódus meghatározza az OLE objektum típusát, amely egy alkalmazáshoz kapcsolódik. Például a `Word.Document.12` egy Word dokumentumot azonosít. A beágyazott fájl kiterjesztése külön érték. A ProgID önmagában nem tudja megerősíteni a formátumot vagy a tárolt adatok érvényességét.

A példa minden diát átvizsgál a `sample.pptx` fájlban, és a [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) segítségével belép a beágyazott csoportokba. Minden egyes [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/) esetén kiírja a dia számát, a [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/) nevét, a [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) értékét és az eredeti ProgID-t. A nem ismert ProgID úgy jelenik meg, ahogy tárolva van. Egy üres ProgID az utolsó oszlopot üresen hagyja. A példa csak a metaadatokat olvassa, anélkül, hogy kinyerné, megnyitná vagy aktiválná az OLE tartalmat.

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

**Mi jelenik meg, ha egy OLE objektumot PDF-be vagy képre exportálok?**

Az exportálás az ikon vagy a dián látható előnézeti képet jeleníti meg. A megjelenés szabályozásához exportálás előtt állítson be egy egyéni előnézetet. A beágyazott fájl PDF-mellékletként való felvételéhez hívja meg a [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) `true` értékével. Ez a beállítás alapértelmezés szerint le van tiltva. Lásd a [Preserve Embedded OLE Files as PDF Attachments](/slides/hu/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) oldalt.

**Hogyan akadályozhatom meg a véletlen módosításokat egy OLE kereten PowerPointban?**

Alkalmazzon [shape-level locks](/slides/hu/cpp/applying-protection-to-presentation/) szintű zárolásokat a keret mozgatására vagy átméretezésére vonatkozó műveletek korlátozásához.

**Miért mozdul el vagy változik mérete egy hivatkozott Excel objektumnak, amikor megnyitom a prezentációt?**

A PowerPoint a hivatkozott munkalap tartomány méreteivel frissítheti az előnézetet. A méretek állandóságáért a keretet illessze a tartományra, vagy méretezze át a tartományt egy rögzített keretre, és biztosítson megfelelő előnézetet. Lásd a [Working Solution for Worksheet Resizing](/slides/hu/cpp/working-solution-for-worksheet-resizing/) oldalt.

**Tárolhat egy PPTX prezentáció relatív útvonalat a hivatkozott OLE objektumhoz?**

A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén használjon teljes útvonalat, amely a címzettek számára elérhető, vagy ágyazza be a fájlt a prezentációba.