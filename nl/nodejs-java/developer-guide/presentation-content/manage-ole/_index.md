---
title: OLE-objecten beheren in presentaties met JavaScript
linktitle: OLE beheren
type: docs
weight: 40
url: /nl/nodejs-java/manage-ole/
keywords:
- OLE-object
- Object koppeling & insluiting
- OLE toevoegen
- OLE insluiten
- object toevoegen
- object insluiten
- bestand toevoegen
- bestand insluiten
- gekoppeld object
- gekoppeld bestand
- OLE wijzigen
- OLE-pictogram
- OLE-titel
- OLE extraheren
- object extraheren
- bestand extraheren
- PowerPoint
- presentatie
- Node.js
- JavaScript
- Aspose.Slides
description: "Bestanden insluiten, Excel-werkboeken koppelen, OLE-voorbeelden bijwerken en ingebedde bestanden extraheren uit PowerPoint-presentaties met Aspose.Slides voor Node.js via Java."
---
## **Inleiding**

Object Linking and Embedding (OLE) maakt het mogelijk dat een PowerPoint-dia een object bevat dat is gemaakt in een andere toepassing, bijvoorbeeld een grafiek uit een Excel-werkmap. Een ingebed object slaat zijn gegevens op in de presentatie. Een gekoppeld object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud tonen. Door op het object te dubbelklikken wordt het geactiveerd voor bewerking wanneer de gekoppelde toepassing beschikbaar is. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) vertegenwoordigt zowel ingebedde als gekoppelde objecten als een [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Ole-objectframes toevoegen aan dia's**

Om een Excel-werkmap met een grafiek in te sluiten, geeft u de bytes van de werkmap en de extensie `xlsx` door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de gekoppelde toepassing kan selecteren. In dit voorbeeld plaatst [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) de werkmap op de eerste dia en past het formaat van het frame aan zodat het de dia volledig bedekt.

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

### **Gekoppelde OLE-objectframes toevoegen**

De gekoppelde overload van [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) neemt een OLE-klasse‑identificator en het pad naar het bronbestand. Hier identificeert `Excel.Sheet.12` een Excel‑werkmap. Het voorbeeld plaatst een frame van 200 × 150 punten, 20 punten vanaf de boven‑ en linkerrand van de eerste dia. De werkmap moet toegankelijk blijven op het opgeslagen pad zodat PowerPoint deze kan openen.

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

## **OLE-objectframes benaderen**

Gebruik [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) om het bestand te lezen dat is opgeslagen in een ingebed OLE‑frame. Dit voorbeeld onderzoekt de eerste vorm op de eerste dia en toont de bestandsextensie en het aantal bytes wanneer ingebedde gegevens beschikbaar zijn.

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

### **Eigenschappen van gekoppelde OLE-objectframes benaderen**

Voor een gekoppeld frame geeft [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) true terug en identificeert [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) het bronbestand. Het voorbeeld toont het opgeslagen pad voor de eerste vorm op de eerste dia. Een PPT‑presentatie kan ook een relatieve pad opslaan, die het voorbeeld leest met [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) en toont wanneer beschikbaar.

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

## **OLE-objectgegevens wijzigen**

{{% alert color="info" title="Note" %}}
Het voorbeeld gebruikt [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) om de ingebedde werkmap te bewerken. Plaats de Aspose.Cells‑JAR in de werkmap onder de naam `aspose-cells.jar` zodat het voorbeeld deze aan de classpath kan toevoegen voordat Aspose.Slides wordt geladen.
{{% /alert %}}

Het voorbeeld verwacht een ingebedde XLSX‑werkmap in de eerste vorm op de eerste dia. Het opent de werkmap vanuit het geheugen, schrijft een label en drie waarden naar de cellen E1:E4 op het eerste werkblad, en slaat de werkmap opnieuw op in het geheugen in XLSX‑formaat. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) vervangt de gegevens die in het frame zijn opgeslagen zodat de bewerkte cellen beschikbaar zijn wanneer de ingebedde werkmap wordt geopend.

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

## **Andere bestandstypen insluiten in dia's**

U kunt ook HTML‑documenten, PDF‑bestanden en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) om een HTML‑document en een ZIP‑archief in afzonderlijke frames op de eerste dia te plaatsen. Door [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) aan te roepen met `true` wordt elk bestand als een pictogram weergegeven dat de lezer kan dubbelklikken om te openen in een gekoppelde toepassing.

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

## **Bestandstypen voor ingebedde objecten instellen**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) beschrijft het formaat van de aangeleverde bytes. Als de eerste vorm op de eerste dia al een ZIP‑archief met een onjuiste extensie bevat, gebruik dan [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) om het type te corrigeren. Het voorbeeld toont de huidige extensie en slaat dezelfde archief‑bytes op met de `zip`‑extensie.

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

## **Pictogramafbeeldingen en titels voor ingebedde objecten instellen**

Om het pictogram voor een ingebed object aan te passen, wijst u een afbeelding uit de afbeeldingenverzameling van de presentatie toe via het afbeeldingsformaat dat wordt geretourneerd door [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) en stelt u het bijschrift in met [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en roept [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) aan met `true` om het pictogram en bijschrift weer te geven.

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

## **Voorkom dat een OLE-objectframe wordt geschaald of verplaatst**

Wanneer PowerPoint het voorbeeld van een gekoppeld object vernieuwt, kan het frame verschuiven of van grootte veranderen. Roep [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) aan met `false` om handmatige updates voor die koppeling te verzoeken. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gekoppeld OLE‑frame is.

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

## **Ingebedde bestanden extraheren**

Lees [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) om de oorspronkelijke bytes te extraheren en [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) om de uitvoer te benoemen. Dit voorbeeld scant de bovenliggende vormen op de eerste dia, slaat gekoppelde objecten over en schrijft elk ingebed bestand naar de huidige map. De vorm‑index onderscheidt bestanden met dezelfde extensie.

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

## **Ingebedde en gekoppelde OLE-objecten weergeven**

De methode [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) identificeert het OLE‑objecttype dat aan een toepassing is gekoppeld. Bijvoorbeeld identificeert `Word.Document.12` een Word‑document. De extensie van het ingebedde bestand is een afzonderlijke waarde. De ProgID op zichzelf kan het formaat of de geldigheid van de opgeslagen gegevens niet bevestigen.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) in geneste groepen. Voor elke [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) toont het het slidennummer, de [naam van vorm](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) en de oorspronkelijke ProgID. Een onbekende ProgID verschijnt zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metagegevens, zonder de OLE‑inhoud te extraheren, te openen of te activeren.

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

**Wat wordt er weergegeven wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**

De export toont het pictogram of de voorbeeldafbeelding die op de dia zichtbaar is. Om het uiterlijk te bepalen, stelt u vóór het exporteren een aangepast voorbeeld in. Om het ingebedde bestand als PDF‑bijlage op te nemen, roept u [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) aan met `true`. Deze optie is standaard uitgeschakeld. Zie [Ingebedde OLE‑bestanden behouden als PDF‑bijlagen](/slides/nl/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik per ongeluk wijzigingen aan een OLE‑frame in PowerPoint voorkomen?**

Pas [vergrendelingen op vormniveau](/slides/nl/nodejs-java/applying-protection-to-presentation/) toe om bewerkingen zoals het verplaatsen of schalen van het frame te beperken.

**Waarom verschuift of verandert een gekoppeld Excel‑object van grootte wanneer ik de presentatie open?**

PowerPoint kan het voorbeeld vernieuwen met de afmetingen van het gekoppelde werkbladbereik. Om de afmetingen consistent te houden, past u het frame aan op het bereik of schaalt u het bereik naar een vast frame en levert u een bijpassend voorbeeld. Zie [Werkende oplossing voor werkbladherdimensionering](/slides/nl/nodejs-java/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad voor een gekoppeld OLE‑object opslaan?**

Het relatieve pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX gebruikt u een volledig pad dat de ontvangers kunnen bereiken of embed het bestand in de presentatie.