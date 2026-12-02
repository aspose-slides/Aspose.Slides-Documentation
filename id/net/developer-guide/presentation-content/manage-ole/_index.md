---
title: Kelola OLE Object dalam Presentasi di .NET
linktitle: Kelola OLE
type: docs
weight: 40
url: /id/net/manage-ole/
keywords:
- objek OLE
- Pengaitan & Penyematan Objek
- tambahkan OLE
- sematkan OLE
- tambahkan objek
- sematkan objek
- tambahkan file
- sematkan file
- objek tertaut
- file tertaut
- ubah OLE
- ikon OLE
- judul OLE
- ekstrak OLE
- ekstrak objek
- ekstrak file
- PowerPoint
- presentasi
- .NET
- C#
- Aspose.Slides
description: "Sematkan file, tautkan buku kerja Excel, perbarui pratinjau OLE, dan ekstrak file yang disematkan dari presentasi PowerPoint dengan Aspose.Slides untuk .NET."
---
## **Pendahuluan**

Object Linking and Embedding (OLE) memungkinkan slide PowerPoint berisi objek yang dibuat di aplikasi lain, seperti diagram dari buku kerja Excel. Objek yang disematkan menyimpan datanya dalam presentasi. Objek yang ditautkan merujuk ke file eksternal.

PowerPoint dapat menampilkan objek sebagai ikon atau menampilkan pratinjau isinya. Mengklik dua kali objek mengaktifkannya untuk penyuntingan ketika aplikasi terkait tersedia. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) merepresentasikan objek yang disematkan dan ditautkan sebagai [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Menambahkan Frame OLE Object ke Slide**

Untuk menyematkan buku kerja Excel dengan diagram, berikan byte buku kerja dan ekstensi `xlsx` ke [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). Ekstensi tersebut mengidentifikasi jenis file sehingga PowerPoint dapat memilih aplikasi yang terkait. Pada contoh ini, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) menempatkan buku kerja pada slide pertama dan mengatur ukuran frame untuk menutupi slide.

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

### **Menambahkan Frame OLE Object yang Ditautkan**

Overload yang ditautkan dari [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) menerima pengidentifikasi kelas OLE dan jalur ke file sumber. Di sini, `Excel.Sheet.12` mengidentifikasi buku kerja Excel. Contoh menempatkan frame 200 × 150 poin 20 poin dari tepi atas dan kiri slide pertama. Buku kerja harus tetap dapat diakses pada jalur yang disimpan agar PowerPoint dapat membukanya.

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

## **Mengakses Frame OLE Object**

Gunakan [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) untuk membaca file yang disimpan dalam frame OLE yang disematkan. Contoh ini memeriksa bentuk pertama pada slide pertama dan mencetak ekstensi file serta jumlah byte ketika data yang disematkan tersedia.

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

### **Mengakses Properti Frame OLE Object yang Ditautkan**

Untuk frame yang ditautkan, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) bernilai true dan [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) mengidentifikasi file sumber. Contoh mencetak jalur yang disimpan untuk bentuk pertama pada slide pertama. Presentasi PPT juga dapat menyimpan jalur relatif di [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), yang dicetak oleh contoh bila tersedia.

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

## **Mengubah Data OLE Object**

{{% alert color="info" title="Note" %}}
Contoh ini menggunakan [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) untuk menyunting buku kerja yang disematkan.
{{% /alert %}}

Contoh mengharapkan sebuah buku kerja XLSX yang disematkan pada bentuk pertama di slide pertama. Ia membuka buku kerja dari memori, menulis sebuah label dan tiga nilai ke sel E1:E4 pada lembar kerja pertama, dan menyimpan kembali buku kerja ke memori dalam format XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) menggantikan data yang disimpan dalam frame sehingga sel yang disunting tersedia ketika buku kerja yang disematkan dibuka.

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

## **Menyematkan Jenis File Lain di Slide**

Anda juga dapat menyematkan dokumen HTML, PDF, dan arsip ZIP. Contoh ini menggunakan [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) untuk menempatkan dokumen HTML dan arsip ZIP dalam frame terpisah pada slide pertama. Menetapkan [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) ke `true` menampilkan setiap file sebagai ikon yang dapat diklik dua kali oleh pembaca untuk membuka di aplikasi terkait.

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

## **Menetapkan Jenis File untuk Objek yang Disematkan**

Ekstensi dalam [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) menjelaskan format byte yang diberikan. Jika bentuk pertama pada slide pertama sudah berisi arsip ZIP dengan ekstensi yang salah, gunakan [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) untuk memperbaiki tipenya. Contoh mencetak ekstensi saat ini dan menyimpan byte arsip yang sama dengan ekstensi `zip`.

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

## **Menetapkan Gambar Ikon dan Judul untuk Objek yang Disematkan**

Untuk menyesuaikan ikon bagi objek yang disematkan, tetapkan gambar dari koleksi gambar presentasi ke [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) dan atur judul dengan [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). Contoh menggunakan gambar PNG untuk bentuk pertama pada slide pertama dan mengaktifkan [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) untuk menampilkan ikon dan caption.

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

## **Mencegah Frame OLE Object diubah Ukuran dan Posisinya**

Saat PowerPoint menyegarkan pratinjau objek yang ditautkan, frame dapat bergerak atau berubah ukuran. Atur [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) ke `false` untuk meminta pembaruan manual untuk tautan tersebut. Contoh menerapkan pengaturan ini pada bentuk pertama di slide pertama ketika itu merupakan frame OLE yang ditautkan.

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

## **Ekstrak File yang Disematkan**

Baca [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) untuk mengekstrak byte asli dan [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) untuk memberi nama output. Contoh ini memindai bentuk tingkat atas pada slide pertama, melewati objek yang ditautkan, dan menulis setiap file yang disematkan ke direktori saat ini. Indeks bentuk membedakan file dengan ekstensi yang sama.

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

## **Daftar OLE Object yang Disematkan dan Ditautkan**

Properti [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) mengidentifikasi jenis OLE object yang terkait dengan sebuah aplikasi. Misalnya, `Word.Document.12` mengidentifikasi dokumen Word. Ekstensi file yang disematkan adalah nilai terpisah. ProgID saja tidak dapat mengonfirmasi format atau keabsahan data yang disimpan.

Contoh memindai setiap slide dalam `sample.pptx` dan mengikuti [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) ke dalam grup bersarang. Untuk setiap [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), ia mencetak nomor slide, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), dan ProgID asli. ProgID yang tidak dikenal muncul sebagaimana disimpan. ProgID kosong meninggalkan kolom terakhir kosong. Contoh hanya membaca metadata, tanpa mengekstrak, membuka, atau mengaktifkan konten OLE.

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

**Apa yang muncul ketika saya mengekspor OLE object ke PDF atau gambar?**  
Ekspor menampilkan ikon atau gambar pratinjau yang terlihat pada slide. Untuk mengontrol penampilannya, atur pratinjau khusus sebelum mengekspor. Untuk menyertakan file yang disematkan sebagai lampiran PDF, aktifkan [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Opsi ini dinonaktifkan secara default. Lihat [Preserve Embedded OLE Files as PDF Attachments](/slides/id/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Bagaimana saya dapat mencegah perubahan tidak sengaja pada frame OLE di PowerPoint?**  
Terapkan [shape-level locks](/slides/id/net/applying-protection-to-presentation/) untuk membatasi tindakan seperti memindahkan atau mengubah ukuran frame.

**Mengapa objek Excel yang ditautkan bergerak atau berubah ukuran ketika saya membuka presentasi?**  
PowerPoint mungkin menyegarkan pratinjau dengan menggunakan dimensi rentang lembar kerja yang ditautkan. Untuk menjaga dimensi tetap konsisten, sesuaikan frame dengan rentang atau skala rentang ke frame tetap dan sediakan pratinjau yang cocok. Lihat [Working Solution for Worksheet Resizing](/slides/id/net/working-solution-for-worksheet-resizing/).

**Apakah presentasi PPTX dapat menyimpan jalur relatif untuk OLE object yang ditautkan?**  
Jalur relatif hanya tersedia dalam format PPT lama. Untuk PPTX, gunakan jalur lengkap yang dapat diakses oleh penerima atau sematkan file dalam presentasi.