---
title: OLE-Objekte in Präsentationen mit .NET verwalten
linktitle: OLE verwalten
type: docs
weight: 40
url: /de/net/manage-ole/
keywords:
- OLE-Objekt
- Objektverknüpfung & Einbettung
- OLE hinzufügen
- OLE einbetten
- Objekt hinzufügen
- Objekt einbetten
- Datei hinzufügen
- Datei einbetten
- Verknüpftes Objekt
- Verknüpfte Datei
- OLE ändern
- OLE-Symbol
- OLE-Titel
- OLE extrahieren
- Objekt extrahieren
- Datei extrahieren
- PowerPoint
- Präsentation
- .NET
- C#
- Aspose.Slides
description: "Dateien einbetten, Excel-Arbeitsmappen verknüpfen, OLE-Vorschauen aktualisieren und eingebettete Dateien aus PowerPoint-Präsentationen mit Aspose.Slides für .NET extrahieren."
---
## **Einführung**

Object Linking and Embedding (OLE) ermöglicht es einer PowerPoint‑Folien, ein in einer anderen Anwendung erstelltes Objekt zu enthalten, beispielsweise ein Diagramm aus einer Excel‑Arbeitsmappe. Ein eingebettetes Objekt speichert seine Daten in der Präsentation. Ein verknüpftes Objekt verweist auf eine externe Datei.

PowerPoint kann das Objekt als Symbol anzeigen oder eine Vorschau seines Inhalts zeigen. Durch Doppelklick auf das Objekt wird es zur Bearbeitung aktiviert, sofern die zugehörige Anwendung verfügbar ist. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) stellt sowohl eingebettete als auch verknüpfte Objekte als ein [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/) dar.

## **OLE‑Objekt‑Frames zu Folien hinzufügen**

Um eine Excel‑Arbeitsmappe mit einem Diagramm einzubetten, übergeben Sie die Arbeitsmappendaten und die `xlsx`‑Erweiterung an [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). Die Erweiterung identifiziert den Dateityp, sodass PowerPoint die zugehörige Anwendung auswählen kann. In diesem Beispiel legt [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) die Arbeitsmappe auf der ersten Folie ab und passt den Frame an, sodass er die Folie ausfüllt.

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

### **Verknüpfte OLE‑Objekt‑Frames hinzufügen**

Die verknüpfte Überladung von [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) akzeptiert eine OLE‑Klassenkennung und den Pfad zur Quelldatei. Hier identifiziert `Excel.Sheet.12` eine Excel‑Arbeitsmappe. Das Beispiel platziert einen 200 × 150‑Punkt‑Frame 20 Punkte vom oberen und linken Rand der ersten Folie. Die Arbeitsmappe muss am gespeicherten Pfad weiterhin zugänglich sein, damit PowerPoint sie öffnen kann.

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

## **Zugriff auf OLE‑Objekt‑Frames**

Verwenden Sie [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/), um die in einem eingebetteten OLE‑Frame gespeicherte Datei zu lesen. Dieses Beispiel untersucht das erste Shape auf der ersten Folie und gibt die Dateierweiterung sowie die Byte‑Anzahl aus, wenn eingebettete Daten vorhanden sind.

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

### **Zugriff auf Eigenschaften verknüpfter OLE‑Objekt‑Frames**

Für einen verknüpften Frame ist [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) *true* und [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) gibt die Quelldatei an. Das Beispiel gibt den gespeicherten Pfad für das erste Shape auf der ersten Folie aus. Eine PPT‑Präsentation kann außerdem einen relativen Pfad in [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) speichern, der vom Beispiel ausgegeben wird, wenn er verfügbar ist.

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

## **OLE‑Objektdaten ändern**

{{% alert color="info" title="Note" %}}
Dieses Beispiel verwendet [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) zum Bearbeiten der eingebetteten Arbeitsmappe.
{{% /alert %}}

Das Beispiel erwartet eine eingebettete XLSX‑Arbeitsmappe im ersten Shape der ersten Folie. Es öffnet die Arbeitsmappe aus dem Speicher, schreibt eine Beschriftung und drei Werte in die Zellen E1:E4 des ersten Arbeitsblatts und speichert die Arbeitsmappe anschließend wieder im Speicher im XLSX‑Format. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) ersetzt die im Frame gespeicherten Daten, sodass die bearbeiteten Zellen beim Öffnen der eingebetteten Arbeitsmappe verfügbar sind.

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

## **Andere Dateitypen in Folien einbetten**

Sie können auch HTML‑Dokumente, PDFs und ZIP‑Archive einbetten. Dieses Beispiel verwendet [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/), um ein HTML‑Dokument und ein ZIP‑Archiv in separaten Frames auf der ersten Folie zu platzieren. Durch Setzen von [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) auf `true` wird jede Datei als Symbol angezeigt, das der Leser durch Doppelklick in der zugehörigen Anwendung öffnen kann.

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

## **Dateitypen für eingebettete Objekte festlegen**

Die Erweiterung in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) beschreibt das Format der übergebenen Bytes. Falls das erste Shape auf der ersten Folie bereits ein ZIP‑Archiv mit falscher Erweiterung enthält, verwenden Sie [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/), um den Typ zu korrigieren. Das Beispiel gibt die aktuelle Erweiterung aus und speichert dieselben Archiv‑Bytes mit der `zip`‑Erweiterung.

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

## **Symbolbilder und Beschriftungen für eingebettete Objekte festlegen**

Um das Symbol für ein eingebettetes Objekt anzupassen, weisen Sie ein Bild aus der Bildsammlung der Präsentation [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) zu und setzen die Beschriftung mit [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). Das Beispiel verwendet ein PNG‑Bild für das erste Shape auf der ersten Folie und aktiviert [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/), um das Symbol und die Beschriftung anzuzeigen.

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

## **Verhindern, dass ein OLE‑Objekt‑Frame skaliert oder verschoben wird**

Wenn PowerPoint die Vorschau eines verknüpften Objekts aktualisiert, kann der Frame sich bewegen oder seine Größe ändern. Setzen Sie [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) auf `false`, um manuelle Aktualisierungen für diesen Link anzufordern. Das Beispiel wendet diese Einstellung auf das erste Shape der ersten Folie an, wenn es sich um einen verknüpften OLE‑Frame handelt.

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

## **Eingebettete Dateien extrahieren**

Lesen Sie [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/), um die ursprünglichen Bytes zu extrahieren, und [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/), um den Ausgabedateinamen zu bestimmen. Dieses Beispiel durchsucht die obersten Shapes der ersten Folie, überspringt verknüpfte Objekte und schreibt jede eingebettete Datei in das aktuelle Verzeichnis. Der Shape‑Index unterscheidet Dateien mit derselben Erweiterung.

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

## **Eingebettete und verknüpfte OLE‑Objekte auflisten**

Die [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/)‑Eigenschaft identifiziert den OLE‑Objekttyp, der mit einer Anwendung verknüpft ist. Beispielsweise identifiziert `Word.Document.12` ein Word‑Dokument. Die Dateierweiterung des eingebetteten Objekts ist ein separater Wert. Die ProgID allein kann das Format oder die Gültigkeit der gespeicherten Daten nicht bestätigen.

Das Beispiel scannt jede Folie in `sample.pptx` und folgt [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) in verschachtelte Gruppen. Für jedes [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) gibt es die Foliennummer, den [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) und die ursprüngliche ProgID aus. Eine unbekannte ProgID wird unverändert angezeigt. Eine leere ProgID lässt die letzte Spalte leer. Das Beispiel liest nur Metadaten, ohne die OLE‑Inhalte zu extrahieren, zu öffnen oder zu aktivieren.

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

**Was wird angezeigt, wenn ich ein OLE‑Objekt in PDF oder ein Bild exportiere?**

Der Export zeigt das Symbol oder das Vorschaubild, das auf der Folie sichtbar ist. Um das Erscheinungsbild zu steuern, setzen Sie vor dem Export eine benutzerdefinierte Vorschau. Um die eingebettete Datei als PDF‑Anhang beizufügen, aktivieren Sie [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Diese Option ist standardmäßig deaktiviert. Siehe [Preserve Embedded OLE Files as PDF Attachments](/slides/de/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Wie kann ich versehentliche Änderungen an einem OLE‑Frame in PowerPoint verhindern?**

Wenden Sie [shape-level locks](/slides/de/net/applying-protection-to-presentation/) an, um Aktionen wie das Verschieben oder Skalieren des Frames zu beschränken.

**Warum verschiebt sich ein verknüpftes Excel‑Objekt oder ändert die Größe, wenn ich die Präsentation öffne?**

PowerPoint kann die Vorschau anhand der Abmessungen des verknüpften Arbeitsblattbereichs aktualisieren. Um die Abmessungen konsistent zu halten, passen Sie den Frame an den Bereich an oder skalieren Sie den Bereich auf einen festen Frame und stellen Sie eine passende Vorschau bereit. Siehe [Working Solution for Worksheet Resizing](/slides/de/net/working-solution-for-worksheet-resizing/).

**Kann eine PPTX‑Präsentation einen relativen Pfad für ein verknüpftes OLE‑Objekt speichern?**

Der relative Pfad ist nur im älteren PPT‑Format verfügbar. Für PPTX verwenden Sie einen vollständigen Pfad, auf den Empfänger zugreifen können, oder betten Sie die Datei in die Präsentation ein.