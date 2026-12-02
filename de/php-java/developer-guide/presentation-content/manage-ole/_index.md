---
title: OLE-Objekte in Präsentationen mit PHP verwalten
linktitle: OLE verwalten
type: docs
weight: 40
url: /de/php-java/manage-ole/
keywords:
- OLE-Objekt
- Objektverknüpfung & Einbettung
- OLE hinzufügen
- OLE einbetten
- Objekt hinzufügen
- Objekt einbetten
- Datei hinzufügen
- Datei einbetten
- Verknüpftes Objekt
- Verknüpfte Datei
- OLE ändern
- OLE-Symbol
- OLE-Titel
- OLE extrahieren
- Objekt extrahieren
- Datei extrahieren
- PowerPoint
- Präsentation
- PHP
- Aspose.Slides
description: "Dateien einbetten, Excel-Arbeitsmappen verknüpfen, OLE-Vorschauen aktualisieren und eingebettete Dateien aus PowerPoint-Präsentationen mit Aspose.Slides für PHP via Java extrahieren."
---
## **Einführung**

Object Linking and Embedding (OLE) ermöglicht, dass eine PowerPoint‑Folie ein in einer anderen Anwendung erstelltes Objekt enthält, z. B. ein Diagramm aus einer Excel‑Arbeitsmappe. Ein eingebettetes Objekt speichert seine Daten in der Präsentation. Ein verknüpftes Objekt verweist auf eine externe Datei.

PowerPoint kann das Objekt als Symbol anzeigen oder eine Vorschau seines Inhalts zeigen. Ein Doppelklick auf das Objekt aktiviert es zur Bearbeitung, wenn die zugehörige Anwendung verfügbar ist. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) stellt sowohl eingebettete als auch verknüpfte Objekte als einen [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) dar.

## **OLE‑Objektrahmen zu Folien hinzufügen**

Um eine Excel‑Arbeitsmappe mit einem Diagramm einzubetten, übergeben Sie die Arbeitsmappendaten und die `xlsx`‑Erweiterung an [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). Die Erweiterung identifiziert den Dateityp, damit PowerPoint die zugehörige Anwendung auswählen kann. In diesem Beispiel platziert [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) die Arbeitsmappe auf der ersten Folie und skaliert den Rahmen, sodass er die Folie abdeckt.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $slideSize = $presentation->getSlideSize()->getSize();

    $files = new JavaClass("java.nio.file.Files");
    $workbookFile = new Java("java.io.File", "book.xlsx");
    $workbookBytes = $files->readAllBytes($workbookFile->toPath());
    $data = new OleEmbeddedDataInfo($workbookBytes, "xlsx");
    $slide->getShapes()->addOleObjectFrame(0, 0, $slideSize->getWidth(), $slideSize->getHeight(), $data);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Verknüpfte OLE‑Objektrahmen hinzufügen**

Die verknüpfte Überladung von [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) akzeptiert einen OLE‑Klassenbezeichner und den Pfad zur Quelldatei. Hier identifiziert `Excel.Sheet.12` eine Excel‑Arbeitsmappe. Das Beispiel platziert einen 200 × 150‑Punkt‑Rahmen 20 Punkte vom oberen und linken Rand der ersten Folie. Die Arbeitsmappe muss unter dem gespeicherten Pfad weiterhin zugänglich sein, damit PowerPoint sie öffnen kann.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $workbookPath = realpath("book.xlsx");
    if ($workbookPath === false) {
        echo "Cannot locate book.xlsx." . PHP_EOL;
        return;
    }
    $slide->getShapes()->addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", $workbookPath);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Zugriff auf OLE‑Objektrahmen**

Verwenden Sie [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData), um die in einem eingebetteten OLE‑Rahmen gespeicherte Datei zu lesen. Dieses Beispiel untersucht die erste Form auf der ersten Folie und gibt die Dateierweiterung sowie die Byte‑Anzahl aus, wenn eingebettete Daten verfügbar sind.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    printf("Embedded file extension: %s, size: %d bytes.\n", $data->getEmbeddedFileExtension(), java_values($array->getLength($bytes)));
} finally {
    $presentation->dispose();
}
```

### **Zugriff auf Eigenschaften verknüpfter OLE‑Objektrahmen**

Für einen verknüpften Rahmen liefert [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) true und [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifiziert die Quelldatei. Das Beispiel gibt den gespeicherten Pfad der ersten Form auf der ersten Folie aus. Eine PPT‑Präsentation kann auch einen relativen Pfad speichern, den das Beispiel mit [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) liest und ausgibt, sofern vorhanden.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.ppt");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    echo "Linked file: " . $frame->getLinkPathLong() . PHP_EOL;
    $relativePath = java_values($frame->getLinkPathRelative());
    if ($relativePath !== null && $relativePath !== "") {
        echo "Relative path: " . $relativePath . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **OLE‑Objektdaten ändern**

{{% alert color="info" title="Note" %}}

Dieses Beispiel verwendet [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/), um die eingebettete Arbeitsmappe zu bearbeiten.

{{% /alert %}}

Das Beispiel erwartet eine eingebettete XLSX‑Arbeitsmappe in der ersten Form auf der ersten Folie. Es öffnet die Arbeitsmappe aus dem Speicher, schreibt ein Label und drei Werte in die Zellen E1:E4 des ersten Arbeitsblatts und speichert die Arbeitsmappe wieder im Speicher im XLSX‑Format. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) ersetzt die im Rahmen gespeicherten Daten, sodass die bearbeiteten Zellen verfügbar sind, wenn die eingebettete Arbeitsmappe geöffnet wird.

```php
use aspose\cells\FileFormatType;
use aspose\cells\Workbook;
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    $extension = (string) $data->getEmbeddedFileExtension();
    if (!in_array(strtolower($extension), ["xlsx", ".xlsx"], true)) {
        echo "The embedded file is not an XLSX workbook." . PHP_EOL;
        return;
    }

    $input = new Java("java.io.ByteArrayInputStream", $bytes);
    $workbook = new Workbook($input);
    try {
        $cells = $workbook->getWorksheets()->get(0)->getCells();
        $cells->get("E1")->putValue("E");
        $cells->get("E2")->putValue(12);
        $cells->get("E3")->putValue(14);
        $cells->get("E4")->putValue(15);

        $output = new Java("java.io.ByteArrayOutputStream");
        $workbook->save($output, FileFormatType::XLSX);
        $updatedBytes = $output->toByteArray();
        $updatedData = new OleEmbeddedDataInfo($updatedBytes, "xlsx");
        $frame->setEmbeddedData($updatedData);
    } finally {
        $workbook->dispose();
    }

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Andere Dateitypen in Folien einbetten**

Sie können auch HTML‑Dokumente, PDFs und ZIP‑Archive einbetten. Dieses Beispiel verwendet [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame), um ein HTML‑Dokument und ein ZIP‑Archiv in separaten Rahmen auf der ersten Folie zu platzieren. Ein Aufruf von [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) mit `true` zeigt jede Datei als Symbol an, das der Leser per Doppelklick in der zugehörigen Anwendung öffnen kann.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $files = new JavaClass("java.nio.file.Files");

    $htmlFile = new Java("java.io.File", "sample.html");
    $htmlBytes = $files->readAllBytes($htmlFile->toPath());
    $htmlData = new OleEmbeddedDataInfo($htmlBytes, "html");
    $htmlFrame = $slide->getShapes()->addOleObjectFrame(150, 120, 50, 50, $htmlData);
    $htmlFrame->setObjectIcon(true);

    $zipFile = new Java("java.io.File", "sample.zip");
    $zipBytes = $files->readAllBytes($zipFile->toPath());
    $zipData = new OleEmbeddedDataInfo($zipBytes, "zip");
    $zipFrame = $slide->getShapes()->addOleObjectFrame(150, 220, 50, 50, $zipData);
    $zipFrame->setObjectIcon(true);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Dateitypen für eingebettete Objekte festlegen**

Die Erweiterung in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) beschreibt das Format der bereitgestellten Bytes. Wenn die erste Form auf der ersten Folie bereits ein ZIP‑Archiv mit falscher Erweiterung enthält, verwenden Sie [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData), um den Typ zu korrigieren. Das Beispiel gibt die aktuelle Erweiterung aus und speichert dieselben Archiv‑Bytes mit der `zip`‑Erweiterung.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    echo "Current embedded file extension: " . $data->getEmbeddedFileExtension() . PHP_EOL;
    $archiveData = new OleEmbeddedDataInfo($bytes, "zip");
    $frame->setEmbeddedData($archiveData);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Symbolbilder und Titel für eingebettete Objekte festlegen**

Um das Symbol eines eingebetteten Objekts anzupassen, weisen Sie ein Bild aus der Bildsammlung der Präsentation über das von [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) zurückgegebene Bildformat zu und setzen die Beschriftung mit [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Das Beispiel verwendet ein PNG‑Bild für die erste Form auf der ersten Folie und ruft [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) mit `true` auf, um das Symbol und die Beschriftung anzuzeigen.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $files = new JavaClass("java.nio.file.Files");
    $imageFile = new Java("java.io.File", "image.png");
    $imageBytes = $files->readAllBytes($imageFile->toPath());
    $iconImage = $presentation->getImages()->addImage($imageBytes);
    $frame->setObjectIcon(true);
    $frame->getSubstitutePictureFormat()->getPicture()->setImage($iconImage);
    $frame->setSubstitutePictureTitle("Embedded workbook");

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Verhindern, dass ein OLE‑Objektrahmen skaliert oder verschoben wird**

Wenn PowerPoint die Vorschau eines verknüpften Objekts aktualisiert, kann sich der Rahmen bewegen oder seine Größe ändern. Rufen Sie [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) mit `false` auf, um manuelle Updates für diese Verknüpfung anzufordern. Das Beispiel wendet diese Einstellung auf die erste Form auf der ersten Folie an, wenn sie ein verknüpfter OLE‑Rahmen ist.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    $frame->setUpdateAutomatic(false);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Eingebettete Dateien extrahieren**

Lesen Sie [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData), um die ursprünglichen Bytes zu extrahieren, und [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension), um den Ausgabedateinamen zu bestimmen. Dieses Beispiel durchsucht die oberen Formen auf der ersten Folie, überspringt verknüpfte Objekte und schreibt jede eingebettete Datei in das aktuelle Verzeichnis. Der Form‑Index unterscheidet Dateien mit derselben Erweiterung.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $extracted = 0;
    $shapeCount = java_values($shapes->size());
    $array = new JavaClass("java.lang.reflect.Array");
    for ($index = 0; $index < $shapeCount; $index++) {
        $frame = $shapes->get_Item($index);
        if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
            continue;
        }

        $data = $frame->getEmbeddedData();
        $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
        if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
            printf("Shape %d contains no embedded file data.\n", $index);
            continue;
        }

        $extension = (string) java_values($data->getEmbeddedFileExtension());
        $suffix = ltrim($extension, ".");
        $fileName = "OLE_object_" . $index . ($suffix === "" ? "" : "." . $suffix);
        $output = new Java("java.io.FileOutputStream", $fileName);
        try {
            $output->write($bytes);
        } finally {
            $output->close();
        }
        $extracted++;
    }

    printf("Extracted %d embedded files.\n", $extracted);
} finally {
    $presentation->dispose();
}
```

## **Eingebettete und verknüpfte OLE‑Objekte auflisten**

Die Methode [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) identifiziert den OLE‑Objekttyp, der mit einer Anwendung verknüpft ist. Zum Beispiel identifiziert `Word.Document.12` ein Word‑Dokument. Die Dateierweiterung des eingebetteten Objekts ist ein separater Wert. Die ProgID allein kann das Format oder die Gültigkeit der gespeicherten Daten nicht bestätigen.

Das Beispiel durchsucht jede Folie in `sample.pptx` und folgt [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) in verschachtelte Gruppen. Für jedes [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), gibt es die Foliennummer, den [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) und die ursprüngliche ProgID aus. Eine unbekannte ProgID erscheint unverändert. Eine leere ProgID lässt die letzte Spalte leer. Das Beispiel liest nur Metadaten, ohne die OLE‑Inhalte zu extrahieren, zu öffnen oder zu aktivieren.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $reportObjects = function ($shapes, $slideNumber) use (&$reportObjects) {
        $shapeCount = java_values($shapes->size());
        for ($i = 0; $i < $shapeCount; $i++) {
            $shape = $shapes->get_Item($i);
            if (java_instanceof($shape, new JavaClass("com.aspose.slides.OleObjectFrame"))) {
                $progId = java_values($shape->getObjectProgId());
                $linked = java_values($shape->isObjectLink());
                printf("%d | %s | %s | %s\n", $slideNumber, $shape->getName(), $linked ? "true" : "false", $progId ?? "");
            } elseif (java_instanceof($shape, new JavaClass("com.aspose.slides.GroupShape"))) {
                $reportObjects($shape->getShapes(), $slideNumber);
            }
        }
    };

    echo "Slide | Shape | IsObjectLink | ObjectProgId" . PHP_EOL;
    $slides = $presentation->getSlides();
    $slideCount = java_values($slides->size());
    for ($i = 0; $i < $slideCount; $i++) {
        $slide = $slides->get_Item($i);
        $reportObjects($slide->getShapes(), java_values($slide->getSlideNumber()));
    }
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**Was wird angezeigt, wenn ich ein OLE‑Objekt in PDF oder ein Bild exportiere?**

Der Export zeigt das Symbol oder die Vorschau, die auf der Folie sichtbar ist. Um das Erscheinungsbild zu steuern, setzen Sie vor dem Export eine benutzerdefinierte Vorschau. Um die eingebettete Datei als PDF‑Anhang einzufügen, rufen Sie [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) mit `true` auf. Diese Option ist standardmäßig deaktiviert. Siehe [Eingebettete OLE‑Dateien als PDF‑Anhänge erhalten](/slides/de/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Wie kann ich vermeiden, dass ein OLE‑Rahmen in PowerPoint versehentlich geändert wird?**

Wenden Sie [Form‑Ebene‑Sperren](/slides/de/php-java/applying-protection-to-presentation/) an, um Aktionen wie das Verschieben oder Skalieren des Rahmens zu beschränken.

**Warum verschiebt sich ein verknüpftes Excel‑Objekt oder ändert die Größe, wenn ich die Präsentation öffne?**

PowerPoint kann die Vorschau anhand der Maße des verknüpften Arbeitsblatt‑Bereichs aktualisieren. Um die Maße konsistent zu halten, passen Sie den Rahmen an den Bereich an oder skalieren Sie den Bereich auf einen festen Rahmen und stellen Sie eine passende Vorschau bereit. Siehe [Lösungsansatz für das Skalieren von Arbeitsblättern](/slides/de/php-java/working-solution-for-worksheet-resizing/).

**Kann eine PPTX‑Präsentation einen relativen Pfad für ein verknüpftes OLE‑Objekt speichern?**

Der relative Pfad ist nur im alten PPT‑Format verfügbar. Für PPTX verwenden Sie einen vollständigen Pfad, den Empfänger erreichen können, oder betten Sie die Datei in die Präsentation ein.