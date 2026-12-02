---
title: Kelola Objek OLE dalam Presentasi dengan Python
linktitle: Kelola OLE
type: docs
weight: 40
url: /id/python-java/manage-ole/
keywords:
- objek OLE
- Penghubungan & Penyematan Objek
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
- Python
- Java
- Aspose.Slides
description: "Sematkan file, tautkan buku kerja Excel, perbarui pratinjau OLE, dan ekstrak file yang disematkan dari presentasi PowerPoint dengan Aspose.Slides untuk Python via Java."
---
## **Pendahuluan**

Object Linking and Embedding (OLE) memungkinkan slide PowerPoint berisi objek yang dibuat di aplikasi lain, seperti diagram dari buku kerja Excel. Objek yang disematkan menyimpan datanya dalam presentasi. Objek yang ditautkan merujuk ke file eksternal.

PowerPoint dapat menampilkan objek sebagai ikon atau menampilkan pratinjau isinya. Mengklik ganda objek mengaktifkannya untuk diedit ketika aplikasi terkait tersedia. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) merepresentasikan objek yang disematkan dan yang ditautkan sebagai [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **Menambahkan Bingkai OLE Object ke Slide**

Untuk menyematkan buku kerja Excel dengan diagram, kirimkan byte buku kerja dan ekstensi `xlsx` ke [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). Ekstensi tersebut mengidentifikasi jenis file sehingga PowerPoint dapat memilih aplikasi terkait. Dalam contoh ini, [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) menempatkan buku kerja pada slide pertama dan mengatur ukuran bingkai agar menutupi slide.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide_size = presentation.getSlideSize().getSize()

    file_data = Path("book.xlsx").read_bytes()
    file_data = jpype.JArray(jpype.JByte)(file_data)
    data_info = OleEmbeddedDataInfo(file_data, "xlsx")
    frame_width = jpype.JFloat(slide_size.getWidth())
    frame_height = jpype.JFloat(slide_size.getHeight())
    slide.getShapes().addOleObjectFrame(0, 0, frame_width, frame_height, data_info)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Menambahkan Bingkai OLE Object yang Ditautkan**

Overload berantai dari [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) menerima pengidentifikasi kelas OLE dan jalur ke file sumber. Di sini, `Excel.Sheet.12` mengidentifikasi buku kerja Excel. Contoh menempatkan bingkai 200 × 150 poin 20 poin dari tepi atas dan kiri slide pertama. Buku kerja harus tetap dapat diakses di jalur yang disimpan agar PowerPoint dapat membukanya.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    workbook_path = str(Path("book.xlsx").resolve())
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Mengakses Bingkai OLE Object**

Gunakan [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) untuk membaca file yang disimpan dalam bingkai OLE yang disematkan. Contoh ini memeriksa bentuk pertama pada slide pertama dan mencetak ekstensi file serta jumlah byte ketika data yang disematkan tersedia.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def describe_embedded_file(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Embedded file extension: {data.getEmbeddedFileExtension()}, size: {len(file_data)} bytes.")


presentation = Presentation("sample.pptx")
try:
    describe_embedded_file(presentation)
finally:
    presentation.dispose()
```

### **Mengakses Properti Bingkai OLE Object yang Ditautkan**

Untuk bingkai yang ditautkan, [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) mengembalikan true dan [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) mengidentifikasi file sumber. Contoh mencetak jalur yang disimpan untuk bentuk pertama pada slide pertama. Presentasi PPT juga dapat menyimpan jalur relatif, yang dibaca contoh dengan [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) dan dicetak bila tersedia.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def print_link_paths(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    print(f"Linked file: {frame.getLinkPathLong()}")
    relative_path = frame.getLinkPathRelative()
    if relative_path:
        print(f"Relative path: {relative_path}")


presentation = Presentation("sample.ppt")
try:
    print_link_paths(presentation)
finally:
    presentation.dispose()
```

## **Mengubah Data OLE Object**

{{% alert color="info" title="Note" %}}
Contoh ini menggunakan [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) untuk mengedit buku kerja yang disematkan.
{{% /alert %}}

Contoh mengharapkan buku kerja XLSX yang disematkan pada bentuk pertama di slide pertama. Ia membuka buku kerja dari memori, menulis label dan tiga nilai ke sel E1:E4 pada lembar kerja pertama, dan menyimpan kembali buku kerja ke memori dalam format XLSX. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) menggantikan data yang disimpan dalam bingkai sehingga sel yang diedit tersedia ketika buku kerja yang disematkan dibuka.

```python
import jpype
import asposeslides
import asposecells

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat
from asposecells.api import Workbook
from asposecells.api import SaveFormat as CellsSaveFormat
from java.io import ByteArrayInputStream, ByteArrayOutputStream


def update_workbook(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    extension = data.getEmbeddedFileExtension()
    if str(extension).lower() not in ("xlsx", ".xlsx"):
        print("The embedded file is not an XLSX workbook.")
        return

    input_stream = ByteArrayInputStream(file_data)
    workbook = Workbook(input_stream)
    try:
        cells = workbook.getWorksheets().get(0).getCells()
        cells.get("E1").putValue("E")
        cells.get("E2").putValue(jpype.JInt(12))
        cells.get("E3").putValue(jpype.JInt(14))
        cells.get("E4").putValue(jpype.JInt(15))

        output_stream = ByteArrayOutputStream()
        workbook.save(output_stream, CellsSaveFormat.XLSX)
        updated_bytes = output_stream.toByteArray()
        updated_data = OleEmbeddedDataInfo(updated_bytes, "xlsx")
        frame.setEmbeddedData(updated_data)
    finally:
        workbook.dispose()

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    update_workbook(presentation)
finally:
    presentation.dispose()
```

## **Menyematkan Jenis File Lain dalam Slide**

Anda juga dapat menyematkan dokumen HTML, PDF, dan arsip ZIP. Contoh ini menggunakan [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) untuk menempatkan dokumen HTML dan arsip ZIP dalam bingkai terpisah pada slide pertama. Memanggil [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) dengan `True` menampilkan setiap file sebagai ikon yang dapat diklik dua kali oleh pembaca untuk membuka dalam aplikasi terkait.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    html_data = Path("sample.html").read_bytes()
    html_data = jpype.JArray(jpype.JByte)(html_data)
    html_data_info = OleEmbeddedDataInfo(html_data, "html")
    html_frame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, html_data_info)
    html_frame.setObjectIcon(True)

    zip_data = Path("sample.zip").read_bytes()
    zip_data = jpype.JArray(jpype.JByte)(zip_data)
    zip_data_info = OleEmbeddedDataInfo(zip_data, "zip")
    zip_frame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zip_data_info)
    zip_frame.setObjectIcon(True)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Menetapkan Jenis File untuk Objek yang Disematkan**

Ekstensi dalam [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) menjelaskan format byte yang diberikan. Jika bentuk pertama pada slide pertama sudah berisi arsip ZIP dengan ekstensi yang salah, gunakan [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) untuk memperbaiki tipenya. Contoh mencetak ekstensi saat ini dan menyimpan kembali byte arsip yang sama dengan ekstensi `zip`.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat


def correct_archive_extension(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Current embedded file extension: {data.getEmbeddedFileExtension()}")
    archive_data = OleEmbeddedDataInfo(file_data, "zip")
    frame.setEmbeddedData(archive_data)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    correct_archive_extension(presentation)
finally:
    presentation.dispose()
```

## **Menetapkan Gambar Ikon dan Judul untuk Objek yang Disematkan**

Untuk menyesuaikan ikon bagi objek yang disematkan, tetapkan gambar dari koleksi gambar presentasi melalui format gambar yang dikembalikan oleh [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) dan atur keterangan dengan [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Contoh menggunakan gambar PNG untuk bentuk pertama pada slide pertama dan memanggil [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) dengan `True` untuk menampilkan ikon dan keterangan.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_workbook_icon(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    image_data = Path("image.png").read_bytes()
    image_bytes = jpype.JArray(jpype.JByte)(image_data)
    icon_image = presentation.getImages().addImage(image_bytes)
    frame.setObjectIcon(True)
    frame.getSubstitutePictureFormat().getPicture().setImage(icon_image)
    frame.setSubstitutePictureTitle("Embedded workbook")

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_workbook_icon(presentation)
finally:
    presentation.dispose()
```

## **Mencegah Bingkai OLE Object Diubah Ukuran dan Dipindahkan**

Ketika PowerPoint menyegarkan pratinjau objek yang ditautkan, bingkai dapat bergerak atau berubah ukuran. Panggil [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) dengan `False` untuk meminta pembaruan manual untuk tautan tersebut. Contoh menerapkan pengaturan ini pada bentuk pertama di slide pertama ketika itu adalah bingkai OLE yang ditautkan.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_manual_updates(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    frame.setUpdateAutomatic(False)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_manual_updates(presentation)
finally:
    presentation.dispose()
```

## **Mengekstrak File yang Disematkan**

Baca [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) untuk mengekstrak byte asli dan [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) untuk memberi nama pada keluaran. Contoh ini memindai bentuk tingkat atas pada slide pertama, melewati objek yang ditautkan, dan menulis setiap file yang disematkan ke direktori saat ini. Indeks bentuk membedakan file dengan ekstensi yang sama.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation

presentation = Presentation("sample.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    extracted = 0
    for index in range(shapes.size()):
        frame = shapes.get_Item(index)
        if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
            continue

        data = frame.getEmbeddedData()
        file_data = data.getEmbeddedFileData() if data is not None else None
        if file_data is None or len(file_data) == 0:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = data.getEmbeddedFileExtension()
        suffix = str(extension or "").lstrip(".")
        file_name = f"OLE_object_{index}" + (f".{suffix}" if suffix else "")
        Path(file_name).write_bytes(bytes(file_data))
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
finally:
    presentation.dispose()
```

## **Daftar OLE Object yang Disematkan dan Ditautkan**

Metode [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) mengidentifikasi tipe objek OLE yang terkait dengan sebuah aplikasi. Misalnya, `Word.Document.12` mengidentifikasi dokumen Word. Ekstensi file yang disematkan adalah nilai terpisah. ProgID saja tidak dapat memastikan format atau keabsahan data yang disimpan.

Contoh memindai setiap slide dalam `sample.pptx` dan mengikuti [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) ke dalam grup bersarang. Untuk setiap [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/), ia mencetak nomor slide, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink), dan ProgID asli. ProgID yang tidak dikenal muncul sebagaimana disimpan. ProgID kosong meninggalkan kolom terakhir kosong. Contoh hanya membaca metadata, tanpa mengekstrak, membuka, atau mengaktifkan konten OLE.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GroupShape, OleObjectFrame, Presentation


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, OleObjectFrame):
            prog_id = shape.getObjectProgId()
            print(f"{slide_number} | {shape.getName()} | {shape.isObjectLink()} | {prog_id or ''}")
        elif isinstance(shape, GroupShape):
            report_objects(shape.getShapes(), slide_number)


presentation = Presentation("sample.pptx")
try:
    print("Slide | Shape | IsObjectLink | ObjectProgId")
    for slide in presentation.getSlides():
        report_objects(slide.getShapes(), slide.getSlideNumber())
finally:
    presentation.dispose()
```

## **FAQ**

**Apa yang muncul ketika saya mengekspor OLE object ke PDF atau gambar?**

Ekspor menampilkan ikon atau gambar pratinjau yang terlihat pada slide. Untuk mengontrol penampilannya, atur pratinjau khusus sebelum mengekspor. Untuk menyertakan file yang disematkan sebagai lampiran PDF, panggil [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) dengan `True`. Opsi ini dinonaktifkan secara default. Lihat [Preserve Embedded OLE Files as PDF Attachments](/slides/id/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Bagaimana saya dapat mencegah perubahan tidak sengaja pada bingkai OLE di PowerPoint?**

Terapkan [shape-level locks](/slides/id/python-java/applying-protection-to-presentation/) untuk membatasi tindakan seperti memindahkan atau mengubah ukuran bingkai.

**Mengapa objek Excel yang ditautkan bergerak atau berubah ukuran saat saya membuka presentasi?**

PowerPoint mungkin menyegarkan pratinjau menggunakan dimensi rentang worksheet yang ditautkan. Untuk menjaga konsistensi dimensi, sesuaikan bingkai dengan rentang atau skalakan rentang ke bingkai tetap dan sediakan pratinjau yang cocok. Lihat [Working Solution for Worksheet Resizing](/slides/id/python-java/working-solution-for-worksheet-resizing/).

**Apakah presentasi PPTX dapat menyimpan jalur relatif untuk OLE object yang ditautkan?**

Jalur relatif hanya tersedia dalam format PPT yang lebih lama. Untuk PPTX, gunakan jalur lengkap yang dapat diakses penerima atau sematkan file dalam presentasi.