---
title: Tambahkan Bentuk Garis ke Presentasi di .NET
linktitle: Garis
type: docs
weight: 50
url: /id/net/line/
aliases:
  - /id/net/Line/
keywords:
- garis
- buat garis
- tambahkan garis
- garis polos
- konfigurasikan garis
- sesuaikan garis
- gaya putus-putus
- kepala panah
- PowerPoint
- presentasi
- .NET
- C#
- Aspose.Slides
description: "Tambahkan garis horizontal dan panah ke slide PowerPoint dalam C# dengan Aspose.Slides untuk .NET. Sesuaikan lebar garis, pola dash, warna, dan kepala panah."
---
## **Ikhtisar**

Aspose.Slides for .NET memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam C#. Contoh di bawah menggunakan garis horizontal yang sama untuk menunjukkan bagaimana posisi dan panjangnya ditetapkan serta bagaimana goresan dan kepala panah mengubah tampilannya.

## **Membuat Garis Biasa**

Gunakan [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) dengan [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) untuk menggambar garis pada slide pertama. Garis tersebut mulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Membuat Garis Berbentuk Panah**

Gunakan [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) untuk memberi gaya pada garis dan mengatur titik ujungnya secara terpisah. Pada contoh ini, sebuah oval pendek menandai ujung kiri dan kepala panah segitiga panjang mengarah ke kanan. Goresan berwarna marun memiliki lebar 10 poin, dengan garis tebal di antara dua garis tipis serta pola dash-dot yang berulang.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Bandingkan Lebar Kepala Panah**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) menentukan ketebalan garis dalam poin. Pada setiap ujung, gaya kepala panah menentukan bentuk, panjang menentukan ukurannya sepanjang garis, dan lebar menentukan ukurannya melintang garis. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) dan [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) masing-masing mengambil ukuran relatif yang telah ditentukan dari [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya kepala panah yang terlihat pada setiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak memberikan efek terlihat pada ujung tersebut.

Contoh ini menggambar empat garis 6 poin dengan kepala panah segitiga berukuran sedang. Hanya lebar kepala panah yang berubah. Garis terakhir menggabungkan kepala panah awal yang sempit dengan kepala panah akhir yang lebar.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

Dari atas ke bawah, PowerPoint menampilkan dua kepala panah sempit, dua kepala panah sedang, dua kepala panah lebar, serta satu kepala panah kiri sempit yang dipasangkan dengan kepala panah kanan lebar.

![Empat garis horizontal dengan ketebalan sama dengan lebar kepala panah awal dan akhir yang berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana cara membuat garis tetap terhubung ke bentuk saat mereka bergerak?**

Gunakan [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) dan [hubungkan titik ujungnya ke bentuk](/slides/id/net/connector/). Garis biasa tetap pada tempatnya saat bentuk bergerak.

**Bagaimana cara membaca pemformatan garis yang ditampilkan PowerPoint ketika garis mewarisi pengaturan tema?**

Baca [effective properties](/slides/id/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) memberikan pengaturan goresan yang sudah diselesaikan, dan [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) memberikan pengaturan isi yang sudah diselesaikan.

**Apakah saya dapat mencegah pengguna memindahkan atau mengubah ukuran garis?**

Ya. Gunakan [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) untuk [mengunci pergerakan, perubahan ukuran, atau keduanya](/slides/id/net/applying-protection-to-presentation/).