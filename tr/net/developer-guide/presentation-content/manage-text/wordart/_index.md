---
title: ".NET'te WordArt Efektlerini Oluşturma ve Uygulama"
linktitle: WordArt
type: docs
weight: 110
url: /tr/net/wordart/
keywords:
- WordArt
- WordArt oluşturma
- WordArt şablonu
- WordArt efekti
- gölge efekti
- yansıma efekti
- parıltı efekti
- WordArt dönüşümü
- 3B efekti
- dış gölge efekti
- iç gölge efekti
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET içinde WordArt efektlerini oluşturun ve özelleştirin. Bu adım adım kılavuz, geliştiricilerin C#'ta profesyonel metinle sunumları geliştirmesine yardımcı olur."
---
## **Genel Bakış**

WordArt efektleri, metni dolgu, kenarlık, gölge, yansıma, parıltı, dönüşüm ve 3B biçimlendirme ile biçimlendirmenizi sağlar. Bu makale, Microsoft Office yüklü olmadan Aspose.Slides for .NET kullanarak PowerPoint sunumlarında bu efektleri nasıl oluşturup özelleştireceğinizi açıklar.

## **Basit Bir WordArt Şablonu Oluşturun ve Metne Uygulayın**

Aşağıdaki örnekler, metni, yazı tipini, desen doldurmasını ve kenarlığı ayarlayarak basit bir WordArt stili oluşturur.

Her örnek yeni bir sunum oluşturur ve ilk slaytına bir dikdörtgen ekler; herhangi bir girdi dosyasına gerek yoktur. İlk örnek metni "Aspose.Slides" olarak ayarlar. Şekil konumu ve boyutları puan cinsindendir:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;

var portion = textFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
```

Biçimlendirmeyi daha belirgin hale getirmek için yazı tipini 36 puan Arial Black olarak ayarlayın:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;
```

Koyu turuncu ön plan ve beyaz arka planıyla bir [KüçükIzgara](https://reference.aspose.com/slides/net/aspose.slides/patternstyle/) deseni uygulayın, ardından 1 puan genişliğinde siyah bir metin kenarlığı ekleyin:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.FillFormat.FillType = FillType.Pattern;
portion.PortionFormat.FillFormat.PatternFormat.ForeColor.Color = Color.DarkOrange;
portion.PortionFormat.FillFormat.PatternFormat.BackColor.Color = Color.White;
portion.PortionFormat.FillFormat.PatternFormat.PatternStyle = PatternStyle.SmallGrid;

portion.PortionFormat.LineFormat.Width = 1;
portion.PortionFormat.LineFormat.FillFormat.FillType = FillType.Solid;
portion.PortionFormat.LineFormat.FillFormat.SolidFillColor.Color = Color.Black;
```

Ortaya çıkan metin:

![Basit WordArt şablonu](WordArt_template.png)

## **Diğer WordArt Efektlerini Uygulayın**

Aşağıdaki örnekler, metne gölge, yansıma, parıltı, dönüşüm ve 3B efektlerinin nasıl uygulanacağını gösterir.

### **Dış Gölge Efektlerini Uygula**

Dış gölge, metnin arkasına bir gölge yerleştirerek derinlik kazandırır. Rengini, yönünü, uzaklığını, bulanıklık yarıçapını, ölçeğini ve eğimini özelleştirebilirsiniz.

Bu örnek [EnableOuterShadowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enableoutershadoweffect/) çağırır ve 4 puan bulanıklık yarıçapı, 230 derece yön ve 30 puan uzaklıkla siyah bir gölge ayarlar. Ölçek değeri 100 gölgenin boyutunu korur, yatay eğim ise 20 derece eğer. Alfa dönüşümü opaklığını %32 olarak ayarlar:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableOuterShadowEffect();
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.Color = Color.Black;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ScaleVertical = 100;
portion.PortionFormat.EffectFormat.OuterShadowEffect.BlurRadius = 4;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Direction = 230;
portion.PortionFormat.EffectFormat.OuterShadowEffect.Distance = 30;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewHorizontal = 20;
portion.PortionFormat.EffectFormat.OuterShadowEffect.SkewVertical = 0;
portion.PortionFormat.EffectFormat.OuterShadowEffect.ShadowColor.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.32f);
```

Ortaya çıkan metin:

![Dış Gölge etkisi](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- Dış ve önceden ayarlanmış gölgeler birlikte kullanıldığında, yalnızca dış gölge uygulanır.
- Dış ve iç gölgeler aynı anda kullanılırsa, ortaya çıkan efekt PowerPoint sürümüne bağlıdır. Örneğin, PowerPoint 2013'te efekt iki katına çıkar, PowerPoint 2007'de ise yalnızca dış gölge uygulanır.
{{% /alert %}}

### **Yansıma Efektlerini Uygula**

Yansıma, metnin bir ayna kopyasını oluşturur. Görünümünü kontrol etmek için konumunu, ölçeğini, bulanıklığını ve opaklığını ayarlayın.

Bu örnek [EnableReflectionEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablereflectioneffect/) çağırır ve yansımayı -100% ölçekle dikey olarak ters çevirir. 0,5 puan bulanıklık yarıçapı ve 4,72 puan uzaklık kullanır. Opaklık, yansıma boyunca konumlar 0% ile 60% arasında %60'tan %0,9'a düşer:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableReflectionEffect();
portion.PortionFormat.EffectFormat.ReflectionEffect.BlurRadius = 0.5;
portion.PortionFormat.EffectFormat.ReflectionEffect.Distance = 4.72;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartPosAlpha = 0f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndPosAlpha = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.Direction = 90;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleHorizontal = 100;
portion.PortionFormat.EffectFormat.ReflectionEffect.ScaleVertical = -100;
portion.PortionFormat.EffectFormat.ReflectionEffect.StartReflectionOpacity = 60f;
portion.PortionFormat.EffectFormat.ReflectionEffect.EndReflectionOpacity = 0.9f;
portion.PortionFormat.EffectFormat.ReflectionEffect.RectangleAlign = RectangleAlignment.BottomLeft;
```

Ortaya çıkan metin:

![Yansıma etkisi](reflection_effect.png)

Degrade konumları, opaklık değerleri ve solma açıları için görsel karşılaştırma görmek isterseniz, [Yansıma Solmasını Kontrol Et](/slides/tr/net/shape-effect/#control-the-reflection-fade) sayfasına bakın.

### **Parıltı Efektlerini Uygula**

Parıltı, metnin etrafına yumuşak renkli bir kenarlık ekler. Etkiyi kontrol etmek için rengini, opaklığını ve yarıçapını ayarlayın.

Bu örnek [EnableGlowEffect](https://reference.aspose.com/slides/net/aspose.slides/effectformat/enablegloweffect/) çağırır ve %54 opaklıkta ve 7 puan yarıçapta kırmızı bir parıltı uygular:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var portion = autoShape.TextFrame.Paragraphs[0].Portions[0];
portion.Text = "Aspose.Slides";
portion.PortionFormat.LatinFont = new FontData("Arial Black");
portion.PortionFormat.FontHeight = 36;

portion.PortionFormat.EffectFormat.EnableGlowEffect();
portion.PortionFormat.EffectFormat.GlowEffect.Color.Color = System.Drawing.Color.Red;
portion.PortionFormat.EffectFormat.GlowEffect.Color.ColorTransform.Add(ColorTransformOperation.SetAlpha, 0.54f);
portion.PortionFormat.EffectFormat.GlowEffect.Radius = 7;
```

Ortaya çıkan metin:

![Parıltı etkisi](glow_effect.png)

### **WordArt Dönüşümlerini Uygula**

WordArt dönüşümleri, bir metin bloğunu bükebilir, uzatabilir veya şekillendirebilir.

Tam metin çerçevesini yukarı doğru kavislemek için [Transform](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/transform/)'ı [ArchUpPour](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) olarak ayarlayın:

```cs
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";
textFrame.TextFrameFormat.Transform = TextShapeType.ArchUpPour;
```

Ortaya çıkan metin:

![WordArt dönüşümü](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for .NET, önceden tanımlanmış bir dizi [dönüşüm türü](https://reference.aspose.com/slides/net/aspose.slides/textshapetype/) sağlar.
{{% /alert %}}

### **Şekillere ve Metne 3B Efektler Uygula**

Bir şekle veya metnine 3B efektler uygulayabilirsiniz. Kirişler, ekstrüzyon, ışıklandırma ve kamera ayarları ortaya çıkan görünümü kontrol eder.

Aşağıdaki örnek, dikdörtgene dairesel kirişler, turuncu ekstrüzyon ve koyu kırmızı bir kontur eklemek için [ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/threedformat/) kullanır. Kiriş boyutları, ekstrüzyon yüksekliği, kontur genişliği ve derinlik puan cinsindendir. Plastik bir malzeme, Z ekseni etrafında 40 derece döndürülmüş dengeli aydınlatma ve perspektif kamera görünümünü tanımlar:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
autoShape.TextFrame.Text = "Aspose.Slides";

autoShape.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelBottom.Height = 10.5;
autoShape.ThreeDFormat.BevelBottom.Width = 10.5;

autoShape.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
autoShape.ThreeDFormat.BevelTop.Height = 12.5;
autoShape.ThreeDFormat.BevelTop.Width = 11;

autoShape.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
autoShape.ThreeDFormat.ExtrusionHeight = 6;

autoShape.ThreeDFormat.ContourColor.Color = Color.DarkRed;
autoShape.ThreeDFormat.ContourWidth = 1.5;

autoShape.ThreeDFormat.Depth = 3;

autoShape.ThreeDFormat.Material = MaterialPresetType.Plastic;

autoShape.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
autoShape.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
autoShape.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

autoShape.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

Ortaya çıkan şekil:

![Şekil 3B efekti](shape_3D_effect.png)

Bu örnek, metne benzer 3B biçimlendirmeyi [TextFrameFormat.ThreeDFormat](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/threedformat/) aracılığıyla uygular. Daha küçük kirişler harf kenarlarını şekillendirirken, ekstrüzyon ve ışıklandırma metne derinlik kazandırır:

```cs
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var autoShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
var textFrame = autoShape.TextFrame;
textFrame.Text = "Aspose.Slides";

textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Height = 3.5;
textFrame.TextFrameFormat.ThreeDFormat.BevelBottom.Width = 3.5;

textFrame.TextFrameFormat.ThreeDFormat.BevelTop.BevelType = BevelPresetType.Circle;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Height = 4;
textFrame.TextFrameFormat.ThreeDFormat.BevelTop.Width = 4;

textFrame.TextFrameFormat.ThreeDFormat.ExtrusionColor.Color = Color.Orange;
textFrame.TextFrameFormat.ThreeDFormat.ExtrusionHeight = 6;

textFrame.TextFrameFormat.ThreeDFormat.ContourColor.Color = Color.DarkRed;
textFrame.TextFrameFormat.ThreeDFormat.ContourWidth = 1.5;

textFrame.TextFrameFormat.ThreeDFormat.Depth = 3;

textFrame.TextFrameFormat.ThreeDFormat.Material = MaterialPresetType.Plastic;

textFrame.TextFrameFormat.ThreeDFormat.LightRig.Direction = LightingDirection.Top;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.LightType = LightRigPresetType.Balanced;
textFrame.TextFrameFormat.ThreeDFormat.LightRig.SetRotation(0, 0, 40);

textFrame.TextFrameFormat.ThreeDFormat.Camera.CameraType = CameraPresetType.PerspectiveContrastingRightFacing;
```

Ortaya çıkan metin:

![Metin 3B efekti](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
Metne veya şekillerine 3B efektlerin uygulanması—ve bu efektler arasındaki etkileşim—belirli kurallara tabidir. Hem metni hem de onu içeren şekli içeren bir sahneyi düşünün. 3B efekt, nesnenin 3B temsili ve yerleştirildiği sahneyi içerir.

- Hem şekil hem de metin için bir sahne ayarlanmışsa, şeklin sahnesi öncelikli olur ve metnin sahnesi yok sayılır.
- Şeklin kendi sahnesi yok ama bir 3B temsili varsa, metnin sahnesi kullanılır.
- Şeklin hiç 3B efekti yoksa, düz olarak kabul edilir ve 3B efekt yalnızca metne uygulanır.

Bu davranışlar, [ThreeDFormat.LightRig](https://reference.aspose.com/slides/net/aspose.slides/threedformat/lightrig/) ve [ThreeDFormat.Camera](https://reference.aspose.com/slides/net/aspose.slides/threedformat/camera/) özellikleriyle ilgilidir.
{{% /alert %}}

Metni düz ve okunabilir tutarken şeklin 3B biçimlendirmesini korumak için, her iki ayarın karşılaştırması ve tam bir C# örneği için [3B Şekilde Metni Düz Tut](/slides/tr/net/3d-presentation/) sayfasına bakın.

## **SSS**

**Farklı yazı tipleri veya betiklerle (ör. Arapça, Çince) WordArt efektleri kullanabilir miyim?**

Evet, Aspose.Slides for .NET Unicode desteği sağlar ve tüm başlıca yazı tipleri ve betiklerle çalışır. Gölge, dolgu ve kenarlık gibi WordArt efektleri dili ne olursa olsun uygulanabilir, ancak yazı tipi bulunabilirliği ve renderleme sistem yazı tiplerine bağlı olabilir.

**Slide master (ana slayt) öğelerine WordArt efektleri uygulayabilir miyim?**

Evet, başlık yer tutucuları, altbilgiler veya arka plan metni dahil olmak üzere ana slayd üzerindeki şekillere WordArt efektleri uygulayabilirsiniz. Ana düzen üzerinde yapılan değişiklikler, ilişkili tüm slaytlara yansıtılır.

**WordArt efektleri sunum dosya boyutunu etkiler mi?**

Biraz. Gölge, parıltı ve degrade dolgular gibi WordArt efektleri, ek biçimlendirme meta verileri nedeniyle dosya boyutunu hafifçe artırabilir, ancak fark genellikle ihmal edilebilir.

**Sunumu kaydetmeden WordArt efektlerinin sonucunu önizleyebilir miyim?**

Evet, WordArt içeren slaytları [ISlide.GetImage](https://reference.aspose.com/slides/net/aspose.slides/islide/getimage/) kullanarak görüntülere (ör. PNG, JPEG) renderleyebilir veya tek tek şekilleri [IShape.GetImage](https://reference.aspose.com/slides/net/aspose.slides/ishape/getimage/) ile renderleyebilirsiniz. Bu sayede tam sunumu kaydetmeden veya dışa aktarmadan önce sonucu bellek içinde ya da ekranda önizleyebilirsiniz.