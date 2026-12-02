---
title: Menambahkan Bentuk Garis ke Presentasi dalam Python via Java
linktitle: Garis
type: docs
weight: 50
url: /id/python-java/line/
keywords:
- garis
- membuat garis
- menambahkan garis
- garis polos
- mengonfigurasi garis
- menyesuaikan garis
- gaya dash
- kepala panah
- PowerPoint
- presentasi
- Python
- Aspose.Slides
description: "Menambahkan garis horizontal dan panah ke slide PowerPoint dalam Python dengan Aspose.Slides untuk Python via Java. Menyesuaikan lebar garis, pola dash, warna, dan kepala panah."
---
## **Ikhtisar**

Aspose.Slides for Python via Java memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam Python. Contoh di bawah menggunakan garis horizontal yang sama untuk menunjukkan cara mengatur posisi dan panjangnya serta bagaimana goresan dan kepala panah mengubah penampilannya.

## **Buat Garis Polos**

Gunakan [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) dengan [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) untuk menggambar garis pada slide pertama. Garis dimulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Buat Garis Berbentuk Panah**

Gunakan [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) untuk memberi gaya pada garis dan mengatur ujungnya secara independen. Pada contoh ini, oval pendek menandai ujung kiri dan kepala panah segitiga panjang mengarah ke kanan. Goresan berwarna marun berukuran 10 poin, dengan stripe tebal di antara dua stripe tipis dan pola dash‑dot berulang.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Bandingkan Lebar Kepala Panah**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) mengatur ketebalan garis dalam poin. Pada setiap ujung, gaya kepala panah menentukan bentuk, panjang mengatur ukuran sepanjang garis, dan lebar mengatur ukuran melintang garis. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) dan [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) masing‑masing mengambil ukuran relatif yang telah ditentukan dari [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya kepala panah yang terlihat pada setiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak berpengaruh terlihat pada ujung tersebut.

Contoh ini menggambar empat garis 6 poin dengan kepala panah segitiga panjang sedang. Hanya lebar kepala panah yang berubah. Garis terakhir menggabungkan kepala panah mulai sempit dengan kepala panah akhir lebar.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Dari atas ke bawah, PowerPoint menampilkan dua kepala panah sempit, dua kepala panah sedang, dua kepala panah lebar, dan sebuah kepala panah kiri sempit dipasangkan dengan kepala panah kanan lebar.

![Empat garis horizontal dengan ketebalan yang sama namun lebar kepala panah awal dan akhir yang berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana cara membuat garis tetap terhubung ke bentuk saat mereka bergerak?**

Gunakan [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) dan [lampirkan ujungnya ke bentuk](/slides/id/python-java/connector/). Garis polos tetap di tempat ketika bentuk bergerak.

**Bagaimana cara membaca pemformatan garis yang ditampilkan PowerPoint ketika garis mewarisi pengaturan tema?**

Baca [properti efektif](/slides/id/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) mengembalikan pengaturan goresan yang telah diselesaikan, termasuk pengaturan isian yang efektif.

**Apakah saya dapat mencegah pengguna memindahkan atau mengubah ukuran garis?**

Ya. Gunakan [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) untuk [mengunci pergerakan, pengubahan ukuran, atau keduanya](/slides/id/python-java/applying-protection-to-presentation/).