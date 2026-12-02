---
title: Zarządzanie obiektami OLE w prezentacjach przy użyciu JavaScript
linktitle: Zarządzanie OLE
type: docs
weight: 40
url: /pl/nodejs-java/manage-ole/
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Osadzaj pliki, łącz skoroszyty Excel, aktualizuj podglądy OLE i wyodrębniaj osadzone pliki z prezentacji PowerPoint za pomocą Aspose.Slides dla Node.js poprzez Java."
---
## **Wstęp**

Object Linking and Embedding (OLE) pozwala slajdowi PowerPoint zawierać obiekt utworzony w innej aplikacji, na przykład wykres z skoroszytu Excel. Obiekt osadzony przechowuje swoje dane w prezentacji. Obiekt połączony odnosi się do zewnętrznego pliku.

PowerPoint może wyświetlać obiekt jako ikonę lub pokazać podgląd jego zawartości. Dwukrotne kliknięcie obiektu aktywuje go do edycji, gdy dostępna jest powiązana aplikacja. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) reprezentuje zarówno osadzone, jak i połączone obiekty jako [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Dodawanie ramek obiektów OLE do slajdów**

Aby osadzić skoroszyt Excel z wykresem, przekaż bajty skoroszytu i rozszerzenie `xlsx` do [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). Rozszerzenie określa typ pliku, aby PowerPoint mógł wybrać powiązaną aplikację. W tym przykładzie, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) umieszcza skoroszyt na pierwszym slajdzie i dopasowuje rozmiar ramki, aby pokryła slajd.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const slideSize = presentation.getSlideSize().getSize();

    const workbookBuffer = fs.readFileSync("book.xlsx");
    const workbookBytes = java.newArray("byte", Array.from(new Int8Array(workbookBuffer)));
    const data = new slides.OleEmbeddedDataInfo(workbookBytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Dodawanie połączonych ramek obiektów OLE**

Przeciążenie połączone metody [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) przyjmuje identyfikator klasy OLE oraz ścieżkę do pliku źródłowego. Tutaj `Excel.Sheet.12` identyfikuje skoroszyt Excel. Przykład umieszcza ramkę o wymiarach 200 × 150 punktów, 20 punktów od górnej i lewej krawędzi pierwszego slajdu. Skoroszyt musi pozostać dostępny pod zapisaną ścieżką, aby PowerPoint mógł go otworzyć.

```javascript
const slides = require("aspose.slides.via.java");
const path = require("path");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const workbookPath = path.resolve("book.xlsx");
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Dostęp do ramek obiektów OLE**

Użyj [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) aby odczytać plik przechowywany w osadzonej ramce OLE. Ten przykład sprawdza pierwszy kształt na pierwszym slajdzie i wypisuje rozszerzenie pliku oraz liczbę bajtów, gdy dostępne są osadzone dane.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log(`Embedded file extension: ${data.getEmbeddedFileExtension()}, size: ${bytes.length} bytes.`);
} finally {
    presentation.dispose();
}
```

### **Dostęp do właściwości połączonych ramek obiektów OLE**

Dla połączonej ramki, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) zwraca true, a [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) identyfikuje plik źródłowy. Przykład wypisuje zapisaną ścieżkę dla pierwszego kształtu na pierwszym slajdzie. Prezentacja PPT może także przechowywać ścieżkę względną, którą przykład odczytuje przy użyciu [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) i wypisuje, gdy jest dostępna.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.ppt");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    console.log("Linked file:", frame.getLinkPathLong());
    const relativePath = frame.getLinkPathRelative();
    if (relativePath) {
        console.log("Relative path:", relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **Zmienianie danych obiektu OLE**

{{% alert color="info" title="Note" %}}
Ten przykład używa [Aspose.Cells for Java](https://docs.aspose.com/cells/java/), aby edytować osadzony skoroszyt. Umieść plik JAR Aspose.Cells w katalogu roboczym jako `aspose-cells.jar`, aby przykład mógł dodać go do ścieżki klas przed załadowaniem Aspose.Slides.
{{% /alert %}}

Przykład oczekuje osadzonego skoroszytu XLSX w pierwszym kształcie na pierwszym slajdzie. Otwiera skoroszyt z pamięci, zapisuje etykietę i trzy wartości w komórkach E1:E4 na pierwszym arkuszu oraz zapisuje skoroszyt z powrotem do pamięci w formacie XLSX. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) zastępuje dane przechowywane w ramce, aby edytowane komórki były dostępne po otwarciu osadzonego skoroszytu.

```javascript
const java = require("java");
const path = require("path");
java.classpath.push(path.resolve("aspose-cells.jar"));
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    const extension = data.getEmbeddedFileExtension();
    if (!/^\.?xlsx$/i.test(extension)) {
        console.log("The embedded file is not an XLSX workbook.");
        return;
    }

    const workbookBytes = java.newArray("byte", Array.from(bytes));
    const input = java.newInstanceSync("java.io.ByteArrayInputStream", workbookBytes);
    const workbook = java.newInstanceSync("com.aspose.cells.Workbook", input);
    try {
        const cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        const output = java.newInstanceSync("java.io.ByteArrayOutputStream");
        const xlsx = java.getStaticFieldValue("com.aspose.cells.SaveFormat", "XLSX");
        workbook.save(output, xlsx);
        const updatedBytes = java.newArray("byte", Array.from(output.toByteArray()));
        const updatedData = new slides.OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Osadzanie innych typów plików na slajdach**

Możesz także osadzać dokumenty HTML, PDF-y i archiwa ZIP. Ten przykład używa [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) aby umieścić dokument HTML i archiwum ZIP w oddzielnych ramkach na pierwszym slajdzie. Wywołanie [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) z wartością `true` wyświetla każdy plik jako ikonę, którą czytelnik może dwukrotnie kliknąć, aby otworzyć w powiązanej aplikacji.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const htmlBuffer = fs.readFileSync("sample.html");
    const htmlBytes = java.newArray("byte", Array.from(new Int8Array(htmlBuffer)));
    const htmlData = new slides.OleEmbeddedDataInfo(htmlBytes, "html");
    const htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    const zipBuffer = fs.readFileSync("sample.zip");
    const zipBytes = java.newArray("byte", Array.from(new Int8Array(zipBuffer)));
    const zipData = new slides.OleEmbeddedDataInfo(zipBytes, "zip");
    const zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ustawianie typów plików dla osadzonych obiektów**

Rozszerzenie w [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) opisuje format dostarczonych bajtów. Jeśli pierwszy kształt na pierwszym slajdzie już zawiera archiwum ZIP z nieprawidłowym rozszerzeniem, użyj [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) aby poprawić jego typ. Przykład wypisuje bieżące rozszerzenie i zapisuje te same bajty archiwum z rozszerzeniem `zip`.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log("Current embedded file extension:", data.getEmbeddedFileExtension());
    const archiveBytes = java.newArray("byte", Array.from(bytes));
    const archiveData = new slides.OleEmbeddedDataInfo(archiveBytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ustawianie obrazów ikon i tytułów dla osadzonych obiektów**

Aby dostosować ikonę dla osadzonego obiektu, przypisz obraz z kolekcji obrazów prezentacji poprzez format obrazu zwrócony przez [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) i ustaw podpis za pomocą [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Przykład używa obrazu PNG dla pierwszego kształtu na pierwszym slajdzie i wywołuje [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) z wartością `true`, aby wyświetlić ikonę i podpis.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const imageBuffer = fs.readFileSync("image.png");
    const imageBytes = java.newArray("byte", Array.from(new Int8Array(imageBuffer)));
    const iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Zapobieganie zmianie rozmiaru i przemieszczenia ramki obiektu OLE**

Gdy PowerPoint odświeża podgląd połączonego obiektu, ramka może się przemieścić lub zmienić rozmiar. Wywołaj [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) z wartością `false`, aby żądać ręcznych aktualizacji dla tego łącza. Przykład stosuje to ustawienie do pierwszego kształtu na pierwszym slajdzie, gdy jest on połączoną ramką OLE.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Wyodrębnianie osadzonych plików**

Odczytaj [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) aby wyodrębnić oryginalne bajty oraz [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) aby nadać nazwę wyjściu. Ten przykład przegląda kształty najwyższego poziomu na pierwszym slajdzie, pomija połączone obiekty i zapisuje każdy osadzony plik w bieżącym katalogu. Indeks kształtu rozróżnia pliki o tym samym rozszerzeniu.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    let extracted = 0;
    for (let index = 0; index < shapes.size(); index++) {
        const frame = shapes.get_Item(index);
        if (!java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
            continue;
        }

        const data = frame.getEmbeddedData();
        const bytes = data && data.getEmbeddedFileData();
        if (!bytes || bytes.length === 0) {
            console.log(`Shape ${index} contains no embedded file data.`);
            continue;
        }

        const extension = data.getEmbeddedFileExtension() || "";
        const suffix = extension.replace(/^\.+/, "");
        const fileName = "OLE_object_" + index + (suffix ? "." + suffix : "");
        fs.writeFileSync(fileName, Buffer.from(bytes));
        extracted++;
    }

    console.log(`Extracted ${extracted} embedded files.`);
} finally {
    presentation.dispose();
}
```

## **Lista osadzonych i połączonych obiektów OLE**

Metoda [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) identyfikuje typ obiektu OLE powiązany z aplikacją. Na przykład `Word.Document.12` identyfikuje dokument Word. Rozszerzenie osadzonego pliku jest osobną wartością. Sam ProgID nie może potwierdzić formatu ani poprawności przechowywanych danych.

Przykład przegląda każdy slajd w `sample.pptx` i podąża za [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) do zagnieżdżonych grup. Dla każdego [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), wypisuje numer slajdu, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink), oraz oryginalny ProgID. Nieznany ProgID pojawia się w takiej formie, w jakiej został zapisany. Pusty ProgID pozostawia ostatnią kolumnę pustą. Przykład odczytuje jedynie metadane, bez wyodrębniania, otwierania czy aktywacji treści OLE.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    function reportObjects(shapes, slideNumber) {
        for (let index = 0; index < shapes.size(); index++) {
            const shape = shapes.get_Item(index);
            if (java.instanceOf(shape, "com.aspose.slides.OleObjectFrame")) {
                const progId = shape.getObjectProgId() || "";
                console.log(`${slideNumber} | ${shape.getName()} | ${shape.isObjectLink()} | ${progId}`);
            } else if (java.instanceOf(shape, "com.aspose.slides.GroupShape")) {
                reportObjects(shape.getShapes(), slideNumber);
            }
        }
    }

    console.log("Slide | Shape | IsObjectLink | ObjectProgId");
    const slideCollection = presentation.getSlides();
    for (let index = 0; index < slideCollection.size(); index++) {
        const slide = slideCollection.get_Item(index);
        reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Co się pojawia, gdy eksportuję obiekt OLE do PDF lub obrazu?**

Eksport pokazuje ikonę lub obraz podglądu widoczny na slajdzie. Aby kontrolować jego wygląd, ustaw własny podgląd przed eksportem. Aby dołączyć osadzony plik jako załącznik PDF, wywołaj [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) z wartością `true`. Ta opcja jest domyślnie wyłączona. Zobacz [Preserve Embedded OLE Files as PDF Attachments](/slides/pl/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mogę zapobiec przypadkowym zmianom ramki OLE w PowerPoint?**

Zastosuj [shape-level locks](/slides/pl/nodejs-java/applying-protection-to-presentation/), aby ograniczyć czynności takie jak przemieszczanie lub zmiana rozmiaru ramki.

**Dlaczego połączony obiekt Excel przemieszcza się lub zmienia rozmiar po otwarciu prezentacji?**

PowerPoint może odświeżać podgląd, używając wymiarów zakresu połączonego arkusza. Aby zachować spójność wymiarów, dopasuj ramkę do zakresu lub skaluj zakres do stałej ramki i zapewnij odpowiedni podgląd. Zobacz [Working Solution for Worksheet Resizing](/slides/pl/nodejs-java/working-solution-for-worksheet-resizing/).

**Czy prezentacja PPTX może przechowywać względną ścieżkę dla połączonego obiektu OLE?**

Ścieżka względna jest dostępna tylko w starszym formacie PPT. Dla PPTX użyj pełnej ścieżki, którą odbiorcy mogą uzyskać, lub osadź plik w prezentacji.