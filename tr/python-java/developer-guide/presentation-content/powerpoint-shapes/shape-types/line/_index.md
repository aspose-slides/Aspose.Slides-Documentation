---
title: Python ile Java aracılığıyla Sunumlara Çizgi Şekilleri Ekle
linktitle: Çizgi
type: docs
weight: 50
url: /tr/python-java/line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- düz çizgi
- çizgi yapılandır
- çizgi özelleştir
- çizgi stili
- ok ucu
- PowerPoint
- sunum
- Python
- Aspose.Slides
description: "Python ile Java aracılığıyla Aspose.Slides for Python kullanarak PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi genişliği, tire desenleri, renkler ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for Python via Java, PowerPoint slaytlarına çizgi çizebilmenizi ve bunları Python'da biçimlendirmenizi sağlar. Aşağıdaki örnekler, aynı yatay çizgiyi konumu ve uzunluğu nasıl ayarlanır ve çizgi stili ile ok başlarının görünümünü nasıl değiştirdiğini göstermek için kullanır.

## **Düz Bir Çizgi Oluşturun**

İlk slayta bir çizgi çizmek için [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) ile [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) kullanın. Çizgi, sol kenardan 50 puan ve üstten 150 puan uzaklıkta başlar. 300 puan genişlik ve sıfır yükseklik, çizginin sağa yatay olarak uzanmasını sağlar.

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

## **Ok Şeklinde Bir Çizgi Oluşturun**

Çizgiyi biçimlendirmek ve uç noktalarını bağımsız olarak ayarlamak için [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) kullanın. Bu örnekte, sol ucu kısa bir oval işaretler ve uzun bir üçgen ok ucu sağa doğru işaret eder. Bordo renkli çizgi 10 puan kalınlığındadır; iki ince çizgi arasında kalın bir şerit ve yinelenen tire-nokta deseni bulunur.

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

## **Ok Ucu Genişliklerini Karşılaştırın**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) çizginin kalınlığını puan cinsinden ayarlar. Her uçta, ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu ayarlar ve genişlik çizgiye dik olarak boyutunu ayarlar. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) ve [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) her biri [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/)‘dan önceden tanımlanmış bir göreceli boyut alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uçta görülebilir bir ok ucu stili seçin. `None` ile genişlik ayarı o uçta görünür bir etki yapmaz.

Bu örnek, orta uzunlukta üçgen ok uçlarıyla dört adet 6 puan çizgi çizer. Sadece ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucunu geniş bir bitiş ok ucu ile birleştirir.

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

Üstten alta doğru, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar bir sol ok ucunun geniş bir sağ ok ucu ile eşleştiğini gösterir.

![Eşit kalınlıktaki dört yatay çizgi, farklı başlangıç ve bitiş ok ucu genişlikleriyle](arrowhead-widths.png)

## **SSS**

**Bir çizgi hareket ettiğinde şekillere bağlı kalmasını nasıl sağlarım?**  
Bir [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) ve [uçlarını şekillere bağlayın](/slides/tr/python-java/connector/). Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**Bir çizgi tema ayarlarını devraldığında PowerPoint'in gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**  
[effective properties](/slides/tr/python-java/shape-effective-properties/) okuyun. [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) çözülmüş çizgi ayarlarını, etkili dolgu ayarları da dahil olmak üzere döndürür.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**  
Evet. [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) kullanarak [hareketi, yeniden boyutlandırmayı veya ikisini de kilitleyin](/slides/tr/python-java/applying-protection-to-presentation/).