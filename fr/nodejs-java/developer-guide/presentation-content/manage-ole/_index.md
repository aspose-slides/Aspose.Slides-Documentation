---
title: Gérer les objets OLE dans les présentations avec JavaScript
linktitle: Gérer OLE
type: docs
weight: 40
url: /fr/nodejs-java/manage-ole/
keywords:
- objet OLE
- Liaison et incorporation d'objets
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Incorporez des fichiers, liez des classeurs Excel, mettez à jour les aperçus OLE et extrayez les fichiers incorporés des présentations PowerPoint avec Aspose.Slides pour Node.js via Java."
---
## **Introduction**

Object Linking and Embedding (OLE) permet à une diapositive PowerPoint de contenir un objet créé dans une autre application, comme un graphique provenant d'un classeur Excel. Un objet incorporé stocke ses données dans la présentation. Un objet lié fait référence à un fichier externe.

PowerPoint peut afficher l'objet sous forme d'icône ou montrer un aperçu de son contenu. Un double‑clic sur l'objet l'active pour la modification lorsque l'application associée est disponible. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) représente à la fois les objets incorporés et liés comme un [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Ajouter des cadres d'objets OLE aux diapositives**

Pour incorporer un classeur Excel avec un graphique, transmettez les octets du classeur et l'extension `xlsx` à [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). L'extension identifie le type de fichier afin que PowerPoint puisse sélectionner l'application associée. Dans cet exemple, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) place le classeur sur la première diapositive et dimensionne le cadre pour couvrir la diapositive.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const slideSize = presentation.getSlideSize().getSize();

    const workbookBuffer = fs.readFileSync("book.xlsx");
    const workbookBytes = java.newArray("byte", Array.from(new Int8Array(workbookBuffer)));
    const data = new slides.OleEmbeddedDataInfo(workbookBytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Ajouter des cadres d'objets OLE liés**

La surcharge liée de [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) reçoit un identifiant de classe OLE et le chemin du fichier source. Ici, `Excel.Sheet.12` identifie un classeur Excel. L'exemple place un cadre de 200 × 150 points à 20 points du bord supérieur et gauche de la première diapositive. Le classeur doit rester accessible au chemin stocké pour que PowerPoint puisse l'ouvrir.

```javascript
const slides = require("aspose.slides.via.java");
const path = require("path");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const workbookPath = path.resolve("book.xlsx");
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Accéder aux cadres d'objets OLE**

Utilisez [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) pour lire le fichier stocké dans un cadre OLE incorporé. Cet exemple inspecte la première forme de la première diapositive et affiche l'extension du fichier ainsi que le nombre d'octets lorsque des données incorporées sont disponibles.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log(`Embedded file extension: ${data.getEmbeddedFileExtension()}, size: ${bytes.length} bytes.`);
} finally {
    presentation.dispose();
}
```

### **Accéder aux propriétés du cadre d'objet OLE lié**

Pour un cadre lié, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) renvoie true et [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifie le fichier source. L'exemple affiche le chemin stocké pour la première forme de la première diapositive. Une présentation PPT peut également stocker un chemin relatif, que l'exemple lit avec [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) et affiche lorsqu'il est disponible.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.ppt");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    console.log("Linked file:", frame.getLinkPathLong());
    const relativePath = frame.getLinkPathRelative();
    if (relativePath) {
        console.log("Relative path:", relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **Modifier les données d'un objet OLE**

{{% alert color="info" title="Note" %}}
Cet exemple utilise [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) pour modifier le classeur incorporé. Placez le JAR Aspose.Cells dans le répertoire de travail sous le nom `aspose-cells.jar` afin que l'exemple puisse l'ajouter au classpath avant de charger Aspose.Slides.
{{% /alert %}}

L'exemple attend un classeur XLSX incorporé dans la première forme de la première diapositive. Il ouvre le classeur depuis la mémoire, écrit une étiquette et trois valeurs dans les cellules E1:E4 de la première feuille, puis enregistre le classeur de nouveau en mémoire au format XLSX. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) remplace les données stockées dans le cadre afin que les cellules modifiées soient disponibles lorsque le classeur incorporé est ouvert.

```javascript
const java = require("java");
const path = require("path");
java.classpath.push(path.resolve("aspose-cells.jar"));
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    const extension = data.getEmbeddedFileExtension();
    if (!/^\.?xlsx$/i.test(extension)) {
        console.log("The embedded file is not an XLSX workbook.");
        return;
    }

    const workbookBytes = java.newArray("byte", Array.from(bytes));
    const input = java.newInstanceSync("java.io.ByteArrayInputStream", workbookBytes);
    const workbook = java.newInstanceSync("com.aspose.cells.Workbook", input);
    try {
        const cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        const output = java.newInstanceSync("java.io.ByteArrayOutputStream");
        const xlsx = java.getStaticFieldValue("com.aspose.cells.SaveFormat", "XLSX");
        workbook.save(output, xlsx);
        const updatedBytes = java.newArray("byte", Array.from(output.toByteArray()));
        const updatedData = new slides.OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Incorporer d'autres types de fichiers dans les diapositives**

Vous pouvez également incorporer des documents HTML, des PDF et des archives ZIP. Cet exemple utilise [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) pour placer un document HTML et une archive ZIP dans des cadres séparés sur la première diapositive. L'appel à [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) avec `true` affiche chaque fichier sous forme d'icône que le lecteur peut double‑cliquer pour ouvrir dans l'application associée.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const htmlBuffer = fs.readFileSync("sample.html");
    const htmlBytes = java.newArray("byte", Array.from(new Int8Array(htmlBuffer)));
    const htmlData = new slides.OleEmbeddedDataInfo(htmlBytes, "html");
    const htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    const zipBuffer = fs.readFileSync("sample.zip");
    const zipBytes = java.newArray("byte", Array.from(new Int8Array(zipBuffer)));
    const zipData = new slides.OleEmbeddedDataInfo(zipBytes, "zip");
    const zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Définir les types de fichiers pour les objets incorporés**

L'extension dans [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) décrit le format des octets fournis. Si la première forme de la première diapositive contient déjà une archive ZIP avec une extension incorrecte, utilisez [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) pour corriger son type. L'exemple affiche l'extension actuelle et enregistre les mêmes octets d'archive avec l'extension `zip`.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log("Current embedded file extension:", data.getEmbeddedFileExtension());
    const archiveBytes = java.newArray("byte", Array.from(bytes));
    const archiveData = new slides.OleEmbeddedDataInfo(archiveBytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Définir les images d'icône et les titres pour les objets incorporés**

Pour personnaliser l'icône d'un objet incorporé, affectez une image de la collection d'images de la présentation via le format d'image retourné par [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) et définissez la légende avec [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). L'exemple utilise une image PNG pour la première forme de la première diapositive et appelle [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) avec `true` pour afficher l'icône et la légende.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const imageBuffer = fs.readFileSync("image.png");
    const imageBytes = java.newArray("byte", Array.from(new Int8Array(imageBuffer)));
    const iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Empêcher le redimensionnement et le repositionnement d'un cadre d'objet OLE**

Lorsque PowerPoint rafraîchit l'aperçu d'un objet lié, le cadre peut se déplacer ou changer de taille. Appelez [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) avec `false` pour demander des mises à jour manuelles pour ce lien. L'exemple applique ce réglage à la première forme de la première diapositive lorsqu'il s'agit d'un cadre OLE lié.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Extraire les fichiers incorporés**

Lisez [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) pour extraire les octets originaux et [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) pour nommer la sortie. Cet exemple parcourt les formes de niveau supérieur de la première diapositive, ignore les objets liés, et écrit chaque fichier incorporé dans le répertoire courant. L'index de forme distingue les fichiers ayant la même extension.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    let extracted = 0;
    for (let index = 0; index < shapes.size(); index++) {
        const frame = shapes.get_Item(index);
        if (!java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
            continue;
        }

        const data = frame.getEmbeddedData();
        const bytes = data && data.getEmbeddedFileData();
        if (!bytes || bytes.length === 0) {
            console.log(`Shape ${index} contains no embedded file data.`);
            continue;
        }

        const extension = data.getEmbeddedFileExtension() || "";
        const suffix = extension.replace(/^\.+/, "");
        const fileName = "OLE_object_" + index + (suffix ? "." + suffix : "");
        fs.writeFileSync(fileName, Buffer.from(bytes));
        extracted++;
    }

    console.log(`Extracted ${extracted} embedded files.`);
} finally {
    presentation.dispose();
}
```

## **Lister les objets OLE incorporés et liés**

La méthode [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) identifie le type d'objet OLE associé à une application. Par exemple, `Word.Document.12` identifie un document Word. L'extension du fichier incorporé est une valeur distincte. Le ProgID seul ne peut pas confirmer le format ou la validité des données stockées.

L'exemple parcourt chaque diapositive dans `sample.pptx` et suit [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) dans les groupes imbriqués. Pour chaque [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), il affiche le numéro de diapositive, le [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) et le ProgID original. Un ProgID inconnu apparaît tel quel. Un ProgID vide laisse la dernière colonne vide. L'exemple ne lit que les métadonnées, sans extraire, ouvrir ou activer le contenu OLE.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    function reportObjects(shapes, slideNumber) {
        for (let index = 0; index < shapes.size(); index++) {
            const shape = shapes.get_Item(index);
            if (java.instanceOf(shape, "com.aspose.slides.OleObjectFrame")) {
                const progId = shape.getObjectProgId() || "";
                console.log(`${slideNumber} | ${shape.getName()} | ${shape.isObjectLink()} | ${progId}`);
            } else if (java.instanceOf(shape, "com.aspose.slides.GroupShape")) {
                reportObjects(shape.getShapes(), slideNumber);
            }
        }
    }

    console.log("Slide | Shape | IsObjectLink | ObjectProgId");
    const slideCollection = presentation.getSlides();
    for (let index = 0; index < slideCollection.size(); index++) {
        const slide = slideCollection.get_Item(index);
        reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Que se passe-t-il lorsque j'exporte un objet OLE vers PDF ou une image ?**

L'exportation montre l'icône ou l'image d'aperçu visible sur la diapositive. Pour contrôler son apparence, définissez un aperçu personnalisé avant l'exportation. Pour inclure le fichier incorporé comme pièce jointe PDF, appelez [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) avec `true`. Cette option est désactivée par défaut. Voir [Preserve Embedded OLE Files as PDF Attachments](/slides/fr/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Comment puis‑je empêcher les modifications accidentelles d'un cadre OLE dans PowerPoint ?**

Appliquez les [shape-level locks](/slides/fr/nodejs-java/applying-protection-to-presentation/) pour restreindre les actions telles que le déplacement ou le redimensionnement du cadre.

**Pourquoi un objet Excel lié se déplace-t-il ou change-t-il de taille lorsque j'ouvre la présentation ?**

PowerPoint peut rafraîchir l'aperçu en utilisant les dimensions de la plage de la feuille liée. Pour garder les dimensions cohérentes, adaptez le cadre à la plage ou redimensionnez la plage à un cadre fixe et fournissez un aperçu correspondant. Voir [Working Solution for Worksheet Resizing](/slides/fr/nodejs-java/working-solution-for-worksheet-resizing/).

**Une présentation PPTX peut-elle stocker un chemin relatif pour un objet OLE lié ?**

Le chemin relatif n'est disponible que dans l'ancien format PPT. Pour PPTX, utilisez un chemin complet accessible aux destinataires ou incorporez le fichier dans la présentation.