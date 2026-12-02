---
title: Gestire gli oggetti OLE nelle presentazioni in Java
linktitle: Gestire OLE
type: docs
weight: 40
url: /it/java/manage-ole/
keywords:
- oggetto OLE
- Collegamento e incorporamento di oggetti
- aggiungi OLE
- incorpora OLE
- aggiungi oggetto
- incorpora oggetto
- aggiungi file
- incorpora file
- oggetto collegato
- file collegato
- modifica OLE
- icona OLE
- titolo OLE
- estrai OLE
- estrai oggetto
- estrai file
- PowerPoint
- presentazione
- Java
- Aspose.Slides
description: "Incorpora file, collega cartelle di lavoro Excel, aggiorna le anteprime OLE e estrai i file incorporati dalle presentazioni PowerPoint con Aspose.Slides per Java."
---
## **Introduzione**

Object Linking and Embedding (OLE) consente a una diapositiva PowerPoint di contenere un oggetto creato in un'altra applicazione, ad esempio un grafico da una cartella di lavoro Excel. Un oggetto incorporato memorizza i suoi dati nella presentazione. Un oggetto collegato fa riferimento a un file esterno.

PowerPoint può visualizzare l'oggetto come icona o mostrare un'anteprima del suo contenuto. Facendo doppio clic sull'oggetto lo si attiva per la modifica quando l'applicazione associata è disponibile. [Aspose.Slides per Java](https://products.aspose.com/slides/java/) rappresenta sia gli oggetti incorporati che quelli collegati come un [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **Aggiungere Frame OLE alle Diapositive**

Per incorporare una cartella di lavoro Excel con un grafico, passa i byte della cartella di lavoro e l'estensione `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). L'estensione identifica il tipo di file in modo che PowerPoint possa selezionare l'applicazione associata. In questo esempio, [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) posiziona la cartella di lavoro sulla prima diapositiva e dimensiona il frame per coprire l'intera diapositiva.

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

### **Aggiungere Frame OLE Collegati**

La versione collegata di [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) accetta un identificatore di classe OLE e il percorso al file sorgente. Qui, `Excel.Sheet.12` identifica una cartella di lavoro Excel. L'esempio posiziona un frame di 200 × 150 punti a 20 punti dal bordo superiore e sinistro della prima diapositiva. La cartella di lavoro deve rimanere accessibile nel percorso memorizzato affinché PowerPoint possa aprirla.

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

## **Accedere ai Frame OLE**

Utilizza [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) per leggere il file memorizzato in un frame OLE incorporato. Questo esempio esamina la prima forma nella prima diapositiva e stampa l'estensione del file e il conteggio dei byte quando i dati incorporati sono disponibili.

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

### **Accedere alle Proprietà del Frame OLE Collegato**

Per un frame collegato, [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) restituisce true e [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) identifica il file sorgente. L'esempio stampa il percorso memorizzato per la prima forma nella prima diapositiva. Una presentazione PPT può anche memorizzare un percorso relativo, che l'esempio legge con [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) e stampa se disponibile.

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

## **Modificare i Dati dell'Oggetto OLE**

{{% alert color="info" title="Note" %}}
Questo esempio utilizza [Aspose.Cells per Java](https://docs.aspose.com/cells/java/) per modificare la cartella di lavoro incorporata.
{{% /alert %}}

L'esempio si aspetta una cartella di lavoro XLSX incorporata nella prima forma della prima diapositiva. Apre la cartella di lavoro dalla memoria, scrive un'etichetta e tre valori nelle celle E1:E4 del primo foglio di lavoro e salva nuovamente la cartella di lavoro in memoria nel formato XLSX. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) sostituisce i dati memorizzati nel frame in modo che le celle modificate siano disponibili quando la cartella di lavoro incorporata viene aperta.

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

## **Incorporare Altri Tipi di File nelle Diapositive**

È possibile incorporare anche documenti HTML, PDF e archivi ZIP. Questo esempio utilizza [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) per posizionare un documento HTML e un archivio ZIP in frame separati nella prima diapositiva. Chiamando [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) con `true` si visualizza ogni file come icona che il lettore può doppio cliccare per aprire nell'applicazione associata.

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

## **Impostare i Tipi di File per gli Oggetti Incorporati**

L'estensione in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) descrive il formato dei byte forniti. Se la prima forma nella prima diapositiva contiene già un archivio ZIP con un'estensione errata, utilizza [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) per correggere il tipo. L'esempio stampa l'estensione corrente e salva gli stessi byte dell'archivio con l'estensione `zip`.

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

## **Impostare Immagini Icona e Titoli per gli Oggetti Incorporati**

Per personalizzare l'icona di un oggetto incorporato, assegna un'immagine dalla raccolta di immagini della presentazione tramite il formato immagine restituito da [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) e imposta la didascalia con [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). L'esempio utilizza un'immagine PNG per la prima forma nella prima diapositiva e chiama [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) con `true` per visualizzare l'icona e la didascalia.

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

## **Impedire che un Frame OLE venga Ridimensionato e Riposizionato**

Quando PowerPoint aggiorna l'anteprima di un oggetto collegato, il frame può spostarsi o cambiare dimensione. Chiama [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) con `false` per richiedere aggiornamenti manuali per quel collegamento. L'esempio applica questa impostazione alla prima forma nella prima diapositiva quando è un frame OLE collegato.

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

## **Estrarre File Incorporati**

Leggi [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) per estrarre i byte originali e [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) per denominare l'output. Questo esempio analizza le forme di livello superiore nella prima diapositiva, ignora gli oggetti collegati e scrive ogni file incorporato nella directory corrente. L'indice della forma distingue i file con la stessa estensione.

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

## **Elencare Oggetti OLE Incorporati e Collegati**

Il metodo [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identifica il tipo di oggetto OLE associato a un'applicazione. Ad esempio, `Word.Document.12` identifica un documento Word. L'estensione del file incorporato è un valore separato. Il solo ProgID non può confermare il formato o la validità dei dati memorizzati.

L'esempio scansiona ogni diapositiva in `sample.pptx` e segue [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) nei gruppi nidificati. Per ogni [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/), stampa il numero della diapositiva, il [nome della forma](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--), e il ProgID originale. Un ProgID non familiare appare così come memorizzato. Un ProgID vuoto lascia vuota l'ultima colonna. L'esempio legge solo i metadati, senza estrarre, aprire o attivare il contenuto OLE.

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

**Cosa appare quando esporti un oggetto OLE in PDF o in un'immagine?**

L'esportazione mostra l'icona o l'immagine di anteprima visibile sulla diapositiva. Per controllarne l'aspetto, imposta un'anteprima personalizzata prima dell'esportazione. Per includere il file incorporato come allegato PDF, chiama [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) con `true`. Questa opzione è disabilitata per impostazione predefinita. Vedi [Preserve Embedded OLE Files as PDF Attachments](/slides/it/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Come posso impedire modifiche accidentali a un frame OLE in PowerPoint?**

Applica i [blocchi a livello di forma](/slides/it/java/applying-protection-to-presentation/) per limitare azioni come lo spostamento o il ridimensionamento del frame.

**Perché un oggetto Excel collegato si sposta o cambia dimensione quando apro la presentazione?**

PowerPoint potrebbe aggiornare l'anteprima usando le dimensioni dell'intervallo di foglio di lavoro collegato. Per mantenere le dimensioni coerenti, adatta il frame all'intervallo o scala l'intervallo a un frame fisso e fornisci un'anteprima corrispondente. Vedi [Working Solution for Worksheet Resizing](/slides/it/java/working-solution-for-worksheet-resizing/).

**Una presentazione PPTX può memorizzare un percorso relativo per un oggetto OLE collegato?**

Il percorso relativo è disponibile solo nel formato PPT più vecchio. Per PPTX, utilizza un percorso completo a cui i destinatari possano accedere o incorpora il file nella presentazione.