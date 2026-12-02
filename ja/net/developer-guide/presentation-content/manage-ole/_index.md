---
title: .NET でプレゼンテーションの OLE オブジェクトを管理する
linktitle: OLE の管理
type: docs
weight: 40
url: /ja/net/manage-ole/
keywords:
- OLE オブジェクト
- オブジェクトのリンクと埋め込み
- OLE を追加
- OLE を埋め込む
- オブジェクトを追加
- オブジェクトを埋め込む
- ファイルを追加
- ファイルを埋め込む
- リンクされたオブジェクト
- リンクされたファイル
- OLE を変更
- OLE アイコン
- OLE タイトル
- OLE を抽出
- オブジェクトを抽出
- ファイルを抽出
- PowerPoint
- プレゼンテーション
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET を使用して、ファイルを埋め込み、Excel ブックをリンクし、OLE プレビューを更新し、PowerPoint プレゼンテーションから埋め込みファイルを抽出します。"
---
## **はじめに**

Object Linking and Embedding (OLE) は、PowerPoint のスライドに Excel ブックからのチャートなど、別のアプリケーションで作成されたオブジェクトを含めることができます。埋め込みオブジェクトはデータをプレゼンテーションに保存します。リンクされたオブジェクトは外部ファイルを参照します。

PowerPoint はオブジェクトをアイコンとして表示するか、内容のプレビューを表示できます。オブジェクトをダブルクリックすると、関連付けられたアプリケーションが利用可能な場合に編集用にアクティブ化されます。[Aspose.Slides for .NET](https://products.aspose.com/slides/net/) は埋め込みオブジェクトとリンクオブジェクトの両方を [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/) として表します。

## **スライドへの OLE オブジェクト フレームの追加**

チャートを含む Excel ワークブックを埋め込むには、ワークブックのバイト配列と `xlsx` 拡張子を [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) に渡します。拡張子はファイルの種類を識別し、PowerPoint が関連付けられたアプリケーションを選択できるようにします。この例では、[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) がワークブックを最初のスライドに配置し、スライド全体をカバーするようにフレームのサイズを設定します。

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

### **リンクされた OLE オブジェクト フレームの追加**

リンクされたオーバーロードの [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) は OLE クラス識別子とソースファイルへのパスを受け取ります。ここでは `Excel.Sheet.12` が Excel ワークブックを識別します。この例では、最初のスライドの上端および左端から 20 ポイント離れた位置に、200 × 150 ポイントのフレームを配置します。PowerPoint が開くためには、保存されたパスでワークブックにアクセスできる状態である必要があります。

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

## **OLE オブジェクト フレームへのアクセス**

[EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) を使用して、埋め込まれた OLE フレームに保存されたファイルを読み取ります。この例では、最初のスライドの最初のシェイプを調べ、埋め込みデータが利用可能な場合にファイル拡張子とバイト数を表示します。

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

### **リンクされた OLE オブジェクト フレームのプロパティへのアクセス**

リンクされたフレームの場合、[IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) が true で、[LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) がソースファイルを示します。この例では、最初のスライドの最初のシェイプの保存されたパスを表示します。PPT プレゼンテーションは [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) に相対パスを保存することもでき、利用可能な場合は例で表示されます。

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

## **OLE オブジェクト データの変更**

{{% alert color="info" title="Note" %}}
この例では、埋め込みワークブックを編集するために [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) を使用します。
{{% /alert %}}

この例では、最初のスライドの最初のシェイプに埋め込まれた XLSX ワークブックが存在することを前提としています。メモリ上でワークブックを開き、最初のワークシートのセル E1:E4 にラベルと 3 つの値を書き込み、XLSX 形式でメモリに再保存します。[SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) はフレームに保存されたデータを置き換え、埋め込みワークブックを開いたときに編集されたセルが利用できるようにします。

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

## **スライドに他のファイルタイプを埋め込む**

HTML ドキュメント、PDF、ZIP アーカイブも埋め込むことができます。この例では、[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) を使用して、最初のスライド上に HTML ドキュメントと ZIP アーカイブを別々のフレームに配置します。[IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) を `true` に設定すると、各ファイルがアイコンとして表示され、読み手はダブルクリックで関連付けられたアプリケーションで開くことができます。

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

## **埋め込みオブジェクトのファイルタイプを設定する**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) の拡張子は、提供されたバイト列の形式を示します。最初のスライドの最初のシェイプにすでに誤った拡張子の ZIP アーカイブが含まれている場合は、[SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) を使用して正しいタイプに修正します。この例では現在の拡張子を表示し、同じアーカイブバイトを `zip` 拡張子で保存します。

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

## **埋め込みオブジェクトのアイコン画像とタイトルを設定する**

埋め込みオブジェクトのアイコンをカスタマイズするには、プレゼンテーションの画像コレクションから画像を取得して [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) に割り当て、[SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) でキャプションを設定します。この例では、最初のスライドの最初のシェイプに PNG 画像を使用し、[IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) を有効にしてアイコンとキャプションを表示します。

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

## **OLE オブジェクト フレームのサイズ変更と再配置を防止する**

PowerPoint がリンクオブジェクトのプレビューを更新すると、フレームが移動したりサイズが変わったりすることがあります。[UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) を `false` に設定すると、そのリンクの手動更新を要求できます。この例では、リンクされた OLE フレームである場合に、最初のスライドの最初のシェイプにこの設定を適用します。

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

## **埋め込みファイルの抽出**

[EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) を読み取って元のバイト列を抽出し、[EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) で出力ファイル名を決定します。この例では、最初のスライドのトップレベルシェイプを走査し、リンクオブジェクトを除外して各埋め込みファイルを現在のディレクトリに書き込みます。シェイプインデックスは同じ拡張子のファイルを区別します。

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

## **埋め込みおよびリンクされた OLE オブジェクトの一覧**

[ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) プロパティは、アプリケーションに関連付けられた OLE オブジェクトの種類を識別します。例えば、`Word.Document.12` は Word ドキュメントを示します。埋め込みファイルの拡張子は別の値です。ProgID だけでは、保存されたデータの形式や有効性を確認できません。

この例では、`sample.pptx` のすべてのスライドを走査し、[IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) をたどって入れ子のグループに入ります。各 [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) に対して、スライド番号、[shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/)、[IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) および元の ProgID を表示します。未知の ProgID はそのまま表示され、空の ProgID は最終列を空白にします。この例はメタデータのみを読み取り、OLE コンテンツの抽出、開封、またはアクティブ化は行いません。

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

## **よくある質問**

**OLE オブジェクトを PDF または画像にエクスポートしたときに何が表示されますか？**

エクスポートでは、スライド上に表示されているアイコンまたはプレビュー画像が表示されます。外観を制御するには、エクスポート前にカスタムプレビューを設定します。埋め込みファイルを PDF 添付ファイルとして含めるには、[PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) を有効にします。このオプションはデフォルトで無効です。[Preserve Embedded OLE Files as PDF Attachments](/slides/ja/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) を参照してください。

**PowerPoint で OLE フレームの誤操作による変更を防ぐにはどうすればよいですか？**

フレームの移動やサイズ変更などの操作を制限するには、[shape-level locks](/slides/ja/net/applying-protection-to-presentation/) を適用します。

**プレゼンテーションを開くとリンクされた Excel オブジェクトが移動したりサイズが変わったりするのはなぜですか？**

PowerPoint はリンクされたワークシートの範囲サイズを使用してプレビューを更新することがあります。サイズを一定に保つには、フレームを範囲に合わせるか、範囲を固定フレームにスケールし、対応するプレビューを提供してください。[Working Solution for Worksheet Resizing](/slides/ja/net/working-solution-for-worksheet-resizing/) を参照してください。

**PPTX プレゼンテーションはリンクされた OLE オブジェクトの相対パスを保存できますか？**

相対パスは旧版の PPT 形式でのみ利用可能です。PPTX では、受信者がアクセスできるフルパスを使用するか、ファイルをプレゼンテーションに埋め込んでください。