---
title: Python'da Özel Animasyon Davranışları Oluşturma ve Değiştirme
linktitle: Özel Animasyon
type: docs
weight: 151
url: /tr/python-net/custom-animation/
keywords:
- özel animasyon
- animasyon davranışı
- hareket yolu
- PowerPoint
- sunum
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET ile PowerPoint sunumlarında özel animasyon davranışlarını ve düzenlenebilir hareket yollarını oluşturun, inceleyin ve değiştirin."
---
## **Genel Bakış**

Özel animasyon davranışları, bir animasyon etkisi içinde renk değiştirme, bir şekli döndürme veya düzenlenebilir bir hareket yolu izleme gibi bireysel işlemleri kontrol etmenizi sağlar. Bu kılavuz, davranışların nasıl oluşturulup birleştirileceğini, zamanlamalarının nasıl yapılandırılacağını, mevcut animasyonların nasıl incelenip değiştirileceğini ve özelliklerin bir sunumu kaydedip yeniden açtıktan sonra da korunup korunmadığını doğrulamayı gösterir.

Önceden tanımlı efektler ve tıklama tetikleyicileri için [Şekil Animasyonu](/slides/tr/python-net/shape-animation/) bölümüne bakın.

## **Animasyon Modelini Anlamak**

Bir animasyon **Timeline → Sequence → Effect → Behaviors** şeklinde düzenlenir:

- Slaytın [timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) ana dizisini ve etkileşimli dizileri içerir.
- Bir [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) farklı şekillere uygulanabilecek efektleri barındırır.
- Bir [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) hedef şekli, ön ayarı, alt tipini ve efekt zamanlamasını tanımlar.
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) efekti uygulayan işlemleri içerir: renk değiştirme, taşıma, döndürme, özellik ayarlama vb.

## **Bireysel Davranışları Oluşturma**

[Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) metodunu çağırarak bir efekt oluşturabilir ve onun [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) koleksiyonuna erişebilirsiniz. Bir ön ayar bu koleksiyonu otomatik olarak doldurabilir. Ön ayarı genişletirken işlemlerini koruyun veya kasıtlı olarak değiştirmek istediğinizde [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) metodunu kullanın.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) aşağıda gösterilen sekiz davranış tipini oluşturur. Hareket, [Build a Motion Path](#build-a-motion-path) bölümünde ele alınmıştır. Her oluşturma örneği tam bir programdır; sonraki düzenleme örnekleri hangi çıktı dosyasını kullandıklarını belirtir.

### **Dönme**

[create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) metodu bir döndürme oluşturur. [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) göreceli açı (derece) belirtir; [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) ve [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) uç noktaları tanımlar.

Örnek bir Spin etkisiyle başlar, ön ayar işlemlerini tek bir döndürme davranışıyla değiştirir ve bu işleme iki saniyelik bir süre verir. 90 derece göreceli açı, şeklin başlangıç yönünden bir çeyrek dönüş anlamına gelir; bu nedenle açık bir başlangıç açısına ihtiyaç yoktur.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` bir şekil ve bir döndürme davranışı içerir. Aşağıdaki koleksiyon, zamanlama ve döndürme düzenleme örnekleri bu dosyayı kullanır.

### **Ölçekleme**

[create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) metodunu X/Y yüzde değerleriyle kullanın: [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) ve [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) başlangıç ve bitiş boyutlarını, [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) ise göreceli değişikliği tanımlar. Burada 100 orijinal boyutu ifade eder.

Örnek iki saniye içinde her iki yönü de %100'den %125'e büyütür. Yatay ve dikey yüzde değerlerini eşit tutmak şeklin oranını korur; farklı değerler bir yönü diğerinden fazla uzatır.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **Renk**

[ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/) ile [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) ve [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) dolgu renkleri arasında PowerPoint'in nasıl ara değerler üreteceğini seçin. [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) kırmızı, yeşil ve mavi kanalları ara değerleştirir. HSL ise ton, doygunluk ve açıklık kullanır. HSL için [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) [clockwise or counterclockwise](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) yönlerinden birini seçer. Her iki yön de şekil yerinde kalırken başlangıç renginden bitiş rengine doğru ilerler.

Örnek, [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) kullanarak üç dikdörtgenin dolgusunu kırmızıdan maviye animasyonlaştırır. Üçü aynı anda başlar ve altı saniye sürer.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

`color-spaces.pptx` dosyasını PowerPoint'te açın ve **F5** tuşuna basarak slayt gösterisini başlatın. Dönüşümün ortasında dolgu renklerine bakın. RGB dikdörtgeni koyu mor üzerinden geçerken, saat yönünde HSL dikdörtgeni yeşile, saat yönünün tersindeki HSL dikdörtgeni ise parlak magentaya geçer.

![Üç dikdörtgenin PowerPoint'te kırmızıdan maviye, sırasıyla koyu mor, yeşil ve magenta üzerinden değişmesi.](color-spaces.gif)

### **Filtre**

[create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) ile bir silme efekti seçin. [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/) ve [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) sırasıyla filtrenin, yönün ve şeklin ortaya çıkarılıp gizleneceğini belirler.

Bu örnek, sağ yön alt tipini kullanarak şekli ortaya çıkaran iki saniyelik bir silme efekti yapılandırır. Filtre ayarları efektin içindeki davranışa ait olduğundan, ön ayarın orijinal işlemleri kaldırıldıktan sonra yapılandırılır.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **Özellik**

[create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) ile opaklığı animasyonlaştırın. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/) ve [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) string değerlerdir; bunlar [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) ve [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/) ile yorumlanır. Üçünü de rastgele ayarlamak yerine uç noktaları ya da göreceli bir offseti seçin.

Burada hedeflenen öznitelik opaklıktır ve sayısal stringler %25 opaklıktan tam opaklığa bir değişimi temsil eder. Lineer ara değerleme bu değerler arasında kademeli bir değişim sağlar. Bu örneği başka bir öznitelik için uyarlarken, o özniteliğe uygun bir değer tipi ve uç değerler seçin.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **Ayarlama**

[create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) ile [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/) aracılığıyla görünürlük atayın. Ayarlama davranışı uç noktalar arasında ara değerleme yapmaz.

Örnek, görünürlük özniteliğini seçer ve davranış çalıştığında `visible` dizesini atar. Bu minimal sunumda dikdörtgen zaten görünür olduğundan, atama tek başına belirgin bir görsel değişim üretmeyebilir. Bu tür bir işlem, şeklin ne zaman gizleneceğini veya görünür hâle geleceğini kontrol eden daha büyük bir etkinin parçası olarak yararlıdır.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **Komut**

[create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) kullanın ve [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/) ve [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/) ayarlarını yapın. Çalışma dizinine `sample.wav` adlı bir WAV kaydı koyun. Bu örnek, [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) ile sıkıştırılmış olarak ekler ve ses çerçevesine bir çalma komutu ekler.

Ses çerçevesi hem etkinin hem de komutun hedefidir. Bu, çalma isteğini gömülü kayda bağlar; yalnız bir komut dizesi hangi medya nesnesinin kontrol edileceğini belirtmez. Etkinin slayt gösterisi sırasında tıklama ile başlaması için ayarlanmıştır.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

Kaydetme, komutu `command.pptx` içinde saklar; kaydı oynatmaz. Çalma, komutu ve medya hedefini destekleyen bir slayt gösterisi oynatıcısı gerektirir.

## **Davranış Koleksiyonunu Yönetme**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/), ve [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/) metodlarını destekler. Bu örnek `rotation.pptx` dosyasını açar, ölçekleme ekler, döndürmeden önce taşır ve döndürmeyi kaldırır. Aynı nesneyi kaldırıp yeniden eklemek, kopya oluşturmaz; yalnızca depolanan konumunu değiştirir.

Düzenleme sırası koleksiyonu döndürme‑ölçekleme’dan ölçekleme‑döndürmeye, ardından yalnız ölçeklemeye değiştirir. İndeksler mevcut koleksiyona göre değerlendirilir; bu yüzden kaldırma, yeniden sıralamadan sonra döndürmenin yeni indeksini kullanır. Son sayım, kaydedilecek davranışları onaylar.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

Çıktı `ScaleEffect` olur: yalnız ölçekleme kalır. Koleksiyon sırası, davranışların otomatik olarak birbiri ardına oynatılmasını sağlamaz. Tüm işlemleri değiştirmek istediğinizde koleksiyonu temizleyin.

## **Davranış Zamanlamasını Yapılandırma**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/) nesnesine bağımsız olarak erişim sağlar; bu, [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/) dışındaki bir zamanlamadır. Etkin zamanlaması kapsayan etkinin zamanlamasını belirler; davranış zamanlaması içinde bir işlemin zamanlamasını tanımlar.

### **Süre, Gecikme, Tekrar ve Hızlanma Ayarlama**

`rotation.pptx` dosyasını açın ve [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) ve [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) değerlerini saniye olarak ayarlayın, ardından [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/) ayarlayın. [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) ve [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) değerleri sürenin kesirleridir; toplamları en fazla 1 olmalıdır.

Giriş dosyası, döndürme örneğinde oluşturulan dosyadır; ilk davranışın bir döndürme olduğu bilinir. Bu örnek yalnız o davranışın zamanlamasını değiştirir; 90 derece açı aynı kalır. Açıyı ve zamanlamayı ayrı tutmak, animasyonu yeniden inşa etmeden hızı ayarlamayı kolaylaştırır.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

Davranış iki saniyelik bir süre, yarım saniyelik bir gecikme ve 3 tekrar sayısı kullanır. Süresinin ilk ve son %20’si hızlanma ve yavaşlama için ayrılmıştır.

Diğer tekrar politikaları arasında [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/) ve [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/) bulunur; hepsini aynı anda etkinleştirmek yerine birini seçin. [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) ileri geçişten sonra animasyonu ters yönde oynatır. Hızlanma ve yavaşlama, sürekli değişimlere uygulanır; kesikli atamalara veya komutlara uygulanmaz.

## **Bir Hareket Yolu Oluşturma**

[create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) kullanarak hareket oluşturun. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/) ve [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) yüzde tabanlı koordinatları veya offsetleri tanımlar. Düzenlenebilir bir rota için bir [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) oluşturun ve bunu [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/) öğesine atayın. [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) yol komutlarını saklar.

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) işlemi seçer:

| Komut | Noktalar | Anlam |
| --- | --- | --- |
| MOVE_TO | One | Başlangıç konumunu ayarlar. |
| LINE_TO | One | Düz bir segment boyunca son noktasına hareket eder. |
| CURVE_TO | Three | İki kontrol noktası ve bir son nokta ile tanımlanan kübik eğriyi izler. |
| CLOSE_LOOP | None | Başlangıç konumuna geri döner. |
| END | None | Yolu sonlandırır. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) köşe veya yumuşak noktalar gibi nokta düzenleme özelliklerini tanımlar; komut tipini değiştirmez. Aşağıdaki eğri örneği için eğri nokta tipini, düz segmentler için köşe nokta tipini kullanın.

Yol koordinatları slayt boyutlarına göre normalleştirilir: 0.25 X kayması slayt genişliğinin dörtte birini temsil eder, 0.25 puan değil. Pozitif Y aşağı doğru gider. Mutlak komutlar yol koordinat sistemindeki konumları belirtir; göreceli komutlar mevcut konuma göre offsetleri tanımlar. Bu, yolu hangi referans çerçevesinde konumlandıracağını seçen [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/) ve şekil taşındığında yolun nasıl hareket edeceğini kontrol eden [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/) öğelerinden ayrı bir konudur.

### **Düz Bir Yol Oluşturma**

Başlangıç noktası, bir düz segment ve bir son komut içeren bir hareket davranışı oluşturun. [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) komut tipini, noktalarını, nokta tipini ve göreceli‑koordinat bayrağını alır.

Başlangıç komutu (0, 0) konumunu kurar ve çizgi (0.25, 0)’da biter; bu, yolun slayt genişliğinin dörtte birine yatay bir kayma yapması demektir. Son komutun koordinat noktası yoktur. Yol atandıktan sonra hareket davranışı etkene eklenir ve bu rota dikdörtgene bağlanır.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

`motion.pptx` bir hareket davranışı ve üç yol komutu içerir. Aşağıdaki dosya‑düzenleme örnekleri bu bilinen yapıyı kullanır.

### **Mutlak ve Göreceli Koordinatları Karşılaştırma**

Bu iki yol nesnesi aynı rotayı tanımlar. Mutlak komut (0.3, 0.1)’de biter; göreceli komut mevcut konuma (0.2, 0) (0.1, 0.1) ekler.

Her iki yol da aynı konumda başlar. Göreceli çizgi için mevcut konuma X ve Y offsetlerini ekleyerek son noktayı elde edin; mutlak çizgi için doğrudan son noktayı okuyun. Bayrağı dönüştürmeden koordinatları değiştirmek farklı bir rota tanımlamaya yol açar.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

Her iki yolu da bir hareket davranışına atayarak bir sunumda kullanabilirsiniz. Son Boolean argümanı, o komut için göreceli koordinatları seçer.


<!-- visual-explanation:custom-animation:start -->
[![Eşdeğer rotalar .2,0 noktasından başlayıp .3,.1 noktasında biter; bir mutlak uç nokta ya da göreceli .1,.1 offset ile aynı sonucu verir.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Her iki yol komutu da (0.3, 0.1)’de biter. Mutlak komut bu uç noktayı belirtir; göreceli komut mevcut konuma (0.2, 0) (0.1, 0.1) ekler. Diyagramlar yol‑koordinat aritmetiğini gösterir, slayt piksel ölçüsünü değil.*
<!-- visual-explanation:custom-animation:end -->

### **Bir Çizgiyi Eğriyle Değiştirme**

`motion.pptx` dosyasını açın ve çizgi komutunu kübik bir eğriyle değiştirin. Önce iki kontrol noktasını, ardından son noktayı verin.

Başlangıç konumu önceki komut tarafından sağlanır. İlk iki nokta eğriyi şekillendirirken üçüncü nokta varış noktasını oluşturur; bunlar ardışık hedefler değildir. Komut tipini, nokta‑düzenleme tipini ve nokta dizisini birlikte güncellemek, segmenti yeni geometrisine uygun tutar.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

`curve.pptx` içindeki yol hâlâ üç komuta sahiptir; ortadaki komut şimdi bir eğri tanımlar.

## **Kaydedilmiş Bir Yolu İnceleme ve Düzenleme**

Her [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/), ve [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/) öğelerini ortaya koyar. Aşağıdaki örnekler `motion.pptx` içindeki bilinen üç‑komut yolu üzerine kuruludur. Rastgele bir giriş için, düzenleme yapmadan önce hedef efekti bulun, komut tiplerini ve nokta sayılarını indeksle kontrol edin.

### **Komutları ve Koordinatları Okuma**

Yolu değiştirmeden okuyun. Son ve kapanış‑döngü komutları nokta almaz; bu yüzden `None` nokta dizisine izin verin.

Çıktı, her komutu onun göreceli‑koordinat bayrağıyla eşleştirir ve ardından noktalarını listeler. Bu, yolu düzenlemeden önce bir noktanın uç nokta mı yoksa offset mi olduğunu ayırmanıza yardımcı olur. Eğri üç nokta listelerken, bu dosyadaki düz çizgi yalnız bir nokta listeler.

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

Liste bir başlangıç noktası, (0.25, 0)’de biten mutlak bir çizgi ve bir son komut içerir.

### **Bir Uç Noktayı Değiştirme**

`motion.pptx` dosyasını açın ve çizginin nokta dizisini değiştirerek uç noktasını taşıyın.

Giriş dosyasında, indeks 0 başlangıç komutu, indeks 1 ise çizgidir. Çizginin tek noktasını değiştirerek, komut tipini, zamanlamasını veya koleksiyon içindeki konumunu etkilemeden hedef konumu değiştirirsiniz. Komut mutlak koordinatlar kullandığından, yeni çift bir konum belirtir, ek bir offset değil.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

`motion-endpoint.pptx` içerisindeki çizgi (0.4, 0.1)’de biter; özgün dosya değişmemiştir.

### **Bir Segmenti Değiştirme**

[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) ve [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) kullanarak `motion.pptx` içindeki çizgiyi değiştirin. Ekleme, eski çizgiyi indeks 2’ye kaydırır.

Bu, mevcut koordinatları düzenlemek yerine bir komut nesnesini değiştirmeyi gösterir. Eklemeden sonra koleksiyon geçici olarak başlangıç komutu, yeni çizgi, eski çizgi ve son komuttan oluşur. İndeks 2’yi kaldırmak eski çizgiyi atar ve yeni rotayı bırakır.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

Kaydedilen yol hâlâ üç komuta sahiptir; yeni çizgi (0.2, 0.1)’de biter ve son komut en sonda yer alır.

## **Mevcut Bir Davranışı Değiştirme ve Doğrulama**

Davranışın indeksi bilinmiyorsa, tipine göre seçin. Bu örnek `rotation.pptx` dosyasını açar, [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/) bulur, açıyı değiştirir ve yeniden açıldıktan sonra kaydedilen değeri kontrol eder.

Tip kontrolü, döndürme olmayan davranışları döngüden atar. İkinci yükleme dosyayı ayrı bir sunum nesnesine okur; böylece karşılaştırma hafızada tutulan değeri değil, kalıcı veriyi inceler. Bu örnek hâlâ etkisinin ana dizide ilk olduğunu varsayar; tipine göre davranış seçmek, rastgele bir sunumda doğru efekti bulmayabilir.

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

Çıktı `Rotation preserved: True` olur. Aynı tip‑kontrol desenini diğer davranışlar için de uygulayın. Tam bir koruma kontrolü için hedef şekil, efekt, davranış tipleri ve sırası, zamanlama ve yol komutlarını karşılaştırın. Ondalık değerler için sayısal tolerans kullanın. Bilinmeyen bir animasyon düzeni içeren bir sunum için [Read Shape Animations](/slides/tr/python-net/shape-animation/#read-shape-animations) bölümüne bakın.

## **Davranış Sırası, Ön Ayarlar ve Oynatma**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) içindeki sıralama, bir etkinin işlemlerinin depolanma sırasıdır. Bu, her davranışın kendiliğinden bir öncekinin ardından beklediği bir çalma listesi değildir. Zamanlama ve kapsayan etkin, planlamayı belirler. Davranışlar çakışabilir ve aynı özelliğe yönelik işlemler [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) ve [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/) aracılığıyla etkileşebilir. “Taşı, sonra döndür” gibi bir planlamayı yalnız koleksiyon sırasını değiştirerek sağlamayın; bunun yerine [Shape Animation](/slides/tr/python-net/shape-animation/) bölümünde açıklandığı gibi açık zamanlama veya ayrı efektler kullanın.

Etkinin [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) ve [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) ön ayarını tanımlar; bu, düzenlenmiş bir davranış ağacının tam açıklaması değildir. Davranışları özelleştirmeden önce ön ayar ve alt tip seçin: ön ayarı değiştirmek koleksiyonu yeniden oluşturabilir ve özel işlemlerinizi silebilir. Örneğin, özelleştirilmiş bir Spin etkisini Fade’a değiştirirseniz, döndürme davranışı set ve filter davranışlarıyla değiştirilebilir. Bir ön ayar veya alt tip değiştirildikten sonra koleksiyonu yeniden inceleyin. Ön ayar davranışlarını temizlemek, ön ayarın gerektirdiği görünürlük veya başlatma işlemlerini de kaldırabilir. Örnekler bilinçli olarak görünür şekiller kullanır ve davranışları değiştirir; her ön ayarın tüm uygulamasını yeniden inşa etmez.

## **Biçim Uyumluluğu**

Bir davranış ağacının korunması, her görüntüleyicide veya dışa aktarım render’ında aynı oynatımı garanti etmez. Kaydedilen veriyi ve render edilen çıktıyı ayrı ayrı kontrol edin.

| Biçim veya çıktı | Doğrulanacak şey |
| --- | --- |
| PPTX | Bu örneklerde birincil biçim olarak kullanın. Yeniden açıp düzenlenebilir davranış ağacını doğrulayın, ardından hedef PowerPoint sürümünde oynatımı kontrol edin. |
| PPT | Eski ikili temsili PPTX’den farklı olabilir. Ayrı bir kaydet‑aç döngüsü ve oynatma testi yapın; PPTX çıktısının başarılı olması, her özel kombinasyonun desteklendiği anlamına gelmez. |
| PDF, PNG, JPEG ve diğer statik slayt görüntüleri | Statik slayt temsili sağlar; oynatılabilir bir davranış zaman çizelgesi veya garantili son animasyon karesi içermez. |
| [HTML5](/slides/tr/python-net/export-to-html5/) | Dışa aktarım seçeneklerinde şekil animasyonu etkinleştirildiğinde desteklenen animasyonları oynatabilir. Tarayıcıda özel kombinasyonları test edin. |
| [Animated GIF](/slides/tr/python-net/convert-powerpoint-to-animated-gif/) | Render edilmiş kareleri saklar; düzenlenebilir davranışları veya tıklama‑tetiklenen etkileşimi içermez. Gerçek render edilmiş hareketi kontrol edin. |
| [Video](/slides/tr/python-net/convert-powerpoint-to-video/) | Animasyon karelerini render edip video olarak kodlar. Destek, renderlayıcının [supported animations and effects](/slides/tr/python-net/convert-powerpoint-to-video/#supported-animations-and-effects) ile sınırlıdır; komutlar ve etkileşimli olaylar düzenlenebilir bir zaman çizelgesi haline gelmez. |

## **SSS**

**Efektime davranış eklemeden önce neden davranışlar var?**

Önceden tanımlı bir efekt oluşturmak, onun altında yatan işlemleri de oluşturabilir. Genişletme mi yoksa davranışları değiştirme mi yapacağınıza karar vermeden önce bu işlemleri inceleyin.

**Bir davranışı başa taşıdığımda önce mi oynatılır?**

Zorunlu değildir. Koleksiyon sırası zamanlama yerini tutmaz. Gecikmeleri, süreleri ve aynı özelliğe yönelik işlemlerin etkileşimlerini kontrol edin.

**Bir end komutunun noktası neden yok?**

Yolun sonunu işaret eder ve koordinata ihtiyaç duymaz. Dosyadan bir yol okurken `None` nokta dizisini kontrol edin.

**Başarılı bir tur dönüşü oynatımı onaylamak için yeterli mi?**

Hayır. Yeniden açma, kontrol ettiğiniz özelliklerin korunmasını gösterir. Görsel davranışı onaylamak için slayt gösterisi oynatıcısını veya animasyon‑dışa aktarımını ayrı ayrı test edin.