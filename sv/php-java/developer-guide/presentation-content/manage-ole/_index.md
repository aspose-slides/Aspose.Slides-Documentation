---
title: Hantera OLE-objekt i presentationer med PHP
linktitle: Hantera OLE
type: docs
weight: 40
url: /sv/php-java/manage-ole/
keywords:
- OLE-objekt
- Objektlankning och inbaddning
- lagg till OLE
- badda in OLE
- lagg till objekt
- badda in objekt
- lagg till fil
- badda in fil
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
- PHP
- Aspose.Slides
description: "Bädda in filer, länka Excel-arbetsböcker, uppdatera OLE-förhandsgranskningar och extrahera inbäddade filer från PowerPoint-presentationer med Aspose.Slides för PHP via Java."
---
## **Introduktion**

Object Linking and Embedding (OLE) låter en PowerPoint‑bild innehålla ett objekt som skapats i ett annat program, till exempel ett diagram från en Excel‑arbetsbok. Ett inbäddat objekt lagrar sina data i presentationen. Ett länkat objekt hänvisar till en extern fil.

PowerPoint kan visa objektet som en ikon eller visa en förhandsgranskning av dess innehåll. Att dubbelklicka på objektet aktiverar det för redigering när det associerade programmet är tillgängligt. [Aspose.Slides för PHP via Java](https://products.aspose.com/slides/php-java/) representerar både inbäddade och länkade objekt som en [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **Lägg till OLE‑objektramar på bilder**

För att bädda in en Excel‑arbetsbok med ett diagram, skicka arbetsbokens byte‑data och `xlsx`‑tillägget till [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). Tillägget identifierar filtypen så att PowerPoint kan välja det associerade programmet. I det här exemplet placerar [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) arbetsboken på den första bilden och justerar ramens storlek så att den täcker bilden.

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

### **Lägg till länkade OLE‑objektramar**

Den länkade överlagringen av [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) tar en OLE‑klassidentifierare och sökvägen till källfilen. Här identifierar `Excel.Sheet.12` en Excel‑arbetsbok. Exemplet placerar en ram på 200 × 150 punkter 20 punkter från över- och vänsterkanten på den första bilden. Arbetsboken måste förbli åtkomlig på den lagrade sökvägen för att PowerPoint ska kunna öppna den.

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

## **Åtkomst till OLE‑objektramar**

Använd [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) för att läsa filen som lagras i en inbäddad OLE‑ram. Detta exempel inspekterar den första formen på den första bilden och skriver ut filändelsen och antalet byte när inbäddade data finns tillgängliga.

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

### **Åtkomst till egenskaper för länkade OLE‑objektramar**

För en länkad ram returnerar [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) **true** och [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifierar källfilen. Exemplet skriver ut den lagrade sökvägen för den första formen på den första bilden. En PPT‑presentation kan också lagra en relativ sökväg, som exemplet läser med [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) och skriver ut när den finns.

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

## **Ändra OLE‑objektdata**

{{% alert color="info" title="Note" %}}
Det här exemplet använder [Aspose.Cells för PHP via Java](https://docs.aspose.com/cells/php-java/) för att redigera den inbäddade arbetsboken.
{{% /alert %}}

Exemplet förväntar sig en inbäddad XLSX‑arbetsbok i den första formen på den första bilden. Det öppnar arbetsboken från minnet, skriver en etikett och tre värden till cellerna E1:E4 på det första kalkylbladet och sparar arbetsboken tillbaka till minnet i XLSX‑format. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) ersätter data som lagras i ramen så att de redigerade cellerna finns tillgängliga när den inbäddade arbetsboken öppnas.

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

## **Bädda in andra filtyper på bilder**

Du kan också bädda in HTML‑dokument, PDF‑filer och ZIP‑arkiv. Detta exempel använder [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) för att placera ett HTML‑dokument och ett ZIP‑arkiv i separata ramar på den första bilden. Genom att anropa [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) med `true` visas varje fil som en ikon som läsaren kan dubbelklicka på för att öppna i ett associerat program.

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

## **Ange filtyper för inbäddade objekt**

Tillägget i [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) beskriver formatet på de levererade bytena. Om den första formen på den första bilden redan innehåller ett ZIP‑arkiv med felaktigt tillägg, använd [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) för att korrigera dess typ. Exemplet skriver ut det aktuella tillägget och sparar samma arkivbyten med `zip`‑tillägget.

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

## **Ange ikonbilder och titlar för inbäddade objekt**

För att anpassa ikonen för ett inbäddat objekt, tilldela en bild från presentationens bildsamling via bildformatet som returneras av [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) och sätt rubriken med [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Exemplet använder en PNG‑bild för den första formen på den första bilden och anropar [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) med `true` för att visa ikonen och rubriken.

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

## **Förhindra att en OLE‑objektram ändras i storlek eller position**

När PowerPoint uppdaterar en länkad objekts förhandsgranskning kan ramen flyttas eller ändra storlek. Anropa [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) med `false` för att begära manuella uppdateringar för den länken. Exemplet tillämpar denna inställning på den första formen på den första bilden när den är en länkad OLE‑ram.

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

## **Extrahera inbäddade filer**

Läs [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) för att extrahera de ursprungliga bytena och [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) för att namnge utdata. Detta exempel skannar de översta formerna på den första bilden, hoppar över länkade objekt och skriver varje inbäddad fil till den aktuella katalogen. Formindexet skiljer filer med samma tillägg.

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

## **Lista inbäddade och länkade OLE‑objekt**

Metoden [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) identifierar OLE‑objektets typ som är associerad med ett program. Till exempel identifierar `Word.Document.12` ett Word‑dokument. Den inbäddade filändelsen är ett separat värde. Enbart ProgID kan inte bekräfta formatet eller giltigheten för de lagrade data.

Exemplet skannar varje bild i `sample.pptx` och följer [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) in i nästlade grupper. För varje [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) skriver det ut bildnumret, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) och det ursprungliga ProgID‑värdet. Ett okänt ProgID visas som lagrat. En tom ProgID lämnar den sista kolumnen tom. Exemplet läser endast metadata, utan att extrahera, öppna eller aktivera OLE‑innehållet.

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

**Vad visas när jag exporterar ett OLE‑objekt till PDF eller en bild?**

Exporten visar den ikon eller förhandsgranskningsbild som är synlig på bilden. För att styra dess utseende, ange en anpassad förhandsgranskning innan export. För att inkludera den inbäddade filen som en PDF‑bilaga, anropa [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) med `true`. Detta alternativ är inaktiverat som standard. Se [Preserve Embedded OLE Files as PDF Attachments](/slides/sv/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Hur kan jag förhindra oavsiktliga ändringar av en OLE‑ram i PowerPoint?**

Applicera [shape-level locks](/slides/sv/php-java/applying-protection-to-presentation/) för att begränsa åtgärder såsom att flytta eller ändra storlek på ramen.

**Varför flyttar eller ändrar en länkad Excel‑objekt storlek när jag öppnar presentationen?**

PowerPoint kan uppdatera förhandsgranskningen med dimensionerna på det länkade kalkylbladsområdet. För att hålla dimensionerna konsekventa, anpassa ramen till området eller skala området till en fast ram och tillhandahåll en matchande förhandsgranskning. Se [Working Solution for Worksheet Resizing](/slides/sv/php-java/working-solution-for-worksheet-resizing/).

**Kan en PPTX‑presentation lagra en relativ sökväg för ett länkat OLE‑objekt?**

Den relativa sökvägen är endast tillgänglig i det äldre PPT‑formatet. För PPTX, använd en fullständig sökväg som mottagare kan komma åt eller bädda in filen i presentationen.