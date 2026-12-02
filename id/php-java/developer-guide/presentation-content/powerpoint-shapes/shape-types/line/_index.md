---
title: Menambahkan Bentuk Garis ke Presentasi dalam PHP
linktitle: Garis
type: docs
weight: 50
url: /id/php-java/line/
aliases:
  - /id/php-java/Line/
keywords:
- garis
- buat garis
- tambahkan garis
- garis biasa
- konfigurasikan garis
- sesuaikan garis
- gaya garis putus-putus
- ujung panah
- PowerPoint
- presentasi
- PHP
- Aspose.Slides
description: "Tambahkan garis horizontal dan panah ke slide PowerPoint dalam PHP dengan Aspose.Slides for PHP via Java. Sesuaikan lebar garis, pola putus-putus, warna, dan ujung panah."
---
## **Gambaran Umum**

Aspose.Slides for PHP via Java memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam PHP. Contoh di bawah menggunakan garis horizontal yang sama untuk menunjukkan cara mengatur posisi dan panjangnya serta bagaimana goresan dan ujung panah mengubah penampilannya.

## **Membuat Garis Biasa**

Gunakan [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) dengan [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) untuk menggambar garis pada slide pertama. Garis tersebut mulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Membuat Garis Berbentuk Panah**

Gunakan [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) untuk memberi gaya pada garis dan mengatur titik akhir secara terpisah. Pada contoh ini, oval pendek menandai ujung kiri dan ujung panah segitiga panjang mengarah ke kanan. Goresan warna marun setebal 10 poin, dengan garis tebal di antara dua garis tipis dan pola dash‑dot yang berulang.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Bandingkan Lebar Ujung Panah**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) menetapkan ketebalan garis dalam poin. Pada setiap ujung, gaya ujung panah menentukan bentuknya, length mengatur ukuran sepanjang garis, dan width mengatur ukuran melintang garis. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) dan [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) masing‑masing mengambil ukuran relatif yang telah ditentukan dari [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya ujung panah yang terlihat pada setiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak berpengaruh pada ujung tersebut.

Contoh ini menggambar empat garis 6‑point dengan ujung panah segitiga menengah. Hanya lebar ujung panah yang berubah. Garis terakhir menggabungkan ujung panah awal yang sempit dengan ujung panah akhir yang lebar.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Dari atas ke bawah, PowerPoint menampilkan dua ujung panah sempit, dua ujung panah menengah, dua ujung panah lebar, dan satu ujung panah kiri sempit dipasangkan dengan ujung panah kanan lebar.

![Empat garis horizontal dengan ketebalan sama tetapi lebar ujung panah awal dan akhir berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana cara membuat garis tetap terikat pada bentuk ketika mereka bergerak?**

Gunakan [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) dan [lampirkan ujungnya ke bentuk](/slides/id/php-java/connector/). Garis biasa tetap pada tempatnya ketika bentuk bergerak.

**Bagaimana saya dapat membaca format garis yang ditampilkan PowerPoint ketika sebuah garis mewarisi pengaturan tema?**

Baca [properti efektif](/slides/id/php-java/shape-effective-properties/). Panggil [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) pada format garis untuk membaca pengaturan goresan yang telah diselesaikan, kemudian baca format isiannya untuk pengaturan isi yang telah diselesaikan.

**Bisakah saya mencegah pengguna memindahkan atau mengubah ukuran sebuah garis?**

Ya. Gunakan [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) untuk [kunci pergerakan, perubahan ukuran, atau keduanya](/slides/id/php-java/applying-protection-to-presentation/).