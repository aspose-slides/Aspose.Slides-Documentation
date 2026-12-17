---
title: Manage Existing OLE Objects in Presentations in .NET
linktitle: Manage Existing OLE Objects
type: docs
weight: 20
url: /net/manage-existing-ole-objects/
keywords:
- OLE object
- embedded file
- linked object
- link path
- update OLE data
- extract embedded files
- list OLE objects
- ProgID
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Use Aspose.Slides for .NET to inspect OLE objects in PowerPoint, read link paths, update embedded workbooks, extract files, and list objects by ProgID."
---

## **Overview**

An embedded OLE object stores a file in the presentation. A linked OLE object stores a path to an external file. To find out which objects a presentation contains and where they appear, [list the OLE objects](#list-embedded-and-linked-ole-objects) before editing or extracting files.

To create a sample presentation, follow the steps in [Add and Configure OLE Objects](/slides/net/add-ole-objects/).

## **Access OLE Object Frames**

Use [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) to read the file stored in an embedded OLE frame. This example inspects the first shape on the first slide and prints the file extension and byte count when embedded data is available.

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

### **Access Linked OLE Object Frame Properties**

For a linked frame, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) is true and [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) identifies the source file. The example prints the stored path for the first shape on the first slide. A PPT presentation can also store a relative path in [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), which the example prints when available.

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

## **Change OLE Object Data**

{{% alert color="info" title="Note" %}}

This example uses [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) to edit the embedded workbook.

{{% /alert %}}

The example expects an embedded XLSX workbook in the first shape on the first slide. It opens the workbook from memory, writes a label and three values to cells E1:E4 on the first worksheet, and saves the workbook back to memory in XLSX format. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) replaces the data stored in the frame so the edited cells are available when the embedded workbook is opened.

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

## **Extract Embedded Files**

Read [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) to extract the original bytes and [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) to name the output. This example scans the top-level shapes on the first slide, skips linked objects, and writes each embedded file to the current directory. The shape index distinguishes files with the same extension.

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

## **List Embedded and Linked OLE Objects**

The [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) property identifies the OLE object type associated with an application. For example, `Word.Document.12` identifies a Word document. The embedded file extension is a separate value. The ProgID alone cannot confirm the format or validity of the stored data.

The example scans every slide in `sample.pptx` and follows [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) into nested groups. For each [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), it prints the slide number, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), and the original ProgID. An unfamiliar ProgID appears as stored. An empty ProgID leaves the last column blank. The example reads only metadata, without extracting, opening, or activating the OLE content.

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

**Can a PPTX presentation store a relative path for a linked OLE object?**

The relative path is available only in the older PPT format. For PPTX, use a full path that recipients can access or embed the file in the presentation.
