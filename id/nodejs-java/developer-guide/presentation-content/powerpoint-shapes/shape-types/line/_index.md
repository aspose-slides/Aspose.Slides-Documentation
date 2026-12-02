---
title: Menambahkan Bentuk Garis ke Presentasi dalam JavaScript
linktitle: Garis
type: docs
weight: 50
url: /id/nodejs-java/line/
keywords:
- garis
- membuat garis
- menambahkan garis
- garis biasa
- mengonfigurasi garis
- menyesuaikan garis
- gaya dash
- kepala panah
- PowerPoint
- presentasi
- Node.js
- JavaScript
- Aspose.Slides
description: "Menambahkan garis horizontal dan panah ke slide PowerPoint dalam JavaScript dengan Aspose.Slides untuk Node.js via Java. Sesuaikan lebar garis, pola dash, warna, dan kepala panah."
---
## **Gambaran Umum**

Aspose.Slides for Node.js via Java memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam JavaScript. Contoh di bawah ini menggunakan garis horizontal yang sama untuk menunjukkan bagaimana posisi dan panjangnya diatur serta bagaimana goresan dan kepala panah mengubah penampilannya.

## **Buat Garis Biasa**

Gunakan [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) dengan [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) untuk menggambar garis pada slide pertama. Garis dimulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Buat Garis Berbentuk Panah**

Gunakan [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) untuk menata gaya garis dan mengatur ujung‑ujungnya secara terpisah. Pada contoh ini, sebuah oval pendek menandai ujung kiri dan kepala panah segitiga panjang menunjuk ke kanan. Goresan berwarna marun berukuran 10 poin, dengan garis tebal di antara dua garis tipis dan pola dash‑dot berulang.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Bandingkan Lebar Kepala Panah**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) mengatur ketebalan garis dalam poin. Pada tiap ujung, gaya kepala panah menentukan bentuknya, panjang mengatur ukuran sepanjang garis, dan lebar mengatur ukuran melintang garis. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) dan [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) masing‑masing menerima ukuran relatif yang telah ditentukan dari [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya kepala panah yang terlihat pada tiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak berpengaruh secara visual pada ujung tersebut.

Contoh ini menggambar empat garis 6‑poin dengan kepala panah segitiga panjang menengah. Hanya lebar kepala panah yang berubah. Garis terakhir menggabungkan kepala panah awal yang sempit dengan kepala panah akhir yang lebar.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Dari atas ke bawah, PowerPoint menampilkan dua kepala panah sempit, dua kepala panah menengah, dua kepala panah lebar, dan sebuah kepala panah kiri sempit dipasangkan dengan kepala panah kanan lebar.

![Empat garis horizontal dengan ketebalan sama dan lebar kepala panah awal serta akhir yang berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana cara membuat garis tetap terhubung ke bentuk saat mereka bergerak?**

Gunakan [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) dan [attach its endpoints to the shapes](/slides/id/nodejs-java/connector/). Garis biasa tetap pada tempatnya ketika bentuk‑bentuk bergerak.

**Bagaimana cara membaca pemformatan garis yang ditampilkan PowerPoint ketika sebuah garis mewarisi pengaturan tema?**

Baca [effective properties](/slides/id/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) memberikan Anda pengaturan goresan yang telah diselesaikan, dan `LineFillFormatEffectiveData` memberikan pengaturan isian yang telah diselesaikan.

**Apakah saya dapat mencegah pengguna memindahkan atau mengubah ukuran sebuah garis?**

Ya. Gunakan [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) untuk [lock movement, resizing, or both](/slides/id/nodejs-java/applying-protection-to-presentation/).