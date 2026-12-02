---
title: Hantera OLE-objekt i presentationer i Java
linktitle: Hantera OLE
type: docs
weight: 40
url: /sv/java/manage-ole/
keywords:
- OLE-objekt
- Objektlänkning & inbäddning
- lägga till OLE
- bädda in OLE
- lägga till objekt
- bädda in objekt
- lägga till fil
- bädda in fil
- länkat objekt
- länkat fil
- ändra OLE
- OLE-ikon
- OLE-titel
- extrahera OLE
- extrahera objekt
- extrahera fil
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Bädda in filer, länka Excel-arbetsböcker, uppdatera OLE‑förhandsgranskningar och extrahera inbäddade filer från PowerPoint-presentationer med Aspose.Slides för Java."
---
## **Introduktion**

Object Linking and Embedding (OLE) låter en PowerPoint-bild innehålla ett objekt skapat i ett annat program, till exempel ett diagram från en Excel-arbetsbok. Ett inbäddat objekt lagrar sina data i presentationen. Ett länkat objekt hänvisar till en extern fil.

PowerPoint kan visa objektet som en ikon eller visa en förhandsgranskning av dess innehåll. Att dubbelklicka på objektet aktiverar det för redigering när det associerade programmet är tillgängligt. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) representerar både inbäddade och länkade objekt som ett [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **Lägg till OLE-objektramar på bilder**

För att bädda in en Excel-arbetsbok med ett diagram, skicka arbetsbokens byte‑array och `xlsx`‑tillägget till [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). Tillägget identifierar filtypen så att PowerPoint kan välja det associerade programmet. I detta exempel placerar [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) arbetsboken på den första bilden och dimensionerar ramen så att den täcker bilden.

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

### **Lägg till länkade OLE-objektramar**

Den länkade överlagringen av [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) tar en OLE‑klassidentifierare och sökvägen till källfilen. Här identifierar `Excel.Sheet.12` en Excel‑arbetsbok. Exemplet placerar en 200 × 150‑punkts ram 20 punkter från bildens övre och vänstra kant. Arbetsboken måste förbli åtkomlig på den lagrade sökvägen för att PowerPoint ska kunna öppna den.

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

## **Kom åt OLE-objektramar**

Använd [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) för att läsa filen som lagras i en inbäddad OLE‑ram. Detta exempel inspekterar den första formen på den första bilden och skriver ut filens tillägg och byte‑antal när inbäddade data finns tillgängliga.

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

### **Kom åt egenskaper för länkade OLE-objektramar**

För en länkad ram returnerar [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) true och [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) identifierar källfilen. Exemplet skriver ut den lagrade sökvägen för den första formen på den första bilden. En PPT‑presentation kan också lagra en relativ sökväg, vilket exemplet läser med [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) och skriver ut när den finns.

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

## **Ändra OLE-objektsdata**

{{% alert color="info" title="Note" %}}
Det här exemplet använder [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) för att redigera den inbäddade arbetsboken.
{{% /alert %}}

Exemplet förväntar sig en inbäddad XLSX‑arbetsbok i den första formen på den första bilden. Det öppnar arbetsboken från minnet, skriver en rubrik och tre värden till cellerna E1:E4 på det första kalkylbladet och sparar arbetsboken tillbaka till minnet i XLSX‑format. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) ersätter de data som lagras i ramen så att de redigerade cellerna är tillgängliga när den inbäddade arbetsboken öppnas.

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

## **Bädda in andra filtyper på bilder**

Du kan också bädda in HTML‑dokument, PDF‑filer och ZIP‑arkiv. Detta exempel använder [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) för att placera ett HTML‑dokument och ett ZIP‑arkiv i separata ramar på den första bilden. Genom att anropa [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) med `true` visas varje fil som en ikon som läsaren kan dubbelklicka för att öppna i ett associerat program.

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

## **Ange filtyper för inbäddade objekt**

Tillägget i [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) beskriver formatet på de levererade bytena. Om den första formen på den första bilden redan innehåller ett ZIP‑arkiv med felaktigt tillägg, använd [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) för att korrigera dess typ. Exemplet skriver ut det nuvarande tillägget och sparar samma arkivbyten med `zip`‑tillägget.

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

## **Ange ikonbilder och titlar för inbäddade objekt**

För att anpassa ikonen för ett inbäddat objekt, tilldela en bild från presentationens bildsamling via bildformatet som returneras av [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) och ange rubriken med [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Exemplet använder en PNG‑bild för den första formen på den första bilden och anropar [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) med `true` för att visa ikonen och rubriken.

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

## **Förhindra att en OLE-objektram ändrar storlek och position**

När PowerPoint uppdaterar en länkad objekts förhandsgranskning kan ramen flyttas eller ändra storlek. Anropa [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) med `false` för att begära manuella uppdateringar för den länken. Exemplet tillämpar denna inställning på den första formen på den första bilden när den är en länkad OLE‑ram.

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

## **Extrahera inbäddade filer**

Läs [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) för att extrahera de ursprungliga bytena och [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) för att namnge utdata. Detta exempel skannar toppnivåformerna på den första bilden, hoppar över länkade objekt och skriver varje inbäddad fil till den aktuella katalogen. Formens index skiljer filer med samma tillägg.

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

## **Lista inbäddade och länkade OLE-objekt**

Metoden [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identifierar OLE‑objekttypen som är associerad med ett program. Till exempel identifierar `Word.Document.12` ett Word‑dokument. Det inbäddade filtillägget är ett separat värde. ProgID ensam kan inte bekräfta formatet eller giltigheten för de lagrade data.

Exemplet skannar varje bild i `sample.pptx` och följer [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) in i nästlade grupper. För varje [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) skriver det ut bildnumret, [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) och det ursprungliga ProgID. Ett okänt ProgID visas som lagrat. Ett tomt ProgID lämnar den sista kolumnen tom. Exemplet läser endast metadata, utan att extrahera, öppna eller aktivera OLE‑innehållet.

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

**Vad visas när jag exporterar ett OLE-objekt till PDF eller en bild?**

Exporten visar den ikon eller förhandsgranskningsbild som är synlig på bilden. För att styra dess utseende, ange en anpassad förhandsgranskning innan export. För att inkludera den inbäddade filen som en PDF‑bilaga, anropa [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) med `true`. Detta alternativ är inaktiverat som standard. Se [Bevara inbäddade OLE-filer som PDF-bilagor](/slides/sv/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hur kan jag förhindra oavsiktliga ändringar av en OLE-ram i PowerPoint?**

Använd [formnivå lås](/slides/sv/java/applying-protection-to-presentation/) för att begränsa åtgärder som att flytta eller ändra storlek på ramen.

**Varför flyttar eller ändrar en länkad Excel-objekt storlek när jag öppnar presentationen?**

PowerPoint kan uppdatera förhandsgranskningen med hjälp av dimensionerna för det länkade arbetsbladsområdet. För att hålla dimensionerna konsekventa, anpassa ramen till området eller skala området till en fast ram och tillhandahåll en matchande förhandsgranskning. Se [Lösning för att ändra storlek på arbetsblad](/slides/sv/java/working-solution-for-worksheet-resizing/).

**Kan en PPTX-presentation lagra en relativ sökväg för ett länkat OLE-objekt?**

Den relativa sökvägen är endast tillgänglig i det äldre PPT‑formatet. För PPTX, använd en fullständig sökväg som mottagarna kan komma åt eller bädda in filen i presentationen.