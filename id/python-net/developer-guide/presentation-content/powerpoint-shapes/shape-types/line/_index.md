---
title: Tambahkan Bentuk Garis ke Presentasi dalam Python
linktitle: Garis
type: docs
weight: 50
url: /id/python-net/line/
keywords:
- garis
- buat garis
- tambahkan garis
- garis biasa
- konfigurasi garis
- kustomisasi garis
- gaya dash
- ujung panah
- PowerPoint
- presentasi
- Python
- Aspose.Slides
description: "Tambahkan garis horizontal dan panah ke slide PowerPoint dalam Python dengan Aspose.Slides for Python via .NET. Kustomisasi lebar garis, pola dash, warna, dan ujung panah."
---
## **Gambaran Umum**

Aspose.Slides for Python via .NET memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam Python. Contoh di bawah ini menggunakan garis horizontal yang sama untuk menunjukkan bagaimana posisinya dan panjangnya diatur serta bagaimana goresan dan ujung panah mengubah tampilannya.

## **Buat Garis Biasa**

Gunakan [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) dengan [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) untuk menggambar garis pada slide pertama. Garis dimulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Buat Garis Berbentuk Panah**

Gunakan [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) untuk memberi gaya pada garis dan mengatur titik ujungnya secara terpisah. Pada contoh ini, sebuah oval pendek menandai ujung kiri dan ujung panah segitiga panjang menunjuk ke kanan. Goresan berwarna marun memiliki lebar 10 poin, dengan garis tebal di antara dua garis tipis dan pola dash-dot berulang.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Bandingkan Lebar Ujung Panah**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) mengatur ketebalan garis dalam poin. Pada setiap ujung, gaya ujung panah menentukan bentuknya, panjang mengatur ukurannya sepanjang garis, dan lebar mengatur ukurannya melintang garis.  
[begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) dan [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) masing‑masing mengambil ukuran relatif yang telah ditentukan dari [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM`, atau `WIDE`. Pilih gaya ujung panah yang terlihat pada setiap ujung yang ingin Anda format. Dengan `NONE`, pengaturan lebar tidak berpengaruh terlihat pada ujung tersebut.  

Contoh ini menggambar empat garis 6‑poin dengan ujung panah segitiga berukuran sedang. Hanya lebar ujung panah yang berubah. Garis terakhir menggabungkan ujung panah awal yang sempit dengan ujung panah akhir yang lebar.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Dari atas ke bawah, PowerPoint menampilkan dua ujung panah sempit, dua ujung panah sedang, dua ujung panah lebar, dan satu ujung panah kiri sempit yang dipasangkan dengan ujung panah kanan lebar.

![Empat garis horizontal dengan ketebalan sama dengan lebar ujung panah awal dan akhir yang berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana saya dapat membuat garis tetap terpasang pada bentuk saat mereka bergerak?**

Gunakan [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) dan [menempelkan titik ujungnya ke bentuk](/slides/id/python-net/connector/). Garis biasa tetap pada tempatnya ketika bentuk bergerak.

**Bagaimana saya dapat membaca format garis yang ditampilkan PowerPoint ketika sebuah garis mewarisi pengaturan tema?**

Baca [properti efektif](/slides/id/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) memberikan Anda pengaturan goresan yang telah diselesaikan, dan [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) memberikan Anda pengaturan isi yang telah diselesaikan.

**Apakah saya dapat mencegah pengguna memindahkan atau mengubah ukuran garis?**

Ya. Gunakan [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) untuk [mengunci pergerakan, mengubah ukuran, atau keduanya](/slides/id/python-net/applying-protection-to-presentation/).