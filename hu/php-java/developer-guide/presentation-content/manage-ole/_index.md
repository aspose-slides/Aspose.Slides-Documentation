---
title: OLE objektumok kezelése bemutatókban PHP használatával
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/php-java/manage-ole/
keywords:
- OLE objektum
- Objektumösszekapcsolás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- objektum hozzáadása
- objektum beágyazása
- fájl hozzáadása
- fájl beágyazása
- csatolt objektum
- csatolt fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- objektum kinyerése
- fájl kinyerése
- PowerPoint
- prezentáció
- PHP
- Aspose.Slides
description: "Fájlok beágyazása, Excel munkafüzetek csatolása, OLE előnézetek frissítése és beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for PHP via Java segítségével."
---
## **Bevezetés**

Az Objektumösszekapcsolás és Beágyazás (OLE) lehetővé teszi, hogy egy PowerPoint dián olyan objektum legyen, amelyet egy másik alkalmazás hozott létre, például egy diagram egy Excel munkafüzetből. A beágyazott objektum az adatokat a prezentációban tárolja. A csatolt objektum egy külső fájlra hivatkozik.

A PowerPoint megjelenítheti az objektumot ikonként vagy mutathatja a tartalma előnézetét. Dupla kattintásra az objektum szerkesztésre aktiválódik, ha a kapcsolódó alkalmazás elérhető. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) mind a beágyazott, mind a csatolt objektumokat [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) formájában jeleníti meg.

## **OLE objektumkeretek hozzáadása diákhoz**

Egy diagrammal rendelkező Excel munkafüzet beágyazásához adja át a munkafüzet bájtjait és az `xlsx` kiterjesztést a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). A kiterjesztés azonosítja a fájltípust, így a PowerPoint kiválaszthatja a megfelelő alkalmazást. Ebben a példában a [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) a munkafüzetet az első diára helyezi, és úgy méretezi a keretet, hogy lefedje a diát.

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

### **Csatolt OLE objektumkeretek hozzáadása**

A [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) csatolt változata OLE osztály-azonosítót és a forrásfájl elérési útját várja. Itt az `Excel.Sheet.12` egy Excel munkafüzetet azonosít. A példa egy 200 × 150 pont méretű keretet helyez el, amely 20 ponttal a felső és bal szélétől az első diához van. A munkafüzettel elérhetőnek kell maradnia a tárolt útvonalon, hogy a PowerPoint megnyithassa.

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

## **OLE objektumkeretek elérése**

Használja a [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) metódust a beágyazott OLE keretben tárolt fájl olvasásához. Ez a példa az első dián lévő első alakzatot vizsgálja, és kiírja a fájl kiterjesztését és bájt számát, ha beágyazott adat elérhető.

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

### **Csatolt OLE objektumkeret tulajdonságainak elérése**

Egy csatolt keret esetén a [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) true értéket ad, és a [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) azonosítja a forrásfájlt. A példa kiírja az első dián lévő első alakzat tárolt útvonalát. Egy PPT prezentáció tárolhat relatív útvonalat is, amelyet a példa a [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) segítségével olvas be, és ha elérhető, kiír.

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

## **OLE objektum adatának módosítása**

{{% alert color="info" title="Note" %}}
Ez a példa a [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) használja a beágyazott munkafüzet szerkesztéséhez.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dián lévő első alakzatban. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír az E1:E4 cellákba az első munkalapon, majd a munkafüzetet visszaírja memóriába XLSX formátumban. A [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) lecseréli a keretben tárolt adatot, így a szerkesztett cellák elérhetők a beágyazott munkafüzet megnyitásakor.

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

## **Más fájltípusok beágyazása diákba**

HTML dokumentumokat, PDF-eket és ZIP archívumokat is be lehet ágyazni. Ez a példa a [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) használatával elhelyezi egy HTML dokumentumot és egy ZIP archívumot külön keretekben az első dián. A [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) `true` értékkel való meghívása minden fájlt ikonként jelenít meg, amelyet a felhasználó dupla kattintással nyithat meg a kapcsolódó alkalmazásban.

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

## **Beágyazott objektumok fájltípusának beállítása**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) kiterjesztése leírja a megadott bájtok formátumát. Ha az első dián lévő első alakzat már egy ZIP archívumot tartalmaz helytelen kiterjesztéssel, használja a [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) metódust a típus javításához. A példa kiírja az aktuális kiterjesztést, és ugyanazt az archívumot a `zip` kiterjesztéssel menti.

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

## **Ikon képek és címek beállítása beágyazott objektumokhoz**

A beágyazott objektum ikonjának testreszabásához rendelj egy képet a prezentáció képgyűjteményéből a [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) által visszaadott képformátumon keresztül, és a [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) segítségével állítsd be a feliratot. A példa egy PNG képet használ az első dián lévő első alakzathoz, és a [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) `true` értékkel hívja meg az ikon és felirat megjelenítéséhez.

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

## **Megakadályozni egy OLE objektumkeret átméretezését és áthelyezését**

Amikor a PowerPoint frissíti egy csatolt objektum előnézetét, a keret elmozdulhat vagy változhat a mérete. Hívja a [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) metódust `false` értékkel, hogy manuális frissítéseket kérjen az adott hivatkozáshoz. A példa ezt a beállítást alkalmazza az első dián lévő első alakzatra, ha az egy csatolt OLE keret.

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

## **Beágyazott fájlok kinyerése**

Olvassa a [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) metódust az eredeti bájtok kinyeréséhez, és a [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) segítségével adja meg a kimenet nevét. Ez a példa az első dián lévő legfelső szintű alakzatokat vizsgálja, átugorja a csatolt objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat indexe megkülönbözteti a ugyanazzal a kiterjesztéssel rendelkező fájlokat.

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

## **Beágyazott és csatolt OLE objektumok listázása**

A [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) metódus azonosítja az alkalmazáshoz kapcsolódó OLE objektum típusát. Például a `Word.Document.12` egy Word dokumentumot azonosít. A beágyazott fájl kiterjesztése külön érték. A ProgID önmagában nem képes megerősíteni a tárolt adat formátumát vagy érvényességét.

A példa minden diát átvizsgál a `sample.pptx` fájlban, és a [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) segítségével bejárja a beágyazott csoportokat. Minden [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/) esetén kiírja a dia számát, a [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), az [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), és az eredeti ProgID-t. Egy ismeretlen ProgID úgy jelenik meg, ahogy tárolva van. Egy üres ProgID az utolsó oszlopot üresen hagyja. A példa csak metaadatot olvas, nem nyeri ki, nem nyitja meg és nem aktiválja az OLE tartalmat.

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

## **GYIK**

**Mi jelenik meg, amikor egy OLE objektumot PDF-be vagy képbe exportálok?**

Az exportálás az ikon vagy a dián látható előnézeti képet jeleníti meg. A megjelenés szabályozásához állítson be egy egyéni előnézetet az exportálás előtt. A beágyazott fájl PDF mellékletként való belefoglalásához hívd meg a [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) `true` értékkel. Ez a beállítás alapértelmezés szerint le van tiltva. Lásd a [Preserve Embedded OLE Files as PDF Attachments](/slides/hu/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) oldalon.

**Hogyan akadályozhatom meg az OLE keret véletlen módosítását a PowerPointban?**

Alkalmazza a [shape-level locks](/slides/hu/php-java/applying-protection-to-presentation/) beállítást, hogy korlátozza a keret mozgatását vagy átméretezését.

**Miért mozdul el vagy változik mérete egy csatolt Excel objektum, amikor megnyitom a prezentációt?**

A PowerPoint frissítheti az előnézetet a csatolt munkalap tartomány méreteivel. A méretek konzisztenciájának megőrzéséhez illessze a keretet a tartományhoz, vagy skálázza a tartományt egy rögzített keretre, és biztosítson megfelelő előnézetet. Lásd a [Working Solution for Worksheet Resizing](/slides/hu/php-java/working-solution-for-worksheet-resizing/) oldalt.

**Tud egy PPTX prezentáció relatív útvonalat tárolni egy csatolt OLE objektumhoz?**

A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén használjon teljes útvonalat, amelyet a címzettek elérhetnek, vagy ágyazza be a fájlt a prezentációba.