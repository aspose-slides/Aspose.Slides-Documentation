---
title: Beheer OLE-objecten in presentaties met PHP
linktitle: Beheer OLE
type: docs
weight: 40
url: /nl/php-java/manage-ole/
keywords:
- OLE-object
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
- OLE-pictogram
- OLE-titel
- OLE extraheren
- object extraheren
- bestand extraheren
- PowerPoint
- presentatie
- PHP
- Aspose.Slides
description: "Bestanden insluiten, Excel-werkboeken koppelen, OLE-voorbeelden bijwerken en ingesloten bestanden extraheren uit PowerPoint-presentaties met Aspose.Slides voor PHP via Java."
---
## **Introductie**

Object Linking and Embedding (OLE) maakt het mogelijk dat een PowerPoint-dia een object bevat dat is gemaakt in een andere toepassing, zoals een grafiek uit een Excel-werkmap. Een ingesloten object slaat zijn gegevens op in de presentatie. Een gekoppeld object verwijst naar een extern bestand.

PowerPoint kan het object weergeven als een pictogram of een voorbeeld van de inhoud tonen. Door dubbel te klikken op het object wordt het geactiveerd voor bewerking wanneer de bijbehorende toepassing beschikbaar is. [Aspose.Slides voor PHP via Java](https://products.aspose.com/slides/php-java/) vertegenwoordigt zowel ingesloten als gekoppelde objecten als een [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **OLE-objectframes toevoegen aan dia's**

Om een Excel-werkmap met een grafiek in te sluiten, geeft u de bytes van de werkmap en de extensie `xlsx` door aan [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). De extensie identificeert het bestandstype zodat PowerPoint de bijbehorende toepassing kan selecteren. In dit voorbeeld plaatst [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) de werkmap op de eerste dia en past het frame zo aan dat het de dia bedekt.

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

### **Gekoppelde OLE-objectframes toevoegen**

De gekoppelde overload van [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) accepteert een OLE-klasse‑identificatie en het pad naar het bronbestand. Hier identificeert `Excel.Sheet.12` een Excel-werkmap. Het voorbeeld plaatst een frame van 200 × 150 punten, 20 punten vanaf de boven‑ en linkerrand van de eerste dia. De werkmap moet toegankelijk blijven op het opgeslagen pad zodat PowerPoint deze kan openen.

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

## **OLE-objectframes benaderen**

Gebruik [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) om het bestand te lezen dat is opgeslagen in een ingesloten OLE-frame. Dit voorbeeld inspecteert de eerste vorm op de eerste dia en geeft de bestandsextensie en het aantal bytes weer wanneer ingesloten gegevens beschikbaar zijn.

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

### **Eigenschappen van gekoppelde OLE‑objectframes benaderen**

Voor een gekoppeld frame geeft [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) true terug en [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) identificeert het bronbestand. Het voorbeeld geeft het opgeslagen pad weer voor de eerste vorm op de eerste dia. Een PPT-presentatie kan ook een relatief pad opslaan, dat het voorbeeld leest met [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) en weergeeft wanneer beschikbaar.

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

## **OLE‑objectgegevens wijzigen**

{{% alert color="info" title="Note" %}}
Dit voorbeeld gebruikt [Aspose.Cells voor PHP via Java](https://docs.aspose.com/cells/php-java/) om de ingesloten werkmap te bewerken.
{{% /alert %}}

Het voorbeeld verwacht een ingesloten XLSX-werkmap in de eerste vorm op de eerste dia. Het opent de werkmap vanuit het geheugen, schrijft een label en drie waarden naar de cellen E1:E4 op het eerste werkblad, en slaat de werkmap opnieuw op in het geheugen in XLSX-formaat. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) vervangt de gegevens die in het frame zijn opgeslagen zodat de bewerkte cellen beschikbaar zijn wanneer de ingesloten werkmap wordt geopend.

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

## **Andere bestandstypen insluiten in dia's**

U kunt ook HTML‑documenten, PDF‑bestanden en ZIP‑archieven insluiten. Dit voorbeeld gebruikt [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) om een HTML‑document en een ZIP‑archief in aparte frames op de eerste dia te plaatsen. Het aanroepen van [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) met `true` toont elk bestand als een pictogram dat de lezer kan dubbelklikken om te openen in een bijbehorende toepassing.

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

## **Bestandstypen voor ingesloten objecten instellen**

De extensie in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) beschrijft het formaat van de meegeleverde bytes. Als de eerste vorm op de eerste dia al een ZIP‑archief bevat met een onjuiste extensie, gebruik dan [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) om het type te corrigeren. Het voorbeeld geeft de huidige extensie weer en slaat dezelfde archief‑bytes opnieuw op met de extensie `zip`.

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

## **Pictogramafbeeldingen en titels voor ingesloten objecten instellen**

Om het pictogram voor een ingesloten object aan te passen, kent u een afbeelding uit de afbeeldingscollectie van de presentatie toe via het afbeeldingsformaat dat wordt geretourneerd door [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat), en stelt u het bijschrift in met [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Het voorbeeld gebruikt een PNG‑afbeelding voor de eerste vorm op de eerste dia en roept [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) met `true` aan om het pictogram en het bijschrift weer te geven.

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

## **Voorkomen dat een OLE‑objectframe wordt vergroot en verplaatst**

Wanneer PowerPoint een voorbeeld van een gekoppeld object ververst, kan het frame verschuiven of van grootte veranderen. Roep [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) aan met `false` om handmatige updates voor die koppeling te vragen. Het voorbeeld past deze instelling toe op de eerste vorm op de eerste dia wanneer het een gekoppeld OLE‑frame is.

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

## **Ingesloten bestanden extraheren**

Lees [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) om de oorspronkelijke bytes te extraheren en [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) om de uitvoer een naam te geven. Dit voorbeeld scant de vormen van het hoogste niveau op de eerste dia, slaat gekoppelde objecten over, en schrijft elk ingesloten bestand naar de huidige map. De vorm‑index onderscheidt bestanden met dezelfde extensie.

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

## **Lijst van ingesloten en gekoppelde OLE‑objecten**

De methode [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) identificeert het OLE‑objecttype dat aan een toepassing is gekoppeld. Bijvoorbeeld, `Word.Document.12` identificeert een Word‑document. De extensie van het ingesloten bestand is een aparte waarde. De ProgID alleen kan het formaat of de geldigheid van de opgeslagen gegevens niet bevestigen.

Het voorbeeld scant elke dia in `sample.pptx` en volgt [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) naar geneste groepen. Voor elke [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) geeft het het slidennummer, de [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), en de oorspronkelijke ProgID weer. Een onbekende ProgID verschijnt zoals opgeslagen. Een lege ProgID laat de laatste kolom leeg. Het voorbeeld leest alleen metadata, zonder de OLE‑inhoud te extraheren, openen of activeren.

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

**Wat verschijnt er wanneer ik een OLE‑object exporteer naar PDF of een afbeelding?**  
De export toont het pictogram of voorbeeldbeeld dat op de dia zichtbaar is. Om de weergave te beheersen, stelt u vóór het exporteren een aangepast voorbeeld in. Om het ingesloten bestand als PDF‑bijlage op te nemen, roept u [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) aan met `true`. Deze optie is standaard uitgeschakeld. Zie [Ingesloten OLE‑bestanden behouden als PDF‑bijlagen](/slides/nl/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hoe kan ik per ongeluk wijzigen van een OLE‑frame in PowerPoint voorkomen?**  
Pas [vergrendelingen op vormniveau](/slides/nl/php-java/applying-protection-to-presentation/) toe om acties zoals verplaatsen of schalen van het frame te beperken.

**Waarom verschuift of verandert een gekoppeld Excel‑object van grootte wanneer ik de presentatie open?**  
PowerPoint kan het voorbeeld vernieuwen met behulp van de afmetingen van het gekoppelde werkblad‑bereik. Om de afmetingen consistent te houden, past u het frame aan het bereik aan of schaalt u het bereik naar een vast frame en levert u een passend voorbeeld. Zie [Werkende oplossing voor werkblad‑schaling](/slides/nl/php-java/working-solution-for-worksheet-resizing/).

**Kan een PPTX‑presentatie een relatief pad opslaan voor een gekoppeld OLE‑object?**  
Het relatieve pad is alleen beschikbaar in het oudere PPT‑formaat. Voor PPTX moet u een volledig pad gebruiken dat ontvangers kunnen bereiken of het bestand in de presentatie insluiten.