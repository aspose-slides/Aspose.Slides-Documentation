---
title: C++'ta Sunumlara Çizgi Şekilleri Ekle
linktitle: Çizgi
type: docs
weight: 50
url: /tr/cpp/line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- sade çizgi
- çizgi yapılandır
- çizgi özelleştir
- tire stili
- ok ucu
- PowerPoint
- sunum
- C++
- Aspose.Slides
description: "C++ için Aspose.Slides ile PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi genişliğini, tire desenlerini, renkleri ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for C++ PowerPoint slaytlarında çizgiler çizebilir ve bunları C++ ile biçimlendirebilmenizi sağlar. Aşağıdaki örnekler aynı yatay çizgiyi kullanarak konumunun ve uzunluğunun nasıl ayarlandığını ve kenarının ile ok başlarının görünümünü nasıl değiştirdiğini gösterir.

## **Düz Bir Çizgi Oluştur**

İlk slayta bir çizgi çizmek için [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) ve [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) kullanın. Çizgi sol kenardan 50 nokta, üstten 150 nokta uzakta başlar. 300 noktalık genişlik ve sıfır yükseklik, çizgiyi yatay olarak sağa doğru uzatır.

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

## **Ok Şeklinde Bir Çizgi Oluştur**

Çizginin stilini ayarlamak ve uç noktalarını bağımsız olarak belirlemek için [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) kullanın. Bu örnekte, kısa bir oval sol ucu işaret eder ve uzun bir üçgen ok başı sağa işaret eder. Bordo renkli kenar 10 nokta genişliğindedir, iki ince şerit arasına kalın bir şerit ve tekrarlayan tire-nokta deseni eklenmiştir.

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

## **Ok Başı Genişliklerini Karşılaştır**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) çizginin kalınlığını nokta cinsinden ayarlar. Her uçta, ok başı stili şekli belirler, uzunluk çizgi boyunca boyutunu, genişlik ise çizgiye dik boyutunu ayarlar. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) ve [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) her biri [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/) içinde tanımlı önceden belirlenmiş bir göreli boyut alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uçta görünür bir ok başı stili seçin. `None` seçildiğinde, genişlik ayarı o uçta görünür bir etki yaratmaz.

Bu örnek, orta uzunlukta üçgen ok başlarına sahip dört adet 6 noktalık çizgi çizer. Yalnızca ok başı genişlikleri değişir. Son çizgi, dar bir başlangıç ok başını geniş bir bitiş ok başı ile birleştirir.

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

Üstten alta doğru, PowerPoint iki dar ok başı, iki orta ok başı, iki geniş ok başı ve dar bir sol ok başını geniş bir sağ ok başı ile eşleştirilmiş olarak gösterir.

![Farklı başlangıç ve bitiş ok başı genişliklerine sahip eşit kalınlıkta dört yatay çizgi](arrowhead-widths.png)

## **SSS**

**Bir çizgiyi şekiller hareket ettiğinde ona bağlı nasıl tutabilirim?**  
Bir [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) ve [uç noktalarını şekillere bağlayın](/slides/tr/cpp/connector/) kullanın. Düz bir çizgi, şekiller hareket ettiğinde konumunda kalır.

**PowerPoint bir çizgi tema ayarlarını devraldığında gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**  
Etkin özellikleri [etkin özellikler](/slides/tr/cpp/shape-effective-properties/) okuyun. [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) size çözümlenmiş kenar ayarlarını verir ve [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) size çözümlenmiş dolgu ayarlarını verir.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**  
Evet. [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) kullanarak [hareketi, yeniden boyutlandırmayı veya her ikisini kilitle](/slides/tr/cpp/applying-protection-to-presentation/).