---
title: JavaScript'te Sunumlara Çizgi Şekilleri Ekleyin
linktitle: Çizgi
type: docs
weight: 50
url: /tr/nodejs-java/line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- düz çizgi
- çizgi yapılandır
- çizgiyi özelleştir
- çizgi stili
- ok ucu
- PowerPoint
- sunum
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java ile JavaScript'te PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi kalınlığı, tire desenleri, renkler ve ok uçları özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for Node.js via Java, PowerPoint slaytları üzerine çizgiler çizebilir ve bunları JavaScript içinde biçimlendirebilmenizi sağlar. Aşağıdaki örnekler, aynı yatay çizgiyi konumu ve uzunluğunun nasıl ayarlandığını ve kenar çizgisi ile ok uçlarının görünümünü nasıl değiştirdiğini göstermek için kullanır.

## **Düz Bir Çizgi Oluştur**

İlk slaytta bir çizgi çizmek için [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) ile [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) kullanın. Çizgi, sol kenardan 50 puan ve üstten 150 puan uzaklıkta başlar. 300 puan genişlik ve sıfır yükseklik, çizgiyi yatay olarak sağa uzatır.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ok Şeklinde Çizgi Oluştur**

[getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) kullanarak çizgiyi biçimlendirin ve uç noktalarını bağımsız olarak ayarlayın. Bu örnekte, sol ucu kısa bir oval işaretler ve uzun bir üçgen ok ucu sağa doğru gösterir. Kestane renkli kenar çizgisi 10 puan genişliğindedir; iki ince şeridin arasına kalın bir şerit ve tekrarlanan tire‑nokta deseni eklenir.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ok Ucu Genişliklerini Karşılaştır**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) çizginin kalınlığını puan cinsinden ayarlar. Her iki uçta da ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu, genişlik ise çizgiye enine boyutunu ayarlar. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) ve [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) her biri [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/) üzerinden önceden tanımlanmış bir göreli boyut alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uçta görünür bir ok ucu stili seçin. `None` ile, genişlik ayarı o uçta görünür bir etki yapmaz.

Bu örnek, orta uzunlukta üçgen ok uçlarıyla dört adet 6 puanlık çizgi çizer. Yalnızca ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucunu geniş bir bitiş ok ucu ile birleştirir.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Yukarıdan aşağıya doğru, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar bir sol ok ucunun geniş bir sağ ok ucu ile eşleştiğini gösterir.

![Farklı başlangıç ve bitiş ok ucu genişliklerine sahip eşit kalınlıkta dört yatay çizgi](arrowhead-widths.png)

## **SSS**

**Bir çizginin, şekiller hareket ettiğinde şekillere bağlı kalmasını nasıl sağlayabilirim?**  
Bir [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) kullanın ve [uçlarını şekillere bağlayın](/slides/tr/nodejs-java/connector/). Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**Bir çizgi tema ayarlarını devraldığında PowerPoint'in gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**  
[etkin özellikleri](/slides/tr/nodejs-java/shape-effective-properties/) okuyun. [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) size çözümlenmiş kenar çizgisi ayarlarını verir ve `LineFillFormatEffectiveData` size çözümlenmiş dolgu ayarlarını verir.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**  
Evet. [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) kullanarak [hareketi, yeniden boyutlandırmayı veya ikisini de kilitle](/slides/tr/nodejs-java/applying-protection-to-presentation/).