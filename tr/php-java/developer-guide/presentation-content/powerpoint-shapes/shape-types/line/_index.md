---
title: PHP'de Sunumlara Çizgi Şekilleri Ekleyin
linktitle: Çizgi
type: docs
weight: 50
url: /tr/php-java/line/
aliases:
  - /tr/php-java/Line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- düz çizgi
- çizgiyi yapılandır
- çizgiyi özelleştir
- kesikli stil
- ok ucu
- PowerPoint
- sunum
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java ile PHP'de PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi genişliğini, kesikli desenleri, renkleri ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for PHP via Java, PowerPoint slaytlarına çizgiler çizebilir ve PHP'de biçimlendirebilirsiniz. Aşağıdaki örnekler, konumu ve uzunluğunun nasıl ayarlandığını ve çizgi kalınlığı ile ok uçlarının görünümünü nasıl değiştirdiğini göstermek için aynı yatay çizgiyi kullanır.

## **Düz Bir Çizgi Oluştur**

İlk slayta bir çizgi çizmek için [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) ile [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) kullanın. Çizgi, sol kenardan 50 puan ve üstten 150 puan uzaklıkta başlar. 300 puan genişlik ve sıfır yükseklik, çizginin yatay olarak sağa uzanmasını sağlar.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ok Şeklinde Bir Çizgi Oluştur**

[getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) kullanarak çizgiyi biçimlendirin ve uç noktalarını bağımsız olarak ayarlayın. Bu örnekte, sol ucu kısa bir oval, sağ ucu ise uzun bir üçgen ok ucu işaret eder. Kestane rengi çizgi 10 puan genişliğindedir ve iki ince çizgi arasındaki kalın bir şerit ile tekrarlayan çizgi‑nokta deseni vardır.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ok Ucu Genişliklerini Karşılaştır**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) çizginin kalınlığını puan cinsinden ayarlar. Her uçta, ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu, genişlik ise çizgiye dikey boyutunu ayarlar. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) ve [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) her biri [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/)’dan önceden tanımlı bir göreli boyut alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uç için görünür bir ok ucu stili seçin. `None` ile genişlik ayarı o uçta görünür bir etki yapmaz.

Bu örnek, orta uzunlukta üçgen ok uçlarına sahip dört 6 puanlık çizgi çizer. Yalnızca ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucunu geniş bir bitiş ok ucu ile birleştirir.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Yukarıdan aşağıya, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar bir sol ok ucunu geniş bir sağ ok ucu ile eşleştirilmiş olarak gösterir.

![Eşit kalınlıkta dört yatay çizgi, farklı başlangıç ve bitiş ok ucu genişlikleriyle](arrowhead-widths.png)

## **SSS**

**Bir çizgi, şekiller hareket ettiğinde onlara bağlı kalmasını nasıl sağlayabilirim?**  
Bir [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) ve [bağlantı noktalarını şekillere bağlayın](/slides/tr/php-java/connector/) kullanın. Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**PowerPoint bir çizgi tema ayarlarını devraldığında gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**  
[etkin özellikler](/slides/tr/php-java/shape-effective-properties/) okuyun. Çözülmüş çizgi ayarlarını okumak için çizgi formatında [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) çağırın, ardından çözülmüş dolgu ayarları için dolgu formatını okuyun.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**  
Evet. [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) kullanarak [hareketi, yeniden boyutlandırmayı veya her ikisini kilitle](/slides/tr/php-java/applying-protection-to-presentation/).