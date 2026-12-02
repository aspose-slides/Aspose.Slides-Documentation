---
title: Gestion des objets OLE dans les présentations en Java
linktitle: Gestion OLE
type: docs
weight: 40
url: /fr/java/manage-ole/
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
- Java
- Aspose.Slides
description: "Incorporez des fichiers, liez des classeurs Excel, mettez à jour les aperçus OLE et extrayez les fichiers incorporés des présentations PowerPoint avec Aspose.Slides for Java."
---
## **Introduction**

Object Linking and Embedding (OLE) permet à une diapositive PowerPoint de contenir un objet créé dans une autre application, comme un graphique provenant d’un classeur Excel. Un objet incorporé stocke ses données dans la présentation. Un objet lié fait référence à un fichier externe.

PowerPoint peut afficher l’objet sous forme d’icône ou montrer un aperçu de son contenu. Un double‑clic sur l’objet l’active pour la modification lorsque l’application associée est disponible. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) représente les objets incorporés et liés sous forme de [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **Add OLE Object Frames to Slides**

Pour incorporer un classeur Excel avec un graphique, transmettez les octets du classeur et l’extension `xlsx` à [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). L’extension identifie le type de fichier afin que PowerPoint puisse sélectionner l’application associée. Dans cet exemple, [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) place le classeur sur la première diapositive et ajuste la taille du cadre pour couvrir la diapositive.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Add Linked OLE Object Frames**

La surcharge liée de [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) accepte un identifiant de classe OLE et le chemin vers le fichier source. Ici, `Excel.Sheet.12` identifie un classeur Excel. L’exemple place un cadre de 200 × 150 points à 20 points du haut et du bord gauche de la première diapositive. Le classeur doit rester accessible au chemin stocké pour que PowerPoint puisse l’ouvrir.

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Access OLE Object Frames**

Utilisez [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) pour lire le fichier stocké dans un cadre OLE incorporé. Cet exemple examine la première forme de la première diapositive et affiche l’extension du fichier ainsi que le nombre d’octets lorsque des données incorporées sont disponibles.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.printf("Embedded file extension: %s, size: %d bytes.%n", data.getEmbeddedFileExtension(), bytes.length);
} finally {
    presentation.dispose();
}
```

### **Access Linked OLE Object Frame Properties**

Pour un cadre lié, [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) renvoie true et [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) indique le fichier source. L’exemple affiche le chemin stocké pour la première forme de la première diapositive. Une présentation PPT peut également stocker un chemin relatif, que l’exemple lit avec [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) et affiche lorsqu’il est disponible.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.ppt");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    System.out.println("Linked file: " + frame.getLinkPathLong());
    String relativePath = frame.getLinkPathRelative();
    if (relativePath != null && !relativePath.isEmpty()) {
        System.out.println("Relative path: " + relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **Change OLE Object Data**

{{% alert color="info" title="Note" %}}
Cet exemple utilise [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) pour modifier le classeur incorporé.
{{% /alert %}}

L’exemple s’attend à trouver un classeur XLSX incorporé dans la première forme de la première diapositive. Il ouvre le classeur depuis la mémoire, écrit une étiquette et trois valeurs dans les cellules E1:E4 de la première feuille, puis enregistre le classeur à nouveau en mémoire au format XLSX. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) remplace les données stockées dans le cadre afin que les cellules modifiées soient disponibles lorsque le classeur incorporé est ouvert.

```java
import com.aspose.slides.*;
import com.aspose.cells.Cells;
import com.aspose.cells.Workbook;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import com.aspose.cells.FileFormatType;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    String extension = data.getEmbeddedFileExtension();
    if (!"xlsx".equalsIgnoreCase(extension) && !".xlsx".equalsIgnoreCase(extension)) {
        System.out.println("The embedded file is not an XLSX workbook.");
        return;
    }

    ByteArrayInputStream input = new ByteArrayInputStream(bytes);
    Workbook workbook = new Workbook(input);
    try {
        Cells cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        ByteArrayOutputStream output = new ByteArrayOutputStream();
        workbook.save(output, FileFormatType.XLSX);
        byte[] updatedBytes = output.toByteArray();
        OleEmbeddedDataInfo updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Embed Other File Types in Slides**

Vous pouvez également incorporer des documents HTML, des PDF et des archives ZIP. Cet exemple utilise [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) pour placer un document HTML et une archive ZIP dans des cadres séparés sur la première diapositive. Appeler [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) avec `true` affiche chaque fichier sous forme d’icône que le lecteur peut double‑cliquer pour ouvrir dans l’application associée.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set File Types for Embedded Objects**

L’extension dans [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) décrit le format des octets fournis. Si la première forme de la première diapositive contient déjà une archive ZIP avec une extension incorrecte, utilisez [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) pour corriger son type. L’exemple affiche l’extension actuelle et enregistre les mêmes octets d’archive avec l’extension `zip`.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.println("Current embedded file extension: " + data.getEmbeddedFileExtension());
    OleEmbeddedDataInfo archiveData = new OleEmbeddedDataInfo(bytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set Icon Images and Titles for Embedded Objects**

Pour personnaliser l’icône d’un objet incorporé, affectez une image provenant de la collection d’images de la présentation via le format d’image renvoyé par [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) et définissez la légende avec [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). L’exemple utilise une image PNG pour la première forme de la première diapositive et appelle [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) avec `true` pour afficher l’icône et la légende.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Prevent an OLE Object Frame from Being Resized and Repositioned**

Lorsque PowerPoint rafraîchit l’aperçu d’un objet lié, le cadre peut se déplacer ou changer de taille. Appelez [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) avec `false` pour demander des mises à jour manuelles de ce lien. L’exemple applique ce paramètre à la première forme de la première diapositive lorsque celle‑ci est un cadre OLE lié.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Extract Embedded Files**

Lisez [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) pour extraire les octets originaux et [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) pour nommer la sortie. Cet exemple parcourt les formes de niveau supérieur de la première diapositive, ignore les objets liés et écrit chaque fichier incorporé dans le répertoire actuel. L’index de la forme permet de distinguer les fichiers ayant la même extension.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    int extracted = 0;
    for (int index = 0; index < shapes.size(); index++) {
        IShape shape = shapes.get_Item(index);
        if (!(shape instanceof IOleObjectFrame)) {
            continue;
        }
        IOleObjectFrame frame = (IOleObjectFrame) shape;
        if (frame.isObjectLink()) {
            continue;
        }

        IOleEmbeddedDataInfo data = frame.getEmbeddedData();
        byte[] bytes = data == null ? null : data.getEmbeddedFileData();
        if (bytes == null || bytes.length == 0) {
            System.out.printf("Shape %d contains no embedded file data.%n", index);
            continue;
        }

        String extension = data.getEmbeddedFileExtension();
        String suffix = extension == null ? "" : extension.replaceFirst("^\\.+", "");
        String fileName = "OLE_object_" + index + (suffix.isEmpty() ? "" : "." + suffix);
        Files.write(Paths.get(fileName), bytes);
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **List Embedded and Linked OLE Objects**

La méthode [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identifie le type d’objet OLE associé à une application. Par exemple, `Word.Document.12` identifie un document Word. L’extension du fichier incorporé est une valeur distincte. Le ProgID seul ne peut pas confirmer le format ou la validité des données stockées.

L’exemple parcourt chaque diapositive de `sample.pptx` et suit [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) dans les groupes imbriqués. Pour chaque [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/), il affiche le numéro de diapositive, le [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) et le ProgID d’origine. Un ProgID inconnu apparaît tel qu’il est stocké. Un ProgID vide laisse la dernière colonne vide. L’exemple ne lit que les métadonnées, sans extraire, ouvrir ou activer le contenu OLE.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    class ObjectReporter {
        void reportObjects(IShapeCollection shapes, int slideNumber) {
            for (IShape shape : shapes) {
                if (shape instanceof IOleObjectFrame) {
                    IOleObjectFrame frame = (IOleObjectFrame) shape;
                    String progId = frame.getObjectProgId();
                    System.out.printf("%d | %s | %b | %s%n", slideNumber, shape.getName(), frame.isObjectLink(), progId == null ? "" : progId);
                } else if (shape instanceof IGroupShape) {
                    IGroupShape group = (IGroupShape) shape;
                    reportObjects(group.getShapes(), slideNumber);
                }
            }
        }
    }

    System.out.println("Slide | Shape | IsObjectLink | ObjectProgId");
    ObjectReporter reporter = new ObjectReporter();
    for (ISlide slide : presentation.getSlides()) {
        reporter.reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**What appears when I export an OLE object to PDF or an image?**  
L’exportation montre l’icône ou l’image d’aperçu visible sur la diapositive. Pour contrôler son apparence, définissez un aperçu personnalisé avant l’exportation. Pour inclure le fichier incorporé comme pièce jointe PDF, appelez [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) avec `true`. Cette option est désactivée par défaut. Voir [Preserve Embedded OLE Files as PDF Attachments](/slides/fr/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**How can I prevent accidental changes to an OLE frame in PowerPoint?**  
Appliquez les [shape-level locks](/slides/fr/java/applying-protection-to-presentation/) pour restreindre les actions telles que le déplacement ou le redimensionnement du cadre.

**Why does a linked Excel object move or change size when I open the presentation?**  
PowerPoint peut rafraîchir l’aperçu en utilisant les dimensions de la plage de la feuille de calcul liée. Pour maintenir des dimensions cohérentes, adaptez le cadre à la plage ou redimensionnez la plage à un cadre fixe et fournissez un aperçu correspondant. Voir [Working Solution for Worksheet Resizing](/slides/fr/java/working-solution-for-worksheet-resizing/).

**Can a PPTX presentation store a relative path for a linked OLE object?**  
Le chemin relatif n’est disponible que dans le format PPT ancien. Pour PPTX, utilisez un chemin complet accessible aux destinataires ou incorporez le fichier dans la présentation.