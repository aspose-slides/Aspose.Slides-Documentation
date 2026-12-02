---
title: Verwalten von OLE-Objekten in Präsentationen mit Java
linktitle: OLE verwalten
type: docs
weight: 40
url: /de/java/manage-ole/
keywords:
- OLE-Objekt
- Objektverknüpfung & -einbettung
- OLE hinzufügen
- OLE einbetten
- Objekt hinzufügen
- Objekt einbetten
- Datei hinzufügen
- Datei einbetten
- verknüpftes Objekt
- verknüpfte Datei
- OLE ändern
- OLE-Symbol
- OLE-Titel
- OLE extrahieren
- Objekt extrahieren
- Datei extrahieren
- PowerPoint
- Präsentation
- Java
- Aspose.Slides
description: "Dateien einbetten, Excel-Arbeitsmappen verknüpfen, OLE-Vorschauen aktualisieren und eingebettete Dateien aus PowerPoint-Präsentationen mit Aspose.Slides für Java extrahieren."
---
## **Einleitung**

Object Linking and Embedding (OLE) ermöglicht es einer PowerPoint-Folie, ein in einer anderen Anwendung erstelltes Objekt zu enthalten, z. B. ein Diagramm aus einer Excel-Arbeitsmappe. Ein eingebettetes Objekt speichert seine Daten in der Präsentation. Ein verknüpftes Objekt verweist auf eine externe Datei.

PowerPoint kann das Objekt als Symbol anzeigen oder eine Vorschau seines Inhalts zeigen. Durch Doppelklicken auf das Objekt wird es zur Bearbeitung aktiviert, sofern die zugehörige Anwendung verfügbar ist. [Aspose.Slides für Java](https://products.aspose.com/slides/java/) stellt sowohl eingebettete als auch verknüpfte Objekte als ein [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/) dar.

## **OLE-Objektrahmen zu Folien hinzufügen**

Um eine Excel-Arbeitsmappe mit einem Diagramm einzubetten, übergeben Sie die Arbeitsmappendaten und die `xlsx`-Erweiterung an [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). Die Erweiterung identifiziert den Dateityp, damit PowerPoint die zugehörige Anwendung auswählen kann. In diesem Beispiel fügt [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) die Arbeitsmappe auf der ersten Folie ein und passt die Größe des Rahmens so an, dass er die Folie abdeckt.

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

### **Verknüpfte OLE-Objektrahmen hinzufügen**

Die verknüpfte Überladung von [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) akzeptiert einen OLE-Klassenbezeichner und den Pfad zur Quelldatei. Hier identifiziert `Excel.Sheet.12` eine Excel-Arbeitsmappe. Das Beispiel fügt einen 200 x 150-Punkt-Rahmen 20 Punkte vom oberen und linken Rand der ersten Folie ein. Die Arbeitsmappe muss unter dem gespeicherten Pfad weiterhin zugänglich sein, damit PowerPoint sie öffnen kann.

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

## **Zugriff auf OLE-Objektrahmen**

Verwenden Sie [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) , um die in einem eingebetteten OLE-Rahmen gespeicherte Datei zu lesen. Dieses Beispiel prüft die erste Form auf der ersten Folie und gibt die Dateierweiterung sowie die Byte-Anzahl aus, wenn eingebettete Daten verfügbar sind.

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

### **Zugriff auf Eigenschaften verknüpfter OLE-Objektrahmen**

Für einen verknüpften Rahmen liefert [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) true und [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) identifiziert die Quelldatei. Das Beispiel gibt den gespeicherten Pfad für die erste Form auf der ersten Folie aus. Eine PPT-Präsentation kann zudem einen relativen Pfad speichern, den das Beispiel mit [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) ausliest und bei Verfügbarkeit ausgibt.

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

## **OLE-Objektdaten ändern**

{{% alert color="info" title="Note" %}}
Dieses Beispiel verwendet [Aspose.Cells für Java](https://docs.aspose.com/cells/java/), um die eingebettete Arbeitsmappe zu bearbeiten.
{{% /alert %}}

Das Beispiel erwartet eine eingebettete XLSX-Arbeitsmappe in der ersten Form auf der ersten Folie. Es öffnet die Arbeitsmappe aus dem Speicher, schreibt eine Beschriftung und drei Werte in die Zellen E1:E4 des ersten Arbeitsblatts und speichert die Arbeitsmappe wieder im Speicher im XLSX-Format. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) ersetzt die im Rahmen gespeicherten Daten, sodass die bearbeiteten Zellen verfügbar sind, wenn die eingebettete Arbeitsmappe geöffnet wird.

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

## **Andere Dateitypen in Folien einbetten**

Sie können auch HTML-Dokumente, PDFs und ZIP-Archive einbetten. Dieses Beispiel verwendet [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-), um ein HTML-Dokument und ein ZIP-Archiv in separaten Rahmen auf der ersten Folie zu platzieren. Der Aufruf von [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) mit `true` zeigt jede Datei als Symbol an, das der Leser per Doppelklick in einer zugehörigen Anwendung öffnen kann.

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

## **Dateityp für eingebettete Objekte festlegen**

Die Erweiterung in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) beschreibt das Format der bereitgestellten Bytes. Enthält die erste Form auf der ersten Folie bereits ein ZIP-Archiv mit einer falschen Erweiterung, verwenden Sie [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-), um den Typ zu korrigieren. Das Beispiel gibt die aktuelle Erweiterung aus und speichert dieselben Archiv-Bytes mit der `zip`-Erweiterung.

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

## **Symbolbilder und Titel für eingebettete Objekte festlegen**

Um das Symbol für ein eingebettetes Objekt anzupassen, weisen Sie ein Bild aus der Bildersammlung der Präsentation über das Bildformat zu, das von [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) zurückgegeben wird, und setzen Sie die Beschriftung mit [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Das Beispiel verwendet ein PNG-Bild für die erste Form auf der ersten Folie und ruft [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) mit `true` auf, um Symbol und Beschriftung anzuzeigen.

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

## **Verhindern, dass ein OLE-Objektrahmen in der Größe geändert oder verschoben wird**

Wenn PowerPoint die Vorschau eines verknüpften Objekts aktualisiert, kann sich der Rahmen bewegen oder die Größe ändern. Rufen Sie [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) mit `false` auf, um manuelle Aktualisierungen für diesen Link anzufordern. Das Beispiel wendet diese Einstellung auf die erste Form auf der ersten Folie an, wenn es sich um einen verknüpften OLE-Rahmen handelt.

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

## **Eingbettete Dateien extrahieren**

Lesen Sie [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) , um die ursprünglichen Bytes zu extrahieren, und [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) , um die Ausgabe zu benennen. Dieses Beispiel durchsucht die obersten Formen auf der ersten Folie, überspringt verknüpfte Objekte und schreibt jede eingebettete Datei in das aktuelle Verzeichnis. Der Form-Index unterscheidet Dateien mit derselben Erweiterung.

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

## **Eingettete und verknüpfte OLE-Objekte auflisten**

Die Methode [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) ermittelt den OLE-Objekttyp, der mit einer Anwendung verknüpft ist. Zum Beispiel identifiziert `Word.Document.12` ein Word-Dokument. Die Erweiterung der eingebetteten Datei ist ein separater Wert. Die ProgID allein kann das Format oder die Gültigkeit der gespeicherten Daten nicht bestätigen.

Das Beispiel durchsucht jede Folie in `sample.pptx` und folgt [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) in verschachtelte Gruppen. Für jedes [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) gibt es die Foliennummer, den [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) und die ursprüngliche ProgID aus. Eine unbekannte ProgID wird unverändert angezeigt. Eine leere ProgID lässt die letzte Spalte leer. Das Beispiel liest nur Metadaten, ohne die OLE-Inhalte zu extrahieren, zu öffnen oder zu aktivieren.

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

**Was wird angezeigt, wenn ich ein OLE-Objekt in PDF oder ein Bild exportiere?**

Der Export zeigt das Symbol oder das Vorschau-Bild, das auf der Folie sichtbar ist. Um das Aussehen zu steuern, setzen Sie vor dem Export eine benutzerdefinierte Vorschau. Um die eingebettete Datei als PDF-Anhang einzuschließen, rufen Sie [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) mit `true` auf. Diese Option ist standardmäßig deaktiviert. Siehe [Preserve Embedded OLE Files as PDF Attachments](/slides/de/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Wie kann ich versehentliche Änderungen an einem OLE-Rahmen in PowerPoint verhindern?**

Wenden Sie [shape-level locks](/slides/de/java/applying-protection-to-presentation/) an, um Aktionen wie das Verschieben oder Ändern der Größe des Rahmens zu beschränken.

**Warum bewegt sich ein verknüpftes Excel-Objekt oder ändert die Größe, wenn ich die Präsentation öffne?**

PowerPoint kann die Vorschau anhand der Abmessungen des verknüpften Tabellenblattbereichs aktualisieren. Um die Abmessungen konsistent zu halten, passen Sie den Rahmen an den Bereich an oder skalieren den Bereich auf einen festen Rahmen und stellen eine passende Vorschau bereit. Siehe [Working Solution for Worksheet Resizing](/slides/de/java/working-solution-for-worksheet-resizing/).

**Kann eine PPTX-Präsentation einen relativen Pfad für ein verknüpftes OLE-Objekt speichern?**

Der relative Pfad ist nur im älteren PPT-Format verfügbar. Für PPTX verwenden Sie einen vollständigen Pfad, auf den Empfänger zugreifen können, oder betten die Datei in die Präsentation ein.