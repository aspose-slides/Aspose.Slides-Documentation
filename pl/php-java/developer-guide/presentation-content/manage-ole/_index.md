---
title: Zarządzanie obiektami OLE w prezentacjach przy użyciu PHP
linktitle: Zarządzanie OLE
type: docs
weight: 40
url: /pl/php-java/manage-ole/
keywords:
- obiekt OLE
- Łączenie i osadzanie obiektów
- dodaj OLE
- osadź OLE
- dodaj obiekt
- osadź obiekt
- dodaj plik
- osadź plik
- połączony obiekt
- połączony plik
- zmień OLE
- ikona OLE
- tytuł OLE
- wyodrębnij OLE
- wyodrębnij obiekt
- wyodrębnij plik
- PowerPoint
- prezentacja
- PHP
- Aspose.Slides
description: "Osadzaj pliki, łącz skoroszyty Excel, aktualizuj podglądy OLE i wyodrębniaj osadzone pliki z prezentacji PowerPoint przy użyciu Aspose.Slides for PHP via Java."
---
## **Wprowadzenie**

Object Linking and Embedding (OLE) pozwala slajdowi PowerPoint zawierać obiekt utworzony w innej aplikacji, na przykład wykres z skoroszytu Excel. Osadzony obiekt przechowuje swoje dane w prezentacji. Obiekt połączony odnosi się do zewnętrznego pliku.

PowerPoint może wyświetlać obiekt jako ikonę lub pokazać podgląd jego zawartości. Dwukrotne kliknięcie obiektu aktywuje go do edycji, gdy dostępna jest powiązana aplikacja. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) reprezentuje zarówno osadzone, jak i połączone obiekty jako [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **Dodawanie ramek obiektów OLE do slajdów**

Aby osadzić skoroszyt Excel z wykresem, przekaż bajty skoroszytu i rozszerzenie `xlsx` do [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). Rozszerzenie identyfikuje typ pliku, aby PowerPoint mógł wybrać odpowiednią aplikację. W tym przykładzie, [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) umieszcza skoroszyt na pierwszym slajdzie i dopasowuje rozmiar ramki, aby pokryła slajd.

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

### **Dodawanie połączonych ramek obiektów OLE**

Przeciążona wersja połączona metody [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) przyjmuje identyfikator klasy OLE oraz ścieżkę do pliku źródłowego. Tutaj `Excel.Sheet.12` identyfikuje skoroszyt Excel. Przykład umieszcza ramkę o wymiarach 200 × 150 punktów, 20 punktów od górnej i lewej krawędzi pierwszego slajdu. Skoroszyt musi pozostawać dostępny pod zapisaną ścieżką, aby PowerPoint mógł go otworzyć.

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

## **Dostęp do ramek obiektów OLE**

Użyj [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData), aby odczytać plik przechowywany w osadzonej ramce OLE. Ten przykład sprawdza pierwszy kształt na pierwszym slajdzie i wypisuje rozszerzenie pliku oraz liczbę bajtów, gdy dostępne są osadzone dane.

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

### **Dostęp do właściwości połączonych ramek obiektów OLE**

Dla połączonej ramki, [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) zwraca true, a [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) identyfikuje plik źródłowy. Przykład wypisuje zapisaną ścieżkę dla pierwszego kształtu na pierwszym slajdzie. Prezentacja PPT może również przechowywać ścieżkę względną, którą przykład odczytuje za pomocą [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) i wypisuje, gdy jest dostępna.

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

## **Zmiana danych obiektu OLE**

{{% alert color="info" title="Note" %}}
Ten przykład używa [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) do edycji osadzonego skoroszytu.
{{% /alert %}}

Przykład oczekuje osadzonego skoroszytu XLSX w pierwszym kształcie na pierwszym slajdzie. Otwiera skoroszyt z pamięci, zapisuje etykietę i trzy wartości w komórkach E1:E4 na pierwszym arkuszu i zapisuje skoroszyt z powrotem do pamięci w formacie XLSX. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) zastępuje dane przechowywane w ramce, aby edytowane komórki były dostępne po otwarciu osadzonego skoroszytu.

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

## **Osadzanie innych typów plików na slajdach**

Możesz również osadzać dokumenty HTML, pliki PDF i archiwa ZIP. Ten przykład używa [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) do umieszczenia dokumentu HTML i archiwum ZIP w osobnych ramkach na pierwszym slajdzie. Wywołanie [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) z wartością `true` wyświetla każdy plik jako ikonę, którą czytelnik może dwukrotnie kliknąć, aby otworzyć w powiązanej aplikacji.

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

## **Ustawianie typów plików dla osadzonych obiektów**

Rozszerzenie w [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) opisuje format dostarczonych bajtów. Jeśli pierwszy kształt na pierwszym slajdzie już zawiera archiwum ZIP z nieprawidłowym rozszerzeniem, użyj [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData), aby poprawić jego typ. Przykład wypisuje bieżące rozszerzenie i zapisuje te same bajty archiwum z rozszerzeniem `zip`.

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

## **Ustawianie obrazów ikon i tytułów dla osadzonych obiektów**

Aby dostosować ikonę dla osadzonego obiektu, przypisz obraz z kolekcji obrazów prezentacji poprzez format obrazu zwrócony przez [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat), i ustaw podpis przy pomocy [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Przykład używa obrazu PNG dla pierwszego kształtu na pierwszym slajdzie i wywołuje [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) z wartością `true`, aby wyświetlić ikonę i podpis.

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

## **Zapobieganie zmianie rozmiaru i położenia ramki obiektu OLE**

Gdy PowerPoint odświeża podgląd połączonego obiektu, ramka może przemieścić się lub zmienić rozmiar. Wywołaj [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) z wartością `false`, aby żądać ręcznych aktualizacji dla tego łącza. Przykład stosuje to ustawienie do pierwszego kształtu na pierwszym slajdzie, gdy jest to połączona ramka OLE.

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

## **Wydobywanie osadzonych plików**

Użyj [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData), aby wyodrębnić oryginalne bajty oraz [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension), aby nazwać wynik. Ten przykład przegląda kształty najwyższego poziomu na pierwszym slajdzie, pomija połączone obiekty i zapisuje każdy osadzony plik do bieżącego katalogu. Indeks kształtu rozróżnia pliki o tym samym rozszerzeniu.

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

## **Lista osadzonych i połączonych obiektów OLE**

Metoda [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) identyfikuje typ obiektu OLE powiązanego z aplikacją. Na przykład `Word.Document.12` identyfikuje dokument Word. Rozszerzenie pliku osadzonego jest oddzielną wartością. Sam ProgID nie może potwierdzić formatu ani ważności przechowywanych danych.

Przykład przegląda każdy slajd w `sample.pptx` i podąża za [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) w głąb zagnieżdżonych grup. Dla każdej [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), wypisuje numer slajdu, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), oraz oryginalny ProgID. Nieznany ProgID wyświetlany jest tak, jak jest zapisany. Pusty ProgID pozostawia ostatnią kolumnę pustą. Przykład odczytuje jedynie metadane, bez wydobywania, otwierania lub aktywowania zawartości OLE.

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

**Co pojawia się po wyeksportowaniu obiektu OLE do PDF lub obrazu?**

Eksport wyświetla ikonę lub obraz podglądu widoczny na slajdzie. Aby kontrolować jego wygląd, ustaw niestandardowy podgląd przed eksportem. Aby dołączyć osadzony plik jako załącznik PDF, wywołaj [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) z wartością `true`. Opcja ta jest domyślnie wyłączona. Zobacz [Zachowaj osadzone pliki OLE jako załączniki PDF](/slides/pl/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mogę zapobiec przypadkowym zmianom ramki OLE w PowerPoint?**

Zastosuj [blokady na poziomie kształtu](/slides/pl/php-java/applying-protection-to-presentation/), aby ograniczyć działania takie jak przemieszczanie lub zmiana rozmiaru ramki.

**Dlaczego połączony obiekt Excel przemieszcza się lub zmienia rozmiar po otwarciu prezentacji?**

PowerPoint może odświeżać podgląd, używając wymiarów zakresu połączonego arkusza. Aby zachować spójne wymiary, dopasuj ramkę do zakresu lub skaluj zakres do stałej ramki i zapewnij pasujący podgląd. Zobacz [Rozwiązanie dotyczące zmiany rozmiaru arkusza](/slides/pl/php-java/working-solution-for-worksheet-resizing/).

**Czy prezentacja PPTX może przechowywać względną ścieżkę dla połączonego obiektu OLE?**

Ścieżka względna jest dostępna tylko w starszym formacie PPT. Dla PPTX użyj pełnej ścieżki, do której odbiorcy mają dostęp, lub osadź plik w prezentacji.