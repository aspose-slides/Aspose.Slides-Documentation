---
title: Gestire gli oggetti OLE nelle presentazioni in .NET
linktitle: Gestire OLE
type: docs
weight: 40
url: /it/net/manage-ole/
keywords:
- oggetto OLE
- Collegamento e incorporamento di oggetti
- aggiungi OLE
- incorpora OLE
- aggiungi oggetto
- incorpora oggetto
- aggiungi file
- incorpora file
- oggetto collegato
- file collegato
- modifica OLE
- icona OLE
- titolo OLE
- estrai OLE
- estrai oggetto
- estrai file
- PowerPoint
- presentazione
- .NET
- C#
- Aspose.Slides
description: "Incorpora file, collega cartelle di lavoro Excel, aggiorna le anteprime OLE e estrai i file incorporati dalle presentazioni PowerPoint con Aspose.Slides per .NET."
---
## **Introduzione**

Object Linking and Embedding (OLE) consente a una diapositiva PowerPoint di contenere un oggetto creato in un'altra applicazione, ad esempio un grafico da una cartella di lavoro Excel. Un oggetto incorporato memorizza i suoi dati nella presentazione. Un oggetto collegato fa riferimento a un file esterno.

PowerPoint può visualizzare l'oggetto come icona o mostrare un'anteprima del suo contenuto. Un doppio clic sull'oggetto lo attiva per la modifica quando l'applicazione associata è disponibile. [Aspose.Slides per .NET](https://products.aspose.com/slides/net/) rappresenta sia gli oggetti incorporati che quelli collegati come un [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Aggiungere frame OLE alle diapositive**

Per incorporare una cartella di lavoro Excel con un grafico, passare i byte della cartella di lavoro e l'estensione `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). L'estensione identifica il tipo di file in modo che PowerPoint possa selezionare l'applicazione associata. In questo esempio, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) posiziona la cartella di lavoro sulla prima diapositiva e dimensiona il frame per coprire la diapositiva.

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

### **Aggiungere frame OLE collegati**

Il sovraccarico collegato di [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) accetta un identificatore di classe OLE e il percorso del file di origine. Qui, `Excel.Sheet.12` identifica una cartella di lavoro Excel. L'esempio posiziona un frame di 200 × 150 punti a 20 punti dal bordo superiore e sinistro della prima diapositiva. La cartella di lavoro deve rimanere accessibile al percorso memorizzato affinché PowerPoint possa aprirla.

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

## **Accedere ai frame OLE**

Usa [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) per leggere il file memorizzato in un frame OLE incorporato. Questo esempio esamina la prima forma nella prima diapositiva e stampa l'estensione del file e il conteggio dei byte quando i dati incorporati sono disponibili.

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

### **Accedere alle proprietà del frame OLE collegato**

Per un frame collegato, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) è true e [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) identifica il file di origine. L'esempio stampa il percorso memorizzato per la prima forma nella prima diapositiva. Una presentazione PPT può anche memorizzare un percorso relativo in [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), che l'esempio stampa quando disponibile.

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

## **Modificare i dati dell'oggetto OLE**

{{% alert color="info" title="Note" %}}
Questo esempio utilizza [Aspose.Cells per .NET](https://docs.aspose.com/cells/net/) per modificare la cartella di lavoro incorporata.
{{% /alert %}}

L'esempio si aspetta una cartella di lavoro XLSX incorporata nella prima forma sulla prima diapositiva. Apre la cartella di lavoro dalla memoria, scrive un'etichetta e tre valori nelle celle E1:E4 del primo foglio di lavoro, e salva la cartella di lavoro nuovamente in memoria in formato XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) sostituisce i dati memorizzati nel frame in modo che le celle modificate siano disponibili quando la cartella di lavoro incorporata viene aperta.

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

## **Incorporare altri tipi di file nelle diapositive**

È possibile incorporare anche documenti HTML, PDF e archivi ZIP. Questo esempio utilizza [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) per posizionare un documento HTML e un archivio ZIP in frame separati sulla prima diapositiva. Impostando [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) su `true` si visualizza ogni file come icona che il lettore può fare doppio clic per aprire nell'applicazione associata.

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

## **Impostare i tipi di file per gli oggetti incorporati**

L'estensione in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) descrive il formato dei byte forniti. Se la prima forma nella prima diapositiva contiene già un archivio ZIP con un'estensione errata, usa [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) per correggere il suo tipo. L'esempio stampa l'estensione corrente e salva gli stessi byte dell'archivio con l'estensione `zip`.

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

## **Impostare immagini icona e titoli per gli oggetti incorporati**

Per personalizzare l'icona di un oggetto incorporato, assegna un'immagine dalla raccolta di immagini della presentazione a [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) e imposta la didascalia con [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). L'esempio utilizza un'immagine PNG per la prima forma nella prima diapositiva e abilita [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) per visualizzare l'icona e la didascalia.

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

## **Impedire il ridimensionamento e lo spostamento di un frame OLE**

Quando PowerPoint aggiorna l'anteprima di un oggetto collegato, il frame può spostarsi o cambiare dimensione. Imposta [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) su `false` per richiedere aggiornamenti manuali per quel collegamento. L'esempio applica questa impostazione alla prima forma nella prima diapositiva quando è un frame OLE collegato.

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

## **Estrarre file incorporati**

Leggi [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) per estrarre i byte originali e [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) per nominare l'output. Questo esempio scansiona le forme di livello superiore nella prima diapositiva, ignora gli oggetti collegati e scrive ogni file incorporato nella directory corrente. L'indice della forma distingue i file con la stessa estensione.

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

## **Elencare gli oggetti OLE incorporati e collegati**

La proprietà [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) identifica il tipo di oggetto OLE associato a un'applicazione. Per esempio, `Word.Document.12` identifica un documento Word. L'estensione del file incorporato è un valore separato. Il ProgID da solo non può confermare il formato o la validità dei dati memorizzati.

L'esempio scansiona ogni diapositiva in `sample.pptx` e segue [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) nei gruppi nidificati. Per ogni [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), stampa il numero della diapositiva, il [nome della forma](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), e il ProgID originale. Un ProgID sconosciuto appare così com'è memorizzato. Un ProgID vuoto lascia vuota l'ultima colonna. L'esempio legge solo i metadati, senza estrarre, aprire o attivare il contenuto OLE.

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

**Cosa appare quando esporti un oggetto OLE in PDF o in un'immagine?**

L'esportazione mostra l'icona o l'immagine di anteprima visibile sulla diapositiva. Per controllarne l'aspetto, imposta un'anteprima personalizzata prima dell'esportazione. Per includere il file incorporato come allegato PDF, abilita [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Questa opzione è disabilitata per impostazione predefinita. Vedi [Preserve Embedded OLE Files as PDF Attachments](/slides/it/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Come posso impedire modifiche accidentali a un frame OLE in PowerPoint?**

Applica [blocchi a livello di forma](/slides/it/net/applying-protection-to-presentation/) per limitare azioni come spostare o ridimensionare il frame.

**Perché un oggetto Excel collegato si sposta o cambia dimensione quando apro la presentazione?**

PowerPoint potrebbe aggiornare l'anteprima usando le dimensioni dell'intervallo di foglio di lavoro collegato. Per mantenere le dimensioni coerenti, adatta il frame all'intervallo o scala l'intervallo a un frame fisso e fornisci un'anteprima corrispondente. Vedi [Working Solution for Worksheet Resizing](/slides/it/net/working-solution-for-worksheet-resizing/).

**Una presentazione PPTX può memorizzare un percorso relativo per un oggetto OLE collegato?**

Il percorso relativo è disponibile solo nel formato PPT più vecchio. Per PPTX, utilizza un percorso completo a cui i destinatari possono accedere o incorpora il file nella presentazione.