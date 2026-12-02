---
title: Kelola Objek OLE dalam Presentasi di Android
linktitle: Kelola OLE
type: docs
weight: 40
url: /id/androidjava/manage-ole/
keywords:
- Objek OLE
- Penghubungan & Penyematan Objek
- tambah OLE
- semat OLE
- tambah objek
- semat objek
- tambah file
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
- Android
- Java
- Aspose.Slides
description: "Sematkan file, tautkan buku kerja Excel, perbarui pratinjau OLE, dan ekstrak file yang disematkan dari presentasi PowerPoint dengan Aspose.Slides untuk Android via Java."
---
## **Pendahuluan**

Object Linking and Embedding (OLE) memungkinkan slide PowerPoint berisi objek yang dibuat di aplikasi lain, seperti diagram dari buku kerja Excel. Objek yang disematkan menyimpan datanya dalam presentasi. Objek yang ditautkan merujuk ke file eksternal.

PowerPoint dapat menampilkan objek sebagai ikon atau menunjukkan pratinjau isinya. Mengklik dua kali objek mengaktifkannya untuk penyuntingan ketika aplikasi terkait tersedia. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) represents both embedded and linked objects as an [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/).

## **Menambahkan Bingkai OLE Object ke Slide**

Untuk menyematkan buku kerja Excel dengan diagram, berikan byte buku kerja dan ekstensi `xlsx` ke [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/). Ekstensi tersebut mengidentifikasi tipe file sehingga PowerPoint dapat memilih aplikasi terkait. Dalam contoh ini, [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) menempatkan buku kerja pada slide pertama dan mengatur ukuran bingkai untuk menutupi slide.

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

### **Menambahkan Bingkai OLE Object yang Ditautkan**

Overload yang ditautkan dari [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) menerima pengenal kelas OLE dan jalur ke file sumber. Di sini, `Excel.Sheet.12` mengidentifikasi sebuah buku kerja Excel. Contoh menempatkan bingkai berukuran 200 × 150 poin 20 poin dari tepi atas dan kiri slide pertama. Buku kerja harus tetap dapat diakses pada jalur yang disimpan agar PowerPoint dapat membukanya.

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

## **Mengakses Bingkai OLE Object**

Gunakan [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) untuk membaca file yang disimpan dalam bingkai OLE yang disematkan. Contoh ini memeriksa shape pertama pada slide pertama dan mencetak ekstensi file serta jumlah byte ketika data yang disematkan tersedia.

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

### **Mengakses Properti Bingkai OLE Object yang Ditautkan**

Untuk bingkai yang ditautkan, [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) mengembalikan true dan [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) mengidentifikasi file sumber. Contoh mencetak jalur yang disimpan untuk shape pertama pada slide pertama. Sebuah presentasi PPT juga dapat menyimpan jalur relatif, yang dibaca contoh dengan [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) dan dicetak bila tersedia.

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

## **Mengubah Data OLE Object**

{{% alert color="info" title="Note" %}}
Contoh ini menggunakan [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) untuk menyunting buku kerja yang disematkan.
{{% /alert %}}

Contoh mengharapkan sebuah buku kerja XLSX yang disematkan pada shape pertama di slide pertama. Ia membuka buku kerja dari memori, menulis label dan tiga nilai ke sel E1:E4 pada lembar kerja pertama, dan menyimpan kembali buku kerja ke memori dalam format XLSX. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) menggantikan data yang disimpan dalam bingkai sehingga sel yang disunting tersedia ketika buku kerja yang disematkan dibuka.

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

## **Menyematkan Jenis File Lain di Slide**

Anda juga dapat menyematkan dokumen HTML, PDF, dan arsip ZIP. Contoh ini menggunakan [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) untuk menempatkan dokumen HTML dan arsip ZIP dalam bingkai terpisah pada slide pertama. Memanggil [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) dengan `true` menampilkan setiap file sebagai ikon yang dapat diklik dua kali oleh pembaca untuk dibuka dalam aplikasi terkait.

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

## **Mengatur Tipe File untuk Objek yang Disematkan**

Ekstensi pada [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) menjelaskan format byte yang disediakan. Jika shape pertama pada slide pertama sudah berisi arsip ZIP dengan ekstensi yang salah, gunakan [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) untuk memperbaiki tipenya. Contoh mencetak ekstensi saat ini dan menyimpan byte arsip yang sama dengan ekstensi `zip`.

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

## **Mengatur Gambar Ikon dan Judul untuk Objek yang Disematkan**

Untuk menyesuaikan ikon bagi objek yang disematkan, tetapkan gambar dari koleksi gambar presentasi melalui format gambar yang dikembalikan oleh [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) dan atur caption dengan [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Contoh menggunakan gambar PNG untuk shape pertama pada slide pertama dan memanggil [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) dengan `true` untuk menampilkan ikon dan caption.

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

## **Mencegah Bingkai OLE Object diubah Ukuran dan Posisinya**

Ketika PowerPoint menyegarkan pratinjau objek yang ditautkan, bingkai dapat berpindah atau mengubah ukuran. Panggil [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) dengan `false` untuk meminta pembaruan manual bagi tautan tersebut. Contoh menerapkan pengaturan ini pada shape pertama di slide pertama ketika itu adalah bingkai OLE yang ditautkan.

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

## **Mengekstrak File yang Disematkan**

Baca [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) untuk mengekstrak byte asli dan [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) untuk memberi nama output. Contoh ini memindai shape tingkat atas pada slide pertama, melewati objek yang ditautkan, dan menulis setiap file yang disematkan ke direktori saat ini. Indeks shape membedakan file dengan ekstensi yang sama.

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

## **Daftar OLE Object yang Disematkan dan Ditautkan**

Metode [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) mengidentifikasi tipe objek OLE yang terkait dengan sebuah aplikasi. Misalnya, `Word.Document.12` mengidentifikasi dokumen Word. Ekstensi file yang disematkan merupakan nilai terpisah. ProgID saja tidak dapat mengonfirmasi format atau keabsahan data yang disimpan.

Contoh memindai setiap slide dalam `sample.pptx` dan mengikuti [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) ke dalam grup bersarang. Untuk setiap [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/), ia mencetak nomor slide, [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--), dan ProgID asli. ProgID yang tidak dikenal muncul sebagaimana disimpan. ProgID kosong meninggalkan kolom terakhir kosong. Contoh hanya membaca metadata, tanpa mengekstrak, membuka, atau mengaktifkan konten OLE.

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

**Apa yang muncul saat saya mengekspor OLE object ke PDF atau gambar?**

Ekspor menampilkan ikon atau gambar pratinjau yang terlihat pada slide. Untuk mengendalikan tampilannya, atur pratinjau khusus sebelum mengekspor. Untuk menyertakan file yang disematkan sebagai lampiran PDF, panggil [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) dengan `true`. Opsi ini dinonaktifkan secara default. Lihat [Preserve Embedded OLE Files as PDF Attachments](/slides/id/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Bagaimana cara mencegah perubahan tidak sengaja pada bingkai OLE di PowerPoint?**

Terapkan [shape-level locks](/slides/id/androidjava/applying-protection-to-presentation/) untuk membatasi tindakan seperti memindahkan atau mengubah ukuran bingkai.

**Mengapa objek Excel yang ditautkan berpindah atau mengubah ukuran ketika saya membuka presentasi?**

PowerPoint mungkin menyegarkan pratinjau menggunakan dimensi rentang worksheet yang ditautkan. Untuk menjaga konsistensi dimensi, sesuaikan bingkai dengan rentang atau skala rentang ke bingkai tetap dan sediakan pratinjau yang cocok. Lihat [Working Solution for Worksheet Resizing](/slides/id/androidjava/working-solution-for-worksheet-resizing/).

**Apakah presentasi PPTX dapat menyimpan jalur relatif untuk OLE object yang ditautkan?**

Jalur relatif hanya tersedia pada format PPT lama. Untuk PPTX, gunakan jalur lengkap yang dapat diakses penerima atau sematkan file dalam presentasi.