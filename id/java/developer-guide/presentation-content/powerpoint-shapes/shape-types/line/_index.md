---
title: Menambahkan Bentuk Garis ke Presentasi dalam Java
linktitle: Garis
type: docs
weight: 50
url: /id/java/line/
aliases:
  - /id/java/Line/
keywords:
- garis
- buat garis
- tambahkan garis
- garis polos
- konfigurasi garis
- kustomisasi garis
- gaya garis putus
- kepala panah
- PowerPoint
- presentasi
- Java
- Aspose.Slides
description: "Menambahkan garis horizontal dan panah ke slide PowerPoint dalam Java dengan Aspose.Slides for Java. Kustomisasi lebar garis, pola putus, warna, dan kepala panah."
---
## **Overview**

Aspose.Slides for Java memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam Java. Contoh di bawah menggunakan garis horizontal yang sama untuk menunjukkan bagaimana posisi dan panjangnya ditetapkan serta bagaimana goresan dan kepala panah mengubah penampilannya.

## **Create a Plain Line**

Gunakan [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) dengan [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) untuk menggambar garis pada slide pertama. Garis tersebut dimulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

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

## **Create an Arrow-Shaped Line**

Gunakan [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) untuk menata garis dan mengatur titik ujungnya secara independen. Dalam contoh ini, sebuah oval pendek menandai ujung kiri dan kepala panah segitiga panjang menunjuk ke kanan. Goresan marun memiliki lebar 10 poin, dengan garis tebal di antara dua garis tipis dan pola dash‑dot berulang.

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

## **Compare Arrowhead Widths**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) menetapkan ketebalan garis dalam poin. Pada setiap ujung, gaya kepala panah menentukan bentuk, panjang mengatur ukuran sepanjang garis, dan lebar mengatur ukuran melintang garis. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) dan [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) masing‑masing mengambil ukuran relatif yang telah ditentukan sebelumnya dari [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya kepala panah yang terlihat di setiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak memberikan efek yang terlihat pada ujung tersebut.

Contoh ini menggambar empat garis 6‑point dengan kepala panah segitiga berukuran sedang. Hanya lebar kepala panah yang berubah. Garis terakhir menggabungkan kepala panah awal yang sempit dengan kepala panah akhir yang lebar.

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

Dari atas ke bawah, PowerPoint menampilkan dua kepala panah sempit, dua kepala panah sedang, dua kepala panah lebar, dan satu kepala panah kiri sempit yang dipasangkan dengan kepala panah kanan lebar.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**How can I make a line stay attached to shapes when they move?**

Gunakan [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) dan [lampirkan ujungnya ke shape](/slides/id/java/connector/). Garis polos tetap pada tempatnya ketika shape bergerak.

**How can I read the line formatting that PowerPoint displays when a line inherits theme settings?**

Baca [effective properties](/slides/id/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) memberikan pengaturan goresan yang telah diselesaikan, dan [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) memberikan pengaturan isi yang telah diselesaikan.

**Can I prevent users from moving or resizing a line?**

Ya. Gunakan [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) untuk [mengunci pergerakan, pengubahan ukuran, atau keduanya](/slides/id/java/applying-protection-to-presentation/).