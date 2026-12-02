---
title: OLE objektumok kezelése prezentációkban .NET környezetben
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/net/manage-ole/
keywords:
- OLE objektum
- Objektumkapcsolás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- Objektum hozzáadása
- Objektum beágyazása
- Fájl hozzáadása
- Fájl beágyazása
- Hivatkozott objektum
- Hivatkozott fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- Objektum kinyerése
- Fájl kinyerése
- PowerPoint
- Prezentáció
- .NET
- C#
- Aspose.Slides
description: "Fájlok beágyazása, Excel munkafüzetek hivatkozása, OLE előnézetek frissítése, valamint beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for .NET segítségével."
---
## **Bevezetés**

Az Object Linking and Embedding (OLE) lehetővé teszi, hogy egy PowerPoint-diára egy másik alkalmazásban létrehozott objektum, például egy Excel-munkafüzetből származó diagram kerüljön. A beágyazott objektum az adatokat a prezentációban tárolja. A hivatkozott objektum egy külső fájlra mutat.

A PowerPoint megjelenítheti az objektumot ikonjként, vagy megmutathatja annak tartalmának előnézetét. Az objektum duplakattintása aktiválja a szerkesztést, ha a kapcsolódó alkalmazás elérhető. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) represents both embedded and linked objects as an [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **OLE objektumkeretek hozzáadása a diákhoz**

Egy diagramot tartalmazó Excel-munkafüzet beágyazásához adja át a munkafüzet bájtjait és az `xlsx` kiterjesztést a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). A kiterjesztés azonosítja a fájltípust, így a PowerPoint kiválaszthatja a kapcsolódó alkalmazást. Ebben a példában az [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) a munkafüzetet az első diára helyezi, és a keretet úgy méretezi, hogy lefedje a diát.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];
var slideSize = presentation.SlideSize.Size;

var bytes = File.ReadAllBytes("book.xlsx");
var data = new OleEmbeddedDataInfo(bytes, "xlsx");
slide.Shapes.AddOleObjectFrame(0, 0, slideSize.Width, slideSize.Height, data);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

### **Hivatkozott OLE objektumkeretek hozzáadása**

A [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) hivatkozott túlterhelése egy OLE osztályazonosítót és a forrásfájl útvonalát veszi. Itt az `Excel.Sheet.12` egy Excel-munkafüzetet azonosít. A példa egy 200 × 150 pont méretű keretet helyez el, amely 20 pont távolságra van a felső és bal oldalról az első dián. A munkafüzetnek a tárolt útvonalon elérhetőnek kell maradnia, hogy a PowerPoint meg tudja nyitni.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var workbookPath = Path.GetFullPath("book.xlsx");
slide.Shapes.AddOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **OLE objektumkeretek elérése**

Használja a [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) metódust a beágyazott OLE keretben tárolt fájl beolvasásához. Ez a példa az első dián lévő első alakzatot vizsgálja, és kiírja a fájl kiterjesztését és a bájtok számát, ha beágyazott adat elérhető.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Embedded file extension: {data.EmbeddedFileExtension}, size: {bytes.Length} bytes.");
```

### **Hivatkozott OLE objektumkeret tulajdonságainak elérése**

Egy hivatkozott keret esetén a [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) értéke igaz, és a [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) azonosítja a forrásfájlt. A példa kiírja az első dián lévő első alakzat tárolt útvonalát. Egy PPT prezentáció relatív útvonalat is tárolhat a [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) mezőben, amelyet a példa kiír, ha elérhető.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.ppt");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

Console.WriteLine($"Linked file: {frame.LinkPathLong}");
if (!string.IsNullOrEmpty(frame.LinkPathRelative))
{
    Console.WriteLine($"Relative path: {frame.LinkPathRelative}");
}
```

## **OLE objektum adatok módosítása**

{{% alert color="info" title="Note" %}}
Ez a példa a [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) használja a beágyazott munkafüzet szerkesztéséhez.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dián lévő első alakzatban. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír az E1:E4 cellákba az első munkalapon, majd visszaírja a munkafüzetet memóriába XLSX formátumban. A [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) felülírja a keretben tárolt adatokat, így a szerkesztett cellák elérhetők a beágyazott munkafüzet megnyitásakor.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

if (!string.Equals(data.EmbeddedFileExtension?.TrimStart('.'), "xlsx", StringComparison.OrdinalIgnoreCase))
{
    Console.WriteLine("The embedded file is not an XLSX workbook.");
    return;
}

using var input = new MemoryStream(bytes);
using var workbook = new Aspose.Cells.Workbook(input);
var cells = workbook.Worksheets[0].Cells;
cells["E1"].PutValue("E");
cells["E2"].PutValue(12);
cells["E3"].PutValue(14);
cells["E4"].PutValue(15);

using var output = new MemoryStream();
workbook.Save(output, Aspose.Cells.SaveFormat.Xlsx);
var updatedBytes = output.ToArray();
var updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
frame.SetEmbeddedData(updatedData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Más fájltípusok beágyazása a diákba**

HTML dokumentumokat, PDF-eket és ZIP-archívumokat is be lehet ágyazni. Ez a példa a [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) használatával egy HTML dokumentumot és egy ZIP archívumot helyez el külön keretekben az első dián. Az [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) `true` értékre állítása minden fájlt ikonjává alakít, amelyre a felhasználó duplán kattintva megnyithatja a kapcsolódó alkalmazásban.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var htmlBytes = File.ReadAllBytes("sample.html");
var htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
var htmlFrame = slide.Shapes.AddOleObjectFrame(150, 120, 50, 50, htmlData);
htmlFrame.IsObjectIcon = true;

var zipBytes = File.ReadAllBytes("sample.zip");
var zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
var zipFrame = slide.Shapes.AddOleObjectFrame(150, 220, 50, 50, zipData);
zipFrame.IsObjectIcon = true;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Beágyazott objektumok fájltípusainak beállítása**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) kiterjesztése leírja a megadott bájtok formátumát. Ha az első dián lévő első alakzat már tartalmaz egy ZIP archívumot helytelen kiterjesztéssel, használja a [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) metódust a típus javításához. A példa kiírja a jelenlegi kiterjesztést, és ugyanazt az archívumot a `zip` kiterjesztéssel menti.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Current embedded file extension: {data.EmbeddedFileExtension}");
var archiveData = new OleEmbeddedDataInfo(bytes, "zip");
frame.SetEmbeddedData(archiveData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Beágyazott objektumok ikonjainak és címeinek beállítása**

A beágyazott objektum ikonjának testreszabásához rendelje a prezentáció képgyűjteményéből egy képet a [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) attribútumhoz, és állítsa be a feliratot a [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) segítségével. A példa egy PNG képet használ az első dián lévő első alakzathoz, és engedélyezi az [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) beállítást az ikon és felirat megjelenítéséhez.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var imageBytes = File.ReadAllBytes("image.png");
var iconImage = presentation.Images.AddImage(imageBytes);
frame.IsObjectIcon = true;
frame.SubstitutePictureFormat.Picture.Image = iconImage;
frame.SubstitutePictureTitle = "Embedded workbook";

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Megakadályozni, hogy egy OLE objektumkeret átméreteződjön vagy áthelyeződjön**

Amikor a PowerPoint frissíti egy hivatkozott objektum előnézetét, a keret elmozdulhat vagy mérete megváltozhat. Állítsa az [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) értékét `false`-ra, hogy manuális frissítést kérjen az adott hivatkozáshoz. A példa ezt a beállítást alkalmazza az első dián lévő első alakzatra, ha az egy hivatkozott OLE keret.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

frame.UpdateAutomatic = false;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Beágyazott fájlok kinyerése**

Olvassa a [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) adatot az eredeti bájtok kinyeréséhez, és a [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) értékét a kimenet nevének meghatározásához. Ez a példa az első dián lévő felső szintű alakzatokat vizsgálja, kihagyja a hivatkozott objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat-index megkülönbözteti a ugyanazzal a kiterjesztéssel rendelkező fájlokat.

```csharp
using System;
using System.IO;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

var extracted = 0;
for (var index = 0; index < shapes.Count; index++)
{
    if (shapes[index] is not IOleObjectFrame frame || frame.IsObjectLink)
        continue;

    var data = frame.EmbeddedData;
    if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
    {
        Console.WriteLine($"Shape {index} contains no embedded file data.");
        continue;
    }

    var extension = data.EmbeddedFileExtension?.TrimStart('.');
    var path = Path.ChangeExtension($"OLE_object_{index}", extension);
    File.WriteAllBytes(path, bytes);
    extracted++;
}

Console.WriteLine($"Extracted {extracted} embedded files.");
```

## **Beágyazott és hivatkozott OLE objektumok felsorolása**

Az [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) tulajdonság meghatározza az alkalmazáshoz kapcsolódó OLE objektum típusát. Például a `Word.Document.12` egy Word dokumentumot azonosít. A beágyazott fájl kiterjesztése külön érték. A ProgID önmagában nem erősítheti meg a tárolt adat formátumát vagy érvényességét.

A példa a `sample.pptx` minden diáját átvizsgálja, és a [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) segítségével bejárja a beágyazott csoportokat. Minden [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) esetén kiírja a dia számát, a [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/) értékét, az [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) állapotát és az eredeti ProgID-t. Egy ismeretlen ProgID úgy jelenik meg, ahogy tárolva van. Egy üres ProgID az utolsó oszlopot üresen hagyja. A példa csak a metaadatokat olvassa, nem vonja ki, nyitja meg vagy aktiválja az OLE tartalmat.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");

Console.WriteLine("Slide | Shape | IsObjectLink | ObjectProgId");
foreach (var slide in presentation.Slides)
{
    ReportObjects(slide.Shapes, slide.SlideNumber);
}

static void ReportObjects(IShapeCollection shapes, int slideNumber)
{
    foreach (var shape in shapes)
    {
        if (shape is IOleObjectFrame frame)
        {
            Console.WriteLine($"{slideNumber} | {shape.Name} | {frame.IsObjectLink} | {frame.ObjectProgId}");
        }
        else if (shape is IGroupShape group)
        {
            ReportObjects(group.Shapes, slideNumber);
        }
    }
}
```

## **FAQ**

**Mi jelenik meg, amikor egy OLE objektumot PDF‑re vagy képre exportálok?**

Az export a dián látható ikont vagy előnézeti képet jeleníti meg. A megjelenés szabályozásához állítson be egy egyéni előnézetet exportálás előtt. A beágyazott fájl PDF‑mellékletként való belefoglalásához engedélyezze a [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) lehetőséget. Ez az opció alapértelmezés szerint le van tiltva. Lásd a [Beágyazott OLE fájlok megőrzése PDF mellékletként](/slides/hu/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) oldalt.

**Hogyan akadályozhatom meg a véletlen módosításokat egy OLE kereten a PowerPointban?**

Alkalmazzon [alakzatszintű zárolásokat](/slides/hu/net/applying-protection-to-presentation/), hogy korlátozza a keret mozgásával vagy átméretezésével kapcsolatos műveleteket.

**Miért mozdul el vagy változik mérete egy hivatkozott Excel objektumnak, amikor megnyitom a prezentációt?**

A PowerPoint frissítheti az előnézetet a hivatkozott munkalap tartomány méretei alapján. A méretek állandó megtartásához igazítsa a keretet a tartományhoz, vagy skálázza a tartományt egy rögzített kerethez, és biztosítson megfelelő előnézetet. Lásd a [Működő megoldás a munkalap átméretezésére](/slides/hu/net/working-solution-for-worksheet-resizing/) oldalt.

**Tárolhat-e egy PPTX prezentáció relatív útvonalat egy hivatkozott OLE objektum számára?**

A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén használjon teljes útvonalat, amelyet a címzettek elérnek, vagy ágyazza be a fájlt a prezentációba.