---
title: Terapkan Efek Bentuk dalam Presentasi Menggunakan PHP
linktitle: Efek Bentuk
type: docs
weight: 30
url: /id/php-java/shape-effect/
keywords:
- efek bentuk
- efek bayangan
- efek refleksi
- efek cahaya
- efek pinggiran lembut
- format efek
- PowerPoint
- presentasi
- PHP
- Aspose.Slides
description: "Ubah file PPT dan PPTX Anda dengan efek bentuk lanjutan menggunakan Aspose.Slides untuk PHP via Java—buat slide yang menarik dan profesional dalam hitungan detik."
---
## **Pendahuluan**

Sementara efek di PowerPoint dapat digunakan untuk membuat sebuah bentuk menonjol, efek berbeda dari [isi](/slides/id/php-java/shape-formatting/#gradient-fill) atau garis tepi. Dengan menggunakan efek PowerPoint, Anda dapat membuat refleksi yang meyakinkan pada sebuah bentuk, menyebarkan cahaya pada bentuk, dll.

![Efek bentuk](shape-effect.png)

PowerPoint menyediakan enam efek yang dapat diterapkan pada bentuk. Anda dapat menerapkan satu atau lebih efek pada sebuah bentuk.

Beberapa kombinasi efek terlihat lebih baik daripada yang lain. Karena itu, PowerPoint menyediakan opsi di bawah **Preset**. Opsi Preset adalah kombinasi dua atau lebih efek yang diketahui menghasilkan tampilan bagus. Dengan memilih preset, Anda tidak perlu membuang waktu menguji atau menggabungkan efek yang berbeda untuk menemukan kombinasi yang tepat.

Aspose.Slides menyediakan properti dan metode di bawah kelas [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) yang memungkinkan Anda menerapkan efek yang sama pada bentuk dalam presentasi PowerPoint.

## **Terapkan Efek Bayangan**

Aspose.Slides for PHP via Java mendukung bayangan luar dan dalam untuk bentuk. Anda dapat menyesuaikan warna, arah, jarak, dan radius blur agar sesuai dengan desain presentasi Anda.

### **Terapkan Bayangan Luar**

Gunakan bayangan luar untuk membuat kartu atau panel menonjol di atas latar belakang slide. Bayangan tersebut meluas melewati tepi bentuk, menciptakan kesan bahwa bentuk tersebut terangkat di atas slide. Sesuaikan warna, arah, jarak, dan radius blur agar sesuai dengan pencahayaan dan gaya template Anda.

Kode PHP berikut menunjukkan cara menerapkan [efek bayangan luar](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) pada sebuah persegi panjang:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableOuterShadowEffect();
    $shadowColor = new Java("java.awt.Color", 169, 169, 169);
    $shape->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor($shadowColor);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDistance(10);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDirection(45);

    $presentation->save("shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Efek bayangan](shadow_effect.png)

#### **Kontrol Arah Bayangan Saat Bentuk Berputar**

Secara default, bayangan luar berputar bersama bentuk. Untuk membuat bentuk dengan rotasi berbeda tampak terkena cahaya dari arah yang sama, panggil [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) dengan `false` dan gunakan [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) untuk memberi bayangan arah yang sama.

Contoh tersebut membuat dua panah biru dengan bayangan abu‑abu yang dipindahkan 42 poin ke kanan (0°). Kemudian slide diduplikasi dan kedua panah diputar 90° searah jarum jam.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $before = $presentation->getSlides()->get_Item(0);
    
    $left = $before->getShapes()->addAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
    $left->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $left->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $left->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $left->getEffectFormat()->enableOuterShadowEffect();
    $shadow = $left->getEffectFormat()->getOuterShadowEffect();
    $shadow->getShadowColor()->setColor(java("java.awt.Color")->GRAY);
    $shadow->setDirection(0);
    $shadow->setDistance(42);
    $shadow->setBlurRadius(0);
    $shadow->setRotateShadowWithShape(true);

    $right = $before->getShapes()->addClone($left);
    $right->setX(395);
    $right->getEffectFormat()->getOuterShadowEffect()->setRotateShadowWithShape(false);

    $after = $presentation->getSlides()->addClone($before);
    foreach ($after->getShapes()->toArray() as $arrow) {
        $arrow->setRotation(90);
    }

    $presentation->save("arrow_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Pada slide kedua, panah kiri melemparkan bayangannya ke bawah, sementara panah kanan masih melemparkan bayangannya ke kanan. Arah yang dikonfigurasi tetap 0° untuk kedua bayangan.

![Render PowerPoint sebelum dan setelah rotasi 90°. Kedua bayangan mulai di sebelah kanan. Setelah rotasi, bayangan berpindah ke bawah panah kiri dan tetap di kanan panah kanan.](arrow-shadow-rotation.png)

### **Terapkan Bayangan Dalam**

Saat mereproduksi gaya visual template, gunakan bayangan dalam untuk memberikan tampilan kartu atau panel yang tertekan. Bayangan luar meluas di luar bentuk dan membuatnya tampak terangkat, sementara bayangan dalam memberi bayangan pada sisi dalam tepinya.

Panggil [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect), kemudian konfigurasikan bayangan yang dikembalikan oleh [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect). Nilai radius blur yang lebih besar menghasilkan tepi yang lebih lembut.

Contoh PHP berikut membuat kartu biru muda dengan bayangan dalam abu‑abu gelap dan menyimpannya sebagai file PPTX. Arah bayangan 225°, jaraknya 7 poin, dan radius blurnya 6 poin:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 200, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 173, 216, 230);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $shape->getEffectFormat()->enableInnerShadowEffect();
    $shadow = $shape->getEffectFormat()->getInnerShadowEffect();
    $shadowColor = new Java("java.awt.Color", 105, 105, 105);
    $shadow->getShadowColor()->setColor($shadowColor);
    $shadow->setDirection(225);
    $shadow->setDistance(7);
    $shadow->setBlurRadius(6);

    $presentation->save("inner_shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Persegi panjang biru muda dengan bayangan dalam](inner_shadow_effect.png)

Untuk menghapus bayangan dalam, panggil [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) pada format efek bentuk.

### **Terapkan, Ubah, dan Hapus Bayangan Preset**

Panggil [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) untuk mengaktifkan bayangan preset. Gunakan [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) untuk memilih [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) atau beralih ke gaya lain pada bentuk yang sama. Panggil [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) untuk menghapus bayangan sambil mempertahankan isi dan garis tepi.

Contoh PHP ini menggandakan persegi panjang setelah masing‑masing tiga tahapan pertama sehingga Anda dapat membandingkan keempat tahapan berdampingan pada satu slide. Kedua bayangan dipindahkan 10 poin. Arah 225° menempatkan bayangan pertama di atas dan ke kiri persegi panjang, dan 45° menempatkan bayangan kedua di bawah dan ke kanan.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\PresetShadowType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(800, 120, SlideSizeScaleType::DoNotScale);
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $shape = $shapes->addAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $lineFill = $shape->getLineFormat()->getFillFormat();
    $lineFill->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $lineFill->getSolidFillColor()->setColor($lineColor);
    $shape->getTextFrame()->setText("No shadow");
    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
    $paragraph->getParagraphFormat()->getDefaultPortionFormat()->setFontHeight(14);
    $shapes->addClone($shape);

    $shape->setX(215);
    $effects = $shape->getEffectFormat();
    $effects->enablePresetShadowEffect();
    $shadow = $effects->getPresetShadowEffect();
    $shadow->setPreset(PresetShadowType::TopLeftDropShadow);
    $shadow->setDistance(10);
    $shadow->setDirection(225);
    $shape->getTextFrame()->setText("TopLeftDropShadow");
    $shapes->addClone($shape);

    $shape->setX(415);
    $shadow->setPreset(PresetShadowType::BottomRightDropShadow);
    $shadow->setDirection(45);
    $shape->getTextFrame()->setText("BottomRightDropShadow");
    $shapes->addClone($shape);

    $shape->setX(615);
    $effects->disablePresetShadowEffect();
    $shape->getTextFrame()->setText("No shadow");

    $presentation->save("preset_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| Asli | Preset pertama | Preset kedua | Setelah dihapus |
| :---: | :---: | :---: | :---: |
| ![Tanpa bayangan](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![Tanpa bayangan setelah dihapus](preset_shadow_removed.png) |

## **Terapkan Efek Refleksi**

Untuk menerapkan efek refleksi di Aspose.Slides for PHP via Java, Anda dapat menambahkan refleksi mirip cermin pada bentuk, menyesuaikan parameter seperti jarak, transparansi, dan ukuran. Efek ini meningkatkan estetika presentasi Anda dengan memberikan bentuk tampilan yang lebih halus dan canggih. Mudah diimplementasikan dengan kode sederhana, memungkinkan penerapan cepat pada banyak elemen untuk desain yang konsisten.

Kode PHP berikut menunjukkan cara menerapkan [efek refleksi](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) pada sebuah bentuk:

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableReflectionEffect();
    $shape->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::Bottom);
    $shape->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $shape->getEffectFormat()->getReflectionEffect()->setDistance(40);
    $shape->getEffectFormat()->getReflectionEffect()->setBlurRadius(2);

    $presentation->save("reflection_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Efek refleksi](reflection_effect.png)

### **Kontrol Fade Refleksi**

[setStartPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartPosAlpha) dan [setEndPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndPosAlpha) menentukan **di mana** fade dimulai dan berakhir, sebagai persentase jarak sepanjang gradien. [setStartReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartReflectionOpacity) dan [setEndReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndReflectionOpacity) menentukan **seberapa pekat** refleksi pada posisi tersebut. Misalnya, dengan posisi 0% dan 50% serta opasitas 80% dan 0%, refleksi dimulai dengan opasitas 80% dan menjadi sepenuhnya transparan di tengah gradien.

[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setDirection) mengatur sudut offset refleksi dari bentuk. [setFadeDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setFadeDirection) mengatur sudut di mana opasitas berubah. Contoh menempatkan lima refleksi di bawah persegi panjang mereka dan mempertahankan skala, jarak, serta blur yang identik.

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(720, 200, SlideSizeScaleType::DoNotScale);
    $slide = $presentation->getSlides()->get_Item(0);

    // Posisi awal (%), posisi akhir (%), opasitas awal (%), opasitas akhir (%), sudut fade (derajat).
    $settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    foreach ($settings as $i => $fade) {
        $x = 16 + 144 * $i;

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 48, 112, 62);
        $shape->getEffectFormat()->enableReflectionEffect();
        $reflection = $shape->getEffectFormat()->getReflectionEffect();
        $reflection->setRectangleAlign(RectangleAlignment::Bottom);
        $reflection->setDirection(90);
        $reflection->setDistance(6);
        $reflection->setScaleHorizontal(100);
        $reflection->setScaleVertical(-100);
        $reflection->setBlurRadius(0);
        $reflection->setStartPosAlpha($fade[0]);
        $reflection->setEndPosAlpha($fade[1]);
        $reflection->setStartReflectionOpacity($fade[2]);
        $reflection->setEndReflectionOpacity($fade[3]);
        $reflection->setFadeDirection($fade[4]);
    }

    $presentation->save("reflection_fade.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Lima persegi panjang berlabel dalam satu baris. Empat refleksi pertama memudar ke bawah dan yang terakhir memudar ke kanan.](reflection_fade.png)

Ilustrasi menunjukkan lima pengaturan dari kiri ke kanan.

- **Baseline.** Opasitas menurun dari 80% menjadi 0% sepanjang tinggi penuh refleksi.
- **Awal lebih lama.** Setengah bagian atas tetap pada opasitas 80%. Fade dimulai setengah ke bawah.
- **Akhir lebih awal.** Refleksi mencapai 0% opasitas setengah ke bawah, meninggalkan setengah bawah transparan.
- **Opasitas berbeda.** Fade mencakup seluruh tinggi, dimulai pada 50% opasitas dan berakhir pada 25%, sehingga tepi bawah tetap terlihat.
- **Fade horizontal.** Bandingkan persegi panjang terakhir dengan baseline di paling kiri. Kedua refleksi dipindahkan ke bawah pada 90°. Mengubah sudut fade dari 90° ke 0° memutar gradien ke kanan.

## **Terapkan Efek Cahaya**

Untuk menerapkan efek cahaya pada sebuah bentuk di Aspose.Slides for PHP via Java, Anda dapat menambahkan aura lembut yang bersinar di sekitar bentuk, menyesuaikan properti seperti warna dan ukuran. Efek ini membantu bentuk menonjol dan menambah elemen visual yang menarik pada presentasi Anda. Mudah diimplementasikan dengan kode minimal, meningkatkan tampilan keseluruhan slide Anda.

Kode PHP berikut menunjukkan cara menerapkan [efek cahaya](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) pada sebuah bentuk:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableGlowEffect();
    $shape->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->MAGENTA);
    $shape->getEffectFormat()->getGlowEffect()->setRadius(15);

    $presentation->save("glow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Efek cahaya](glow_effect.png)

## **Terapkan Efek Pinggiran Lembut**

Untuk menerapkan efek pinggiran lembut di Aspose.Slides for PHP via Java, Anda dapat membuat transisi halus dan kabur di sekitar tepi sebuah bentuk. Efek ini menambahkan tampilan yang lebih halus dan halus, cocok untuk desain yang memerlukan penampilan lembut. Anda dapat dengan mudah menyesuaikan parameter seperti radius untuk mencapai efek yang diinginkan pada berbagai bentuk dalam presentasi Anda.

Kode PHP berikut menunjukkan cara menerapkan [efek pinggiran lembut](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) pada sebuah bentuk:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 150);
    $shape->getEffectFormat()->enableSoftEdgeEffect();
    $shape->getEffectFormat()->getSoftEdgeEffect()->setRadius(8);

    $presentation->save("soft_edges_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![Efek pinggiran lembut](soft_edges_effect.png)

## **Terapkan Efek Blur**

Gunakan blur bentuk untuk melunakkan isi dan garis tepi bentuk sambil tetap mempertahankan bentuk dapat diedit. Panggil [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) pada format efek bentuk. Radius diukur dalam poin (1/72 inci): gunakan nilai non‑negatif, dengan nilai lebih besar menghasilkan blur yang lebih kuat. Radius nol mempertahankan tampilan asli.

Pengaturan [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) mengontrol batas tampak efek. Dengan `false`, blur dipotong pada batas yang digambar asli, termasuk garis tepi. Dengan `true`, blur dapat meluas melampaui batas tersebut. Kedua pengaturan tidak mengubah posisi atau dimensi bentuk.

Perbandingan di bawah menggunakan isi, garis tepi, dan dimensi bentuk yang sama sepanjang contoh. Baris atas menggunakan `grow = false`; baris bawah menggunakan `grow = true`.

![Persegi panjang asli dibandingkan dengan radius blur 5 dan 15 poin, dengan grow dinonaktifkan dan diaktifkan](shape_blur_comparison.png)

Contoh PHP ini membuat persegi panjang oranye dengan garis tepi biru gelap, menerapkan blur 5 poin, lalu memperbaruinya menjadi blur 15 poin dengan memanggil [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) lagi. Kedua keadaan blur disimpan, kemudian dipanggil [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) dan menyimpan bentuk tanpa blur.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 80, 160, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 255, 165, 0);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $shape->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor($lineColor);
    $shape->getLineFormat()->setWidth(8);

    $shape->getEffectFormat()->setBlurEffect(5, false);
    $presentation->save("shape_blur_5.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->setBlurEffect(15, true);
    $presentation->save("shape_blur_15.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->disableBlurEffect();
    $presentation->save("shape_blur_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Blur bentuk memengaruhi isi dan garis tepi secara bersamaan. Efek pinggiran lembut memudarkan tepi bentuk, sementara blur bayangan melunakkan hanya bayangan. Efek transformasi gambar beroperasi pada konten gambar; contoh ini menerapkan blur langsung pada format efek bentuk tanpa mengubah bentuk menjadi gambar.

## **Terapkan Overlay Isi**

Metode [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) sebuah bentuk mengembalikan pengaturan isi dasar. Panggil [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) untuk menambahkan isi kedua. Gunakan [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) pada overlay yang dikembalikan oleh [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) untuk mengatur warna overlay. Metodenya [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) mengambil nilai [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) yang mengontrol cara dua isi digabungkan.

Contoh ini mempertahankan persegi panjang biru asli untuk perbandingan. Ia menerapkan overlay solid coral pada salinan, kemudian mengubah hanya mode blend pada salinan berikutnya. Pada salinan terakhir, [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) menghapus overlay untuk menampilkan isi dasar.

```php
use aspose\slides\FillBlendMode;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $original = $shapes->addAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
    $original->getFillFormat()->setFillType(FillType::Solid);
    $original->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 80, 140, 200));
    $original->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $multiply = $shapes->addClone($original);
    $multiply->setX(170);
    $multiply->getEffectFormat()->enableFillOverlayEffect();
    $overlay = $multiply->getEffectFormat()->getFillOverlayEffect();
    $overlay->getFillFormat()->setFillType(FillType::Solid);
    $overlay->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 200, 100, 80));
    $overlay->setBlend(FillBlendMode::Multiply);

    $screen = $shapes->addClone($multiply);
    $screen->setX(330);
    $screen->getEffectFormat()->getFillOverlayEffect()->setBlend(FillBlendMode::Screen);

    $removed = $shapes->addClone($multiply);
    $removed->setX(490);
    $removed->getEffectFormat()->disableFillOverlayEffect();

    $presentation->save("fill_overlay.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Di PowerPoint, `Multiply` menggelapkan persegi panjang biru dan `Screen` mempercerahnya. Setelah overlay dihapus, persegi panjang terakhir cocok dengan yang asli.

![Empat persegi panjang di PowerPoint, dari kiri ke kanan: biru asli, gelap dengan Multiply, cerah dengan Screen, dan biru lagi setelah overlay dihapus](fill_overlay_comparison.png)

## **FAQ**

**Apakah saya dapat menerapkan beberapa efek pada bentuk yang sama?**

Ya, Anda dapat menggabungkan berbagai efek, seperti bayangan, refleksi, dan cahaya, pada satu bentuk untuk menciptakan tampilan yang lebih dinamis.

**Bentuk apa saja yang dapat saya terapkan efek?**

Anda dapat menerapkan efek pada berbagai bentuk, termasuk autoshape, bagan, tabel, gambar, objek SmartArt, objek OLE, dan lainnya.

**Apakah saya dapat menerapkan efek pada bentuk yang dikelompokkan?**

Ya, Anda dapat menerapkan efek pada bentuk yang dikelompokkan. Efek akan diterapkan pada seluruh grup.