---
title: OLE‑objecten beheren in presentaties in .NET
linktitle: OLE beheren
type: docs
weight: 40
url: /nl/net/manage-ole/
keywords:
- OLE‑object
- Objectkoppeling en -invoeging
- OLE toevoegen
- OLE insluiten
- object toevoegen
- object insluiten
- bestand toevoegen
- bestand insluiten
- gekoppeld object
- gekoppeld bestand
- OLE wijzigen
- OLE‑pictogram
- OLE‑titel
- OLE extraheren
- object extraheren
- bestand extraheren
- PowerPoint
- presentatie
- .NET
- C#
- Aspose.Slides
description: "Bestanden insluiten, Excel‑werkmappen koppelen, OLE‑previews bijwerken en ingebedde bestanden extraheren uit PowerPoint‑presentaties met Aspose.Slides for .NET."
---
## **Introductie**

Object Linking and Embedding (OLE) stelt een PowerPoint‑dia in staat een object te bevatten dat in een andere toepassing is gemaakt, bijvoorbeeld een grafiek uit een Excel-werkmap. Een ingebed object slaat zijn gegevens op in de presentatie. Een gekoppeld object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud tonen. Door dubbel te klikken op het object wordt het geactiveerd voor bewerking wanneer de bijbehorende toepassing beschikbaar is. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) vertegenwoordigt zowel ingebedde als gekoppelde objecten als een [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **OLE‑objectframes aan dia's toevoegen**

Om een Excel‑werkmap met een grafiek in te sluiten, geeft u de bytes van de werkmap en de `xlsx`‑extensie door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de bijbehorende toepassing kan selecteren. In dit voorbeeld plaatst [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) de werkmap op de eerste dia en past de afmeting van het frame aan zodat het de dia bedekt.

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

### **Gekoppelde OLE‑objectframes toevoegen**

De gekoppelde overload van [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) neemt een OLE‑klasse‑identifier en het pad naar het bronbestand. Hier identificeert `Excel.Sheet.12` een Excel‑werkmap. Het voorbeeld plaatst een frame van 200 × 150 punten, 20 punten vanaf de boven‑ en linkerrand van de eerste dia. De werkmap moet toegankelijk blijven op het opgeslagen pad zodat PowerPoint deze kan openen.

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

## **Toegang tot OLE‑objectframes**

Gebruik [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) om het bestand te lezen dat is opgeslagen in een ingebed OLE‑frame. Dit voorbeeld inspecteert de eerste vorm op de eerste dia en geeft de bestandsextensie en het aantal bytes weer wanneer ingebedde gegevens beschikbaar zijn.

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

### **Eigenschappen van gekoppelde OLE‑objectframes benaderen**

Voor een gekoppeld frame is [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) waar en identificeert [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) het bronbestand. Het voorbeeld geeft het opgeslagen pad weer voor de eerste vorm op de eerste dia. Een PPT‑presentatie kan ook een relatief pad opslaan in [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), dat het voorbeeld afdrukt wanneer beschikbaar.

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

## **OLE‑objectgegevens wijzigen**

{{% alert color="info" title="Note" %}}
Dit voorbeeld gebruikt [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) om de ingebedde werkmap te bewerken.
{{% /alert %}}

Het voorbeeld verwacht een ingebedde XLSX‑werkmap in de eerste vorm op de eerste dia. Het opent de werkmap uit het geheugen, schrijft een label en drie waarden naar de cellen E1:E4 op het eerste werkblad, en slaat de werkmap terug op in het geheugen in XLSX‑formaat. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) vervangt de gegevens die in het frame zijn opgeslagen, zodat de bewerkte cellen beschikbaar zijn wanneer de ingebedde werkmap wordt geopend.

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

## **Andere bestandstypen in dia's insluiten**

U kunt ook HTML‑documenten, PDF‑bestanden en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) om een HTML‑document en een ZIP‑archief in afzonderlijke frames op de eerste dia te plaatsen. Door [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) op `true` te zetten, wordt elk bestand weergegeven als een pictogram dat de lezer kan dubbelklikken om te openen in een bijbehorende toepassing.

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

## **Bestandstypen voor ingebedde objecten instellen**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) beschrijft het formaat van de geleverde bytes. Als de eerste vorm op de eerste dia al een ZIP‑archief bevat met een onjuiste extensie, gebruik dan [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) om het type te corrigeren. Het voorbeeld drukt de huidige extensie af en slaat dezelfde archief‑bytes op met de `zip`‑extensie.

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

## **Pictogramafbeeldingen en titels voor ingebedde objecten instellen**

Om het pictogram voor een ingebed object aan te passen, kent u een afbeelding uit de afbeeldingscollectie van de presentatie toe aan [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) en stelt u het bijschrift in met [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en schakelt [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) in om het pictogram en het bijschrift weer te geven.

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

## **Voorkom dat een OLE‑objectframe wordt vergroot of verplaatst**

Wanneer PowerPoint het voorbeeld van een gekoppeld object vernieuwt, kan het frame zich verplaatsen of van grootte veranderen. Zet [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) op `false` om handmatige updates voor die koppeling te verzoeken. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gekoppeld OLE‑frame is.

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

## **Ingebedde bestanden extraheren**

Lees [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) om de oorspronkelijke bytes te extraheren en [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) om de uitvoer te benoemen. Dit voorbeeld scant de vormen op het hoogste niveau op de eerste dia, slaat gekoppelde objecten over en schrijft elk ingebed bestand weg naar de huidige map. De vorm‑index onderscheidt bestanden met dezelfde extensie.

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

## **Lijst van ingebedde en gekoppelde OLE‑objecten**

De eigenschap [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) identificeert het OLE‑objecttype dat met een toepassing is geassocieerd. Bijvoorbeeld, `Word.Document.12` identificeert een Word‑document. De extensie van het ingebedde bestand is een afzonderlijke waarde. De ProgID op zich kan het formaat of de geldigheid van de opgeslagen gegevens niet bevestigen.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) naar geneste groepen. Voor elke [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), drukt het het slidennummer, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), en de oorspronkelijke ProgID af. Een onbekende ProgID wordt getoond zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metadata, zonder de OLE‑inhoud te extraheren, te openen of te activeren.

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

**Wat verschijnt er wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**

De export toont het pictogram of de voorbeeldafbeelding die op de dia zichtbaar is. Om het uiterlijk te regelen, stelt u vóór het exporteren een aangepaste preview in. Om het ingebedde bestand als PDF‑bijlage op te nemen, schakelt u [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) in. Deze optie is standaard uitgeschakeld. Zie [Preserve Embedded OLE Files as PDF Attachments](/slides/nl/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik per ongeluk wijzigen van een OLE‑frame in PowerPoint voorkomen?**

Pas [shape-level locks](/slides/nl/net/applying-protection-to-presentation/) toe om bewerkingen zoals het verplaatsen of vergroten/verkleinen van het frame te beperken.

**Waarom verschuift of verandert een gekoppeld Excel‑object van grootte wanneer ik de presentatie open?**

PowerPoint kan de preview vernieuwen met behulp van de afmetingen van het gekoppelde werkbladbereik. Om de afmetingen consistent te houden, past u het frame aan het bereik aan of schaalt u het bereik naar een vast frame en levert u een bijpassende preview. Zie [Working Solution for Worksheet Resizing](/slides/nl/net/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad voor een gekoppeld OLE‑object opslaan?**

Het relatieve pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX dient u een volledig pad te gebruiken dat ontvangers kunnen bereiken of het bestand in de presentatie in te sluiten.