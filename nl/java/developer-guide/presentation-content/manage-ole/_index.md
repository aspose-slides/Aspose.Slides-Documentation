---
title: Beheer OLE-objecten in presentaties in Java
linktitle: Beheer OLE
type: docs
weight: 40
url: /nl/java/manage-ole/
keywords:
- OLE object
- Objectkoppeling en insluiting
- OLE toevoegen
- OLE insluiten
- object toevoegen
- object insluiten
- bestand toevoegen
- bestand insluiten
- gekoppeld object
- gekoppeld bestand
- OLE wijzigen
- OLE pictogram
- OLE titel
- OLE extraheren
- object extraheren
- bestand extraheren
- PowerPoint
- presentatie
- Java
- Aspose.Slides
description: "Bestanden insluiten, Excel-werkmappen koppelen, OLE-voorbeelden bijwerken en ingebedde bestanden extraheren uit PowerPoint-presentaties met Aspose.Slides voor Java."
---
## **Inleiding**

Object Linking and Embedding (OLE) laat een PowerPoint‑dia een object bevatten dat in een andere toepassing is gemaakt, zoals een grafiek uit een Excel‑werkmap. Een ingebed object slaat zijn gegevens op in de presentatie. Een gekoppeld object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud laten zien. Dubbelklikken op het object activeert het voor bewerking wanneer de bijbehorende toepassing beschikbaar is. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) vertegenwoordigt zowel ingebedde als gekoppelde objecten als een [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **OLE‑objectframes toevoegen aan dia's**

Om een Excel‑werkmap met een grafiek in te sluiten, geef je de bytes van de werkmap en de extensie `xlsx` door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de bijbehorende toepassing kan selecteren. In dit voorbeeld plaatst [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) de werkmap op de eerste dia en stelt het frame zo in dat het de dia volledig bedekt.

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

### **Gelinkte OLE‑objectframes toevoegen**

De gekoppelde overload van [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) neemt een OLE‑klasse‑identificatie en het pad naar het bronbestand. Hieridentificeert `Excel.Sheet.12` een Excel‑werkmap. Het voorbeeld plaatst een frame van 200 × 150 punt 20 punten vanaf de boven‑ en linkerrand van de eerste dia. De werkmap moet toegankelijk blijven op het opgeslagen pad zodat PowerPoint deze kan openen.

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

## **Toegang tot OLE‑objectframes**

Gebruik [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) om het bestand te lezen dat is opgeslagen in een ingebed OLE‑frame. Dit voorbeeld inspecteert de eerste vorm op de eerste dia en geeft de bestandsextensie en het aantal bytes weer wanneer ingebedde gegevens beschikbaar zijn.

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

### **Toegang tot eigenschappen van gelinkte OLE‑objectframes**

Voor een gekoppeld frame geeft [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) **true** terug en identificeert [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) het bronbestand. Het voorbeeld drukt het opgeslagen pad af voor de eerste vorm op de eerste dia. Een PPT‑presentatie kan ook een relatief pad opslaan, dat het voorbeeld uitleest met [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) en afdrukt wanneer beschikbaar.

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

## **OLE‑objectgegevens wijzigen**

{{% alert color="info" title="Note" %}}
Dit voorbeeld gebruikt [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) om de ingebedde werkmap te bewerken.
{{% /alert %}}

Het voorbeeld gaat uit van een ingebedde XLSX‑werkmap in de eerste vorm op de eerste dia. Het opent de werkmap uit het geheugen, schrijft een label en drie waarden naar de cellen E1:E4 op het eerste werkblad, en slaat de werkmap terug op in het geheugen in XLSX‑formaat. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) vervangt de in het frame opgeslagen gegevens zodat de bewerkte cellen beschikbaar zijn wanneer de ingebedde werkmap wordt geopend.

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

## **Andere bestandstypen insluiten in dia's**

U kunt ook HTML‑documenten, PDF‑bestanden en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) om een HTML‑document en een ZIP‑archief in afzonderlijke frames op de eerste dia te plaatsen. Door [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) met `true` aan te roepen, wordt elk bestand weergegeven als een pictogram dat de lezer kan dubbelklikken om te openen in een bijbehorende toepassing.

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

## **Bestandstypen instellen voor ingesloten objecten**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) beschrijft het formaat van de aangeleverde bytes. Als de eerste vorm op de eerste dia al een ZIP‑archief met een onjuiste extensie bevat, gebruik dan [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) om het type te corrigeren. Het voorbeeld drukt de huidige extensie af en slaat dezelfde archief‑bytes opnieuw op met de extensie `zip`.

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

## **Pictogramafbeeldingen en -titels instellen voor ingesloten objecten**

Om het pictogram van een ingebed object aan te passen, kent u een afbeelding uit de afbeeldingscollectie van de presentatie toe via het afbeeldingsformaat dat wordt teruggegeven door [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) en stelt u de bijschrifttekst in met [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en roept [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) met `true` aan om het pictogram en het bijschrift weer te geven.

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

## **Voorkomen dat een OLE‑objectframe wordt vergroot en verplaatst**

Wanneer PowerPoint een voorbeeld van een gekoppeld object vernieuwt, kan het frame verplaatsen of van grootte veranderen. Roep [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) met `false` aan om handmatige updates voor die koppeling te vragen. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gekoppeld OLE‑frame is.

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

## **Ingesloten bestanden extraheren**

Lees [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) om de oorspronkelijke bytes te extraheren en [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) om de uitvoer een naam te geven. Dit voorbeeld scant de vormen op de bovenste laag van de eerste dia, slaat gekoppelde objecten over, en schrijft elk ingebed bestand naar de huidige map. De vorm‑index maakt onderscheid tussen bestanden met dezelfde extensie.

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

## **Ingesloten en gelinkte OLE‑objecten weergeven**

De methode [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identificeert het OLE‑objecttype dat aan een toepassing is gekoppeld. Bijvoorbeeld, `Word.Document.12` identificeert een Word‑document. De ingebedde bestandsextensie is een aparte waarde. Alleen de ProgID kan niet bevestigen of het formaat of de geldigheid van de opgeslagen gegevens correct is.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) naar geneste groepen. Voor elk [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) drukt het het diacijfer, de [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) en de originele ProgID af. Een onbekende ProgID wordt weergegeven zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metadata, zonder het OLE‑inhoud te extraheren, te openen of te activeren.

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

## **Veelgestelde vragen**

**Wat wordt weergegeven wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**

De export toont het pictogram of voorbeeldbeeld dat zichtbaar is op de dia. Om het uiterlijk te besturen, stelt u vóór het exporteren een aangepast voorbeeld in. Om het ingebedde bestand als PDF‑bijlage op te nemen, roept u [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) met `true` aan. Deze optie is standaard uitgeschakeld. Zie [Preserve Embedded OLE Files as PDF Attachments](/slides/nl/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik onbedoelde wijzigingen aan een OLE‑frame in PowerPoint voorkomen?**

Pas [shape‑level locks](/slides/nl/java/applying-protection-to-presentation/) toe om handelingen zoals verplaatsen of wijzigen van de grootte van het frame te beperken.

**Waarom verplaatst of verandert een gekoppeld Excel‑object van grootte wanneer ik de presentatie open?**

PowerPoint kan het voorbeeld vernieuwen met de afmetingen van het gekoppelde werkbladbereik. Om de afmetingen consistent te houden, past u het frame aan op het bereik of schaalt u het bereik naar een vast frame en levert u een overeenkomend voorbeeld. Zie [Working Solution for Worksheet Resizing](/slides/nl/java/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad opslaan voor een gekoppeld OLE‑object?**

Een relatief pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX dient u een volledig pad te gebruiken dat ontvangers kunnen bereiken of het bestand in de presentatie in te sluiten.