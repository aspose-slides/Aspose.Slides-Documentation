---
title: Управление OLE‑объектами в презентациях на .NET
linktitle: Управление OLE
type: docs
weight: 40
url: /ru/net/manage-ole/
keywords:
- OLE‑объект
- Связывание и встраивание объектов
- добавить OLE
- встроить OLE
- добавить объект
- встроить объект
- добавить файл
- встроить файл
- связанный объект
- связанный файл
- изменить OLE
- значок OLE
- заголовок OLE
- извлечь OLE
- извлечь объект
- извлечь файл
- PowerPoint
- презентация
- .NET
- C#
- Aspose.Slides
description: "Встраивание файлов, связывание рабочих книг Excel, обновление предварительных просмотров OLE и извлечение встроенных файлов из презентаций PowerPoint с помощью Aspose.Slides для .NET."
---
## **Введение**

Object Linking and Embedding (OLE) позволяет слайду PowerPoint содержать объект, созданный в другом приложении, например, диаграмму из рабочей книги Excel. Встроенный объект хранит свои данные в презентации. Связанный объект ссылается на внешний файл.

PowerPoint может отображать объект в виде значка или показывать предварительный просмотр его содержимого. Двойной щелчок по объекту активирует его для редактирования, если доступно связанное приложение. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) представляет как встроенные, так и связанные объекты как [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Добавление кадров OLE‑объектов на слайды**

Чтобы встроить рабочую книгу Excel с диаграммой, передайте байты книги и расширение `xlsx` в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). Расширение определяет тип файла, чтобы PowerPoint мог выбрать соответствующее приложение. В этом примере [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) размещает книгу на первом слайде и масштабирует кадр, чтобы покрыть слайд.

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

### **Добавление связанных OLE‑объектов**

Связанная перегрузка [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) принимает идентификатор класса OLE и путь к исходному файлу. Здесь `Excel.Sheet.12` идентифицирует рабочую книгу Excel. Пример размещает кадр размером 200 × 150 пунктов на расстоянии 20 пунктов от верхнего и левого краёв первого слайда. Рабочая книга должна оставаться доступной по сохранённому пути, чтобы PowerPoint мог её открыть.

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

## **Доступ к кадрам OLE‑объектов**

Используйте [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) для чтения файла, хранящегося во встроенном OLE‑кадре. Этот пример проверяет первую форму на первом слайде и выводит расширение файла и количество байт, когда встроенные данные доступны.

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

### **Доступ к свойствам связанных OLE‑кадров**

Для связанного кадра [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) равно true, а [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) указывает исходный файл. Пример выводит сохранённый путь для первой формы на первом слайде. Презентация PPT может также хранить относительный путь в [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), который пример выводит, если он доступен.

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

## **Изменение данных OLE‑объекта**

{{% alert color="info" title="Note" %}}
Этот пример использует [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) для редактирования встроенной рабочей книги.
{{% /alert %}}

Пример ожидает встроенную рабочую книгу XLSX в первой форме на первом слайде. Он открывает книгу из памяти, записывает метку и три значения в ячейки E1:E4 первого листа и сохраняет книгу обратно в память в формате XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) заменяет данные, хранящиеся в кадре, чтобы отредактированные ячейки были доступны при открытии встроенной книги.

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

## **Встраивание других типов файлов в слайды**

Вы также можете встроить HTML‑документы, PDF‑файлы и ZIP‑архивы. Этот пример использует [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) для размещения HTML‑документа и ZIP‑архива в отдельных кадрах на первом слайде. Установка [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) в `true` отображает каждый файл как значок, по которому пользователь может дважды щёлкнуть, чтобы открыть его в связанном приложении.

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

## **Установка типов файлов для встроенных объектов**

Расширение в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) описывает формат предоставленных байтов. Если первая форма на первом слайде уже содержит ZIP‑архив с неправильным расширением, используйте [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) для исправления его типа. Пример выводит текущее расширение и сохраняет те же байты архива с расширением `zip`.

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

## **Установка изображений значков и заголовков для встроенных объектов**

Чтобы настроить значок встроенного объекта, назначьте изображение из коллекции изображений презентации свойству [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) и задайте подпись с помощью [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). Пример использует PNG‑изображение для первой формы на первом слайде и включает [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/), чтобы отобразить значок и подпись.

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

## **Предотвращение изменения размеров и перемещения кадра OLE‑объекта**

Когда PowerPoint обновляет предварительный просмотр связанного объекта, кадр может переместиться или изменить размер. Установите [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) в `false`, чтобы запросить ручные обновления для этой ссылки. Пример применяет эту настройку к первой форме на первом слайде, если это связанный OLE‑кадр.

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

## **Извлечение встроенных файлов**

Чтение [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) позволяет извлечь исходные байты, а [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) — задать имя выходного файла. Этот пример сканирует формы верхнего уровня на первом слайде, пропускает связанные объекты и записывает каждый встроенный файл в текущий каталог. Индекс формы различает файлы с одинаковым расширением.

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

## **Список встроенных и связанных OLE‑объектов**

Свойство [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) определяет тип OLE‑объекта, связанный с приложением. Например, `Word.Document.12` идентифицирует документ Word. Расширение встроенного файла — отдельное значение. Одного лишь ProgID недостаточно, чтобы подтвердить формат или допустимость хранимых данных.

Пример сканирует каждый слайд в `sample.pptx` и переходит по [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) в вложенные группы. Для каждого [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) выводятся номер слайда, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) и оригинальный ProgID. Незнакомый ProgID отображается как сохранённый. Пустой ProgID оставляет последний столбец пустым. Пример читает только метаданные, без извлечения, открытия или активации содержимого OLE.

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

**Что отображается при экспорте OLE‑объекта в PDF или изображение?**

Экспорт показывает значок или предварительное изображение, видимое на слайде. Чтобы управлять его внешним видом, задайте собственный предварительный просмотр перед экспортом. Чтобы включить встроенный файл как вложение PDF, включите [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Эта опция отключена по умолчанию. См. [Preserve Embedded OLE Files as PDF Attachments](/slides/ru/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Как предотвратить случайные изменения кадра OLE в PowerPoint?**

Примените [shape-level locks](/slides/ru/net/applying-protection-to-presentation/) для ограничения действий, таких как перемещение или изменение размера кадра.

**Почему связанный объект Excel перемещается или меняет размер при открытии презентации?**

PowerPoint может обновлять предварительный просмотр, используя размеры связанного диапазона листа. Чтобы размеры оставались постоянными, подгоните кадр под диапазон или масштабируйте диапазон до фиксированного кадра и предоставьте соответствующий предварительный просмотр. См. [Working Solution for Worksheet Resizing](/slides/ru/net/working-solution-for-worksheet-resizing/).

**Может ли презентация PPTX хранить относительный путь для связанного OLE‑объекта?**

Относительный путь доступен только в старом формате PPT. Для PPTX используйте полный путь, доступный получателям, или встроите файл в презентацию.