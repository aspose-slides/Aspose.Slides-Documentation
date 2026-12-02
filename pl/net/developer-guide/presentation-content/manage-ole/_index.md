---
title: Zarządzanie obiektami OLE w prezentacjach w .NET
linktitle: Zarządzaj OLE
type: docs
weight: 40
url: /pl/net/manage-ole/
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
- .NET
- C#
- Aspose.Slides
description: "Osadzaj pliki, łącz skoroszyty Excel, aktualizuj podglądy OLE i wyodrębniaj osadzone pliki z prezentacji PowerPoint przy użyciu Aspose.Slides dla .NET."
---
## **Wprowadzenie**

Łączenie i osadzanie obiektów (OLE) pozwala slajdowi programu PowerPoint zawierać obiekt utworzony w innej aplikacji, na przykład wykres z skoroszytu programu Excel. Obiekt osadzony przechowuje swoje dane w prezentacji. Obiekt połączony odnosi się do zewnętrznego pliku.

PowerPoint może wyświetlać obiekt jako ikonę lub pokazać podgląd jego zawartości. Dwukrotne kliknięcie obiektu aktywuje go do edycji, gdy dostępna jest powiązana aplikacja. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) reprezentuje zarówno osadzone, jak i połączone obiekty jako [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Dodaj ramki obiektów OLE do slajdów**

Aby osadzić skoroszyt programu Excel z wykresem, przekaż bajty skoroszytu i rozszerzenie `xlsx` do [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). Rozszerzenie określa typ pliku, aby PowerPoint mógł wybrać powiązaną aplikację. W tym przykładzie [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) umieszcza skoroszyt na pierwszym slajdzie i dopasowuje rozmiar ramki, aby pokryła slajd.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];
var slideSize = presentation.SlideSize.Size;

var bytes = File.ReadAllBytes("book.xlsx");
var data = new OleEmbeddedDataInfo(bytes, "xlsx");
slide.Shapes.AddOleObjectFrame(0, 0, slideSize.Width, slideSize.Height, data);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

### **Dodaj połączone ramki obiektów OLE**

Połączona przeciążona metoda [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) przyjmuje identyfikator klasy OLE oraz ścieżkę do pliku źródłowego. Tutaj `Excel.Sheet.12` identyfikuje skoroszyt programu Excel. Przykład umieszcza ramkę o wymiarach 200 × 150 punktów, oddaloną o 20 punktów od górnej i lewej krawędzi pierwszego slajdu. Skoroszyt musi pozostać dostępny pod zapisaną ścieżką, aby PowerPoint mógł go otworzyć.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var workbookPath = Path.GetFullPath("book.xlsx");
slide.Shapes.AddOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Uzyskaj dostęp do ramek obiektów OLE**

Użyj [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) , aby odczytać plik przechowywany w osadzonej ramce OLE. Ten przykład sprawdza pierwszy kształt na pierwszym slajdzie i wypisuje rozszerzenie pliku oraz liczbę bajtów, gdy dostępne są osadzone dane.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Embedded file extension: {data.EmbeddedFileExtension}, size: {bytes.Length} bytes.");
```

### **Uzyskaj dostęp do właściwości połączonej ramki obiektu OLE**

Dla połączonej ramki [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) zwraca true, a [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) określa plik źródłowy. Przykład wypisuje zapisaną ścieżkę dla pierwszego kształtu na pierwszym slajdzie. Prezentacja PPT może również przechowywać ścieżkę względną w [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), którą przykład wypisuje, gdy jest dostępna.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.ppt");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

Console.WriteLine($"Linked file: {frame.LinkPathLong}");
if (!string.IsNullOrEmpty(frame.LinkPathRelative))
{
    Console.WriteLine($"Relative path: {frame.LinkPathRelative}");
}
```

## **Zmień dane obiektu OLE**

{{% alert color="info" title="Note" %}}
Przykład używa [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) do edycji osadzonego skoroszytu.
{{% /alert %}}

Przykład oczekuje osadzonego skoroszytu XLSX w pierwszym kształcie na pierwszym slajdzie. Otwiera skoroszyt z pamięci, zapisuje etykietę i trzy wartości do komórek E1:E4 w pierwszym arkuszu i zapisuje skoroszyt ponownie do pamięci w formacie XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) zastępuje dane przechowywane w ramce, aby edytowane komórki były dostępne po otwarciu osadzonego skoroszytu.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

if (!string.Equals(data.EmbeddedFileExtension?.TrimStart('.'), "xlsx", StringComparison.OrdinalIgnoreCase))
{
    Console.WriteLine("The embedded file is not an XLSX workbook.");
    return;
}

using var input = new MemoryStream(bytes);
using var workbook = new Aspose.Cells.Workbook(input);
var cells = workbook.Worksheets[0].Cells;
cells["E1"].PutValue("E");
cells["E2"].PutValue(12);
cells["E3"].PutValue(14);
cells["E4"].PutValue(15);

using var output = new MemoryStream();
workbook.Save(output, Aspose.Cells.SaveFormat.Xlsx);
var updatedBytes = output.ToArray();
var updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
frame.SetEmbeddedData(updatedData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Osadzaj inne typy plików na slajdach**

Możesz także osadzać dokumenty HTML, pliki PDF i archiwa ZIP. Ten przykład używa [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) , aby umieścić dokument HTML i archiwum ZIP w oddzielnych ramkach na pierwszym slajdzie. Ustawienie [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) na `true` wyświetla każdy plik jako ikonę, którą czytelnik może dwukrotnie kliknąć, aby otworzyć w powiązanej aplikacji.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var htmlBytes = File.ReadAllBytes("sample.html");
var htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
var htmlFrame = slide.Shapes.AddOleObjectFrame(150, 120, 50, 50, htmlData);
htmlFrame.IsObjectIcon = true;

var zipBytes = File.ReadAllBytes("sample.zip");
var zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
var zipFrame = slide.Shapes.AddOleObjectFrame(150, 220, 50, 50, zipData);
zipFrame.IsObjectIcon = true;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Ustaw typy plików dla osadzonych obiektów**

Rozszerzenie w [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) opisuje format dostarczonych bajtów. Jeśli pierwszy kształt na pierwszym slajdzie już zawiera archiwum ZIP z niepoprawnym rozszerzeniem, użyj [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) , aby skorygować jego typ. Przykład wypisuje bieżące rozszerzenie i zapisuje te same bajty archiwum z rozszerzeniem `zip`.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Current embedded file extension: {data.EmbeddedFileExtension}");
var archiveData = new OleEmbeddedDataInfo(bytes, "zip");
frame.SetEmbeddedData(archiveData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Ustaw obrazy ikon i tytuły dla osadzonych obiektów**

Aby dostosować ikonę osadzonego obiektu, przypisz obraz z kolekcji obrazów prezentacji do [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) i ustaw podpis za pomocą [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). Przykład używa obrazu PNG dla pierwszego kształtu na pierwszym slajdzie i włącza [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) , aby wyświetlić ikonę i podpis.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var imageBytes = File.ReadAllBytes("image.png");
var iconImage = presentation.Images.AddImage(imageBytes);
frame.IsObjectIcon = true;
frame.SubstitutePictureFormat.Picture.Image = iconImage;
frame.SubstitutePictureTitle = "Embedded workbook";

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Zapobiegaj zmianie rozmiaru i przemieszczeniu ramki obiektu OLE**

Gdy PowerPoint odświeża podgląd połączonego obiektu, ramka może się przemieścić lub zmienić rozmiar. Ustaw [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) na `false`, aby żądać ręcznych aktualizacji dla tego łącza. Przykład zastosowuje to ustawienie do pierwszego kształtu na pierwszym slajdzie, gdy jest to połączona ramka OLE.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

frame.UpdateAutomatic = false;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Wyodrębnij osadzone pliki**

Odczytaj [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) , aby wyodrębnić oryginalne bajty oraz [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) , aby nazwę wyjścia. Ten przykład przegląda kształty najwyższego poziomu na pierwszym slajdzie, pomija połączone obiekty i zapisuje każdy osadzony plik w bieżącym katalogu. Indeks kształtu rozróżnia pliki o tym samym rozszerzeniu.

```csharp
using System;
using System.IO;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

var extracted = 0;
for (var index = 0; index < shapes.Count; index++)
{
    if (shapes[index] is not IOleObjectFrame frame || frame.IsObjectLink)
        continue;

    var data = frame.EmbeddedData;
    if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
    {
        Console.WriteLine($"Shape {index} contains no embedded file data.");
        continue;
    }

    var extension = data.EmbeddedFileExtension?.TrimStart('.');
    var path = Path.ChangeExtension($"OLE_object_{index}", extension);
    File.WriteAllBytes(path, bytes);
    extracted++;
}

Console.WriteLine($"Extracted {extracted} embedded files.");
```

## **Wypisz osadzone i połączone obiekty OLE**

Właściwość [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) identyfikuje typ obiektu OLE powiązany z aplikacją. Na przykład `Word.Document.12` identyfikuje dokument Word. Rozszerzenie pliku osadzonego jest oddzielną wartością. Sam ProgID nie może potwierdzić formatu ani poprawności przechowywanych danych.

Przykład przegląda każdy slajd w `sample.pptx` i podąża za [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) , wchodząc w zagnieżdżone grupy. Dla każdego [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) , wypisuje numer slajdu, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/) , [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) , oraz oryginalny ProgID. Nieznany ProgID pojawia się w takiej formie, w jakiej jest zapisany. Pusty ProgID pozostawia ostatnią kolumnę pustą. Przykład odczytuje jedynie metadane, bez wyodrębniania, otwierania ani aktywacji zawartości OLE.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");

Console.WriteLine("Slide | Shape | IsObjectLink | ObjectProgId");
foreach (var slide in presentation.Slides)
{
    ReportObjects(slide.Shapes, slide.SlideNumber);
}

static void ReportObjects(IShapeCollection shapes, int slideNumber)
{
    foreach (var shape in shapes)
    {
        if (shape is IOleObjectFrame frame)
        {
            Console.WriteLine($"{slideNumber} | {shape.Name} | {frame.IsObjectLink} | {frame.ObjectProgId}");
        }
        else if (shape is IGroupShape group)
        {
            ReportObjects(group.Shapes, slideNumber);
        }
    }
}
```

## **FAQ**

**Co pojawia się, gdy eksportuję obiekt OLE do PDF lub obrazu?**

Eksport wyświetla ikonę lub podgląd obrazu widoczny na slajdzie. Aby kontrolować jego wygląd, ustaw własny podgląd przed eksportem. Aby dołączyć osadzony plik jako załącznik PDF, włącz [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Ta opcja jest domyślnie wyłączona. Zobacz [Preserve Embedded OLE Files as PDF Attachments](/slides/pl/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mogę zapobiec przypadkowym zmianom ramki OLE w PowerPoint?**

Zastosuj [blokady na poziomie kształtu](/slides/pl/net/applying-protection-to-presentation/), aby ograniczyć działania takie jak przemieszczanie lub zmiana rozmiaru ramki.

**Dlaczego połączony obiekt Excel przemieszcza się lub zmienia rozmiar po otwarciu prezentacji?**

PowerPoint może odświeżać podgląd, używając wymiarów zakresu połączonego arkusza. Aby zachować spójność wymiarów, dopasuj ramkę do zakresu lub przeskaluj zakres do stałej ramki i zapewnij pasujący podgląd. Zobacz [Rozwiązanie działania dla zmiany rozmiaru arkusza](/slides/pl/net/working-solution-for-worksheet-resizing/).

**Czy prezentacja PPTX może przechowywać względną ścieżkę dla połączonego obiektu OLE?**

Ścieżka względna jest dostępna tylko w starszym formacie PPT. Dla PPTX użyj pełnej ścieżki, do której odbiorcy mają dostęp, lub osadź plik w prezentacji.