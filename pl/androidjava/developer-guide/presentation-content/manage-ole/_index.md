---
title: Zarządzanie obiektami OLE w prezentacjach na Androidzie
linktitle: Zarządzanie OLE
type: docs
weight: 40
url: /pl/androidjava/manage-ole/
keywords:
- Obiekt OLE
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
- Android
- Java
- Aspose.Slides
description: "Osadzaj pliki, linkuj zeszyty Excel, aktualizuj podglądy OLE i wyodrębniaj osadzone pliki z prezentacji PowerPoint przy pomocy Aspose.Slides for Android via Java."
---
## **Wprowadzenie**

Object Linking and Embedding (OLE) umożliwia slajdowi PowerPoint zawarcie obiektu utworzonego w innej aplikacji, takiego jak wykres z zeszytu Excel. Osadzony obiekt przechowuje swoje dane w prezentacji. Połączony obiekt odwołuje się do pliku zewnętrznego.

PowerPoint może wyświetlać obiekt jako ikonę lub pokazać podgląd jego zawartości. Podwójne kliknięcie obiektu aktywuje go do edycji, gdy dostępna jest powiązana aplikacja. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) reprezentuje zarówno osadzone, jak i połączone obiekty jako [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/).

## **Dodaj ramki obiektów OLE do slajdów**

Aby osadzić zeszyt Excel z wykresem, przekaż bajty zeszytu i rozszerzenie `xlsx` do [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/). Rozszerzenie określa typ pliku, aby PowerPoint mógł wybrać odpowiednią aplikację. W tym przykładzie [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) umieszcza zeszyt na pierwszym slajdzie i dopasowuje ramkę, aby zakryła cały slajd.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;
import com.aspose.slides.android.SizeF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    SizeF slideSize = presentation.getSlideSize().getSize();

    File bookFile = new File("book.xlsx");
    byte[] bytes = new byte[(int) bookFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(bookFile))) {
        input.readFully(bytes);
    }
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Dodaj połączone ramki obiektów OLE**

Przeciążona metoda połączona [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) przyjmuje identyfikator klasy OLE oraz ścieżkę do pliku źródłowego. Tutaj `Excel.Sheet.12` identyfikuje zeszyt Excel. Przykład umieszcza ramkę 200 × 150 punktów 20 punktów od górnej i lewej krawędzi pierwszego slajdu. Zeszyt musi pozostać dostępny pod podaną ścieżką, aby PowerPoint mógł go otworzyć.

```java
import com.aspose.slides.*;
import java.io.File;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = new File("book.xlsx").getCanonicalPath();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Dostęp do ramek obiektów OLE**

Użyj [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) aby odczytać plik przechowywany w osadzonej ramce OLE. Ten przykład analizuje pierwszy kształt na pierwszym slajdzie i wypisuje rozszerzenie pliku oraz liczbę bajtów, gdy dostępne są osadzone dane.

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

### **Dostęp do właściwości połączonej ramki obiektu OLE**

Dla połączonej ramki metoda [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) zwraca wartość true, a [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) wskazuje plik źródłowy. Przykład wypisuje zapisaną ścieżkę dla pierwszego kształtu na pierwszym slajdzie. Prezentacja PPT może także przechowywać ścieżkę względną, którą przykład odczytuje za pomocą [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) i wypisuje, gdy jest dostępna.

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

## **Zmień dane obiektu OLE**

{{% alert color="info" title="Note" %}}
Ten przykład używa [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/), aby edytować osadzony zeszyt.
{{% /alert %}}

Przykład zakłada, że w pierwszym kształcie na pierwszym slajdzie znajduje się osadzony zeszyt XLSX. Otwiera zeszyt z pamięci, zapisuje etykietę i trzy wartości w komórkach E1:E4 na pierwszym arkuszu, a następnie zapisuje zeszyt z powrotem do pamięci w formacie XLSX. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) zastępuje dane przechowywane w ramce, aby edytowane komórki były dostępne po otwarciu osadzonego zeszytu.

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

## **Osadź inne typy plików na slajdach**

Można także osadzać dokumenty HTML, pliki PDF i archiwa ZIP. Ten przykład używa [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) do umieszczenia dokumentu HTML i archiwum ZIP w oddzielnych ramkach na pierwszym slajdzie. Wywołanie [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) z wartością `true` wyświetla każdy plik jako ikonę, którą czytelnik może dwukrotnie kliknąć, aby otworzyć w powiązanej aplikacji.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    File htmlFile = new File("sample.html");
    byte[] htmlBytes = new byte[(int) htmlFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(htmlFile))) {
        input.readFully(htmlBytes);
    }
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    File zipFile = new File("sample.zip");
    byte[] zipBytes = new byte[(int) zipFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(zipFile))) {
        input.readFully(zipBytes);
    }
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ustaw typy plików dla osadzonych obiektów**

Rozszerzenie w [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) opisuje format dostarczonych bajtów. Jeśli pierwszy kształt na pierwszym slajdzie już zawiera archiwum ZIP z nieprawidłowym rozszerzeniem, użyj [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-), aby skorygować jego typ. Przykład wypisuje bieżące rozszerzenie i zapisuje te same bajty archiwum z rozszerzeniem `zip`.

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

## **Ustaw obrazy ikon i tytuły dla osadzonych obiektów**

Aby spersonalizować ikonę osadzonego obiektu, przypisz obraz z kolekcji obrazów prezentacji poprzez format obrazu zwrócony przez [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) i ustaw podpis za pomocą [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Przykład używa obrazu PNG dla pierwszego kształtu na pierwszym slajdzie i wywołuje [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) z wartością `true`, aby wyświetlić ikonę i podpis.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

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

    File imageFile = new File("image.png");
    byte[] imageBytes = new byte[(int) imageFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(imageFile))) {
        input.readFully(imageBytes);
    }
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Zapobiegaj zmianie rozmiaru i położenia ramki obiektu OLE**

Gdy PowerPoint odświeża podgląd połączonego obiektu, ramka może się przemieścić lub zmienić rozmiar. Wywołaj [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) z wartością `false`, aby żądać ręcznych aktualizacji dla tego odnośnika. Przykład stosuje to ustawienie do pierwszego kształtu na pierwszym slajdzie, gdy jest to połączona ramka OLE.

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

## **Wyodrębnij osadzone pliki**

Odczytaj [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) aby wyodrębnić oryginalne bajty i [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) aby nazwać wynikowy plik. Ten przykład przegląda kształty najwyższego poziomu na pierwszym slajdzie, pomija połączone obiekty i zapisuje każdy osadzony plik w bieżącym katalogu. Indeks kształtu rozróżnia pliki o tym samym rozszerzeniu.

```java
import com.aspose.slides.*;
import java.io.FileOutputStream;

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
        try (FileOutputStream output = new FileOutputStream(fileName)) {
            output.write(bytes);
        }
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **Wymień osadzone i połączone obiekty OLE**

Metoda [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identyfikuje typ obiektu OLE powiązany z aplikacją. Na przykład `Word.Document.12` identyfikuje dokument Word. Rozszerzenie pliku osadzonego jest oddzielną wartością. Sam ProgID nie może potwierdzić formatu ani ważności przechowywanych danych.

Przykład przegląda każdy slajd w `sample.pptx` i wchodzi w [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) wewnątrz zagnieżdżonych grup. Dla każdego [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/) wypisuje numer slajdu, [nazwa kształtu](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--), oraz oryginalny ProgID. Nieznany ProgID pojawia się tak, jak jest zapisany. Pusty ProgID pozostawia ostatnią kolumnę pustą. Przykład odczytuje wyłącznie metadane, bez wyodrębniania, otwierania czy aktywacji zawartości OLE.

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

**Co pojawia się po wyeksportowaniu obiektu OLE do PDF lub obrazu?**  
Eksport pokazuje ikonę lub podglądowy obraz widoczny na slajdzie. Aby kontrolować jego wygląd, ustaw własny podgląd przed eksportem. Aby dołączyć osadzony plik jako załącznik PDF, wywołaj [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) z wartością `true`. Ta opcja jest domyślnie wyłączona. Zobacz [Zachowaj osadzone pliki OLE jako załączniki PDF](/slides/pl/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mogę zapobiec przypadkowym zmianom w ramce OLE w PowerPoint?**  
Zastosuj [blokady na poziomie kształtu](/slides/pl/androidjava/applying-protection-to-presentation/), aby ograniczyć działania takie jak przemieszczanie lub zmiana rozmiaru ramki.

**Dlaczego połączony obiekt Excel przemieszcza się lub zmienia rozmiar po otwarciu prezentacji?**  
PowerPoint może odświeżać podgląd, używając wymiarów zakresu połączonego arkusza. Aby utrzymać spójne wymiary, dopasuj ramkę do zakresu lub skaluj zakres do stałej ramki i zapewnij pasujący podgląd. Zobacz [Rozwiązanie dotyczące zmiany rozmiaru arkusza](/slides/pl/androidjava/working-solution-for-worksheet-resizing/).

**Czy prezentacja PPTX może przechowywać ścieżkę względną dla połączonego obiektu OLE?**  
Ścieżka względna jest dostępna tylko w starszym formacie PPT. Dla PPTX użyj pełnej ścieżki, do której odbiorcy mają dostęp, lub osadź plik w prezentacji.