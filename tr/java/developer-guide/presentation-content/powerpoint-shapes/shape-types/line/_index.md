---
title: Java’da Sunumlara Çizgi Şekilleri Ekleyin
linktitle: Çizgi
type: docs
weight: 50
url: /tr/java/line/
aliases:
  - /tr/java/Line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- düz çizgi
- çizgi yapılandır
- çizgi özelleştir
- kesikli stil
- ok ucu
- PowerPoint
- sunum
- Java
- Aspose.Slides
description: "Aspose.Slides for Java ile Java’da PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi genişliğini, kesik desenlerini, renklerini ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for Java, PowerPoint slaytları üzerinde çizgiler çizebilmenizi ve bunları Java’da biçimlendirebilmenizi sağlar. Aşağıdaki örnekler, konumu ve uzunluğu nasıl ayarlanır ve çizgi stili ile ok uçları görünümünü nasıl değiştirir gösteren aynı yatay çizgiyi kullanır.

## **Düz Bir Çizgi Oluştur**

İlk slayta bir çizgi çizmek için [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) metodunu [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) ile kullanın. Çizgi sol kenardan 50 puan, üstten 150 puan uzağa başlar. 300 puan genişlik ve sıfır yükseklik, çizginin yatay olarak sağa uzanmasını sağlar.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ok Şeklinde Çizgi Oluştur**

[ getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) metodunu kullanarak çizgiyi biçimlendirin ve uçlarını bağımsız olarak ayarlayın. Bu örnekte, sol ucu kısa bir oval ve sağ ucu uzun bir üçgen ok ucu gösterir. Bordo renkli çizgi 10 puan genişliğinde, iki ince çizgi arasında kalın bir şerit ve tekrarlayan tire‑nokta desenine sahiptir.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ok Ucu Genişliklerini Karşılaştır**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) metodu, çizginin kalınlığını puan cinsinden ayarlar. Her iki uçta da ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu, genişlik ise çizgiye dik genişliğini ayarlar. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) ve [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) metodları, [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) sınıfından önceden tanımlı göreceli boyutları alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uçta görünür bir ok ucu stili seçin. `None` seçildiğinde, genişlik ayarı o uçta görünür bir etki yaratmaz.

Bu örnek, orta uzunlukta üçgen ok uçlarıyla dört 6 puanlık çizgi çizer. Sadece ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucu ile geniş bir bitiş ok ucunu birleştirir.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Üstten alta, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar sol ok ucu ile geniş sağ ok ucunu gösterir.

![Eşit kalınlıkta dört yatay çizgi, farklı başlangıç ve bitiş ok ucu genişlikleriyle](arrowhead-widths.png)

## **SSS**

**Bir çizginin şekiller taşındığında onlara bağlı kalmasını nasıl sağlayabilirim?**

Bir [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) kullanın ve [uçlarını şekillere bağla](/slides/tr/java/connector/). Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**Bir çizgi tema ayarlarını devraldığında PowerPoint'in gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**

[etkin özellikler](/slides/tr/java/shape-effective-properties/) okuyun. [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) size çözümlenmiş çizgi ayarlarını, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) ise çözümlenmiş dolgu ayarlarını verir.

**Kullanıcıların bir çizgiyi taşımasını veya yeniden boyutlandırmasını önleyebilir miyim?**

Evet. [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) metodunu kullanarak [taşıma, yeniden boyutlandırma veya her ikisini de kilitle](/slides/tr/java/applying-protection-to-presentation/).