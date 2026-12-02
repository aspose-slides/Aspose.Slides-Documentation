---
title: Tambahkan Bentuk Garis ke Presentasi dalam C++
linktitle: Garis
type: docs
weight: 50
url: /id/cpp/line/
keywords:
- garis
- buat garis
- tambahkan garis
- garis biasa
- konfigurasi garis
- kustomisasi garis
- gaya garis putus-putus
- kepala panah
- PowerPoint
- presentasi
- C++
- Aspose.Slides
description: "Tambahkan garis horizontal dan panah ke slide PowerPoint dalam C++ dengan Aspose.Slides untuk C++. Kustomisasi lebar garis, pola putus-putus, warna, dan kepala panah."
---
## **Gambaran Umum**

Aspose.Slides for C++ memungkinkan Anda menggambar garis pada slide PowerPoint dan memformatnya dalam C++. Contoh di bawah ini menggunakan garis horizontal yang sama untuk menunjukkan cara mengatur posisi dan panjangnya serta bagaimana goresan dan kepala panah mengubah tampilannya.

## **Buat Garis Sederhana**

Gunakan [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) dengan [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) untuk menggambar garis pada slide pertama. Garis dimulai 50 poin dari tepi kiri dan 150 poin dari atas. Lebar 300 poin dan tinggi nol membuatnya memanjang secara horizontal ke kanan.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **Buat Garis Berbentuk Panah**

Gunakan [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) untuk memberi gaya pada garis dan mengatur titik ujungnya secara independen. Pada contoh ini, sebuah oval pendek menandai ujung kiri dan sebuah kepala panah segitiga panjang menunjuk ke kanan. Garis berwarna merah marun memiliki lebar 10 poin, dengan garis tebal di antara dua garis tipis serta pola dash-dot berulang.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **Bandingkan Lebar Kepala Panah**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) mengatur ketebalan garis dalam poin. Pada setiap ujung, gaya kepala panah menentukan bentuk, panjang menentukan ukurannya sepanjang garis, dan lebar menentukan ukurannya melintang garis. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) dan [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) masing-masing mengambil ukuran relatif yang telah ditentukan sebelumnya dari [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, atau `Wide`. Pilih gaya kepala panah yang terlihat pada setiap ujung yang ingin Anda format. Dengan `None`, pengaturan lebar tidak berpengaruh secara visual pada ujung tersebut.

Contoh ini menggambar empat garis 6-poin dengan kepala panah segitiga berukuran sedang. Hanya lebar kepala panah yang berubah. Garis terakhir menggabungkan kepala panah awal yang sempit dengan kepala panah akhir yang lebar.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

Dari atas ke bawah, PowerPoint menampilkan dua kepala panah sempit, dua kepala panah sedang, dua kepala panah lebar, serta sebuah kepala panah kiri sempit yang dipasangkan dengan kepala panah kanan lebar.

![Empat garis horizontal dengan ketebalan sama namun lebar kepala panah awal dan akhir yang berbeda](arrowhead-widths.png)

## **FAQ**

**Bagaimana cara membuat garis tetap terikat pada bentuk saat mereka bergerak?**

Gunakan sebuah [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) dan [tempelkan ujungnya ke bentuk](/slides/id/cpp/connector/). Garis sederhana tetap di tempat ketika bentuk bergerak.

**Bagaimana saya dapat membaca format garis yang ditampilkan PowerPoint ketika sebuah garis mewarisi pengaturan tema?**

Baca [properti efektif](/slides/id/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) memberikan pengaturan goresan yang telah diselesaikan, dan [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) memberikan pengaturan isi yang telah diselesaikan.

**Apakah saya dapat mencegah pengguna memindahkan atau mengubah ukuran garis?**

Ya. Gunakan [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) untuk [mengunci pergerakan, pengubahan ukuran, atau keduanya](/slides/id/cpp/applying-protection-to-presentation/).