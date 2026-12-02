---
title: Sunumlara .NET'te Çizgi Şekilleri Ekle
linktitle: Çizgi
type: docs
weight: 50
url: /tr/net/line/
aliases:
  - /tr/net/Line/
keywords:
- çizgi
- çizgi oluştur
- çizgi ekle
- düz çizgi
- çizgiyi yapılandır
- çizgiyi özelleştir
- kesik çizgi stili
- ok ucu
- PowerPoint
- sunum
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET ile C# kullanarak PowerPoint slaytlarına yatay çizgiler ve oklar ekleyin. Çizgi genişliğini, kesik desenlerini, renkleri ve ok uçlarını özelleştirin."
---
## **Genel Bakış**

Aspose.Slides for .NET, PowerPoint slaytları üzerinde çizgiler çizebilir ve bunları C# ile biçimlendirebilmenizi sağlar. Aşağıdaki örnekler aynı yatay çizgiyi kullanarak konumunun ve uzunluğunun nasıl ayarlandığını ve çizgi kalınlığı ile ok uçlarının görünümünü nasıl değiştirdiğini gösterir.

## **Düz Çizgi Oluştur**

İlk slaytta bir çizgi çizmek için [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) ve [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) kullanın. Çizgi, sol kenardan 50 puan ve üstten 150 puan uzakta başlar. 300 puan genişlik ve sıfır yükseklik, çizginin yatay olarak sağa uzanmasını sağlar.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Ok Şeklinde Çizgi Oluştur**

[LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) kullanarak çizgiyi biçimlendirin ve uç noktalarını bağımsız olarak ayarlayın. Bu örnekte, sol ucu kısa bir oval işaretler ve sağa doğru uzun bir üçgen ok ucu işaret eder. Kestane rengi çizgi 10 puan genişliğinde, iki ince çizgi arasında kalın bir şerit ve tekrarlayan tire‑nokta desenine sahiptir.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Ok Ucu Genişliklerini Karşılaştır**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) çizginin kalınlığını puan cinsinden ayarlar. Her uçta, ok ucu stili şekli belirler, uzunluk çizgi boyunca boyutunu, genişlik ise çizgiye enine boyutunu ayarlar. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) ve [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/) üzerinden önceden tanımlı bir göreceli boyut alır: `Narrow`, `Medium` veya `Wide`. Biçimlendirmek istediğiniz her uçta görülebilir bir ok ucu stili seçin. `None` ile, genişlik ayarı o uçta görünür bir etki yapmaz.

Bu örnek, orta uzunlukta üçgen ok uçlu dört adet 6 puanlık çizgi çizer. Sadece ok ucu genişlikleri değişir. Son çizgi, dar bir başlangıç ok ucunu geniş bir bitiş ok ucu ile birleştirir.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

Yukarıdan aşağıya doğru, PowerPoint iki dar ok ucu, iki orta ok ucu, iki geniş ok ucu ve dar sol ok ucunu geniş sağ ok ucu ile eşleştirilmiş olarak gösterir.

![Farklı başlangıç ve bitiş ok ucu genişliklerine sahip eşit kalınlıkta dört yatay çizgi](arrowhead-widths.png)

## **SSS**

**Bir çizginin, şekiller hareket ettiğinde onlara bağlı kalmasını nasıl sağlayabilirim?**

Bir [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) ve [uçlarını şekillere bağlayın](/slides/tr/net/connector/). Düz bir çizgi, şekiller hareket ettiğinde yerinde kalır.

**PowerPoint'in bir çizgi tema ayarlarını devraldığında gösterdiği çizgi biçimlendirmesini nasıl okuyabilirim?**

[etkili özellikler](/slides/tr/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) size çözülmüş çizgi kalemi ayarlarını, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) ise çözülmüş dolgu ayarlarını sağlar.

**Kullanıcıların bir çizgiyi hareket ettirmesini veya yeniden boyutlandırmasını engelleyebilir miyim?**

Evet. [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) kullanarak [hareketi, yeniden boyutlandırmayı veya her ikisini kilitle](/slides/tr/net/applying-protection-to-presentation/).