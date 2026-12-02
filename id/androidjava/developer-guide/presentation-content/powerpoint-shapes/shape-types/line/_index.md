---
title: Tambahkan Bentuk Garis ke Presentasi di Android
linktitle: Garis
type: docs
weight: 50
url: /id/androidjava/line/
aliases:
  - /id/androidjava/Line/
keywords:
- garis
- buat garis
- tambahkan garis
- garis sederhana
- konfigurasi garis
- sesuaikan garis
- gaya dash
- kepala panah
- PowerPoint
- presentasi
- Android
- Java
- Aspose.Slides
description: "Tambahkan garis horizontal dan panah ke slide PowerPoint di Android dengan Aspose.Slides untuk Android via Java. Sesuaikan lebar garis, pola dash, warna, dan kepala panah."
---
## **Ikhtisar**

Aspose.Slides untuk Android via Java memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya di Java. Contoh di bawah ini menggunakan garis horizontal yang sama untuk menunjukkan bagaimana posisi dan panjangnya diatur serta bagaimana goresan dan kepala panah mengubah tampilannya.

## **Buat Garis Sederhana**

Gunakan [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) dengan [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) untuk menggambar garis pada slide pertama. Garis dimulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Buat Garis Berbentuk Panah**

Gunakan [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) untuk menata gaya garis dan mengatur titik ujungnya secara terpisah. Dalam contoh ini, sebuah oval pendek menandai ujung kiri dan sebuah kepala panah segitiga panjang menunjuk ke kanan. Goresan merah marun memiliki lebar 10 poin, dengan garis tebal di antara dua garis tipis dan pola dash-dot berulang.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Bandingkan Lebar Kepala Panah**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) mengatur ketebalan garis dalam poin. Pada setiap ujung, gaya kepala panah menentukan bentuknya, panjang mengatur ukuran sepanjang garis, dan lebar mengatur ukuran melintang garis.  
[setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) dan [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) masing‑masing mengambil ukuran relatif yang telah ditentukan dari [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya kepala panah yang terlihat pada setiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak memberikan efek visual pada ujung tersebut.

Contoh ini menggambar empat garis 6 poin dengan kepala panah segitiga berukuran sedang. Hanya lebar kepala panah yang berubah. Garis terakhir menggabungkan kepala panah sempit pada awal dengan kepala panah lebar pada akhir.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Dari atas ke bawah, PowerPoint menampilkan dua kepala panah sempit, dua kepala panah sedang, dua kepala panah lebar, dan sebuah kepala panah kiri sempit yang dipasangkan dengan kepala panah kanan lebar.

![Empat garis horizontal dengan ketebalan sama serta lebar kepala panah awal dan akhir yang berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana saya dapat membuat garis tetap melekat pada bentuk saat mereka bergerak?**

Gunakan sebuah [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) dan [lampirkan titik ujungnya ke bentuk](/slides/id/androidjava/connector/). Garis biasa tetap berada di tempat ketika bentuk‑bentuk tersebut bergerak.

**Bagaimana saya dapat membaca format garis yang ditampilkan PowerPoint ketika sebuah garis mewarisi pengaturan tema?**

Baca [effective properties](/slides/id/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) memberikan pengaturan goresan yang telah diselesaikan, dan [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) memberikan pengaturan isi yang telah diselesaikan.

**Apakah saya dapat mencegah pengguna memindahkan atau mengubah ukuran garis?**

Ya. Gunakan [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) untuk [kunci pergerakan, pengubahan ukuran, atau keduanya](/slides/id/androidjava/applying-protection-to-presentation/).