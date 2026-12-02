---
title: Android'de Sunumlara Çizgi Şekilleri Ekle
linktitle: Çizgi
type: docs
weight: 50
url: /tr/androidjava/line/
aliases:
  - /tr/androidjava/Line/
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
- Android
- Java
- Aspose.Slides
description: "Android'de Aspose.Slides for Android via Java kullanarak PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi kalınlığını, çizgi desenlerini, renkleri ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for Android via Java, Java'da PowerPoint slaytlarına çizgi çizmenizi ve formatlamanızı sağlar. Aşağıdaki örnekler, konumu ve uzunluğunun nasıl ayarlandığını ve çizgi kalınlığı ile ok uçlarının görünümünü nasıl değiştirdiğini göstermek için aynı yatay çizgiyi kullanır.

## **Düz Çizgi Oluşturma**

İlk slayta bir çizgi çizmek için [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) ile [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) kullanın. Çizgi, sol kenardan 50 nokta ve üstten 150 nokta uzaklıkta başlar. 300 nokta genişlik ve sıfır yükseklik, çizginin yatay olarak sağa uzanmasını sağlar.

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

## **Ok Şeklinde Çizgi Oluşturma**

Çizgiyi biçimlendirmek ve uç noktalarını bağımsız olarak ayarlamak için [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) kullanın. Bu örnekte, sol ucu kısa bir oval, sağ ucu ise uzun bir üçgen ok ucu işaret eder. Kestane rengi çizgi 10 nokta kalınlığındadır; iki ince şerit arasındaki kalın şerit ve tekrar eden tire-nokta deseni vardır.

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

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) çizginin kalınlığını nokta cinsinden ayarlar. Her uçta, ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu, genişlik ise çizgiye dik olarak boyutunu ayarlar. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) ve [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) her ikisi de [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/) içinden önceden tanımlı bir göreceli boyut alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uçta görünür bir ok ucu stili seçin. `None` ile genişlik ayarı o uçta görünür bir etki yapmaz.

Bu örnek, orta uzunlukta üçgen ok uçlarıyla dört adet 6 noktalık çizgi çizer. Sadece ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucunu geniş bir bitiş ok ucu ile birleştirir.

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

Yukarıdan aşağıya doğru, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar bir sol ok ucunun geniş bir sağ ok ucu ile eşleştirildiğini gösterir.

![Dört eşit kalınlıkta yatay çizgi, farklı başlangıç ve bitiş ok ucu genişlikleri](arrowhead-widths.png)

## **SSS**

**Bir çizginin şekiller hareket ettiğinde onlara bağlı kalmasını nasıl sağlarım?**

Bir [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) ve uç noktalarını şekillere [bağlayın](/slides/tr/androidjava/connector/). Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**Bir çizgi tema ayarlarını devraldığında PowerPoint'in gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**

Etkin özellikleri [etkin özellikler](/slides/tr/androidjava/shape-effective-properties/) okuyun. [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) çözülmüş çizgi kalınlığı ayarlarını, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) ise çözülmüş dolgu ayarlarını sağlar.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**

Evet. [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) kullanarak hareketi, yeniden boyutlandırmayı veya her ikisini kilitleyin [hareketi, yeniden boyutlandırmayı veya ikisini kilitleyin](/slides/tr/androidjava/applying-protection-to-presentation/).