---
title: Hantera OLE-objekt i presentationer med JavaScript
linktitle: Hantera OLE
type: docs
weight: 40
url: /sv/nodejs-java/manage-ole/
keywords:
- OLE-objekt
- Objektlänkning och inbäddning
- lägg till OLE
- bädda in OLE
- lägg till objekt
- bädda in objekt
- lägg till fil
- bädda in fil
- länkat objekt
- länkad fil
- ändra OLE
- OLE-ikon
- OLE-titel
- extrahera OLE
- extrahera objekt
- extrahera fil
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Bädda in filer, länka Excel-arbetsböcker, uppdatera OLE-förhandsgranskningar och extrahera inbäddade filer från PowerPoint-presentationer med Aspose.Slides för Node.js via Java."
---
## **Introduktion**

Object Linking and Embedding (OLE) låter ett PowerPoint‑bildblad innehålla ett objekt skapat i ett annat program, till exempel ett diagram från en Excel‑arbetsbok. Ett inbäddat objekt lagrar sina data i presentationen. Ett länkat objekt refererar till en extern fil.

PowerPoint kan visa objektet som en ikon eller visa en förhandsgranskning av dess innehåll. Att dubbelklicka på objektet aktiverar det för redigering när det associerade programmet är tillgängligt. [Aspose.Slides för Node.js via Java](https://products.aspose.com/slides/nodejs-java/) representerar både inbäddade och länkade objekt som en [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Lägg till OLE‑objekt‑ramar på bilder**

För att bädda in en Excel‑arbetsbok med ett diagram, skicka arbetsbokens byte‑array och `xlsx`‑tillägget till [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). Tillägget identifierar filtypen så att PowerPoint kan välja det associerade programmet. I det här exemplet placerar [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) arbetsboken på den första bilden och anpassar ramen så att den täcker bilden.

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

### **Lägg till länkade OLE‑objekt‑ramar**

Den länkade överlagringen av [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) tar en OLE‑klassidentifierare och sökvägen till källfilen. Här identifierar `Excel.Sheet.12` en Excel‑arbetsbok. Exemplet placerar en ram på 200 × 150 punkter 20 punkter från bildens övre och vänstra kant på den första bilden. Arbetsboken måste förbli åtkomlig på den lagrade sökvägen för att PowerPoint ska kunna öppna den.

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

## **Åtkomst till OLE‑objekt‑ramar**

Använd [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) för att läsa filen som lagras i en inbäddad OLE‑ram. Detta exempel granskar den första formen på den första bilden och skriver ut filändelsen och byte‑antalet när inbäddade data är tillgängliga.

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

### **Åtkomst till egenskaper för länkad OLE‑objekt‑ram**

För en länkad ram returnerar [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) true och [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifierar källfilen. Exemplet skriver ut den lagrade sökvägen för den första formen på den första bilden. En PPT‑presentation kan också lagra en relativ sökväg, vilket exemplet läser med [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) och skriver ut när den finns tillgänglig.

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

## **Ändra OLE‑objektdata**

{{% alert color="info" title="Note" %}}
Detta exempel använder [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) för att redigera den inbäddade arbetsboken. Placera Aspose.Cells‑JAR‑filen i arbetskatalogen som `aspose-cells.jar` så att exemplet kan lägga till den i klassökvägen innan Aspose.Slides laddas.
{{% /alert %}}

Exemplet förväntar sig en inbäddad XLSX‑arbetsbok i den första formen på den första bilden. Det öppnar arbetsboken från minnet, skriver en etikett och tre värden till cellerna E1:E4 på det första kalkylbladet och sparar arbetsboken tillbaka till minnet i XLSX‑format. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) ersätter de data som lagras i ramen så att de redigerade cellerna är tillgängliga när den inbäddade arbetsboken öppnas.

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

## **Bädda in andra filtyper på bilder**

Du kan också bädda in HTML‑dokument, PDF‑filer och ZIP‑arkiv. Detta exempel använder [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) för att placera ett HTML‑dokument och ett ZIP‑arkiv i separata ramar på den första bilden. Genom att anropa [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) med `true` visas varje fil som en ikon som läsaren kan dubbelklicka på för att öppna i ett associerat program.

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

## **Ange filtyper för inbäddade objekt**

Tillägget i [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) beskriver formatet på de tillhandahållna bytena. Om den första formen på den första bilden redan innehåller ett ZIP‑arkiv med felaktig filändelse, använd [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) för att korrigera dess typ. Exemplet skriver ut den aktuella filändelsen och sparar samma arkivbyten med `zip`‑tillägget.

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

## **Ange ikonbilder och titlar för inbäddade objekt**

För att anpassa ikonen för ett inbäddat objekt, tilldela en bild från presentationens bildsamling via bildformatet som returneras av [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) och ange rubriken med [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Exemplet använder en PNG‑bild för den första formen på den första bilden och anropar [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) med `true` för att visa ikonen och rubriken.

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

## **Förhindra att en OLE‑objekt‑ram ändras i storlek eller position**

När PowerPoint uppdaterar förhandsgranskningen av ett länkat objekt kan ramen flyttas eller ändra storlek. Anropa [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) med `false` för att begära manuella uppdateringar för den länken. Exemplet tillämpar denna inställning på den första formen på den första bilden när den är en länkad OLE‑ram.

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

## **Extrahera inbäddade filer**

Läs [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) för att extrahera de ursprungliga bytena och [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) för att namnge utdata. Detta exempel skannar top‑nivåformerna på den första bilden, hoppar över länkade objekt och skriver varje inbäddad fil till den aktuella katalogen. Form‑indexet skiljer filer med samma filändelse.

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

## **Lista inbäddade och länkade OLE‑objekt**

[getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId)-metoden identifierar OLE‑objekttypen som är associerad med ett program. Till exempel identifierar `Word.Document.12` ett Word‑dokument. Den inbäddade filändelsen är ett separat värde. ProgID‑en ensam kan inte bekräfta formatet eller giltigheten för de lagrade data.

Exemplet skannar varje bild i `sample.pptx` och följer [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) in i nästlade grupper. För varje [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) skriver det ut bildnumret, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) och den ursprungliga ProgID‑en. En okänd ProgID visas som den är lagrad. En tom ProgID lämnar den sista kolumnen tom. Exemplet läser endast metadata, utan att extrahera, öppna eller aktivera OLE‑innehållet.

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

## **Vanliga frågor**

**Vad visas när jag exporterar ett OLE‑objekt till PDF eller en bild?**

Exporten visar ikonen eller förhandsgranskningsbilden som syns på bilden. För att styra dess utseende, ange en anpassad förhandsgranskning innan du exporterar. För att inkludera den inbäddade filen som en PDF‑bilaga, anropa [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) med `true`. Detta alternativ är inaktiverat som standard. Se [Preserve Embedded OLE Files as PDF Attachments](/slides/sv/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hur kan jag förhindra oavsiktliga ändringar av en OLE‑ram i PowerPoint?**

Använd [shape-level locks](/slides/sv/nodejs-java/applying-protection-to-presentation/) för att begränsa åtgärder som att flytta eller ändra storlek på ramen.

**Varför flyttar eller ändrar ett länkat Excel‑objekt storlek när jag öppnar presentationen?**

PowerPoint kan uppdatera förhandsgranskningen med hjälp av dimensionerna på det länkade kalkylbladsområdet. För att hålla dimensionerna konsekventa, anpassa ramen till området eller skala området till en fast ram och tillhandahåll en matchande förhandsgranskning. Se [Working Solution for Worksheet Resizing](/slides/sv/nodejs-java/working-solution-for-worksheet-resizing/).

**Kan en PPTX‑presentation lagra en relativ sökväg för ett länkat OLE‑objekt?**

Den relativa sökvägen är endast tillgänglig i det äldre PPT‑formatet. För PPTX, använd en fullständig sökväg som mottagarna kan komma åt eller bädda in filen i presentationen.