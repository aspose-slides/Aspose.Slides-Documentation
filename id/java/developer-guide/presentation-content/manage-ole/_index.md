---
title: Kelola OLE Object dalam Presentasi di Java
linktitle: Kelola OLE
type: docs
weight: 40
url: /id/java/manage-ole/
keywords:
- objek OLE
- Pengaitan & Penyematan Objek
- menambahkan OLE
- sematkan OLE
- menambahkan objek
- menyematkan objek
- menambahkan file
- menyematkan file
- objek tertaut
- file tertaut
- mengubah OLE
- ikon OLE
- judul OLE
- ekstrak OLE
- ekstrak objek
- ekstrak file
- PowerPoint
- presentasi
- Java
- Aspose.Slides
description: "Sematkan file, tautkan workbook Excel, perbarui pratinjau OLE, dan ekstrak file yang disematkan dari presentasi PowerPoint dengan Aspose.Slides untuk Java."
---
## **Pendahuluan**

Object Linking and Embedding (OLE) memungkinkan sebuah slide PowerPoint berisi objek yang dibuat di aplikasi lain, seperti bagan dari workbook Excel. Objek tertanam menyimpan datanya dalam presentasi. Objek tertaut merujuk ke file eksternal.

PowerPoint dapat menampilkan objek sebagai ikon atau menunjukkan pratinjau isinya. Mengklik ganda objek mengaktifkannya untuk diedit ketika aplikasi terkait tersedia. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) merepresentasikan baik objek tertanam maupun tertaut sebagai [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **Menambahkan Kerangka OLE Object ke Slide**

Untuk menyematkan workbook Excel dengan bagan, berikan bytes workbook dan ekstensi `xlsx` ke [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). Ekstensi tersebut mengidentifikasi jenis file sehingga PowerPoint dapat memilih aplikasi terkait. Dalam contoh ini, [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) menempatkan workbook pada slide pertama dan mengatur ukuran kerangka agar menutupi slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Menambahkan Kerangka OLE Object Tertaut**

Overload tertaut dari [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) menerima pengidentifikasi kelas OLE dan jalur ke file sumber. Di sini, `Excel.Sheet.12` mengidentifikasi sebuah workbook Excel. Contoh menempatkan kerangka 200 × 150 poin 20 poin dari tepi atas dan kiri slide pertama. Workbook harus tetap dapat diakses pada jalur yang disimpan agar PowerPoint dapat membukanya.

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Mengakses Kerangka OLE Object**

Gunakan [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) untuk membaca file yang disimpan dalam kerangka OLE tertanam. Contoh ini memeriksa bentuk pertama pada slide pertama dan mencetak ekstensi file serta jumlah byte ketika data tertanam tersedia.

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

### **Mengakses Properti Kerangka OLE Object Tertaut**

Untuk kerangka tertaut, [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) mengembalikan true dan [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) mengidentifikasi file sumber. Contoh mencetak jalur yang disimpan untuk bentuk pertama pada slide pertama. Sebuah presentasi PPT juga dapat menyimpan jalur relatif, yang dibaca oleh contoh dengan [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) dan dicetak bila tersedia.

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
Contoh ini menggunakan [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) untuk mengedit workbook yang tertanam.
{{% /alert %}}

Contoh mengharapkan workbook XLSX yang tertanam pada bentuk pertama di slide pertama. Ia membuka workbook dari memori, menulis sebuah label dan tiga nilai ke sel E1:E4 pada lembar kerja pertama, dan menyimpan workbook kembali ke memori dalam format XLSX. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) menggantikan data yang disimpan dalam kerangka sehingga sel yang diedit tersedia ketika workbook tertanam dibuka.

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

## **Menyematkan Jenis File Lain ke Slide**

Anda juga dapat menyematkan dokumen HTML, PDF, dan arsip ZIP. Contoh ini menggunakan [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) untuk menempatkan dokumen HTML dan arsip ZIP dalam kerangka terpisah pada slide pertama. Memanggil [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) dengan `true` menampilkan setiap file sebagai ikon yang dapat diklik ganda oleh pembaca untuk dibuka dalam aplikasi terkait.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Menetapkan Jenis File untuk Objek Tertanam**

Ekstensi dalam [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) menjelaskan format byte yang diberikan. Jika bentuk pertama pada slide pertama sudah berisi arsip ZIP dengan ekstensi yang salah, gunakan [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) untuk memperbaiki tipenya. Contoh mencetak ekstensi saat ini dan menyimpan byte arsip yang sama dengan ekstensi `zip`.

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

## **Menetapkan Gambar Ikon dan Judul untuk Objek Tertanam**

Untuk menyesuaikan ikon bagi objek tertanam, tetapkan gambar dari koleksi gambar presentasi melalui format gambar yang dikembalikan oleh [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) dan setel keterangan dengan [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Contoh menggunakan gambar PNG untuk bentuk pertama pada slide pertama dan memanggil [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) dengan `true` untuk menampilkan ikon dan keterangan.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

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

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Mencegah Kerangka OLE Object Diubah Ukuran dan Dipindahkan**

Ketika PowerPoint menyegarkan pratinjau objek tertaut, kerangka dapat bergerak atau berubah ukuran. Panggil [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) dengan `false` untuk meminta pembaruan manual untuk tautan tersebut. Contoh menerapkan pengaturan ini pada bentuk pertama di slide pertama ketika itu adalah kerangka OLE tertaut.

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

## **Mengekstrak File Tertanam**

Baca [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) untuk mengekstrak byte asli dan [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) untuk menamai output. Contoh ini memindai bentuk tingkat atas pada slide pertama, melewatkan objek tertaut, dan menulis setiap file tertanam ke direktori saat ini. Indeks bentuk membedakan file dengan ekstensi yang sama.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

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
        Files.write(Paths.get(fileName), bytes);
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **Daftar OLE Object Tertanam dan Tertaut**

Metode [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) mengidentifikasi tipe objek OLE yang terkait dengan aplikasi. Misalnya, `Word.Document.12` mengidentifikasi dokumen Word. Ekstensi file tertanam adalah nilai terpisah. ProgID saja tidak dapat mengonfirmasi format atau keabsahan data yang disimpan.

Contoh memindai setiap slide dalam `sample.pptx` dan mengikuti [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) ke dalam grup bersarang. Untuk setiap [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/), ia mencetak nomor slide, [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--), dan ProgID asli. ProgID yang tidak dikenal muncul sebagaimana disimpan. ProgID kosong meninggalkan kolom terakhir kosong. Contoh hanya membaca metadata, tanpa mengekstrak, membuka, atau mengaktifkan konten OLE.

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

**Apa yang muncul ketika saya mengekspor OLE object ke PDF atau gambar?**

Ekspor menampilkan ikon atau gambar pratinjau yang terlihat pada slide. Untuk mengontrol penampilannya, atur pratinjau khusus sebelum mengekspor. Untuk menyertakan file tertanam sebagai lampiran PDF, panggil [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) dengan `true`. Opsi ini dinonaktifkan secara default. Lihat [Mempertahankan File OLE Tertanam sebagai Lampiran PDF](/slides/id/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Bagaimana saya dapat mencegah perubahan tidak sengaja pada kerangka OLE di PowerPoint?**

Terapkan [kunci tingkat bentuk](/slides/id/java/applying-protection-to-presentation/) untuk membatasi tindakan seperti memindahkan atau mengubah ukuran kerangka.

**Mengapa objek Excel tertaut bergerak atau berubah ukuran ketika saya membuka presentasi?**

PowerPoint mungkin menyegarkan pratinjau menggunakan dimensi rentang lembar kerja yang tertaut. Untuk menjaga dimensi tetap konsisten, sesuaikan kerangka dengan rentang atau skala rentang ke kerangka tetap dan sediakan pratinjau yang cocok. Lihat [Solusi Bekerja untuk Mengubah Ukuran Worksheet](/slides/id/java/working-solution-for-worksheet-resizing/).

**Apakah presentasi PPTX dapat menyimpan jalur relatif untuk objek OLE tertaut?**

Jalur relatif hanya tersedia dalam format PPT yang lebih lama. Untuk PPTX, gunakan jalur lengkap yang dapat diakses penerima atau sematkan file dalam presentasi.