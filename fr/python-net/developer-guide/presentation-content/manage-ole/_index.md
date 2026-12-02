---
title: Gérer les objets OLE dans les présentations avec Python
linktitle: Gérer OLE
type: docs
weight: 40
url: /fr/python-net/manage-ole/
keywords:
- objet OLE
- liaison et incorporation d'objets
- ajouter OLE
- incorporer OLE
- ajouter objet
- incorporer objet
- ajouter fichier
- incorporer fichier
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
- Python
- Aspose.Slides
description: "Incorporez des fichiers, liez des classeurs Excel, mettez à jour les aperçus OLE et extrayez les fichiers incorporés des présentations PowerPoint avec Aspose.Slides for Python via .NET."
---
## **Introduction**

L'Object Linking and Embedding (OLE) permet à une diapositive PowerPoint de contenir un objet créé dans une autre application, tel qu'un graphique provenant d'un classeur Excel. Un objet incorporé stocke ses données dans la présentation. Un objet lié fait référence à un fichier externe.

PowerPoint peut afficher l'objet sous forme d'icône ou montrer un aperçu de son contenu. Un double-clic sur l'objet l'active pour la modification lorsque l'application associée est disponible. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) représente les objets incorporés et liés sous la forme d'un [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Ajouter des cadres d'objets OLE aux diapositives**

Pour incorporer un classeur Excel avec un graphique, transmettez les octets du classeur et l'extension `xlsx` à [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). L'extension identifie le type de fichier afin que PowerPoint puisse sélectionner l'application associée. Dans cet exemple, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) place le classeur sur la première diapositive et ajuste la taille du cadre pour couvrir la diapositive.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    slide_size = presentation.slide_size.size

    file_bytes = Path("book.xlsx").read_bytes()
    data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "xlsx")
    slide.shapes.add_ole_object_frame(0, 0, slide_size.width, slide_size.height, data)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

### **Ajouter des cadres d'objet OLE liés**

La surcharge liée de [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) accepte un identifiant de classe OLE et le chemin vers le fichier source. Ici, `Excel.Sheet.12` identifie un classeur Excel. L'exemple place un cadre de 200 × 150 points à 20 points du bord supérieur et du bord gauche de la première diapositive. Le classeur doit rester accessible à l'emplacement enregistré pour que PowerPoint puisse l'ouvrir.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Accéder aux cadres d'objet OLE**

Utilisez [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) pour lire le fichier stocké dans un cadre OLE incorporé. Cet exemple examine la première forme sur la première diapositive et affiche l'extension du fichier ainsi que le nombre d'octets lorsque les données incorporées sont disponibles.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Embedded file extension: {data.embedded_file_extension}, size: {len(file_bytes)} bytes.")
```

### **Accéder aux propriétés du cadre d'objet OLE lié**

Pour un cadre lié, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) est `True` et [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) identifie le fichier source. L'exemple affiche le chemin stocké pour la première forme sur la première diapositive. Une présentation PPT peut également stocker un chemin relatif dans [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), que l'exemple affiche lorsqu'il est disponible.

```python
import aspose.slides as slides

with slides.Presentation("sample.ppt") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        print(f"Linked file: {frame.link_path_long}")
        if frame.link_path_relative:
            print(f"Relative path: {frame.link_path_relative}")
```

## **Modifier les données d'objet OLE**

{{% alert color="info" title="Note" %}}
Cet exemple utilise [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) pour modifier le classeur incorporé.
{{% /alert %}}

L'exemple suppose qu'un classeur XLSX incorporé se trouve dans la première forme de la première diapositive. Il ouvre le classeur depuis la mémoire, écrit une étiquette et trois valeurs dans les cellules E1:E4 de la première feuille, puis enregistre le classeur à nouveau en mémoire au format XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) remplace les données stockées dans le cadre afin que les cellules modifiées soient disponibles lorsque le classeur incorporé est ouvert.

```python
from io import BytesIO

import aspose.cells as cells
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        elif (data.embedded_file_extension or "").lstrip(".").lower() != "xlsx":
            print("The embedded file is not an XLSX workbook.")
        else:
            workbook = cells.Workbook(BytesIO(file_bytes))
            worksheet_cells = workbook.worksheets[0].cells
            worksheet_cells.get("E1").put_value("E")
            worksheet_cells.get("E2").put_value(12)
            worksheet_cells.get("E3").put_value(14)
            worksheet_cells.get("E4").put_value(15)

            output = BytesIO()
            workbook.save(output, cells.SaveFormat.XLSX)
            updated_bytes = output.getvalue()
            updated_data = slides.dom.ole.OleEmbeddedDataInfo(updated_bytes, "xlsx")
            frame.set_embedded_data(updated_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Incorporer d'autres types de fichiers dans les diapositives**

Vous pouvez également incorporer des documents HTML, des PDF et des archives ZIP. Cet exemple utilise [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) pour placer un document HTML et une archive ZIP dans des cadres séparés sur la première diapositive. Définir [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) à `True` affiche chaque fichier sous forme d'icône que le lecteur peut double-cliquer pour ouvrir dans l'application associée.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    html_bytes = Path("sample.html").read_bytes()
    html_data = slides.dom.ole.OleEmbeddedDataInfo(html_bytes, "html")
    html_frame = slide.shapes.add_ole_object_frame(150, 120, 50, 50, html_data)
    html_frame.is_object_icon = True

    zip_bytes = Path("sample.zip").read_bytes()
    zip_data = slides.dom.ole.OleEmbeddedDataInfo(zip_bytes, "zip")
    zip_frame = slide.shapes.add_ole_object_frame(150, 220, 50, 50, zip_data)
    zip_frame.is_object_icon = True

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Définir les types de fichiers pour les objets incorporés**

L'extension dans [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) décrit le format des octets fournis. Si la première forme de la première diapositive contient déjà une archive ZIP avec une extension incorrecte, utilisez [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) pour corriger son type. L'exemple affiche l'extension actuelle et enregistre les mêmes octets d'archive avec l'extension `zip`.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Current embedded file extension: {data.embedded_file_extension}")
            archive_data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "zip")
            frame.set_embedded_data(archive_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Définir les images d'icône et les titres pour les objets incorporés**

Pour personnaliser l'icône d'un objet incorporé, attribuez une image provenant de la collection d'images de la présentation à [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) et définissez la légende avec [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). L'exemple utilise une image PNG pour la première forme de la première diapositive et active [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) pour afficher l'icône et la légende.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        image_bytes = Path("image.png").read_bytes()
        icon_image = presentation.images.add_image(image_bytes)
        frame.is_object_icon = True
        frame.substitute_picture_format.picture.image = icon_image
        frame.substitute_picture_title = "Embedded workbook"

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Empêcher le redimensionnement et le repositionnement d'un cadre d'objet OLE**

Lorsque PowerPoint rafraîchit l'aperçu d'un objet lié, le cadre peut se déplacer ou changer de taille. Définissez [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) à `False` pour demander des mises à jour manuelles pour ce lien. L'exemple applique ce réglage à la première forme de la première diapositive lorsqu'il s'agit d'un cadre OLE lié.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        frame.update_automatic = False

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Extraire les fichiers incorporés**

Lisez [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) pour extraire les octets originaux et [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) pour nommer la sortie. Cet exemple parcourt les formes de niveau supérieur sur la première diapositive, ignore les objets liés, et écrit chaque fichier incorporé dans le répertoire courant. L'index des formes distingue les fichiers avec la même extension.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes

    extracted = 0
    for index, frame in enumerate(shapes):
        if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
            continue

        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = (data.embedded_file_extension or "").lstrip(".")
        filename = f"OLE_object_{index}.{extension}" if extension else f"OLE_object_{index}"
        Path(filename).write_bytes(file_bytes)
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
```

## **Lister les objets OLE incorporés et liés**

La propriété [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) identifie le type d'objet OLE associé à une application. Par exemple, `Word.Document.12` identifie un document Word. L'extension du fichier incorporé est une valeur distincte. Le ProgID seul ne peut pas confirmer le format ou la validité des données stockées.

L'exemple parcourt chaque diapositive de `sample.pptx` et suit [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) dans les groupes imbriqués. Pour chaque [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/), il affiche le numéro de la diapositive, le [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), et le ProgID d'origine. Un ProgID inconnu apparaît tel qu'il est stocké. Un ProgID vide laisse la dernière colonne vide. L'exemple ne lit que les métadonnées, sans extraire, ouvrir ou activer le contenu OLE.

```python
import aspose.slides as slides


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, slides.OleObjectFrame):
            print(f"{slide_number} | {shape.name} | {shape.is_object_link} | {shape.object_prog_id or ''}")
        elif isinstance(shape, slides.GroupShape):
            report_objects(shape.shapes, slide_number)


with slides.Presentation("sample.pptx") as presentation:
    print("Slide | Shape | is_object_link | object_prog_id")
    for slide in presentation.slides:
        report_objects(slide.shapes, slide.slide_number)
```

## **FAQ**

**Que se passe-t-il lorsque j'exporte un objet OLE vers PDF ou une image ?**

L'export montre l'icône ou l'image d'aperçu visible sur la diapositive. Pour contrôler son apparence, définissez un aperçu personnalisé avant l'export. Pour inclure le fichier incorporé en tant que pièce jointe PDF, activez [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Cette option est désactivée par défaut. Voir [Preserve Embedded OLE Files as PDF Attachments](/slides/fr/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Comment puis‑je empêcher les modifications accidentelles d'un cadre OLE dans PowerPoint ?**

Appliquez les [shape-level locks](/slides/fr/python-net/applying-protection-to-presentation/) pour restreindre les actions comme le déplacement ou le redimensionnement du cadre.

**Pourquoi un objet Excel lié se déplace‑t‑il ou change‑t‑il de taille lorsque j'ouvre la présentation ?**

PowerPoint peut rafraîchir l'aperçu en utilisant les dimensions de la plage de la feuille de calcul liée. Pour maintenir des dimensions cohérentes, adaptez le cadre à la plage ou redimensionnez la plage à un cadre fixe et fournissez un aperçu correspondant. Voir [Working Solution for Worksheet Resizing](/slides/fr/python-net/working-solution-for-worksheet-resizing/).

**Une présentation PPTX peut‑elle stocker un chemin relatif pour un objet OLE lié ?**

Le chemin relatif n'est disponible que dans le format PPT ancien. Pour PPTX, utilisez un chemin complet accessible aux destinataires ou incorporez le fichier dans la présentation.