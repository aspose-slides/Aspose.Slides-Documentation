---
title: Python'da Sunumlara Çizgi Şekilleri Ekleyin
linktitle: Çizgi
type: docs
weight: 50
url: /tr/python-net/line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- düz çizgi
- çizgi yapılandır
- çizgi özelleştir
- kesik stil
- ok ucu
- PowerPoint
- sunum
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET ile Python'da PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi kalınlığı, kesik desenleri, renkler ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for Python via .NET, PowerPoint slaytlarında çizgiler çizmenizi ve bunları Python'da biçimlendirmenizi sağlar. Aşağıdaki örnekler, konumu ve uzunluğu nasıl ayarlandığını ve çizgi kalınlığı ile ok başlarının görünümünü nasıl değiştirdiğini göstermek için aynı yatay çizgiyi kullanır.

## **Düz Bir Çizgi Oluştur**

İlk slayta bir çizgi çizmek için [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) ile [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) kullanın. Çizgi, sol kenardan 50 puan ve üstten 150 puan uzaklıkta başlar. 300 puan genişlik ve sıfır yükseklik, çizginin yatay olarak sağa uzanmasını sağlar.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Ok Şeklinde Bir Çizgi Oluştur**

Çizgiyi biçimlendirmek ve uç noktalarını bağımsız olarak ayarlamak için [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) kullanın. Bu örnekte, sol ucu kısa bir oval işaretler ve sağa uzun bir üçgen ok ucu işaret eder. Kestane rengi çizgi kalınlığı 10 puan olup, iki ince şeridin arasında kalın bir şerit ve tekrarlayan tire‑nokta deseni vardır.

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

## **Ok Ucu Genişliklerini Karşılaştır**

`[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/)` çizginin kalınlığını puan cinsinden ayarlar. Her uçta, ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu ayarlar ve genişlik çizgiye dik olarak boyutunu ayarlar. `[begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/)` ve `[end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/)` her biri [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/) içinden önceden tanımlı bir göreceli boyut alır: `NARROW`, `MEDIUM` veya `WIDE`. Biçimlendirmek istediğiniz her uçta görünür bir ok ucu stili seçin. `NONE` ile, genişlik ayarı o uçta görünür bir etkiye sahip değildir.

Bu örnek, orta uzunlukta üçgen ok uçlarıyla dört adet 6 puanlık çizgi çizer. Yalnızca ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucunu geniş bir bitiş ok ucu ile birleştirir.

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

Yukarıdan aşağıya doğru, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar bir sol ok ucu ile geniş bir sağ ok ucunu gösterir.

![Farklı başlangıç ve bitiş ok ucu genişliklerine sahip eşit kalınlıkta dört yatay çizgi](arrowhead-widths.png)

## **SSS**

**Bir çizginin, şekiller hareket ettiğinde onlara bağlı kalmasını nasıl sağlayabilirim?**

Bir [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) ve [uç noktalarını şekillere bağlayın](/slides/tr/python-net/connector/) kullanın. Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**Bir çizgi tema ayarlarını devraldığında PowerPoint'in gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**

Etkin özellikleri okuyun: [effective properties](/slides/tr/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) size çözümlenmiş çizgi ayarlarını verir ve [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) size çözümlenmiş dolgu ayarlarını verir.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**

Evet. [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) kullanarak [hareketi, yeniden boyutlandırmayı veya her ikisini kilitle](/slides/tr/python-net/applying-protection-to-presentation/).