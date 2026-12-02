---
title: Gestionar objetos OLE en presentaciones en .NET
linktitle: Gestionar OLE
type: docs
weight: 40
url: /es/net/manage-ole/
keywords:
- objeto OLE
- Vinculación e incrustación de objetos
- agregar OLE
- incrustar OLE
- añadir objeto
- incrustar objeto
- añadir archivo
- incrustar archivo
- objeto vinculado
- archivo vinculado
- cambiar OLE
- icono OLE
- título OLE
- extraer OLE
- extraer objeto
- extraer archivo
- PowerPoint
- presentación
- .NET
- C#
- Aspose.Slides
description: "Incruste archivos, vincule libros de Excel, actualice vistas previas de OLE y extraiga archivos incrustados de presentaciones PowerPoint con Aspose.Slides para .NET."
---
## **Introducción**

Object Linking and Embedding (OLE) permite que una diapositiva de PowerPoint contenga un objeto creado en otra aplicación, como un gráfico de un libro de Excel. Un objeto incrustado almacena sus datos en la presentación. Un objeto vinculado hace referencia a un archivo externo.

PowerPoint puede mostrar el objeto como un icono o mostrar una vista previa de su contenido. Al hacer doble clic en el objeto se activa para su edición cuando la aplicación asociada está disponible. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) representa tanto los objetos incrustados como los vinculados como un [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Añadir marcos de objetos OLE a diapositivas**

Para incrustar un libro de Excel con un gráfico, pase los bytes del libro y la extensión `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). La extensión identifica el tipo de archivo para que PowerPoint pueda seleccionar la aplicación asociada. En este ejemplo, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) coloca el libro en la primera diapositiva y dimensiona el marco para cubrir la diapositiva.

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

### **Añadir marcos de objetos OLE vinculados**

La sobrecarga vinculada de [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) recibe un identificador de clase OLE y la ruta al archivo origen. Aquí, `Excel.Sheet.12` identifica un libro de Excel. El ejemplo coloca un marco de 200 × 150 puntos a 20 puntos de los bordes superior e izquierdo de la primera diapositiva. El libro debe seguir siendo accesible en la ruta almacenada para que PowerPoint lo abra.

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

## **Acceder a los marcos de objetos OLE**

Utilice [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) para leer el archivo almacenado en un marco OLE incrustado. Este ejemplo inspecciona la primera forma en la primera diapositiva e imprime la extensión del archivo y el recuento de bytes cuando los datos incrustados están disponibles.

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

### **Acceder a las propiedades del marco de objeto OLE vinculado**

Para un marco vinculado, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) es verdadero y [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) identifica el archivo origen. El ejemplo imprime la ruta almacenada para la primera forma en la primera diapositiva. Una presentación PPT también puede almacenar una ruta relativa en [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), que el ejemplo imprime cuando está disponible.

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

## **Cambiar los datos del objeto OLE**

{{% alert color="info" title="Note" %}}
Este ejemplo utiliza [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) para editar el libro incrustado.
{{% /alert %}}

El ejemplo espera un libro XLSX incrustado en la primera forma de la primera diapositiva. Abre el libro desde la memoria, escribe una etiqueta y tres valores en las celdas E1:E4 de la primera hoja, y guarda el libro nuevamente en memoria en formato XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) reemplaza los datos almacenados en el marco para que las celdas editadas estén disponibles cuando se abra el libro incrustado.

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

## **Incrustar otros tipos de archivo en diapositivas**

También puede incrustar documentos HTML, PDFs y archivos ZIP. Este ejemplo utiliza [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) para colocar un documento HTML y un archivo ZIP en marcos separados en la primera diapositiva. Configurar [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) a `true` muestra cada archivo como un icono que el lector puede hacer doble clic para abrir en una aplicación asociada.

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

## **Establecer tipos de archivo para objetos incrustados**

La extensión en [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) describe el formato de los bytes proporcionados. Si la primera forma en la primera diapositiva ya contiene un archivo ZIP con una extensión incorrecta, use [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) para corregir su tipo. El ejemplo imprime la extensión actual y guarda los mismos bytes del archivo con la extensión `zip`.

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

## **Establecer imágenes de icono y títulos para objetos incrustados**

Para personalizar el icono de un objeto incrustado, asigne una imagen de la colección de imágenes de la presentación a [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) y establezca el título con [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). El ejemplo utiliza una imagen PNG para la primera forma en la primera diapositiva y habilita [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) para mostrar el icono y el título.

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

## **Impedir que un marco de objeto OLE sea redimensionado y reposicionado**

Cuando PowerPoint actualiza la vista previa de un objeto vinculado, el marco puede moverse o cambiar de tamaño. Configure [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) a `false` para solicitar actualizaciones manuales de ese vínculo. El ejemplo aplica esta configuración a la primera forma en la primera diapositiva cuando es un marco OLE vinculado.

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

## **Extraer archivos incrustados**

Lea [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) para extraer los bytes originales y [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) para nombrar la salida. Este ejemplo recorre las formas de nivel superior en la primera diapositiva, omite los objetos vinculados y escribe cada archivo incrustado en el directorio actual. El índice de forma distingue archivos con la misma extensión.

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

## **Enumerar objetos OLE incrustados y vinculados**

La propiedad [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) identifica el tipo de objeto OLE asociado a una aplicación. Por ejemplo, `Word.Document.12` identifica un documento Word. La extensión del archivo incrustado es un valor separado. El ProgID por sí solo no puede confirmar el formato ni la validez de los datos almacenados.

El ejemplo recorre todas las diapositivas de `sample.pptx` y sigue [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) dentro de grupos anidados. Para cada [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), imprime el número de diapositiva, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) y el ProgID original. Un ProgID desconocido aparece tal como está almacenado. Un ProgID vacío deja la última columna en blanco. El ejemplo solo lee metadatos, sin extraer, abrir o activar el contenido OLE.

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

## **Preguntas frecuentes**

**¿Qué aparece cuando exporto un objeto OLE a PDF o a una imagen?**

La exportación muestra el icono o la imagen de vista previa visible en la diapositiva. Para controlar su apariencia, establezca una vista previa personalizada antes de exportar. Para incluir el archivo incrustado como un adjunto PDF, habilite [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Esta opción está desactivada de forma predeterminada. Consulte [Preserve Embedded OLE Files as PDF Attachments](/slides/es/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**¿Cómo puedo evitar cambios accidentales en un marco OLE en PowerPoint?**

Aplique [shape-level locks](/slides/es/net/applying-protection-to-presentation/) para restringir acciones como mover o redimensionar el marco.

**¿Por qué un objeto Excel vinculado se mueve o cambia de tamaño al abrir la presentación?**

PowerPoint puede actualizar la vista previa utilizando las dimensiones del rango de la hoja de cálculo vinculada. Para mantener las dimensiones consistentes, ajuste el marco al rango o escale el rango a un marco fijo y proporcione una vista previa coincidente. Consulte [Working Solution for Worksheet Resizing](/slides/es/net/working-solution-for-worksheet-resizing/).

**¿Puede una presentación PPTX almacenar una ruta relativa para un objeto OLE vinculado?**

La ruta relativa está disponible solo en el formato PPT antiguo. Para PPTX, utilice una ruta completa a la que los destinatarios puedan acceder o incruste el archivo en la presentación.