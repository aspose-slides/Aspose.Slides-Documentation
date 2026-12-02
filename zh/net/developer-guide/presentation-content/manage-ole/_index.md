---
title: 在 .NET 中管理演示文稿的 OLE 对象
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh/net/manage-ole/
keywords:
- OLE 对象
- 对象链接与嵌入
- 添加 OLE
- 嵌入 OLE
- 添加对象
- 嵌入对象
- 添加文件
- 嵌入文件
- 链接对象
- 链接文件
- 更改 OLE
- OLE 图标
- OLE 标题
- 提取 OLE
- 提取对象
- 提取文件
- PowerPoint
- 演示文稿
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 在 PowerPoint 演示文稿中嵌入文件、链接 Excel 工作簿、更新 OLE 预览并提取嵌入的文件。"
---
## **介绍**

对象链接与嵌入 (OLE) 允许 PowerPoint 幻灯片包含在其他应用程序中创建的对象，例如来自 Excel 工作簿的图表。嵌入的对象将其数据存储在演示文稿中。链接的对象引用外部文件。

PowerPoint 可以将对象显示为图标或显示其内容的预览。双击对象时，如果关联的应用程序可用，则会激活它进行编辑。[Aspose.Slides for .NET](https://products.aspose.com/slides/net/) 将嵌入和链接的对象都表示为 [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/)。

## **向幻灯片添加 OLE 对象帧**

要嵌入带有图表的 Excel 工作簿，请将工作簿字节和 `xlsx` 扩展名传递给 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/)。该扩展名标识文件类型，以便 PowerPoint 能够选择关联的应用程序。在本示例中，[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) 将工作簿放置在第一张幻灯片上，并将帧的大小设置为覆盖整张幻灯片。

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

### **添加链接的 OLE 对象帧**

[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) 的链接重载接受 OLE 类标识符和源文件路径。这里，`Excel.Sheet.12` 标识 Excel 工作簿。示例在第一张幻灯片上放置一个 200 × 150 点的帧，距顶部和左侧边缘各 20 点。PowerPoint 要打开工作簿，必须保持该路径可访问。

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

## **访问 OLE 对象帧**

使用 [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) 读取嵌入式 OLE 帧中存储的文件。此示例检查第一张幻灯片上的第一个形状，并在嵌入数据可用时打印文件扩展名和字节计数。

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

### **访问链接的 OLE 对象帧属性**

对于链接帧，[IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) 为 true，且 [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) 标识源文件。示例打印第一张幻灯片上第一个形状的存储路径。PPT 演示文稿还可以在 [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) 中存储相对路径，示例在可用时打印该路径。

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

## **更改 OLE 对象数据**

{{% alert color="info" title="Note" %}}
此示例使用 [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) 来编辑嵌入的工作簿。
{{% /alert %}}

示例期望在第一张幻灯片的第一个形状中有一个嵌入的 XLSX 工作簿。它从内存中打开工作簿，在第一个工作表的单元格 E1:E4 中写入标签和三个值，并以 XLSX 格式将工作簿保存回内存。[SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) 替换帧中存储的数据，以便在打开嵌入的工作簿时能够使用已编辑的单元格。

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

## **在幻灯片中嵌入其他文件类型**

您还可以嵌入 HTML 文档、PDF 和 ZIP 压缩包。此示例使用 [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) 在第一张幻灯片上将 HTML 文档和 ZIP 压缩包放置在不同的帧中。将 [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) 设置为 `true` 会将每个文件显示为图标，读者可以双击打开关联的应用程序。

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

## **设置嵌入对象的文件类型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) 中的扩展名描述了提供字节的格式。如果第一张幻灯片的第一个形状已经包含一个扩展名不正确的 ZIP 压缩包，请使用 [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) 来纠正其类型。示例打印当前扩展名，并使用 `zip` 扩展名保存相同的压缩包字节。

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

## **为嵌入对象设置图标图像和标题**

要自定义嵌入对象的图标，请将演示文稿的图像集合中的图像分配给 [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/)，并使用 [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) 设置标题。示例为第一张幻灯片的第一个形状使用 PNG 图像，并启用 [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) 来显示图标和标题。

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

## **防止 OLE 对象帧被重新调整大小和重新定位**

当 PowerPoint 刷新链接对象的预览时，帧可能会移动或改变大小。将 [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) 设置为 `false`，即可为该链接请求手动更新。示例在第一张幻灯片的第一个形状是链接的 OLE 帧时应用此设置。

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

## **提取嵌入的文件**

读取 [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) 以提取原始字节，并使用 [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) 为输出命名。此示例扫描第一张幻灯片的顶层形状，跳过链接对象，并将每个嵌入的文件写入当前目录。形状索引用于区分具有相同扩展名的文件。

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

## **列出嵌入和链接的 OLE 对象**

[ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) 属性标识与应用程序关联的 OLE 对象类型。例如，`Word.Document.12` 标识 Word 文档。嵌入文件的扩展名是另一个值。仅凭 ProgID 无法确认存储数据的格式或有效性。

示例扫描 `sample.pptx` 中的每张幻灯片，并遵循 [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) 进入嵌套组。对于每个 [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/)，它打印幻灯片编号、[shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/)、[IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) 和原始 ProgID。未知的 ProgID 按原样显示。空的 ProgID 则使最后一列留空。示例仅读取元数据，不提取、打开或激活 OLE 内容。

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

## **常见问题**

**导出 OLE 对象为 PDF 或图像时会出现什么？**

导出时显示幻灯片上可见的图标或预览图像。要控制其外观，请在导出前设置自定义预览。若要将嵌入的文件作为 PDF 附件包含，请启用 [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/)。此选项默认是禁用的。参见 [Preserve Embedded OLE Files as PDF Attachments](/slides/zh/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 帧？**

应用 [shape-level locks](/slides/zh/net/applying-protection-to-presentation/) 可限制移动或调整帧大小等操作，从而防止意外更改。

**为什么在打开演示文稿时链接的 Excel 对象会移动或改变大小？**

PowerPoint 可能会使用链接工作表范围的尺寸来刷新预览。为保持尺寸一致，可将帧适配到范围，或将范围缩放到固定帧并提供相匹配的预览。参见 [Working Solution for Worksheet Resizing](/slides/zh/net/working-solution-for-worksheet-resizing/)。

**PPTX 演示文稿能存储链接 OLE 对象的相对路径吗？**

相对路径仅在旧的 PPT 格式中可用。对于 PPTX，请使用收件人能够访问的完整路径，或将文件嵌入到演示文稿中。