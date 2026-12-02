---
title: Gérer les objets OLE dans les présentations sous .NET
linktitle: Gérer OLE
type: docs
weight: 40
url: /fr/net/manage-ole/
keywords:
- objet OLE
- Liaison et incorporation d'objets
- ajouter OLE
- intégrer OLE
- ajouter objet
- intégrer objet
- ajouter fichier
- intégrer fichier
- objet lié
- fichier lié
- modifier OLE
- icône OLE
- titre OLE
- extraire OLE
- extraire objet
- extraire fichier
- PowerPoint
- présentation
- .NET
- C#
- Aspose.Slides
description: "Incorporez des fichiers, liez des classeurs Excel, mettez à jour les aperçus OLE et extrayez les fichiers incorporés des présentations PowerPoint avec Aspose.Slides pour .NET."
---
## **Introduction**

Object Linking and Embedding (OLE) permet à une diapositive PowerPoint de contenir un objet créé dans une autre application, comme un graphique provenant d’un classeur Excel. Un objet incorporé stocke ses données dans la présentation. Un objet lié fait référence à un fichier externe.

PowerPoint peut afficher l’objet sous forme d’icône ou montrer un aperçu de son contenu. Un double‑clic sur l’objet l’active pour la modification lorsque l’application associée est disponible. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) représente les objets incorporés et liés comme un [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Ajouter des cadres d’objets OLE aux diapositives**

Pour incorporer un classeur Excel contenant un graphique, transmettez les octets du classeur ainsi que l’extension `xlsx` à [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). L’extension identifie le type de fichier afin que PowerPoint puisse sélectionner l’application associée. Dans cet exemple, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) place le classeur sur la première diapositive et ajuste le cadre pour couvrir la diapositive.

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

### **Ajouter des cadres d’objets OLE liés**

La surcharge liée de [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) accepte un identifiant de classe OLE et le chemin du fichier source. Ici, `Excel.Sheet.12` identifie un classeur Excel. L’exemple place un cadre de 200 × 150 points à 20 points du bord supérieur et gauche de la première diapositive. Le classeur doit rester accessible au chemin stocké pour que PowerPoint puisse l’ouvrir.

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

## **Accéder aux cadres d’objets OLE**

Utilisez [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) pour lire le fichier stocké dans un cadre OLE incorporé. Cet exemple examine la première forme de la première diapositive et affiche l’extension du fichier ainsi que le nombre d’octets lorsque des données incorporées sont disponibles.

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

### **Accéder aux propriétés du cadre d’objet OLE lié**

Pour un cadre lié, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) est vrai et [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) identifie le fichier source. L’exemple affiche le chemin stocké pour la première forme de la première diapositive. Une présentation PPT peut également stocker un chemin relatif dans [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), que l’exemple affiche lorsqu’il est disponible.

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

## **Modifier les données d’un objet OLE**

{{% alert color="info" title="Note" %}}
Cet exemple utilise [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) pour modifier le classeur incorporé.
{{% /alert %}}

L’exemple suppose qu’un classeur XLSX incorporé se trouve dans la première forme de la première diapositive. Il ouvre le classeur depuis la mémoire, écrit une étiquette et trois valeurs dans les cellules E1:E4 de la première feuille, puis enregistre le classeur de nouveau en mémoire au format XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) remplace les données stockées dans le cadre afin que les cellules modifiées soient disponibles lorsque le classeur incorporé est ouvert.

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

## **Incorporer d’autres types de fichiers dans les diapositives**

Vous pouvez également incorporer des documents HTML, des PDF et des archives ZIP. Cet exemple utilise [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) pour placer un document HTML et une archive ZIP dans des cadres distincts sur la première diapositive. En définissant [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) sur `true`, chaque fichier est affiché sous forme d’icône que le lecteur peut double‑cliquer pour ouvrir dans l’application associée.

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

## **Définir les types de fichiers pour les objets incorporés**

L’extension dans [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) décrit le format des octets fournis. Si la première forme de la première diapositive contient déjà une archive ZIP avec une extension incorrecte, utilisez [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) pour corriger son type. L’exemple affiche l’extension actuelle et enregistre les mêmes octets d’archive avec l’extension `zip`.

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

## **Définir les images d’icône et les titres pour les objets incorporés**

Pour personnaliser l’icône d’un objet incorporé, attribuez une image de la collection d’images de la présentation à [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) et définissez la légende avec [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). L’exemple utilise une image PNG pour la première forme de la première diapositive et active [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) afin d’afficher l’icône et la légende.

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

## **Empêcher le redimensionnement et le repositionnement d’un cadre d’objet OLE**

Lorsque PowerPoint rafraîchit l’aperçu d’un objet lié, le cadre peut se déplacer ou changer de taille. Réglez [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) sur `false` pour demander des mises à jour manuelles pour ce lien. L’exemple applique ce paramètre à la première forme de la première diapositive lorsqu’il s’agit d’un cadre OLE lié.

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

## **Extraire les fichiers incorporés**

Lisez [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) pour extraire les octets originaux et [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) pour nommer la sortie. Cet exemple analyse les formes de niveau supérieur de la première diapositive, ignore les objets liés et écrit chaque fichier incorporé dans le répertoire courant. L’indice de forme distingue les fichiers ayant la même extension.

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

## **Lister les objets OLE incorporés et liés**

La propriété [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) identifie le type d’objet OLE associé à une application. Par exemple, `Word.Document.12` identifie un document Word. L’extension du fichier incorporé est une valeur distincte. Le ProgID seul ne peut pas confirmer le format ou la validité des données stockées.

L’exemple parcourt chaque diapositive du fichier `sample.pptx` et suit [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) dans les groupes imbriqués. Pour chaque [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), il affiche le numéro de diapositive, le [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) et le ProgID original. Un ProgID inconnu apparaît tel quel. Un ProgID vide laisse la dernière colonne vide. L’exemple ne lit que les métadonnées, sans extraire, ouvrir ou activer le contenu OLE.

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

**Que se passe-t-il lorsque j’exporte un objet OLE en PDF ou en image ?**

L’exportation affiche l’icône ou l’image d’aperçu visible sur la diapositive. Pour contrôler son apparence, définissez un aperçu personnalisé avant l’exportation. Pour inclure le fichier incorporé comme pièce jointe PDF, activez [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Cette option est désactivée par défaut. Voir [Preserve Embedded OLE Files as PDF Attachments](/slides/fr/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Comment puis‑je empêcher les modifications accidentelles d’un cadre OLE dans PowerPoint ?**

Appliquez les [verrous au niveau de la forme](/slides/fr/net/applying-protection-to-presentation/) pour restreindre les actions comme le déplacement ou le redimensionnement du cadre.

**Pourquoi un objet Excel lié se déplace‑t‑il ou change‑t‑il de taille lorsque j’ouvre la présentation ?**

PowerPoint peut rafraîchir l’aperçu en utilisant les dimensions de la plage de la feuille liée. Pour garder des dimensions cohérentes, ajustez le cadre à la plage ou redimensionnez la plage à un cadre fixe et fournissez un aperçu correspondant. Voir [Working Solution for Worksheet Resizing](/slides/fr/net/working-solution-for-worksheet-resizing/).

**Une présentation PPTX peut‑elle stocker un chemin relatif pour un objet OLE lié ?**

Le chemin relatif n’est disponible que dans le format PPT plus ancien. Pour PPTX, utilisez un chemin complet accessible aux destinataires ou incorporez le fichier dans la présentation.