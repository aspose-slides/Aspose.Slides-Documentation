---
title: "Gestire gli oggetti OLE nelle presentazioni utilizzando PHP"
linktitle: "Gestire OLE"
type: docs
weight: 40
url: /it/php-java/manage-ole/
keywords:
- "oggetto OLE"
- "Collegamento e incorporamento di oggetti"
- "aggiungi OLE"
- "incorpora OLE"
- "aggiungi oggetto"
- "incorpora oggetto"
- "aggiungi file"
- "incorpora file"
- "oggetto collegato"
- "file collegato"
- "modifica OLE"
- "icona OLE"
- "titolo OLE"
- "estrai OLE"
- "estrai oggetto"
- "estrai file"
- "PowerPoint"
- "presentazione"
- "PHP"
- "Aspose.Slides"
description: "Incorpora file, collega cartelle di lavoro Excel, aggiorna le anteprime OLE ed estrai i file incorporati dalle presentazioni PowerPoint con Aspose.Slides per PHP via Java."
---
## **Introduzione**

Object Linking and Embedding (OLE) consente a una diapositiva PowerPoint di contenere un oggetto creato in un'altra applicazione, ad esempio un grafico da una cartella di lavoro Excel. Un oggetto incorporato memorizza i suoi dati nella presentazione. Un oggetto collegato fa riferimento a un file esterno.

PowerPoint può visualizzare l'oggetto come icona o mostrare un'anteprima del suo contenuto. Facendo doppio clic sull'oggetto lo si attiva per la modifica quando l'applicazione associata è disponibile. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) rappresenta sia gli oggetti incorporati che quelli collegati come un [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **Aggiungere frame di oggetti OLE alle diapositive**

Per incorporare una cartella di lavoro Excel con un grafico, passa i byte della cartella di lavoro e l'estensione `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). L'estensione identifica il tipo di file in modo che PowerPoint possa selezionare l'applicazione associata. In questo esempio, [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) posiziona la cartella di lavoro sulla prima diapositiva e dimensiona il frame per coprire la diapositiva.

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

### **Aggiungere frame di oggetti OLE collegati**

La sovraccarico collegata di [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) accetta un identificatore di classe OLE e il percorso del file di origine. Qui, `Excel.Sheet.12` identifica una cartella di lavoro Excel. L'esempio posiziona un frame di 200 × 150 punti a 20 punti dal bordo superiore e sinistro della prima diapositiva. La cartella di lavoro deve rimanere accessibile al percorso memorizzato affinché PowerPoint possa aprirla.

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

## **Accedere ai frame di oggetti OLE**

Usa [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) per leggere il file memorizzato in un frame OLE incorporato. Questo esempio esamina la prima forma sulla prima diapositiva e stampa l'estensione del file e il conteggio dei byte quando i dati incorporati sono disponibili.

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

### **Accedere alle proprietà del frame di oggetti OLE collegati**

Per un frame collegato, [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) restituisce true e [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifica il file di origine. L'esempio stampa il percorso memorizzato per la prima forma sulla prima diapositiva. Una presentazione PPT può anche memorizzare un percorso relativo, che l'esempio legge con [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) e stampa quando disponibile.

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

## **Modificare i dati dell'oggetto OLE**

{{% alert color="info" title="Note" %}}
Questo esempio utilizza [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) per modificare la cartella di lavoro incorporata.
{{% /alert %}}

L'esempio si aspetta una cartella di lavoro XLSX incorporata nella prima forma della prima diapositiva. Apre la cartella di lavoro dalla memoria, scrive un'etichetta e tre valori nelle celle E1:E4 del primo foglio di lavoro e salva nuovamente la cartella di lavoro in memoria nel formato XLSX. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) sostituisce i dati memorizzati nel frame in modo che le celle modificate siano disponibili quando la cartella di lavoro incorporata viene aperta.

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

## **Incorporare altri tipi di file nelle diapositive**

È possibile incorporare anche documenti HTML, PDF e archivi ZIP. Questo esempio utilizza [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) per posizionare un documento HTML e un archivio ZIP in frame separati sulla prima diapositiva. Chiamando [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) con `true` viene visualizzato ogni file come icona che il lettore può doppio cliccare per aprire in un'applicazione associata.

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

## **Impostare i tipi di file per gli oggetti incorporati**

L'estensione in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) descrive il formato dei byte forniti. Se la prima forma sulla prima diapositiva contiene già un archivio ZIP con un'estensione errata, usa [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) per correggere il suo tipo. L'esempio stampa l'estensione corrente e salva gli stessi byte dell'archivio con l'estensione `zip`.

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

## **Impostare immagini e titoli delle icone per gli oggetti incorporati**

Per personalizzare l'icona di un oggetto incorporato, assegna un'immagine dalla collezione di immagini della presentazione tramite il formato immagine restituito da [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) e imposta la didascalia con [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). L'esempio utilizza un'immagine PNG per la prima forma sulla prima diapositiva e chiama [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) con `true` per visualizzare l'icona e la didascalia.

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

## **Impedire il ridimensionamento e lo spostamento di un frame di oggetto OLE**

Quando PowerPoint aggiorna l'anteprima di un oggetto collegato, il frame può muoversi o cambiare dimensione. Chiama [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) con `false` per richiedere aggiornamenti manuali per quel collegamento. L'esempio applica questa impostazione alla prima forma sulla prima diapositiva quando è un frame OLE collegato.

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

## **Estrarre i file incorporati**

Leggi [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) per estrarre i byte originali e [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) per denominare l'output. Questo esempio analizza le forme di livello superiore sulla prima diapositiva, salta gli oggetti collegati e scrive ogni file incorporato nella directory corrente. L'indice delle forme distingue i file con la stessa estensione.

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

## **Elencare gli oggetti OLE incorporati e collegati**

Il metodo [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) identifica il tipo di oggetto OLE associato a un'applicazione. Ad esempio, `Word.Document.12` identifica un documento Word. L'estensione del file incorporato è un valore separato. Il ProgID da solo non può confermare il formato o la validità dei dati memorizzati.

L'esempio analizza ogni diapositiva in `sample.pptx` e segue [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) nei gruppi annidati. Per ogni [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), stampa il numero della diapositiva, il [nome della forma](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), e il ProgID originale. Un ProgID sconosciuto appare così com'è. Un ProgID vuoto lascia l'ultima colonna vuota. L'esempio legge solo i metadati, senza estrarre, aprire o attivare il contenuto OLE.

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

**Cosa appare quando esporto un oggetto OLE in PDF o in immagine?**

L'esportazione mostra l'icona o l'immagine di anteprima visibile sulla diapositiva. Per controllarne l'aspetto, imposta un'anteprima personalizzata prima dell'esportazione. Per includere il file incorporato come allegato PDF, chiama [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) con `true`. Questa opzione è disabilitata per impostazione predefinita. Vedi [Preserve Embedded OLE Files as PDF Attachments](/slides/it/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Come posso evitare modifiche accidentali a un frame OLE in PowerPoint?**

Applica i [shape-level locks](/slides/it/php-java/applying-protection-to-presentation/) per limitare azioni come lo spostamento o il ridimensionamento del frame.

**Perché un oggetto Excel collegato si sposta o cambia dimensione quando apro la presentazione?**

PowerPoint potrebbe aggiornare l'anteprima usando le dimensioni dell'intervallo del foglio di lavoro collegato. Per mantenere le dimensioni coerenti, adatta il frame all'intervallo o scala l'intervallo a un frame fisso e fornisci un'anteprima corrispondente. Vedi [Working Solution for Worksheet Resizing](/slides/it/php-java/working-solution-for-worksheet-resizing/).

**Una presentazione PPTX può memorizzare un percorso relativo per un oggetto OLE collegato?**

Il percorso relativo è disponibile solo nel formato PPT più vecchio. Per PPTX, usa un percorso completo accessibile ai destinatari o incorpora il file nella presentazione.