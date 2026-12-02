---
title: Kelola OLE Objects dalam Presentasi Menggunakan Python
linktitle: Kelola OLE
type: docs
weight: 40
url: /id/python-net/manage-ole/
keywords:
- objek OLE
- Pengaitan & Penyematan Objek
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
- Aspose.Slides
description: "Sematkan file, tautkan buku kerja Excel, perbarui pratinjau OLE, dan ekstrak file yang disematkan dari presentasi PowerPoint dengan Aspose.Slides untuk Python via .NET."
---
## **Introduction**

Object Linking and Embedding (OLE) memungkinkan slide PowerPoint berisi objek yang dibuat di aplikasi lain, seperti diagram dari buku kerja Excel. Objek yang disematkan menyimpan datanya dalam presentasi. Objek yang ditautkan merujuk ke file eksternal.

PowerPoint dapat menampilkan objek sebagai ikon atau menampilkan pratinjau isinya. Mengklik ganda objek mengaktifkannya untuk penyuntingan ketika aplikasi terkait tersedia. [Aspose.Slides untuk Python via .NET](https://products.aspose.com/slides/python-net/) merepresentasikan baik objek yang disematkan maupun yang ditautkan sebagai sebuah [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Tambahkan Bingkai OLE Object ke Slide**

Untuk menyematkan buku kerja Excel dengan diagram, berikan byte buku kerja dan ekstensi `xlsx` ke [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Ekstensi tersebut mengidentifikasi jenis file sehingga PowerPoint dapat memilih aplikasi terkait. Dalam contoh ini, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) menempatkan buku kerja pada slide pertama dan mengatur ukuran bingkai untuk menutupi slide.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    slide_size = presentation.slide_size.size

    file_bytes = Path("book.xlsx").read_bytes()
    data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "xlsx")
    slide.shapes.add_ole_object_frame(0, 0, slide_size.width, slide_size.height, data)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

### **Tambahkan Bingkai OLE Object Tertaut**

Versi tertaut dari [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) menerima pengenal kelas OLE dan jalur ke file sumber. Di sini, `Excel.Sheet.12` mengidentifikasi sebuah buku kerja Excel. Contoh menempatkan bingkai 200 × 150 poin 20 poin dari tepi atas dan kiri slide pertama. Buku kerja harus tetap dapat diakses di jalur yang disimpan agar PowerPoint dapat membukanya.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Akses Bingkai OLE Object**

Gunakan [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) untuk membaca file yang disimpan dalam bingkai OLE yang disematkan. Contoh ini memeriksa bentuk pertama pada slide pertama dan mencetak ekstensi file serta jumlah byte ketika data yang disematkan tersedia.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Embedded file extension: {data.embedded_file_extension}, size: {len(file_bytes)} bytes.")
```

### **Akses Properti Bingkai OLE Object Tertaut**

Untuk bingkai yang ditautkan, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) bernilai `True` dan [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) mengidentifikasi file sumber. Contoh mencetak jalur yang disimpan untuk bentuk pertama pada slide pertama. Presentasi PPT juga dapat menyimpan jalur relatif di [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), yang dicetak contoh ketika tersedia.

```python
import aspose.slides as slides

with slides.Presentation("sample.ppt") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        print(f"Linked file: {frame.link_path_long}")
        if frame.link_path_relative:
            print(f"Relative path: {frame.link_path_relative}")
```

## **Ubah Data OLE Object**

{{% alert color="info" title="Note" %}}
Contoh ini menggunakan [Aspose.Cells untuk Python via .NET](https://docs.aspose.com/cells/python-net/) untuk mengedit buku kerja yang disematkan.
{{% /alert %}}

Contoh mengharapkan sebuah buku kerja XLSX yang disematkan pada bentuk pertama di slide pertama. Ia membuka buku kerja dari memori, menulis sebuah label dan tiga nilai ke sel E1:E4 pada lembar kerja pertama, dan menyimpan kembali buku kerja ke memori dalam format XLSX. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) menggantikan data yang disimpan dalam bingkai sehingga sel yang diedit tersedia saat buku kerja yang disematkan dibuka.

```python
from io import BytesIO

import aspose.cells as cells
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        elif (data.embedded_file_extension or "").lstrip(".").lower() != "xlsx":
            print("The embedded file is not an XLSX workbook.")
        else:
            workbook = cells.Workbook(BytesIO(file_bytes))
            worksheet_cells = workbook.worksheets[0].cells
            worksheet_cells.get("E1").put_value("E")
            worksheet_cells.get("E2").put_value(12)
            worksheet_cells.get("E3").put_value(14)
            worksheet_cells.get("E4").put_value(15)

            output = BytesIO()
            workbook.save(output, cells.SaveFormat.XLSX)
            updated_bytes = output.getvalue()
            updated_data = slides.dom.ole.OleEmbeddedDataInfo(updated_bytes, "xlsx")
            frame.set_embedded_data(updated_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Sematkan Jenis File Lain di Slide**

Anda juga dapat menyematkan dokumen HTML, PDF, dan arsip ZIP. Contoh ini menggunakan [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) untuk menempatkan dokumen HTML dan arsip ZIP dalam bingkai terpisah pada slide pertama. Menetapkan [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) ke `True` menampilkan setiap file sebagai ikon yang dapat diklik ganda pembaca untuk membuka dalam aplikasi terkait.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    html_bytes = Path("sample.html").read_bytes()
    html_data = slides.dom.ole.OleEmbeddedDataInfo(html_bytes, "html")
    html_frame = slide.shapes.add_ole_object_frame(150, 120, 50, 50, html_data)
    html_frame.is_object_icon = True

    zip_bytes = Path("sample.zip").read_bytes()
    zip_data = slides.dom.ole.OleEmbeddedDataInfo(zip_bytes, "zip")
    zip_frame = slide.shapes.add_ole_object_frame(150, 220, 50, 50, zip_data)
    zip_frame.is_object_icon = True

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Atur Jenis File untuk Objek yang Disematkan**

Ekstensi dalam [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) menjelaskan format byte yang diberikan. Jika bentuk pertama pada slide pertama sudah berisi arsip ZIP dengan ekstensi yang salah, gunakan [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) untuk memperbaiki tipenya. Contoh mencetak ekstensi saat ini dan menyimpan byte arsip yang sama dengan ekstensi `zip`.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Current embedded file extension: {data.embedded_file_extension}")
            archive_data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "zip")
            frame.set_embedded_data(archive_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Atur Gambar Ikon dan Judul untuk Objek yang Disematkan**

Untuk menyesuaikan ikon bagi objek yang disematkan, tetapkan gambar dari koleksi gambar presentasi ke [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) , dan atur keterangan dengan [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Contoh menggunakan gambar PNG untuk bentuk pertama pada slide pertama dan mengaktifkan [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) untuk menampilkan ikon serta keterangan.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        image_bytes = Path("image.png").read_bytes()
        icon_image = presentation.images.add_image(image_bytes)
        frame.is_object_icon = True
        frame.substitute_picture_format.picture.image = icon_image
        frame.substitute_picture_title = "Embedded workbook"

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Cegah Bingkai OLE Object agar Tidak Diubah Ukuran dan Posisi**

Ketika PowerPoint menyegarkan pratinjau objek yang ditautkan, bingkai dapat berpindah atau berubah ukuran. Atur [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) ke `False` untuk meminta pembaruan manual bagi tautan tersebut. Contoh menerapkan pengaturan ini pada bentuk pertama di slide pertama ketika itu adalah bingkai OLE yang ditautkan.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        frame.update_automatic = False

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Ekstrak File yang Disematkan**

Baca [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) untuk mengekstrak byte asli dan [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) untuk menamai output. Contoh ini memindai bentuk tingkat atas pada slide pertama, melewati objek yang ditautkan, dan menulis setiap file yang disematkan ke direktori saat ini. Indeks bentuk membedakan file dengan ekstensi yang sama.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes

    extracted = 0
    for index, frame in enumerate(shapes):
        if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
            continue

        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = (data.embedded_file_extension or "").lstrip(".")
        filename = f"OLE_object_{index}.{extension}" if extension else f"OLE_object_{index}"
        Path(filename).write_bytes(file_bytes)
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
```

## **Daftar OLE Object yang Disematkan dan Tertaut**

Properti [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) mengidentifikasi tipe objek OLE yang terkait dengan sebuah aplikasi. Misalnya, `Word.Document.12` mengidentifikasi dokumen Word. Ekstensi file yang disematkan adalah nilai terpisah. ProgID sendiri tidak dapat mengonfirmasi format atau keabsahan data yang disimpan.

Contoh memindai setiap slide dalam `sample.pptx` dan mengikuti [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) ke dalam grup bersarang. Untuk setiap [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/), ia mencetak nomor slide, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), dan ProgID asli. ProgID yang tidak dikenal muncul sebagaimana disimpan. ProgID yang kosong meninggalkan kolom terakhir kosong. Contoh hanya membaca metadata, tanpa mengekstrak, membuka, atau mengaktifkan konten OLE.

```python
import aspose.slides as slides


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, slides.OleObjectFrame):
            print(f"{slide_number} | {shape.name} | {shape.is_object_link} | {shape.object_prog_id or ''}")
        elif isinstance(shape, slides.GroupShape):
            report_objects(shape.shapes, slide_number)


with slides.Presentation("sample.pptx") as presentation:
    print("Slide | Shape | is_object_link | object_prog_id")
    for slide in presentation.slides:
        report_objects(slide.shapes, slide.slide_number)
```

## **FAQ**

**Apa yang muncul ketika saya mengekspor OLE object ke PDF atau gambar?**

Ekspor menampilkan ikon atau gambar pratinjau yang terlihat pada slide. Untuk mengontrol penampilannya, setel pratinjau khusus sebelum mengekspor. Untuk menyertakan file yang disematkan sebagai lampiran PDF, aktifkan [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Opsi ini dinonaktifkan secara default. Lihat [Pertahankan File OLE yang Disematkan sebagai Lampiran PDF](/slides/id/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Bagaimana saya dapat mencegah perubahan tidak sengaja pada bingkai OLE di PowerPoint?**

Terapkan [kunci pada tingkat bentuk](/slides/id/python-net/applying-protection-to-presentation/) untuk membatasi tindakan seperti memindahkan atau mengubah ukuran bingkai.

**Mengapa objek Excel yang ditautkan berpindah atau berubah ukuran ketika saya membuka presentasi?**

PowerPoint mungkin menyegarkan pratinjau menggunakan dimensi rentang lembar kerja yang ditautkan. Untuk menjaga konsistensi dimensi, sesuaikan bingkai dengan rentang atau skala rentang ke bingkai tetap dan sediakan pratinjau yang cocok. Lihat [Solusi Bekerja untuk Mengubah Ukuran Worksheet](/slides/id/python-net/working-solution-for-worksheet-resizing/).

**Apakah presentasi PPTX dapat menyimpan jalur relatif untuk OLE object yang ditautkan?**

Jalur relatif hanya tersedia dalam format PPT lama. Untuk PPTX, gunakan jalur lengkap yang dapat diakses penerima atau sematkan file dalam presentasi.