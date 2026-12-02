---
title: 在 .NET 中管理簡報的 OLE 物件
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh-hant/net/manage-ole/
keywords:
- OLE 物件
- 物件連結與嵌入
- 新增 OLE
- 嵌入 OLE
- 新增物件
- 嵌入物件
- 新增檔案
- 嵌入檔案
- 連結物件
- 連結檔案
- 變更 OLE
- OLE 圖示
- OLE 標題
- 擷取 OLE
- 擷取物件
- 擷取檔案
- PowerPoint
- 簡報
- .NET
- C#
- Aspose.Slides
description: "使用 Aspose.Slides for .NET 在 PowerPoint 簡報中嵌入檔案、連結 Excel 活頁簿、更新 OLE 預覽，並抽取嵌入的檔案。"
---
## **簡介**

Object Linking and Embedding (OLE) 允許 PowerPoint 投影片包含在其他應用程式中建立的物件，例如來自 Excel 活頁簿的圖表。嵌入的物件將其資料儲存在簡報中。連結的物件則參照外部檔案。

PowerPoint 可以將物件顯示為圖示或顯示其內容的預覽。雙擊物件會在相關應用程式可用時啟動編輯。[Aspose.Slides for .NET](https://products.aspose.com/slides/net/) 會將嵌入和連結的物件皆表示為一個 [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/)。

## **將 OLE 物件框架加入投影片**

若要嵌入含圖表的 Excel 活頁簿，請將活頁簿位元組與 `xlsx` 副檔名傳遞給 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/)。副檔名用於識別檔案類型，以便 PowerPoint 能選擇相應的應用程式。在此範例中，[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) 會將活頁簿放置於第一張投影片，並將框架大小調整為覆蓋整張投影片。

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

### **新增連結的 OLE 物件框架**

[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) 的連結重載接受 OLE 類別識別碼與來源檔案的路徑。此處 `Excel.Sheet.12` 代表 Excel 活頁簿。範例在第一張投影片的左上角 20 點處放置一個 200 × 150 點的框架。活頁簿必須在儲存的路徑仍可存取，PowerPoint 才能開啟它。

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

## **存取 OLE 物件框架**

使用 [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) 讀取嵌入的 OLE 框架中儲存的檔案。此範例檢查第一張投影片的第一個圖形，當有嵌入資料時列印檔案副檔名與位元組數。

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

### **存取連結 OLE 物件框架屬性**

對於連結的框架，[IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) 為 true，且 [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) 會指出來源檔案。範例列印第一張投影片第一個圖形的儲存路徑。PPT 簡報也可以在 [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) 中存放相對路徑，範例會在有值時列印該路徑。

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

## **變更 OLE 物件資料**

{{% alert color="info" title="Note" %}}
此範例使用 [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) 編輯嵌入的活頁簿。
{{% /alert %}}

此範例假設第一張投影片第一個圖形中有一個嵌入的 XLSX 活頁簿。它從記憶體開啟活頁簿，於第一個工作表的 E1:E4 儲存格寫入標籤與三個數值，然後以 XLSX 格式將活頁簿儲回記憶體。[SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) 會取代框架中儲存的資料，使編輯後的儲存格在開啟嵌入的活頁簿時可見。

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

## **在投影片中嵌入其他檔案類型**

您也可以嵌入 HTML 文件、PDF 以及 ZIP 壓縮檔。此範例使用 [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) 將 HTML 文件與 ZIP 壓縮檔分別放入第一張投影片的兩個框架中。將 [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) 設為 `true` 後，會以圖示顯示每個檔案，讀者可雙擊圖示在相應的應用程式中開啟。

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

## **設定嵌入物件的檔案類型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) 中的副檔名描述提供位元組的格式。如果第一張投影片的第一個圖形已包含副檔名不正確的 ZIP 壓縮檔，請使用 [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) 來修正其類型。範例列印當前副檔名，並以 `zip` 副檔名儲存相同的壓縮檔位元組。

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

## **為嵌入物件設定圖示影像與標題**

若要自訂嵌入物件的圖示，請將簡報影像集合中的影像指定給 [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/)，並使用 [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) 設定說明文字。範例使用第一張投影片第一個圖形的 PNG 影像，並啟用 [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) 以顯示圖示與說明。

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

## **防止 OLE 物件框架被調整大小或重新定位**

當 PowerPoint 重新整理連結物件的預覽時，框架可能會移動或改變大小。將 [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) 設為 `false`，即可要求手動更新該連結。範例在第一張投影片的第一個圖形為連結 OLE 框架時套用此設定。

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

## **抽取嵌入檔案**

讀取 [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) 可抽取原始位元組，並使用 [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) 取得輸出檔名。此範例掃描第一張投影片的最上層圖形，跳過連結物件，將每個嵌入檔案寫入當前目錄。圖形索引用於區分具有相同副檔名的檔案。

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

## **列出嵌入與連結的 OLE 物件**

[ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) 屬性辨識與應用程式相關聯的 OLE 物件類型。例如，`Word.Document.12` 代表 Word 文件。嵌入檔案的副檔名則是另一個獨立的值。僅靠 ProgID 無法確認儲存資料的格式或有效性。

範例會掃描 `sample.pptx` 中的每張投影片，並透過 [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) 進入巢狀群組。對於每個 [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/)，它會列印投影片編號、[shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/)、[IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) 以及原始 ProgID。未知的 ProgID 會如實顯示，若 ProgID 為空則最後一欄留白。此範例僅讀取中繼資料，並未抽取、開啟或啟動 OLE 內容。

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

## **常見問題**

**匯出 OLE 物件為 PDF 或影像時會顯示什麼？**  
匯出結果會顯示投影片上可見的圖示或預覽影像。若要控制其外觀，請在匯出前設定自訂預覽。若要將嵌入檔案作為 PDF 附件包含，請啟用 [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/)。此選項預設為停用。參閱 [Preserve Embedded OLE Files as PDF Attachments](/slides/zh-hant/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 框架？**  
套用 [shape-level locks](/slides/zh-hant/net/applying-protection-to-presentation/) 以限制移動或調整大小等操作。

**為什麼在開啟簡報時連結的 Excel 物件會移動或改變大小？**  
PowerPoint 可能會使用連結工作表範圍的尺寸重新整理預覽。若要保持尺寸一致，請將框架套合至範圍，或將範圍縮放至固定框架，並提供相符的預覽。請參考 [Working Solution for Worksheet Resizing](/slides/zh-hant/net/working-solution-for-worksheet-resizing/)。

**PPTX 簡報能否為連結的 OLE 物件儲存相對路徑？**  
相對路徑僅在舊版 PPT 格式中支援。對於 PPTX，請使用收件者可存取的完整路徑，或將檔案嵌入簡報中。