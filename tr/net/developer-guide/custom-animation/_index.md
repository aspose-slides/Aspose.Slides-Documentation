---
title: .NET'te Özel Animasyon Davranışlarını Oluşturma ve Değiştirme
linktitle: Özel Animasyon
type: docs
weight: 151
url: /tr/net/custom-animation/
keywords:
- özel animasyon
- animasyon davranışı
- hareket yolu
- PowerPoint
- sunum
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET ile PowerPoint sunumlarında özel animasyon davranışlarını ve düzenlenebilir hareket yollarını oluşturun, inceleyin ve değiştirin."
---
## **Genel Bakış**

Özel animasyon davranışları, bir renk değiştirme, bir şekli döndürme veya düzenlenebilir bir hareket yolu izleme gibi bir animasyon etkisi içindeki bireysel işlemleri kontrol etmenizi sağlar. Bu kılavuz, davranışların nasıl oluşturulup birleştirileceğini, zamanlamalarının nasıl yapılandırılacağını, mevcut animasyonların nasıl inceleneceğini ve değiştirileceğini ve bu özelliklerin bir sunumu kaydedip yeniden açtıktan sonra korunup korunmadığını gösterir.

Önceden tanımlanmış efektler ve tıklama tetikleyicileri için [Şekil Animasyonu](/slides/tr/net/shape-animation/) bölümüne bakın.

## **Animasyon Modelini Anlayın**

Bir animasyon **Zaman Çizelgesi → Sıra → Etki → Davranışlar** şeklinde düzenlenir:

- Slaydın [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) ana sırasını ve etkileşimli sıraları içerir.
- Bir [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) farklı şekillere yönelik etkileri barındırabilir.
- Bir [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) hedef şekli, ön ayarı, alt tipini ve etki zamanlamasını tanımlar.
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) efekti uygulayan işlemleri (renk değiştirme, taşıma, döndürme, özellik ayarlama vb.) içerir.

## **Tek Tek Davranışlar Oluşturun**

Bir etki oluşturmak ve onun [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) koleksiyonuna erişmek için [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) çağırın. Bir ön ayar bu koleksiyonu otomatik olarak doldurabilir. Ön ayarı genişletirken işlemlerini koruyun veya kasıtlı olarak değiştirmek istediğinizde [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) kullanın.

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) aşağıda gösterilen sekiz davranış türünü oluşturur. Hareket, [Bir Hareket Yolu Oluşturun](#build-a-motion-path) bölümünde ele alınır. Her oluşturma örneği tam bir programdır; sonraki düzenleme örnekleri hangi çıktı dosyasını kullandıklarını belirtir.

### **Döndürme**

Bir döndürme oluşturmak için [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) kullanın. [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) açıları derece cinsinden göreli olarak belirtir; [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) ve [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) uç noktaları tanımlar.

Örnek bir Spin etkisi ile başlar, ön ayar işlemlerini tek bir döndürme davranışıyla değiştirir ve bu işleme iki saniyelik bir süre verir. 90 derece göreli açı, şeklin başlangıç yönünden bir çeyrek dönüş anlamına gelir; bu nedenle açık bir başlangıç açısına gerek yoktur.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` bir şekil ve bir döndürme davranışı içerir. Aşağıdaki koleksiyon, zamanlama ve döndürme‑düzenleme örnekleri bu dosyayı kullanır.

### **Ölçek**

[X/Y yüzde] değerleriyle [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) kullanın: [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) ve [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) başlangıç ve bitiş boyutunu, [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) ise göreli değişikliği tanımlar. Burada 100 orijinal boyutu ifade eder.

Örnek iki saniye içinde her iki boyutu da %100’den %125’e büyütür. Yatay ve dikey yüzde değerlerinin eşit olması şeklin orantılarını korur; farklı yüzde değerleri bir boyutu diğerinden daha çok uzatır.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Renk**

[From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) ve [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) doldurma renkleri arasında PowerPoint’in nasıl ara değer alacağını [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/) ile seçin. [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) kırmızı, yeşil ve mavi kanalları ara değerleştirir. HSL ise ton, doygunluk ve açıklık kullanır. HSL için [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) saat yönünde veya saat yönünün tersinde [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) rotayı seçer. Her iki yön de şekil yerinde dururken başlangıç rengine göre bitiş rengine doğru ilerler.

Örnek, üç dikdörtgenin doldurulmasını kırmızıdan maviye animasyonlamak için [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) kullanır. Üçü aynı anda başlar ve altı saniye sürer.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

`color-spaces.pptx` dosyasını PowerPoint’te açın ve **F5** tuşuna basarak slayt gösterisini başlatın. Geçişin ortasındaki doldurma renklerine bakın. RGB dikdörtgeni koyu mor, saat yönünde HSL dikdörtgeni yeşil, saat yönünün tersindeki HSL dikdörtgeni ise parlak magenta üzerinden geçer.

![Üç dikdörtgenin kırmızıdan maviye geçişi; sırasıyla koyu mor, yeşil ve magenta renklerine dönüşür.](color-spaces.gif)

### **Filtre**

Bir silme (wipe) seçmek için [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) kullanın. [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/) ve [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) filtreyi, yönü ve şeklin açığa çıkıp çıkmayacağını belirler.

Bu örnek, sağ‑yön alt tipini kullanarak şekli iki saniyede açığa çıkaran bir silme ayarlar. Filtre ayarları etki içindeki davranışa aittir; bu nedenle ön ayarın orijinal operasyonları kaldırıldıktan sonra yapılandırılır.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Özellik**

Şeffaflığı animasyonlamak için [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) kullanın. [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/) ve [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) değerleri, [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) ve [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/) tarafından yorumlanan dize biçimindedir. Üçünü de rastgele ayarlamak yerine uç noktaları ya da göreli bir kaydırma seçin.

Burada seçilen öznitelik şeffaflık olup, sayısal dizeler %25 şeffaflıktan tam şeffaflığa bir değişimi temsil eder. Lineer ara değerleme bu iki değer arasında kademeli bir değişim tanımlar. Başka bir öznitelik için örneği uyarlarken, o özniteliğe uygun bir değer türü ve uç değerlerini seçin.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Ayarla**

Görünürlüğü [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/) aracılığıyla atamak için [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) kullanın. Bir set davranışı uç noktalar arasında ara değerlemez.

Örnek, görünürlük özniteliğini seçer ve davranış çalıştığında dize `visible` atar. Bu minimal sunumda dikdörtgen zaten görünür olduğundan, atama tek başına belirgin bir görsel değişiklik üretmeyebilir. Bu işlem, şeklin ne zaman gizleneceğini ya da görüneceğini kontrol eden daha büyük bir etkinin parçası olarak faydalıdır.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Komut**

[CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) kullanın ve [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/) ve [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/) yapılandırın. Çalışma dizinine `sample.wav` adlı bir WAV kaydı yerleştirin. Bu örnek, [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) ile kaydı gömer ve ses çerçevesine bir oynatma komutu ekler.

Ses çerçevesi hem etkinin hem de komutun hedefidir. Bu, oynatma isteğini gömülü kayda bağlar; yalnız bir komut dizesi hangi medya nesnesinin kontrol edileceğini belirtmez. Etki, slayt gösterisi sırasında bir tıklamayla başlaması için ayarlanır.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

Kaydetme, komutu `command.pptx` içinde saklar; kaydı oynatmaz. Çalma, komutu ve medya hedefini destekleyen bir slayt gösterisi oynatıcı gerektirir.

## **Davranış Koleksiyonunu Yönetme**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/) ve [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/) yöntemlerini destekler. Bu örnek `rotation.pptx` dosyasını açar, ölçekleme ekler, bunu döndürmeden önce taşır ve döndürmeyi kaldırır. Aynı nesneyi kaldırıp yeniden eklemek, kopya oluşturmadan saklanan konumunu değiştirir.

Düzenleme sırası koleksiyonu döndürme‑ölçeklemeden ölçek‑dönmeye, ardından yalnız ölçeğe değiştirir. İndeksler geçerli koleksiyona göre değerlendirilir; kaldırma, yeniden sıralamadan sonra döndürmenin yeni indeksini kullanır. Son enum, kaydedilecek davranışı onaylar.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

Çıktı `ScaleEffect` olur: yalnız ölçekleme kalır. Koleksiyon sırası tek başına davranışları birbiri ardına zamanlamaz. Tüm işlemleri değiştirmek istediğinizde koleksiyonu temizleyin.

## **Davranış Zamanlamasını Yapılandırma**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/)’den bağımsız olarak [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/) sunar. Etki zamanlaması çevreleyen etkiyi planlarken, davranış zamanlaması içinde bir işlemi tanımlar.

### **Süre, Gecikme, Tekrar ve İvme Ayarlama**

`rotation.pptx` dosyasını açın ve saniye cinsinden [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) ve [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) ayarlayın, ardından [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/) yapılandırın. [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) ve [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) süre içinde kesirlerdir; toplamları en fazla 1 olmalıdır.

Girdi dosyası, döndürme örneğinde oluşturulan dosyadır; ilk davranışın bir döndürme olduğu bilinmektedir. Bu örnek yalnız bu davranışın zamanlamasını değiştirir; 90‑derecelik açı aynı kalır. Açıyı ve zamanlamayı ayrı tutmak, animasyonu yeniden oluşturmak zorunda kalmadan hızı ayarlamayı kolaylaştırır.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

Davranış iki saniyelik bir süre, yarım saniyelik gecikme ve 3 tekrar sayısı kullanır. Süresinin ilk ve son %20’lik kısmı ivme ve yavaşlama için ayrılmıştır.

Diğer tekrar politikaları arasında [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/), ve [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/) bulunur; hepsini aynı anda etkinleştirmek yerine birini seçin. [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) animasyonu ileri geçişten sonra geriye doğru oynatır. İvme ve yavaşlama sürekli değişikliklere uygulanır; kesikli atamalara veya komutlara uygulanmaz.

## **Bir Hareket Yolu Oluşturun**

[CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) ile hareket oluşturun. [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/) ve [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) yüzde tabanlı koordinatları veya kaydırmaları tanımlar. Düzenlenebilir bir rota için bir [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) oluşturun ve bunu [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/) ögesine atayın. [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) yol komutlarını saklar.

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) işlemi seçer:

| Komut | Nokta Sayısı | Anlam |
| --- | --- | --- |
| MoveTo | Bir | Başlangıç konumunu ayarlar. |
| LineTo | Bir | Düz bir segment boyunca uç noktasına taşınır. |
| CurveTo | Üç | İki denetim noktası ve bir uç nokta ile tanımlanan kübik eğriyi izler. |
| CloseLoop | Yok | Başlangıç konumuna geri döner. |
| End | Yok | Yolu sonlandırır. |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) köşe ya da pürüzsüz nokta gibi nokta‑düzenleme özelliklerini tanımlar; komut tipini değiştirmez. Aşağıdaki eğri örneği için bir eğri nokta tipi, düz segmentler için bir köşe nokta tipi kullanın.

Yol koordinatları slayt boyutlarına göre normalleştirilir: X‑de 0.25 kaydırma, slayt genişliğinin dörtte birine eşittir, 0.25 nokta değildir. Pozitif Y aşağı doğru gider. Mutlak komutlar yol koordinat sistemindeki konumu belirtirken, göreli komutlar mevcut konuma göre kaydırma verir. Bu, yolu referans çerçevesi olarak seçen [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/) ve şekil taşındığında yolun nasıl hareket edeceğini kontrol eden [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/)’den ayrı bir kavramdır.

### **Düz Bir Yol Oluşturun**

Başlangıç noktası, tek bir düz segment ve bir bitiş komutu içeren bir hareket davranışı oluşturun. [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) komut tipini, noktalarını, nokta tipini ve göreli‑koordinat bayrağını alır.

Başlangıç komutu (0, 0) konumunu belirler ve çizgi (0.25, 0)’da sona erer; bu, slayt genişliğinin dörtte birine eşit yatay bir kaydırma oluşturur. Bitiş komutunun koordinat noktası yoktur. Yol atandıktan sonra hareket davranışı etkime eklenir ve bu rota dikdörtgene bağlanır.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` üç yol komutu içeren bir hareket davranışı içerir. Aşağıdaki dosya‑düzenleme örnekleri bu yapıyı varsayar.

### **Mutlak ve Göreli Koordinatları Karşılaştırma**

Bu iki yol nesnesi aynı rotayı tanımlar. Mutlak komut (0.3, 0.1)’de sona ererken, göreli komut mevcut konuma (0.1, 0.1) ekler ve (0.2, 0) konumundan başlar.

Her iki yol da aynı konumda başlar. Göreli çizgi için, X ve Y kaydırmalarını mevcut konuma ekleyerek uç noktayı elde edersiniz; mutlak çizgi için ise uç nokta doğrudan okunur. Bayrağı koordinatları dönüştürmeden değiştirirseniz farklı bir rota tarif edersiniz.

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Bu yollardan birini bir hareket davranışına atayarak sunumda kullanabilirsiniz. Son Boolean argüman, bu komut için göreli koordinatların kullanılmasını seçer.

<!-- visual-explanation:custom-animation:start -->
[![Eşdeğer rotalar .2,0 konumunda başlayıp .3,.1’de biter; bir mutlak uç nokta ya da göreli .1,.1 kaydırma kullanılabilir.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Her iki yol komutu da (0.3, 0.1)’de sona erer. Mutlak komut bu uç noktayı belirtir; göreli komut mevcut konuma (0.2, 0) (0.1, 0.1) ekler. Şemalar yol‑koordinat aritmetiğini, ölçülmüş slayt pikselini değil, gösterir.*
<!-- visual-explanation:custom-animation:end -->

### **Bir Çizgiyi Eğriyle Değiştirin**

`motion.pptx` dosyasını açın ve çizgi komutunu bir kübik eğriyle değiştirin. Önce iki denetim noktasını, ardından uç noktayı sağlayın.

Başlangıç konumu önceki komut tarafından belirlenir. İlk iki nokta eğriyi şekillendirirken üçüncü nokta hedefidir; üç ardışık hedef değildir. Komut tipini, nokta‑düzenleme tipini ve nokta dizisini birlikte güncellemek, segmentin yeni geometrisiyle tutarlı kalmasını sağlar.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

`curve.pptx` içindeki yol hâlâ üç komut içerir; orta komut artık bir eğri tanımlar.

## **Kaydedilmiş Bir Yolu İnceleme ve Düzenleme**

Her [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/) ve [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/) sunar. Aşağıdaki örnekler `motion.pptx` içindeki bilinen üç‑komutluk yolu kullanır. Rastgele bir giriş için, düzenlemeden önce etkileri ve nokta sayılarını kontrol edip komut tiplerini doğrulayın.

### **Komutları ve Koordinatları Okuma**

Yolu değiştirmeden okuyun. Bitiş ve kapatma‑döngü komutları nokta gerektirmez; bu yüzden null nokta dizisine izin verin.

Çıktı, her komutu onun göreli‑koordinat bayrağıyla birlikte listeler, ardından noktalarını gösterir. Bu, yolu değiştirmeden önce bir uç nokta mı yoksa bir kaydırma mı olduğunu ayırt etmenizi sağlar. Bir eğri üç nokta listelerken, bu dosyadaki düz çizgi yalnız bir nokta listeler.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

Liste bir başlangıç noktası, (0.25, 0)’da sona eren mutlak bir çizgi ve bir bitiş komutu içerir.

### **Uç Noktayı Değiştirme**

`motion.pptx` dosyasını açın ve çizginin nokta dizisini değiştirerek uç noktasını taşıyın.

Girdi dosyasında, indeks 0 başlangıç komutu, indeks 1 çizgidir. Çizginin tek noktasını değiştirmek, komut tipini, zamanlamasını ya da koleksiyondaki konumunu etkilemeden hedefini değiştirir. Komut mutlak koordinat kullandığından, yeni çift bir konumu belirtir, ek bir kaydırma değil.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

`motion-endpoint.pptx` içindeki çizgi (0.4, 0.1)’de biter; orijinal dosya değişmemiştir.

### **Bir Segmenti Değiştirme**

[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) ve [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) kullanarak `motion.pptx` içindeki çizgiyi değiştirin. Ekleme, eski çizgiyi indeks 2’ye kaydırır.

Bu, mevcut koordinatları düzenlemek yerine bir komut nesnesini değiştirmeyi gösterir. Eklemeden sonra koleksiyon geçici olarak başlangıç komutu, yeni çizgi, eski çizgi ve bitiş komutu içerir. İndeks 2‑yi kaldırmak eski çizgiyi atar ve yeni rotayı yerinde bırakır.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

Kaydedilen yol hâlâ üç komut içerir; yeni çizgi (0.2, 0.1)’de biter ve bitiş komutu son sıradadır.

## **Mevcut Bir Davranışı Değiştirin ve Doğrulayın**

Davranışın indeksi bilinmiyorsa, tipiyle seçin. Bu örnek `rotation.pptx` dosyasını açar, [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/) bulur, açıyı değiştirir ve dosyayı yeniden açtıktan sonra kaydedilen değeri kontrol eder.

Tip kontrolü, döndürme olmayan davranışları döngünün atlamasını sağlar. İkinci yükleme, kaydedilen dosyayı ayrı bir sunum nesnesine okur; böylece karşılaştırma bellekte hâlâ tutulan değeri değil, kalıcı veriyi denetler. Bu örnek hâlâ bilinen etkinin ana sıralamanın ilkinde olduğunu varsayar; tip ile seçim, rastgele bir sunumda doğru etkiyi bulmayabilir.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

Çıktı `Rotation preserved: True` olur. Aynı tip‑kontrol kalıplarını diğer davranışlar için de uygulayın. Tam bir koruma kontrolü için hedef şekil, etki, davranış tipleri ve sırası, zamanlama ve yol komutları karşılaştırılmalıdır. Sayısal değerlerde kayan nokta toleransı kullanın. Animasyon düzeni bilinmeyen bir sunum için ana ve etkileşimli sıraların gezintisi hakkında [Şekil Animasyonlarını Oku](/slides/tr/net/shape-animation/#read-shape-animations) bölümüne bakın.

## **Davranış Sırası, Ön Ayarlar ve Oynatma**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) içindeki sıra, bir etkinin operasyonlarının saklanan sırasıdır. Bu, her davranışın otomatik olarak bir öncekinin bitmesini beklediği bir oynatma listesi değildir. Zamanlama ve çevreleyen etki planlamayı belirler. Davranışlar çakışabilir ve aynı özelliğe yönelik işlemler [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) ve [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/) aracılığıyla etkileşebilir. “Taşı, ardından döndür” gibi bir sıralamayı sadece koleksiyon yeniden sıralamasıyla elde etmeyin; zamanlamayı açıkça ayarlayın veya [Şekil Animasyonu](/slides/tr/net/shape-animation/) bölümünde açıklandığı gibi ayrı etkiler kullanın.

Etkinin [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) ve [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) ön ayarını tanımlar. Bunlar, düzenlenmiş bir davranış ağacının tam bir tanımı değildir. Davranışları özelleştirmeden önce ön ayarı ve alt tipi seçin: ön ayarı değiştirmek koleksiyonu yeniden oluşturabilir ve özel işlemlerinizi kaybedebilir. Örneğin, özelleştirilmiş bir Spin etkisini Fade’a değiştirirseniz, döndürme davranışı set ve filter davranışlarıyla değiştirilebilir. Ön ayar ya da alt tip değiştirildikten sonra koleksiyonu tekrar inceleyin. Ön ayar davranışlarını temizlemek, ön ayarın ihtiyaç duyduğu görünürlük ya da başlatma işlemlerini de kaldırabilir. Örneklerde kasıtlı olarak görünür şekiller kullanılmış ve davranışlar değiştirilmiştir; bütün bir ön ayarın iç uygulaması yeniden oluşturulmamıştır.

## **Biçim Uyumluluğu**

Korunan bir davranış ağacı, her görüntüleyicide ya da dışa aktarma motorunda aynı oynatımı garantilemez. Kaydedilen veriyi ve işlenen çıktıyı ayrı ayrı kontrol edin.

| Biçim veya çıktı | Kontrol Edilmesi Gereken |
| --- | --- |
| PPTX | Bu örnekler için birincil biçim olarak kullanın. Düzenlenebilir davranış ağacını doğrulamak için yeniden açın, ardından hedef PowerPoint sürümünde oynatımı kontrol edin. |
| PPT | Eski ikili temsili PPTX’ten farklı olabilir. Ayrı bir kaydet‑yeniden‑aç döngüsü ve oynatım testi yapın; başarılı PPTX çıktısına dayanarak her özel kombinasyonun desteklendiğini varsaymayın. |
| PDF, PNG, JPEG ve diğer statik slayt görselleri | Statik slayt temsili sağlar; oynatılabilir bir davranış zaman çizelgesi ya da garantili bir son animasyon karesi içermez. |
| [HTML5](/slides/tr/net/export-to-html5/) | Dışa aktarım seçeneklerinde şekil animasyonu etkinleştirildiğinde desteklenen animasyonları oynatabilir. Tarayıcıda özel kombinasyonları test edin. |
| [Animasyonlu GIF](/slides/tr/net/convert-powerpoint-to-animated-gif/) | İşlenmiş kareleri saklar; düzenlenebilir davranışlar ya da tıklama‑tetiklemeli etkileşim içermez. Gerçek render edilen hareketi kontrol edin. |
| [Video](/slides/tr/net/convert-powerpoint-to-video/) | Animasyon karelerini render eder ve video olarak kodlar. Destek, renderlayıcının [desteklenen animasyon ve efektleri](/slides/tr/net/convert-powerpoint-to-video/#supported-animations-and-effects) ile sınırlıdır; komutlar ve etkileşimli olaylar düzenlenebilir bir zaman çizelgesi haline gelmez. |

## **SSS**

**Neden bir etki, ek bir davranış eklemeden önce zaten davranışlar içeriyor?**

Önceden tanımlanmış bir etki, temel operasyonlarını oluşturabilir. Ön ayarı genişletmek mi yoksa davranışlarını değiştirmek mi istediğinize karar vermeden önce bunları inceleyin.

**Bir davranışı başa taşıdığımda önce mi oynatılır?**

Mutlaka değil. Koleksiyon sırası zamanlamanın yerini tutmaz. Gecikmeleri, süreleri ve aynı özelliğe yönelik işlemler arasındaki etkileşimleri kontrol edin.

**Neden bir end komutunun noktası yok?**

Bu, yolun sonunu işaret eder ve koordinat gerektirmez. Dosyadan okunan bir yolu incelerken null nokta dizisi olup olmadığını kontrol edin.

**Başarılı bir yuvarlak dönüş (round‑trip) oynatımı doğrulamak için yeterli mi?**

Hayır. Yeniden açma, kontrol ettiğiniz özelliklerin korunup korunmadığını doğrular. Görsel davranışı onaylamak için slayt gösterisi oynatıcı ya da animasyonlu dışa aktarımı ayrıca test edin.