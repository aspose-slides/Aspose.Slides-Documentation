---
title: Kelola OLE Object dalam Presentasi Menggunakan PHP
linktitle: Kelola OLE
type: docs
weight: 40
url: /id/php-java/manage-ole/
keywords:
- objek OLE
- Pengaitan & Penyematan Objek
- tambahkan OLE
- semat OLE
- tambahkan objek
- semat objek
- tambahkan file
- semat file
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
- PHP
- Aspose.Slides
description: "Sematkan file, tautkan buku kerja Excel, perbarui preview OLE, dan ekstrak file yang disematkan dari presentasi PowerPowerPoint dengan Aspose.Slides untuk PHP via Java."
---
## **Pendahuluan**

Object Linking and Embedding (OLE) memungkinkan slide PowerPoint berisi objek yang dibuat di aplikasi lain, seperti diagram dari buku kerja Excel. Objek yang disematkan menyimpan datanya dalam presentasi. Objek yang ditautkan merujuk ke file eksternal.

PowerPoint dapat menampilkan objek sebagai ikon atau memperlihatkan preview isinya. Mengklik ganda objek mengaktifkannya untuk diedit ketika aplikasi terkait tersedia. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) merepresentasikan baik objek yang disematkan maupun yang ditautkan sebagai sebuah [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **Menambahkan Bingkai OLE Object ke Slide**

Untuk menyematkan buku kerja Excel dengan diagram, kirimkan byte buku kerja dan ekstensi `xlsx` ke [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). Ekstensi tersebut mengidentifikasi jenis file sehingga PowerPoint dapat memilih aplikasi yang terkait. Pada contoh ini, [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) menempatkan buku kerja pada slide pertama dan mengatur ukuran bingkai agar menutupi slide.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $slideSize = $presentation->getSlideSize()->getSize();

    $files = new JavaClass("java.nio.file.Files");
    $workbookFile = new Java("java.io.File", "book.xlsx");
    $workbookBytes = $files->readAllBytes($workbookFile->toPath());
    $data = new OleEmbeddedDataInfo($workbookBytes, "xlsx");
    $slide->getShapes()->addOleObjectFrame(0, 0, $slideSize->getWidth(), $slideSize->getHeight(), $data);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Menambahkan Bingkai OLE Object yang Ditautkan**

The overload yang ditautkan dari [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) menerima pengidentifikasi kelas OLE dan jalur ke file sumber. Di sini, `Excel.Sheet.12` mengidentifikasi buku kerja Excel. Contoh menempatkan bingkai berukuran 200 × 150 poin 20 poin dari tepi atas dan kiri slide pertama. Buku kerja harus tetap dapat diakses pada jalur yang disimpan agar PowerPoint dapat membukanya.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $workbookPath = realpath("book.xlsx");
    if ($workbookPath === false) {
        echo "Cannot locate book.xlsx." . PHP_EOL;
        return;
    }
    $slide->getShapes()->addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", $workbookPath);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Mengakses Bingkai OLE Object**

Gunakan [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) untuk membaca file yang disimpan dalam bingkai OLE yang disematkan. Contoh ini memeriksa shape pertama pada slide pertama dan mencetak ekstensi file serta jumlah byte ketika data yang disematkan tersedia.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    printf("Embedded file extension: %s, size: %d bytes.\n", $data->getEmbeddedFileExtension(), java_values($array->getLength($bytes)));
} finally {
    $presentation->dispose();
}
```

### **Mengakses Properti Bingkai OLE Object yang Ditautkan**

Untuk bingkai yang ditautkan, [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) mengembalikan true dan [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) mengidentifikasi file sumber. Contoh mencetak jalur yang disimpan untuk shape pertama pada slide pertama. Sebuah presentasi PPT juga dapat menyimpan jalur relatif, yang dibaca contoh dengan [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) dan dicetak bila tersedia.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.ppt");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    echo "Linked file: " . $frame->getLinkPathLong() . PHP_EOL;
    $relativePath = java_values($frame->getLinkPathRelative());
    if ($relativePath !== null && $relativePath !== "") {
        echo "Relative path: " . $relativePath . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Mengubah Data OLE Object**

{{% alert color="info" title="Note" %}}
Contoh ini menggunakan [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) untuk mengedit buku kerja yang disematkan.
{{% /alert %}}

Contoh mengharapkan sebuah buku kerja XLSX yang disematkan pada shape pertama di slide pertama. Ia membuka buku kerja dari memori, menulis label dan tiga nilai ke sel E1:E4 pada lembar kerja pertama, dan menyimpan buku kerja kembali ke memori dalam format XLSX. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) menggantikan data yang disimpan dalam bingkai sehingga sel yang diedit tersedia ketika buku kerja yang disematkan dibuka.

```php
use aspose\cells\FileFormatType;
use aspose\cells\Workbook;
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    $extension = (string) $data->getEmbeddedFileExtension();
    if (!in_array(strtolower($extension), ["xlsx", ".xlsx"], true)) {
        echo "The embedded file is not an XLSX workbook." . PHP_EOL;
        return;
    }

    $input = new Java("java.io.ByteArrayInputStream", $bytes);
    $workbook = new Workbook($input);
    try {
        $cells = $workbook->getWorksheets()->get(0)->getCells();
        $cells->get("E1")->putValue("E");
        $cells->get("E2")->putValue(12);
        $cells->get("E3")->putValue(14);
        $cells->get("E4")->putValue(15);

        $output = new Java("java.io.ByteArrayOutputStream");
        $workbook->save($output, FileFormatType::XLSX);
        $updatedBytes = $output->toByteArray();
        $updatedData = new OleEmbeddedDataInfo($updatedBytes, "xlsx");
        $frame->setEmbeddedData($updatedData);
    } finally {
        $workbook->dispose();
    }

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Menyematkan Jenis File Lain ke Slide**

Anda juga dapat menyematkan dokumen HTML, PDF, dan arsip ZIP. Contoh ini menggunakan [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) untuk menempatkan dokumen HTML dan arsip ZIP dalam bingkai terpisah pada slide pertama. Memanggil [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) dengan `true` menampilkan setiap file sebagai ikon yang dapat diklik ganda pembaca untuk membuka dalam aplikasi terkait.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $files = new JavaClass("java.nio.file.Files");

    $htmlFile = new Java("java.io.File", "sample.html");
    $htmlBytes = $files->readAllBytes($htmlFile->toPath());
    $htmlData = new OleEmbeddedDataInfo($htmlBytes, "html");
    $htmlFrame = $slide->getShapes()->addOleObjectFrame(150, 120, 50, 50, $htmlData);
    $htmlFrame->setObjectIcon(true);

    $zipFile = new Java("java.io.File", "sample.zip");
    $zipBytes = $files->readAllBytes($zipFile->toPath());
    $zipData = new OleEmbeddedDataInfo($zipBytes, "zip");
    $zipFrame = $slide->getShapes()->addOleObjectFrame(150, 220, 50, 50, $zipData);
    $zipFrame->setObjectIcon(true);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Menetapkan Jenis File untuk Objek yang Disematkan**

Ekstensi dalam [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) menjelaskan format byte yang diberikan. Jika shape pertama pada slide pertama sudah berisi arsip ZIP dengan ekstensi yang salah, gunakan [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) untuk memperbaiki tipenya. Contoh mencetak ekstensi saat ini dan menyimpan byte arsip yang sama dengan ekstensi `zip`.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    echo "Current embedded file extension: " . $data->getEmbeddedFileExtension() . PHP_EOL;
    $archiveData = new OleEmbeddedDataInfo($bytes, "zip");
    $frame->setEmbeddedData($archiveData);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Menetapkan Gambar Ikon dan Judul untuk Objek yang Disematkan**

Untuk menyesuaikan ikon untuk objek yang disematkan, tetapkan gambar dari koleksi gambar presentasi melalui format gambar yang dikembalikan oleh [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) dan setel caption dengan [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Contoh menggunakan gambar PNG untuk shape pertama pada slide pertama dan memanggil [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) dengan `true` untuk menampilkan ikon dan caption.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $files = new JavaClass("java.nio.file.Files");
    $imageFile = new Java("java.io.File", "image.png");
    $imageBytes = $files->readAllBytes($imageFile->toPath());
    $iconImage = $presentation->getImages()->addImage($imageBytes);
    $frame->setObjectIcon(true);
    $frame->getSubstitutePictureFormat()->getPicture()->setImage($iconImage);
    $frame->setSubstitutePictureTitle("Embedded workbook");

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Mencegah Bingkai OLE Object Diubah Ukuran dan Posisinya**

Ketika PowerPoint menyegarkan preview objek yang ditautkan, bingkai dapat berpindah atau berubah ukuran. Panggil [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) dengan `false` untuk meminta pembaruan manual untuk tautan tersebut. Contoh menerapkan pengaturan ini pada shape pertama di slide pertama ketika itu adalah bingkai OLE yang ditautkan.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    $frame->setUpdateAutomatic(false);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Mengekstrak File yang Disematkan**

Baca [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) untuk mengekstrak byte asli dan [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) untuk memberi nama pada output. Contoh ini memindai shape tingkat atas pada slide pertama, melewati objek yang ditautkan, dan menulis setiap file yang disematkan ke direktori saat ini. Indeks shape membedakan file dengan ekstensi yang sama.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $extracted = 0;
    $shapeCount = java_values($shapes->size());
    $array = new JavaClass("java.lang.reflect.Array");
    for ($index = 0; $index < $shapeCount; $index++) {
        $frame = $shapes->get_Item($index);
        if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
            continue;
        }

        $data = $frame->getEmbeddedData();
        $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
        if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
            printf("Shape %d contains no embedded file data.\n", $index);
            continue;
        }

        $extension = (string) java_values($data->getEmbeddedFileExtension());
        $suffix = ltrim($extension, ".");
        $fileName = "OLE_object_" . $index . ($suffix === "" ? "" : "." . $suffix);
        $output = new Java("java.io.FileOutputStream", $fileName);
        try {
            $output->write($bytes);
        } finally {
            $output->close();
        }
        $extracted++;
    }

    printf("Extracted %d embedded files.\n", $extracted);
} finally {
    $presentation->dispose();
}
```

## **Daftar OLE Object yang Disematkan dan Ditautkan**

The method [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) mengidentifikasi tipe objek OLE yang terkait dengan sebuah aplikasi. Misalnya, `Word.Document.12` mengidentifikasi dokumen Word. Ekstensi file yang disematkan adalah nilai terpisah. ProgID saja tidak dapat memastikan format atau keabsahan data yang disimpan.

Contoh ini memindai setiap slide dalam `sample.pptx` dan mengikuti [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) ke dalam grup bersarang. Untuk setiap [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), ia mencetak nomor slide, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), dan ProgID asli. ProgID yang tidak dikenal muncul sebagaimana disimpan. ProgID kosong membuat kolom terakhir kosong. Contoh ini hanya membaca metadata, tanpa mengekstrak, membuka, atau mengaktifkan konten OLE.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $reportObjects = function ($shapes, $slideNumber) use (&$reportObjects) {
        $shapeCount = java_values($shapes->size());
        for ($i = 0; $i < $shapeCount; $i++) {
            $shape = $shapes->get_Item($i);
            if (java_instanceof($shape, new JavaClass("com.aspose.slides.OleObjectFrame"))) {
                $progId = java_values($shape->getObjectProgId());
                $linked = java_values($shape->isObjectLink());
                printf("%d | %s | %s | %s\n", $slideNumber, $shape->getName(), $linked ? "true" : "false", $progId ?? "");
            } elseif (java_instanceof($shape, new JavaClass("com.aspose.slides.GroupShape"))) {
                $reportObjects($shape->getShapes(), $slideNumber);
            }
        }
    };

    echo "Slide | Shape | IsObjectLink | ObjectProgId" . PHP_EOL;
    $slides = $presentation->getSlides();
    $slideCount = java_values($slides->size());
    for ($i = 0; $i < $slideCount; $i++) {
        $slide = $slides->get_Item($i);
        $reportObjects($slide->getShapes(), java_values($slide->getSlideNumber()));
    }
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**Apa yang muncul ketika saya mengekspor OLE object ke PDF atau gambar?**

Ekspor menampilkan ikon atau gambar preview yang terlihat pada slide. Untuk mengontrol tampilannya, atur preview khusus sebelum mengekspor. Untuk menyertakan file yang disematkan sebagai lampiran PDF, panggil [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) dengan `true`. Opsi ini dinonaktifkan secara default. Lihat [Preserve Embedded OLE Files as PDF Attachments](/slides/id/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Bagaimana cara mencegah perubahan tidak sengaja pada bingkai OLE di PowerPoint?**

Terapkan [shape-level locks](/slides/id/php-java/applying-protection-to-presentation/) untuk membatasi tindakan seperti memindahkan atau mengubah ukuran bingkai.

**Mengapa objek Excel yang ditautkan bergerak atau mengubah ukuran ketika saya membuka presentasi?**

PowerPoint mungkin menyegarkan preview menggunakan dimensi kisaran worksheet yang ditautkan. Untuk menjaga dimensi tetap konsisten, sesuaikan bingkai dengan kisaran tersebut atau skala kisaran ke bingkai tetap dan sediakan preview yang cocok. Lihat [Working Solution for Worksheet Resizing](/slides/id/php-java/working-solution-for-worksheet-resizing/).

**Apakah presentasi PPTX dapat menyimpan jalur relatif untuk OLE object yang ditautkan?**

Jalur relatif hanya tersedia pada format PPT lama. Untuk PPTX, gunakan jalur lengkap yang dapat diakses penerima atau sematkan file dalam presentasi.