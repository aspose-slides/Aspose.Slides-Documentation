---
title: Gerenciar objetos OLE em apresentações no .NET
linktitle: Gerenciar OLE
type: docs
weight: 40
url: /pt/net/manage-ole/
keywords:
- Objeto OLE
- Vinculação e Incorporação de Objetos
- adicionar OLE
- incorporar OLE
- adicionar objeto
- incorporar objeto
- adicionar arquivo
- incorporar arquivo
- objeto vinculado
- arquivo vinculado
- alterar OLE
- ícone OLE
- título OLE
- extrair OLE
- extrair objeto
- extrair arquivo
- PowerPoint
- apresentação
- .NET
- C#
- Aspose.Slides
description: "Incorpore arquivos, vincule pastas de trabalho do Excel, atualize visualizações OLE e extraia arquivos incorporados de apresentações PowerPoint com Aspose.Slides for .NET."
---
## **Introdução**

Object Linking and Embedding (OLE) permite que um slide do PowerPoint contenha um objeto criado em outro aplicativo, como um gráfico de uma pasta de trabalho do Excel. Um objeto incorporado armazena seus dados na apresentação. Um objeto vinculado refere‑se a um arquivo externo.

O PowerPoint pode exibir o objeto como um ícone ou mostrar uma visualização de seu conteúdo. Clicar duas vezes no objeto o ativa para edição quando o aplicativo associado está disponível. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) representa tanto objetos incorporados quanto vinculados como um [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Adicionar quadros de objeto OLE aos slides**

Para incorporar uma pasta de trabalho do Excel com um gráfico, passe os bytes da pasta de trabalho e a extensão `xlsx` para [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). A extensão identifica o tipo de arquivo para que o PowerPoint possa selecionar o aplicativo associado. Neste exemplo, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) coloca a pasta de trabalho no primeiro slide e dimensiona o quadro para cobrir o slide.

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

### **Adicionar quadros de objeto OLE vinculados**

A sobrecarga vinculada de [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) aceita um identificador de classe OLE e o caminho para o arquivo de origem. Aqui, `Excel.Sheet.12` identifica uma pasta de trabalho do Excel. O exemplo coloca um quadro de 200 × 150 pontos a 20 pontos da borda superior e esquerda do primeiro slide. A pasta de trabalho deve permanecer acessível no caminho armazenado para que o PowerPoint a abra.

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

## **Acessar quadros de objeto OLE**

Use [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) para ler o arquivo armazenado em um quadro OLE incorporado. Este exemplo inspeciona a primeira forma no primeiro slide e imprime a extensão do arquivo e a contagem de bytes quando os dados incorporados estão disponíveis.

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

### **Acessar propriedades do quadro de objeto OLE vinculado**

Para um quadro vinculado, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) é verdadeiro e [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) identifica o arquivo de origem. O exemplo imprime o caminho armazenado para a primeira forma no primeiro slide. Uma apresentação PPT também pode armazenar um caminho relativo em [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), que o exemplo imprime quando disponível.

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

## **Alterar dados do objeto OLE**

{{% alert color="info" title="Note" %}}
Este exemplo usa [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) para editar a pasta de trabalho incorporada.
{{% /alert %}}

O exemplo espera uma pasta de trabalho XLSX incorporada na primeira forma do primeiro slide. Ele abre a pasta de trabalho da memória, grava um rótulo e três valores nas células E1:E4 da primeira planilha e salva a pasta de trabalho de volta na memória no formato XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) substitui os dados armazenados no quadro para que as células editadas estejam disponíveis quando a pasta de trabalho incorporada for aberta.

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

## **Incorporar outros tipos de arquivo nos slides**

Você também pode incorporar documentos HTML, PDFs e arquivos ZIP. Este exemplo usa [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) para colocar um documento HTML e um arquivo ZIP em quadros separados no primeiro slide. Definir [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) como `true` exibe cada arquivo como um ícone que o leitor pode clicar duas vezes para abrir em um aplicativo associado.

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

## **Definir tipos de arquivo para objetos incorporados**

A extensão em [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) descreve o formato dos bytes fornecidos. Se a primeira forma no primeiro slide já contém um arquivo ZIP com uma extensão incorreta, use [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) para corrigir seu tipo. O exemplo imprime a extensão atual e salva os mesmos bytes do arquivo com a extensão `zip`.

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

## **Definir imagens e títulos de ícone para objetos incorporados**

Para personalizar o ícone de um objeto incorporado, atribua uma imagem da coleção de imagens da apresentação a [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) e defina a legenda com [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). O exemplo usa uma imagem PNG para a primeira forma no primeiro slide e habilita [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) para exibir o ícone e a legenda.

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

## **Impedir que um quadro de objeto OLE seja redimensionado e reposicionado**

Quando o PowerPoint atualiza a visualização de um objeto vinculado, o quadro pode mover‑se ou mudar de tamanho. Defina [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) como `false` para solicitar atualizações manuais para esse link. O exemplo aplica esta configuração à primeira forma no primeiro slide quando ela é um quadro OLE vinculado.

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

## **Extrair arquivos incorporados**

Leia [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) para extrair os bytes originais e [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) para nomear a saída. Este exemplo analisa as formas de nível superior no primeiro slide, ignora objetos vinculados e grava cada arquivo incorporado no diretório atual. O índice da forma distingue arquivos com a mesma extensão.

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

## **Listar objetos OLE incorporados e vinculados**

A propriedade [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) identifica o tipo de objeto OLE associado a um aplicativo. Por exemplo, `Word.Document.12` identifica um documento Word. A extensão do arquivo incorporado é um valor separado. O ProgID por si só não pode confirmar o formato ou a validade dos dados armazenados.

O exemplo analisa cada slide em `sample.pptx` e segue [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) para grupos aninhados. Para cada [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), ele imprime o número do slide, o [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) e o ProgID original. Um ProgID desconhecido aparece como armazenado. Um ProgID vazio deixa a última coluna em branco. O exemplo lê apenas metadados, sem extrair, abrir ou ativar o conteúdo OLE.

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

**O que aparece quando eu exporto um objeto OLE para PDF ou imagem?**

A exportação mostra o ícone ou a imagem de visualização visível no slide. Para controlar sua aparência, defina uma visualização personalizada antes de exportar. Para incluir o arquivo incorporado como um anexo PDF, habilite [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Essa opção está desativada por padrão. Veja [Preserve Embedded OLE Files as PDF Attachments](/slides/pt/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Como posso evitar alterações acidentais em um quadro OLE no PowerPoint?**

Aplique [shape-level locks](/slides/pt/net/applying-protection-to-presentation/) para restringir ações como mover ou redimensionar o quadro.

**Por que um objeto Excel vinculado se move ou muda de tamanho ao abrir a apresentação?**

O PowerPoint pode atualizar a visualização usando as dimensões do intervalo da planilha vinculada. Para manter as dimensões consistentes, ajuste o quadro ao intervalo ou escale o intervalo para um quadro fixo e forneça uma visualização correspondente. Veja [Working Solution for Worksheet Resizing](/slides/pt/net/working-solution-for-worksheet-resizing/).

**Uma apresentação PPTX pode armazenar um caminho relativo para um objeto OLE vinculado?**

O caminho relativo está disponível apenas no formato PPT mais antigo. Para PPTX, use um caminho completo que os destinatários possam acessar ou incorpore o arquivo na apresentação.