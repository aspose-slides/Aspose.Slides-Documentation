---
title: ".NET에서 프레젠테이션의 OLE 개체 관리"
linktitle: "OLE 관리"
type: docs
weight: 40
url: /ko/net/manage-ole/
keywords:
- OLE 개체
- 객체 연결 및 포함
- OLE 추가
- OLE 삽입
- 개체 추가
- 개체 삽입
- 파일 추가
- 파일 삽입
- 연결된 개체
- 연결된 파일
- OLE 변경
- OLE 아이콘
- OLE 제목
- OLE 추출
- 개체 추출
- 파일 추출
- PowerPoint
- 프레젠테이션
- .NET
- C#
- Aspose.Slides
description: "파일을 삽입하고, Excel 통합 문서를 연결하며, OLE 미리보기를 업데이트하고, Aspose.Slides for .NET을 사용하여 PowerPoint 프레젠테이션에서 삽입된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE)은 PowerPoint 슬라이드에 다른 응용 프로그램에서 만든 개체(예: Excel 통합 문서의 차트)를 포함할 수 있게 합니다. 포함된 개체는 데이터를 프레젠테이션에 저장합니다. 연결된 개체는 외부 파일을 가리킵니다.

PowerPoint은 개체를 아이콘으로 표시하거나 내용의 미리보기를 보여줄 수 있습니다. 개체를 두 번 클릭하면 연결된 응용 프로그램이 있을 때 편집을 위해 활성화됩니다. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/)은 포함 및 연결된 개체를 모두 [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/)으로 나타냅니다.

## **슬라이드에 OLE 개체 프레임 추가**

차트가 포함된 Excel 통합 문서를 삽입하려면 통합 문서 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/)에 전달합니다. 확장자는 파일 유형을 식별하여 PowerPoint가 해당 응용 프로그램을 선택하도록 합니다. 이 예제에서는 [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/)이 첫 번째 슬라이드에 통합 문서를 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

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

### **연결된 OLE 개체 프레임 추가**

[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/)의 연결 오버로드는 OLE 클래스 식별자와 원본 파일 경로를 받습니다. 여기서 `Excel.Sheet.12`는 Excel 통합 문서를 식별합니다. 예제는 첫 번째 슬라이드의 상단 및 왼쪽 가장자리에서 20포인트 떨어진 위치에 200 × 150포인트 프레임을 배치합니다. PowerPoint가 열 수 있도록 통합 문서는 저장된 경로에서 계속 접근 가능해야 합니다.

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

## **OLE 개체 프레임 액세스**

[EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/)를 사용하여 포함된 OLE 프레임에 저장된 파일을 읽습니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 검사하고 포함된 데이터가 있을 때 파일 확장자와 바이트 수를 출력합니다.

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

### **연결된 OLE 개체 프레임 속성 액세스**

연결된 프레임의 경우 [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/)이 true이고 [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/)이 원본 파일을 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 대해 저장된 경로를 출력합니다. PPT 프레젠테이션은 [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/)에 상대 경로를 저장할 수도 있으며, 예제는 사용 가능한 경우 이를 출력합니다.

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

## **OLE 개체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/)을 사용하여 포함된 통합 문서를 편집합니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 도형에 포함된 XLSX 통합 문서를 기대합니다. 메모리에서 통합 문서를 열고, 첫 번째 워크시트의 셀 E1:E4에 레이블과 세 값을 씁니다, 그리고 통합 문서를 XLSX 형식으로 메모리에 다시 저장합니다. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/)는 프레임에 저장된 데이터를 교체하여 편집된 셀을 포함된 통합 문서를 열 때 사용할 수 있게 합니다.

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

## **다른 파일 형식 슬라이드에 삽입**

HTML 문서, PDF 및 ZIP 아카이브도 삽입할 수 있습니다. 이 예제는 [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/)을 사용하여 첫 번째 슬라이드에 HTML 문서와 ZIP 아카이브를 별도의 프레임에 배치합니다. [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/)을 `true`로 설정하면 각 파일이 아이콘으로 표시되며, 사용자는 두 번 클릭하여 연결된 응용 프로그램에서 열 수 있습니다.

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

## **삽입된 개체의 파일 형식 설정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/)의 확장자는 제공된 바이트의 형식을 설명합니다. 첫 번째 슬라이드의 첫 번째 도형에 이미 잘못된 확장자를 가진 ZIP 아카이브가 포함된 경우, [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/)를 사용하여 유형을 수정합니다. 예제는 현재 확장자를 출력하고 동일한 아카이브 바이트를 `zip` 확장자로 저장합니다.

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

## **삽입된 개체의 아이콘 이미지와 제목 설정**

삽입된 개체의 아이콘을 사용자 정의하려면 프레젠테이션 이미지 컬렉션의 이미지를 [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/)에 할당하고 [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/)으로 캡션을 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고 [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/)을 활성화하여 아이콘과 캡션을 표시합니다.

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

## **OLE 개체 프레임이 크기 조정 및 위치 변경되는 것을 방지**

PowerPoint가 연결된 개체의 미리보기를 새로 고칠 때 프레임이 이동하거나 크기가 변경될 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/)을 `false`로 설정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형이 연결된 OLE 프레임인 경우 이 설정을 적용합니다.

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

## **삽입된 파일 추출**

[EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/)를 읽어 원본 바이트를 추출하고 [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/)을 사용하여 출력 파일명을 지정합니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 검사하고 연결된 개체는 건너뛰며 각 삽입된 파일을 현재 디렉터리에 씁니다. 도형 인덱스는 동일한 확장자를 가진 파일을 구분합니다.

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

## **삽입 및 연결된 OLE 개체 목록**

[ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) 속성은 응용 프로그램과 연결된 OLE 개체 유형을 식별합니다. 예를 들어 `Word.Document.12`는 Word 문서를 나타냅니다. 삽입된 파일 확장자는 별도의 값입니다. ProgID 만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx`의 모든 슬라이드를 검사하고 [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/)를 따라 중첩 그룹으로 들어갑니다. 각 [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/)에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), 원본 ProgID를 출력합니다. 익숙하지 않은 ProgID는 그대로 표시됩니다. 빈 ProgID는 마지막 열을 비워 둡니다. 예제는 OLE 콘텐츠를 추출, 열기 또는 활성화하지 않고 메타데이터만 읽습니다.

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

**OLE 개체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보내기에서는 슬라이드에 표시된 아이콘 또는 미리보기 이미지가 나타납니다. 표시 방식을 제어하려면 내보내기 전에 사용자 정의 미리보기를 설정하십시오. 삽입된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/)를 활성화합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)을 참조하십시오.

**PowerPoint에서 OLE 프레임이 실수로 변경되는 것을 어떻게 방지할 수 있나요?**

[shape-level locks](/slides/ko/net/applying-protection-to-presentation/)을 적용하여 프레임 이동 또는 크기 조정과 같은 동작을 제한합니다.

**프레젠테이션을 열 때 연결된 Excel 개체가 이동하거나 크기가 변경되는 이유는 무엇인가요?**

PowerPoint는 연결된 워크시트 범위의 차원을 사용해 미리보기를 새로 고칠 수 있습니다. 차원을 일관되게 유지하려면 프레임을 범위에 맞추거나 범위를 고정 프레임에 맞게 조정하고 일치하는 미리보기를 제공하십시오. [Working Solution for Worksheet Resizing](/slides/ko/net/working-solution-for-worksheet-resizing/)을 참조하십시오.

**PPTX 프레젠테이션이 연결된 OLE 개체에 대한 상대 경로를 저장할 수 있나요?**

상대 경로는 이전 PPT 형식에서만 사용할 수 있습니다. PPTX의 경우 수신자가 접근할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 삽입하십시오.