---
title: .NET'te Sunumlarda Şekil Efektleri Uygula
linktitle: Şekil Efekti
type: docs
weight: 30
url: /tr/net/shape-effect/
keywords:
- şekil efekti
- gölge efekti
- yansıtma efekti
- parıltı efekti
- yumuşak kenarlar efekti
- efekt formatı
- PowerPoint
- sunum
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET kullanarak gelişmiş şekil efektleri ile PPT ve PPTX dosyalarınızı dönüştürün—saniyeler içinde çarpıcı, profesyonel slaytlar oluşturun."
---
## **Giriş**

PowerPoint'teki efektler bir şekli öne çıkarmak için kullanılabilir, ancak bunlar [doldurulmalar](/slides/tr/net/shape-formatting/#gradient-fill) veya kenarlıklardan farklıdır. PowerPoint efektlerini kullanarak bir şeklin üzerinde ikna edici yansımalar oluşturabilir, bir şeklin parıltısını yayabilir vb. işlemleri yapabilirsiniz.

![Şekil efekti](shape-effect.png)

PowerPoint, şekillere uygulanabilen altı efekt sağlar. Bir şekle bir veya daha fazla efekt uygulayabilirsiniz.

Bazı efekt kombinasyonları diğerlerinden daha iyi görünür. Bu nedenle PowerPoint, **Preset** altında seçenekler sunar. Preset seçenekleri, iki veya daha fazla efektin bilinen güzel bir kombinasyonudur. Böylece bir preset seçerek farklı efektleri deneme veya birleştirme zahmetine girmeden güzel bir kombinasyon elde edersiniz.

Aspose.Slides, [EffectFormat](https://reference.aspose.com/slides/net/aspose.slides/effectformat/) sınıfı altında bulunan özellik ve yöntemlerle PowerPoint sunumlarındaki şekillere aynı efektleri uygulamanıza olanak tanır.

## **Bir Gölge Efekti Uygula**

Aspose.Slides for .NET, şekiller için dış ve iç gölgeleri destekler. Renk, yön, mesafe ve bulanıklık yarıçapını sunumunuzun tasarımına göre özelleştirebilirsiniz.

### **Dış Gölge Uygula**

Dış gölgeyi, bir kartın veya panelin slayt arka planına karşı öne çıkmasını sağlamak için kullanın. Gölge, şeklin kenarlarının ötesine uzanır ve şeklin slayt üzerinde yükselmiş izlenimini oluşturur. Renk, yön, mesafe ve bulanıklık yarıçapını şablonunuzun aydınlatma ve stiline uygun şekilde ayarlayın.

Bu C# kodu, bir dikdörtgene [dış gölge efektini](https://reference.aspose.com/slides/net/aspose.slides/effectformat/outershadoweffect/) uygulamayı gösterir:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableOuterShadowEffect();
shape.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.DarkGray;
shape.EffectFormat.OuterShadowEffect.Distance = 10;
shape.EffectFormat.OuterShadowEffect.Direction = 45;

presentation.Save("shadow_effect.pptx", SaveFormat.Pptx);
```

![Gölge efekti](shadow_effect.png)

#### **Bir Şekil Dönerken Gölge Yönünü Kontrol Et**

Varsayılan olarak, [RotateShadowWithShape](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/rotateshadowwithshape/) `true` olur, bu yüzden gölge şekil ile birlikte döner. Farklı döndürmelere sahip şekillerin aynı yönden aydınlatılmış görünmesini sağlamak için bu özelliği `false` olarak ayarlayın ve gölgelerine aynı [Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ioutershadow/direction/) değerini verin.

Örnek, sağa kaydırılmış gri gölgeli iki ok oluşturur (`Direction = 0`). Ardından slaytı çoğaltır ve her iki oku da saat yönünde 90° döndürür.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var before = presentation.Slides[0];

var left = before.Shapes.AddAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
left.FillFormat.FillType = FillType.Solid;
left.FillFormat.SolidFillColor.Color = Color.SteelBlue;
left.LineFormat.FillFormat.FillType = FillType.NoFill;

left.EffectFormat.EnableOuterShadowEffect();
var shadow = left.EffectFormat.OuterShadowEffect;
shadow.ShadowColor.Color = Color.Gray;
shadow.Direction = 0;
shadow.Distance = 42;
shadow.BlurRadius = 0;
shadow.RotateShadowWithShape = true;

var right = before.Shapes.AddClone(left);
right.X = 395;
right.EffectFormat.OuterShadowEffect.RotateShadowWithShape = false;

var after = presentation.Slides.AddClone(before);
foreach (var arrow in after.Shapes)
    arrow.Rotation = 90;

presentation.Save("arrow_shadows.pptx", SaveFormat.Pptx);
```

İkinci slaytta, sol ok gölgesini aşağıya, sağ ok gölgesini ise hâlâ sağa atar. Ayarlanmış yön her iki gölge için de 0° olarak kalır.

![90° döndürmeden önce ve sonrasında PowerPoint renderı. Her iki gölge de sağda başlar. Döndürmeden sonra, gölge sol okun altına ve sağ okun sağına kalır.](arrow-shadow-rotation.png)

### **İç Gölge Uygula**

Bir şablonun görsel stilini yeniden üretirken, bir kartın veya panelin gömülü bir görünüm kazanmasını sağlamak için iç gölgeyi kullanın. Dış gölge şeklin dışına uzanır ve yükselmiş görünürken, iç gölge kenarların içini gölgeler.

[EnableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableinnershadoweffect/) çağırın, ardından [InnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/innershadoweffect/) ayarlayın. Daha büyük değerler daha yumuşak kenarlar üretir.

Bu C# örneği, açık mavi bir kart oluşturur, koyu gri bir iç gölge ekler ve bir PPTX dosyası olarak kaydeder:

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.LightBlue;
shape.LineFormat.FillFormat.FillType = FillType.NoFill;

shape.EffectFormat.EnableInnerShadowEffect();
var shadow = shape.EffectFormat.InnerShadowEffect;
shadow.ShadowColor.Color = Color.DimGray;
shadow.Direction = 225;
shadow.Distance = 7;
shadow.BlurRadius = 6;

presentation.Save("inner_shadow_effect.pptx", SaveFormat.Pptx);
```

![İç gölgeli açık mavi dikdörtgen](inner_shadow_effect.png)

İç gölgeyi kaldırmak için, şeklin effect formatı üzerinde [DisableInnerShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/disableinnershadoweffect/) çağırın.

### **Bir Preset Gölgeyi Uygula, Değiştir ve Kaldır**

[EnablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablepresetshadoweffect/) çağırın ve [Preset](https://reference.aspose.com/slides/net/aspose.slides.effects/ipresetshadow/preset/) değerini adlandırılmış bir [PresetShadowType](https://reference.aspose.com/slides/net/aspose.slides/presetshadowtype/) olarak ayarlayın. Stilleri değiştirmek için aynı şekil üzerinde preset'i değiştirin. Gölgeyi kaldırmak, doldurma ve kenarlığı koruyarak [DisablePresetShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablepresetshadoweffect/) çağırın.

Bu örnek, her aşamada dikdörtgenin bir kopyasını tutar. İki gölge de 10 puan kaydırılmıştır. 225° yönü ilk gölgeyi dikdörtgenin sol üstüne, 45° yönü ise ikinci gölgeyi sağ alta yerleştirir.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(800, 120, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var shape = shapes.AddAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.SteelBlue;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.TextFrame.Text = "No shadow";
shape.TextFrame.Paragraphs[0].ParagraphFormat.DefaultPortionFormat.FontHeight = 14;
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.EnablePresetShadowEffect();
var shadow = shape.EffectFormat.PresetShadowEffect;
shadow.Preset = PresetShadowType.TopLeftDropShadow;
shadow.Distance = 10;
shadow.Direction = 225;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shadow.Preset = PresetShadowType.BottomRightDropShadow;
shadow.Direction = 45;
shape.TextFrame.Text = shadow.Preset.ToString();
shapes.AddClone(shape);

shape.X += 200;
shape.EffectFormat.DisablePresetShadowEffect();
shape.TextFrame.Text = "No shadow";

presentation.Save("preset_shadows.pptx", SaveFormat.Pptx);
```

| Orijinal | İlk preset | İkinci preset | Kaldırma sonrası |
| :---: | :---: | :---: | :---: |
| ![Gölge yok](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![Kaldırma sonrası gölge yok](preset_shadow_removed.png) |

## **Bir Yansıtma Efekti Uygula**

Aspose.Slides for .NET'te bir yansıtma efekti uygulamak için şekillere ayna benzeri bir yansıma ekleyebilir, mesafe, şeffaflık ve boyut gibi parametreleri ayarlayabilirsiniz. Bu efekt, şekillere daha cilalı ve sofistike bir görünüm kazandırarak sunumlarınızın estetiğini artırır. Basit kodla kolayca uygulanabilir ve birden çok öğeye tutarlı bir tasarım sağlamak için hızlı uygulama imkanı verir.

Bu C# kodu, bir şekle [yansıtma efektini](https://reference.aspose.com/slides/net/aspose.slides/effectformat/reflectioneffect/) uygulamayı gösterir:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableReflectionEffect();
shape.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.Bottom;
shape.EffectFormat.ReflectionEffect.Direction = 90;
shape.EffectFormat.ReflectionEffect.Distance = 40;
shape.EffectFormat.ReflectionEffect.BlurRadius = 2;

presentation.Save("reflection_effect.pptx", SaveFormat.Pptx);
```

![Yansıtma efekti](reflection_effect.png)

### **Yansıtma Solmasını Kontrol Et**

[StartPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startposalpha/) ve [EndPosAlpha](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endposalpha/) solmanın nerede başlayıp bittiğini, gradyan üzerindeki mesafenin yüzdesi olarak belirler. [StartReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/startreflectionopacity/) ve [EndReflectionOpacity](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/endreflectionopacity/) bu konumlardaki yansıtmanın ne kadar opak olduğunu tanımlar. Örneğin, konumlar %0 ve %50, opaklıklar %80 ve %0 olduğunda, yansıma %80 opaklıkta başlar ve gradyanın yarısında tamamen şeffaf olur.

[Direction](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/direction/) yansımanın şekilden ne açıyla offset edildiğini ayarlar. [FadeDirection](https://reference.aspose.com/slides/net/aspose.slides.effects/ireflection/fadedirection/) ise opaklığın hangi açıyla değişeceğini belirler. Örnek, beş yansımayı dikdörtgenlerin altında konumlandırır ve ölçek, mesafe ve bulanıklığı aynı tutar.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var settings = new (int StartPos, int EndPos, int StartOpacity, int EndOpacity, int FadeAngle)[]
{
    (0, 100, 80, 0, 90),
    (50, 100, 80, 0, 90),
    (0, 50, 80, 0, 90),
    (0, 100, 50, 25, 90),
    (0, 100, 80, 0, 0)
};

for (int i = 0; i < settings.Length; i++)
{
    var fade = settings[i];
    var x = 16 + 144 * i;
    
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
    shape.EffectFormat.EnableReflectionEffect();
    var reflection = shape.EffectFormat.ReflectionEffect;
    reflection.RectangleAlign = RectangleAlignment.Bottom;
    reflection.Direction = 90;
    reflection.Distance = 6;
    reflection.ScaleHorizontal = 100;
    reflection.ScaleVertical = -100;
    reflection.BlurRadius = 0;
    reflection.StartPosAlpha = fade.StartPos;
    reflection.EndPosAlpha = fade.EndPos;
    reflection.StartReflectionOpacity = fade.StartOpacity;
    reflection.EndReflectionOpacity = fade.EndOpacity;
    reflection.FadeDirection = fade.FadeAngle;
}

presentation.Save("reflection_fade.pptx", SaveFormat.Pptx);
```

![Bir satırda beş etiketli dikdörtgen. İlk dört yansıma aşağı doğru solarken sonuncusu sağa doğru soluyor.](reflection_fade.png)

İllüstrasyon beş ayarı soldan sağa gösterir.

- **Temel.** Opaklık, yansımanın tam yüksekliği boyunca %80'den %0'a düşer.
- **Daha sonraki başlangıç.** Üst yarı %80 opaklıkta kalır. Solma yarıdan aşağıda başlar.
- **Erken bitiş.** Yansıma yarıdan aşağıda %0 opaklığa ulaşır, alt yarıyı şeffaf bırakır.
- **Farklı opaklıklar.** Solma tam yüksekliği kapsar, %50 opaklıkta başlar ve %25'te biter, böylece alt kenar görünür kalır.
- **Yatay solma.** En soldaki temel dikdörtgenle sonuncuyu karşılaştırın. Her iki yansıma da 90° aşağı offset edilmiştir. Solma açısını 90°'den 0°'ye değiştirmek, gradyanı sağa döndürür.

## **Bir Parıltı Efekti Uygula**

Aspose.Slides for .NET'te bir şekle parıltı efekti uygulamak için şekillerin etrafına yumuşak, ışıldayan bir aura ekleyebilir, renk ve boyut gibi özellikleri ayarlayabilirsiniz. Bu efekt, şekilleri öne çıkarmaya yardımcı olur ve sunumunuza çekici, göz alıcı bir görsel öğe ekler. Minimal kodla kolayca uygulanabilir ve slaytlarınızın genel görünümünü iyileştirir.

Bu C# kodu, bir şekle [parıltı efektini](https://reference.aspose.com/slides/net/aspose.slides/effectformat/gloweffect/) uygulamayı gösterir:

```c#
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
shape.EffectFormat.EnableGlowEffect();
shape.EffectFormat.GlowEffect.Color.Color = Color.Magenta;
shape.EffectFormat.GlowEffect.Radius = 15;

presentation.Save("glow_effect.pptx", SaveFormat.Pptx);
```

![Parıltı efekti](glow_effect.png)

## **Yumuşak Kenarlar Efekti Uygula**

Aspose.Slides for .NET'te yumuşak kenarlar efekti uygulayarak bir şeklin kenarları etrafında pürüzsüz, bulanık bir geçiş oluşturabilirsiniz. Bu efekt, daha nazik ve rafine bir görünüm kazandırır; özellikle yumuşak, daha hafif bir görünüm gerektiren tasarımlar için idealdir. Yarıçap gibi parametreleri kolayca ayarlayarak istediğiniz etkiyi çeşitli şekillerde elde edebilirsiniz.

Bu C# kodu, bir şekle [yumuşak kenarları](https://reference.aspose.com/slides/net/aspose.slides/effectformat/softedgeeffect/) uygulamayı gösterir:

```c#
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
shape.EffectFormat.EnableSoftEdgeEffect();
shape.EffectFormat.SoftEdgeEffect.Radius = 8;

presentation.Save("soft_edges_effect.pptx", SaveFormat.Pptx);
```

![Yumuşak kenarlar efekti](soft_edges_effect.png)

## **Bulanıklık Efekti Uygula**

Şekil bulanıklığını kullanarak bir şeklin doldurma ve kenarlığını yumuşatabilir, şekli düzenlenebilir tutabilirsiniz. Şeklin effect formatı üzerinde [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) çağırın. Yarıçap, point cinsindendir (1/72 inç): negatif olmayan bir değer kullanın; daha büyük değerler daha güçlü bulanıklık üretir. Yarıçap sıfır ise görünüm değişmez.

[Grow](https://reference.aspose.com/slides/net/aspose.slides.effects/iblur/grow/) ayarı, efektin görünür sınırlarını kontrol eder. `false` olduğunda bulanıklık orijinal boyanmış sınırlarla, kenarlık dahil, kırpılır. `true` olduğunda bulanıklık bu sınırların ötesine uzanabilir. Hiçbir ayar şeklin konumunu veya boyutlarını değiştirmez.

Aşağıdaki karşılaştırma, aynı doldurma, kenarlık ve şekil boyutlarını tüm satırlarda kullanır. Üst satır `grow = false`; alt satır `grow = true` olur.

![Orijinal dikdörtgen, 5 ve 15 point bulanıklık yarıçaplarıyla, grow kapalı ve açık şekilde karşılaştırması](shape_blur_comparison.png)

Bu C# örneği, turuncu bir dikdörtgen oluşturur, koyu mavi bir kenarlık ekler, 5 point bulanıklık uygular ve ardından aynı şekle tekrar [SetBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/setblureffect/) çağırarak 15 point bulanıklığa yükseltir. Her iki bulanık durumu kaydeder, ardından [DisableBlurEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disableblureffect/) çağırarak bulanık olmadan şekli kaydeder.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.Color = Color.Orange;
shape.LineFormat.FillFormat.FillType = FillType.Solid;
shape.LineFormat.FillFormat.SolidFillColor.Color = Color.DarkBlue;
shape.LineFormat.Width = 8;

shape.EffectFormat.SetBlurEffect(5, false);
presentation.Save("shape_blur_5.pptx", SaveFormat.Pptx);

shape.EffectFormat.SetBlurEffect(15, true);
presentation.Save("shape_blur_15.pptx", SaveFormat.Pptx);

shape.EffectFormat.DisableBlurEffect();
presentation.Save("shape_blur_removed.pptx", SaveFormat.Pptx);
```

Şekil bulanıklığı doldurma ve kenarlığı birlikte etkiler. Yumuşak kenarlar efekti şeklin kenarlarını solarken, gölge bulanıklığı yalnızca gölgeyi yumuşatır. Görüntü dönüşüm efektleri görüntü içeriği üzerinde çalışır; bu örnek, şekli bir görüntüye dönüştürmeden doğrudan şeklin effect formatına bulanıklık uygular.

## **Dolgu Üst Katmanı Uygula**

Bir şeklin [FillFormat](https://reference.aspose.com/slides/net/aspose.slides/ishape/fillformat/) temel doldurmasını tanımlar. İkinci bir doldurma eklemek için [EnableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/enablefilloverlayeffect/) çağırın. [FillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/filloverlayeffect/) içindeki [FillFormat](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/fillformat/) ile üst katman rengini ayarlayın. Bunun [Blend](https://reference.aspose.com/slides/net/aspose.slides.effects/ifilloverlay/blend/) özelliği, iki dolgunun nasıl birleştirileceğini kontrol eden bir [FillBlendMode](https://reference.aspose.com/slides/net/aspose.slides/fillblendmode/) değerini alır.

Örnek, karşılaştırma için orijinal mavi dikdörtgeni korur. Bir kopyasına katı mercan bir üst katman uygular, ardından bir sonraki kopyada yalnızca karışım modunu değiştirir. Son kopyada, [DisableFillOverlayEffect](https://reference.aspose.com/slides/net/aspose.slides/ieffectformat/disablefilloverlayeffect/) üst katmanı kaldırarak temel doldurmayı ortaya çıkarır.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var shapes = presentation.Slides[0].Shapes;

var original = shapes.AddAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
original.FillFormat.FillType = FillType.Solid;
original.FillFormat.SolidFillColor.Color = Color.FromArgb(80, 140, 200);
original.LineFormat.FillFormat.FillType = FillType.NoFill;

var multiply = shapes.AddClone(original);
multiply.X = 170;
multiply.EffectFormat.EnableFillOverlayEffect();
var overlay = multiply.EffectFormat.FillOverlayEffect;
overlay.FillFormat.FillType = FillType.Solid;
overlay.FillFormat.SolidFillColor.Color = Color.FromArgb(200, 100, 80);
overlay.Blend = FillBlendMode.Multiply;

var screen = shapes.AddClone(multiply);
screen.X = 330;
screen.EffectFormat.FillOverlayEffect.Blend = FillBlendMode.Screen;

var removed = shapes.AddClone(multiply);
removed.X = 490;
removed.EffectFormat.DisableFillOverlayEffect();

presentation.Save("fill_overlay.pptx", SaveFormat.Pptx);
```

PowerPoint'te `Multiply` mavi dikdörtgeni karartır ve `Screen` aydınlatır. Üst katman kaldırıldıktan sonra son dikdörtgen orijinaliyle eşleşir.

![PowerPoint'te soldan sağa dört dikdörtgen: orijinal mavi, Multiply ile karartılmış, Screen ile aydınlatılmış ve üst katman kaldırıldıktan sonra tekrar mavi](fill_overlay_comparison.png)

## **SSS**

**Aynı şekle birden fazla efekt uygulayabilir miyim?**

Evet, gölge, yansıtma ve parıltı gibi farklı efektleri tek bir şekle birleştirerek daha dinamik bir görünüm elde edebilirsiniz.

**Hangi şekillere efekt uygulayabilirim?**

Otomatik şekiller, grafikler, tablolar, resimler, SmartArt nesneleri, OLE nesneleri ve daha fazlası dahil olmak üzere çeşitli şekillere efekt uygulayabilirsiniz.

**Gruplandırılmış şekillere efekt uygulayabilir miyim?**

Evet, gruplandırılmış şekillere efekt uygulayabilirsiniz. Efekt, tüm gruba uygulanır.