---
title: Python üzerinden Java ile Özel Animasyon Davranışlarını Oluşturma ve Değiştirme
linktitle: Özel Animasyon
type: docs
weight: 151
url: /tr/python-java/custom-animation/
keywords:
- özel animasyon
- animasyon davranışı
- hareket yolu
- PowerPoint
- sunum
- Python
- Java
- Aspose.Slides
description: "Python üzerinden Java ile PowerPoint sunumlarında Aspose.Slides kullanarak özel animasyon davranışlarını ve düzenlenebilir hareket yollarını oluşturun, inceleyin ve değiştirin."
---
## **Genel Bakış**

Özel animasyon davranışları, bir renk değişikliği, bir şeklin döndürülmesi veya düzenlenebilir bir hareket yolu izlenmesi gibi bir animasyon etkisi içindeki bireysel işlemleri kontrol etmenizi sağlar. Bu kılavuz, davranışların nasıl oluşturulup birleştirileceğini, zamanlamalarının nasıl yapılandırılacağını, mevcut animasyonların nasıl inceleneceğini ve değiştirileceğini ve özelliklerinin bir sunumu kaydedip tekrar açtığınızda korunup korunmadığını gösterir.

Önceden tanımlı efektler ve tıklama tetikleyicileri için, **[Şekil Animasyonu](/slides/tr/python-java/shape-animation/)** bölümüne bakın.

## **Animasyon Modelini Anlamak**

Bir animasyon, **Zaman Çizelgesi → Sekans → Efekt → Davranışlar** şeklinde düzenlenir:

- **[getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline)** yöntemi, ana sekansını ve etkileşimli sekanslarını içeren slayt zaman çizelgesini döndürür.
- **[Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/)**, farklı şekilleri hedefleyebilen efektleri içerir.
- **[Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/)**, hedef şekli, ön ayarı, alt türü ve efekt zamanlamasını tanımlar.
- **[Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors)** tarafından döndürülen koleksiyon, rengi değiştirme, hareket ettirme, döndürme, özellik ayarlama gibi efekti uygulayan işlemleri içerir.

## **Bireysel Davranışlar Oluşturmak**

**[Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect)** ile bir efekt oluşturup **[getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors)** koleksiyonuna erişin. Bir ön ayar bu koleksiyonu otomatik olarak doldurabilir. Ön ayarı genişletirken işlemlerini koruyun veya kasıtlı olarak değiştirmek istediğinizde **[clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear)** kullanın.

**[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/)** aşağıda gösterilen sekiz davranış tipini oluşturur. Hareket, **[Bir Hareket Yolu Oluşturma](#build-a-motion-path)** bölümünde ele alınır. Her örnek, gerekli olduğunda JVM’i başlatan ithalatları içerir. Java nokta nesneleri ve dizileri, API'nin gerektirdiği yerlerde JPype aracılığıyla oluşturulur. Sonradan düzenleme örnekleri, hangi çıktı dosyasını kullandıklarını belirtir.

### **Döndürme**

**[createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect)** ile bir döndürme oluşturun. **[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy)** derece cinsinden göreli bir açı belirler; **[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom)** ve **[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo)** ise uç noktaları tanımlar.

Örnek, bir Spin efektiyle başlar, ön ayar işlemlerini tek bir döndürme davranışıyla değiştirir ve bu işleme iki saniyelik bir süre verir. 90 derecelik göreli bir açı, şeklin başlangıç yönünden çeyrek dönüş anlamına gelir; bu yüzden açık bir başlangıç açısına ihtiyaç yoktur.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` bir şekil ve bir döndürme davranışı içerir. Aşağıdaki koleksiyon, zamanlama ve döndürme‑düzenleme örnekleri bu dosyayı kullanır.

### **Ölçekleme**

**[createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect)** ile X/Y yüzde değerlerini kullanın: **[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom)** ve **[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo)** başlangıç ve bitiş boyutunu tanımlarken, **[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy)** göreli bir değişikliği belirtir. Burada, 100 orijinal boyutu ifade eder.

Örnek, iki saniye içinde her iki boyutu %100’den %125’e büyütür. Yatay ve dikey yüzde değerleri eşit olduğunda şeklin oranı korunur; farklı yüzde değerleri bir boyutu diğerine göre daha fazla uzatır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Renk**

**[ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace)** ile **[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom)** ve **[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo)** dolgu renkleri arasında PowerPoint’in hangi uzayda ara değer alacağını seçin. **[ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB)** kırmızı, yeşil ve mavi kanalları ara değerler olarak kullanır. HSL ise ton, doygunluk ve parlaklık kullanır. HSL için **[ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection)**, **[clockwise or counterclockwise](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/)** yönünü belirler. Her iki yön de şekil yerinde dururken başlangıç renginden bitiş rengine doğru ilerler.

Örnek, üç dikdörtgenin doldurmasını **[createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect)** ile kırmızıdan maviye animasyonlaştırır. Üçü aynı anda başlar ve altı saniye sürer.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`color-spaces.pptx` dosyasını PowerPoint’te açın ve slayt gösterisini başlatmak için **F5** tuşuna basın. Doldurmaların geçişin ortasında nasıl göründüğüne bakın. RGB dikdörtgeni koyu mor, saat yönünde HSL dikdörtgeni yeşil, saat yönünün tersinde HSL dikdörtgeni parlak magenta rengine geçer.

![Üç dikdörtgen kırmızıdan maviye PowerPoint’te sırasıyla koyu mor, yeşil ve magenta rengine dönüşüyor.](color-spaces.gif)

### **Filtre**

**[createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect)** ile bir süpürme (wipe) seçin. **[getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType)**, **[getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype)** ve **[getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal)** sırasıyla filtreyi, yönü ve şeklin gösterilip gizleneceğini belirler.

Bu örnek, sağ yön alt türünü kullanarak şekli ortaya çıkaran iki saniyelik bir süpürme ayarlar. Filtre ayarları, efektin içindeki davranışa aittir; bu yüzden ön ayarın orijinal işlemleri kaldırıldıktan sonra yapılandırılır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Özellik**

**[createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect)** ile şeffaflığı (opacity) animasyonlaştırın. **[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom)**, **[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo)** ve **[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy)**, **[getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType)** ve **[getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode)** ile yorumlanan dize (string) değerlerdir. Üçünü de aynı anda rastgele ayarlamak yerine uç noktaları ya da göreli bir offset seçin.

Burada seçilen nitelik şeffaflıktır ve sayısal dizeler %25 şeffaflıktan tam şeffaflığa bir değişikliği temsil eder. Doğrusal ara değerleme, bu değerler arasında kademeli bir değişim tanımlar. Başka bir niteliğe uyarlarken, o niteliğe uygun bir değer türü ve uç değerleri seçin.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Ayarla (Set)**

**[createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect)** ile **[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo)** aracılığıyla görünürlüğü atayın. Bir set davranışı uç noktalar arasında ara değerleme yapmaz.

Örnek, görünürlük niteliğini seçer ve davranış çalıştığında dizge `visible` atar. Dikdörtgen bu minimal sunumda zaten görünür olduğundan, atama tek başına belirgin bir görsel değişiklik yaratmayabilir. Bu işlem, şeklin ne zaman gizleneceği ya da görüneceği kontrol eden daha büyük bir etkinin parçası olarak kullanışlıdır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Komut**

**[createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect)** kullanın ve **[getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType)**, **[getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString)** ve **[getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget)** yapılandırın. Çalışma dizinine `sample.wav` adlı bir WAV kaydı koyun. Bu örnek, **[addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded)** ile kaydı gömerek bir oynatma komutu ekler.

Ses çerçevesi aynı zamanda efektin ve komutun hedefidir. Bu, oynatma isteğini gömülü kayda bağlar; yalnızca komut dizesi hangi medya nesnesinin kontrol edileceğini belirtmez. Efekt, slayt gösterisi sırasında bir tıklama ile başlaması için ayarlanmıştır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Kaydetme, komutu `command.pptx` dosyasına yazar; kaydı oynatmaz. Oynatma, komutu ve medya hedefini destekleyen bir slayt gösterisi oynatıcı gerektirir.

## **Davranış Koleksiyonunu Yönetmek**

**[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/)** **[add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add)**, **[insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert)**, **[remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove)** ve **[removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt)** yöntemlerini destekler. Bu örnek `rotation.pptx` dosyasını açar, ölçekleme ekler, döndürmeden önce yerleştirir ve döndürmeyi kaldırır. Aynı nesneyi kaldırıp yeniden eklemek, bir kopya oluşturmadan konumunu değiştirir.

Düzenleme sırası, koleksiyonu döndürme‑ölçekleme → ölçekleme‑döndürme → yalnızca ölçekleme olarak değiştirir. İndeksler mevcut koleksiyona göre değerlendirilir; kaldırma işlemi, yeniden sıralamadan sonra döndürmenin yeni indeksini kullanır. Son sayma, hangi davranışın kaydedileceğini onaylar.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Çıktı `ScaleEffect` olur: yalnızca ölçekleme kalır. Koleksiyon sırası, davranışları otomatik olarak birbiri ardına zamanlamaz. Tüm işlemleri değiştirmeyi planlıyorsanız koleksiyonu temizleyin.

## **Davranış Zamanlamasını Yapılandırmak**

**[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming)**, **[Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming)**’den bağımsız **[Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/)** nesnesini ortaya çıkar. Efekt zamanlaması, kapsayan efekti planlarken; davranış zamanlaması, onun içindeki bir işlemi tarif eder.

### **Süre, Gecikme, Tekrar ve Hızlanma Ayarlama**

`rotation.pptx` dosyasını açın ve saniye cinsinden **[getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)** ile süreyi, **[getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime)** ile tetikleme gecikmesini ayarlayın, ardından **[setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount)** ile tekrar sayısını yapılandırın. **[getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate)** ve **[getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate)**, sürenin kesirleridir; toplamları en çok 1 olmalı.

Girdi dosyası, döndürme örneğinde oluşturulan dosyadır; ilk davranışın bir döndürme olduğu bilinir. Bu örnek yalnızca o davranışın zamanlamasını değiştirir; 90‑derecelik açı aynı kalır. Açıyı ve zamanlamayı ayrı tutmak, animasyonu yeniden inşa etmeden hızı ayarlamayı kolaylaştırır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Davranış iki saniye sürecek, yarım saniye gecikmesi ve 3 tekrar sayısı olacak. Süresinin ilk ve son %20’si hızlanma ve yavaşlama için kullanılır.

Diğer tekrar politikaları **[getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration)**, **[getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide)** ve **[getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick)** içerir; hepsini aynı anda etkinleştirmek yerine birini seçin. **[getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse)**, ileri geçişten sonra animasyonu ters yönde oynatır. Hızlanma ve yavaşlama, sürekli değişikliklerde uygulanır; kesikli atamalar veya komutlar için geçerli değildir.

## **Bir Hareket Yolu Oluşturma**

**[createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect)** ile hareket oluşturun. **[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom)**, **[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo)** ve **[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy)**, yüzde tabanlı koordinatları veya offsetleri tanımlar. Düzenlenebilir bir rota için **[MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/)** oluşturup **[MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath)** ile atayın. **[MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/)** yol komutlarını saklar.

**[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/)** işlemi seçer:

| Komut | Nokta Sayısı | Anlam |
| --- | --- | --- |
| MoveTo | Bir | Başlangıç konumunu ayarlar. |
| LineTo | Bir | Düz bir segment boyunca uç noktasına hareket eder. |
| CurveTo | Üç | İki kontrol noktası ve bir uç nokta ile tanımlanan kübik eğriyi izler. |
| CloseLoop | Yok | Başlangıç konumuna döner. |
| End | Yok | Yolu tamamlar. |

**[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/)**, köşe veya yumuşak nokta gibi nokta düzenleme özelliklerini tanımlar; komut tipini değiştirmez. Aşağıdaki eğri örneğinde eğri nokta tipi, düz segmentlerde köşe nokta tipi kullanın.

Yol koordinatları slayt boyutlarına göre normalleştirilir: X ekseninde 0.25, slayt genişliğinin çeyreği anlamına gelir, 0.25 puan değil. Pozitif Y aşağı doğru gider. Mutlak komutlar, yol koordinat sistemindeki konumları belirtirken, göreli komutlar mevcut konuma offset ekler. Bu, **[getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin)** ile yolun referans çerçevesini, **[getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode)** ile şekil taşındığında yolun nasıl hareket edeceğini kontrol eder.

### **Düz Bir Yol Oluşturma**

Başlangıç noktası, bir düz segment ve bir bitiş komutundan oluşan bir hareket davranışı oluşturun. **[MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add)**, komut tipini, noktalarını, nokta tipini ve göreli‑koordinat bayrağını alır.

Başlangıç komutu (0, 0) konumunu kurar ve çizgi (0.25, 0)’da sona ererek rotaya slayt genişliğinin çeyrek'si kadar yatay kayma verir. Bitiş komutunun koordinat noktası yoktur. Yol atandıktan sonra, hareket davranışı efekti eklemek bu rotayı dikdörtgene bağlar.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` üç yol komutlu bir hareket davranışı içerir. Aşağıdaki dosya‑düzenleme örnekleri bu yapıyı baz alır.

### **Mutlak ve Göreli Koordinatları Karşılaştırma**

Bu iki yol nesnesi aynı rotayı tanımlar. Mutlak komut (0.3, 0.1)’de biter; göreli komut mevcut konuma (0.1, 0.1) ekleyerek (0.2, 0) noktasına ulaşır.

Her iki yol da aynı konumdan başlar. Göreli çizgi için, mevcut konuma X ve Y offsetlerini ekleyerek uç nokta elde edilir; mutlak çizgi için uç nokta doğrudan okunur. Bayrağı koordinatları dönüştürmeden değiştirmek farklı bir rota tanımlar.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

Her iki yolu da bir hareket davranışına atayarak sunumda kullanın. Son Boolean argüman, o komut için göreli koordinatları seçer.

### **Bir Çizgiyi Eğriyle Değiştirme**

`motion.pptx` dosyasını açın ve çizgi komutunu bir kübik eğriyle değiştirin. İlk iki kontrol noktasını, ardından uç noktayı sağlayın.

Başlangıç konumu önceki komut tarafından belirlenir. İlk iki nokta eğriyi şekillendirirken, üçüncü nokta hedefidir; üçü de ardışık hedefler değildir. Komut tipini, nokta‑düzenleme tipini ve nokta dizisini birlikte güncellemek, segmentin yeni geometrisiyle tutarlı kalmasını sağlar.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`curve.pptx` dosyasındaki yol hâlâ üç komut içerir; ortadaki komut artık bir eğri tanımlar.


<!-- visual-explanation:custom-animation:start -->
[![Turuncu düz segment .25,0’da biter; mavi kübik ikamesi iki işaretli kontrol noktası kullanır ve .3,.1’de biter.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Orijinal çizgi (0.25, 0)’de biter. Kübik ikamesi (0.1, 0) ve (0.2, 0.1) kontrol noktalarını kullanır, ardından (0.3, 0.1)’de biter. Önceki komut başlangıcı sağlar; kontrol noktaları ardışık hedefler değildir.*
<!-- visual-explanation:custom-animation:end -->

## **Kaydedilmiş Bir Yolu İncelemek ve Düzenlemek**

Her **[MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/)**, **[getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints)**, **[getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType)**, **[getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType)** ve **[isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative)** metodlarını ortaya çıkar. Aşağıdaki örnekler, `motion.pptx` içindeki bilinen üç‑komutluk yolu kullanır. Rastgele bir girdi için, düzenleme yapmadan önce etkili efekti bulun, komut tiplerini ve nokta sayılarını kontrol edin.

### **Komutları ve Koordinatları Okuma**

Yolu değiştirmeden okuyun. Bitiş ve kapatma‑döngü komutları nokta gerektirmez; bu yüzden null nokta dizisine izin verin.

Çıktı, her sayısal komut tipini göreli‑koordinat bayrağıyla eşleştirir, ardından noktalarını listeler. Bu, yolu değiştirmeden önce bir uç nokta mı yoksa bir offset mi olduğunu ayırt etmenizi sağlar. Bir eğri üç nokta listelerken, bu dosyadaki düz çizgi yalnız bir nokta listeler.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

Liste bir başlangıç noktası, (0.25, 0)’de biten mutlak bir çizgi ve bir bitiş komutu içerir.

### **Bir Uç Noktayı Değiştirme**

`motion.pptx` dosyasını açın ve çizginin nokta dizisini değiştirerek uç noktasını taşıyın.

Girdi dosyasında, indeks 0 başlangıç komutu, indeks 1 çizgidir. Çizginin tek noktasını değiştirmek, komut tipini, zamanlamasını veya koleksiyondaki konumunu etkilemeden hedefini değiştirir. Komut mutlak koordinatlar kullandığı için yeni çift bir konum belirtir, ek bir offset değil.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpife.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion-endpoint.pptx` dosyasındaki çizgi (0.4, 0.1)’de biter; orijinal dosya değişmez.

### **Bir Segmenti Değiştirme**

**[insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert)** ve **[removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt)** kullanarak `motion.pptx` içindeki çizgiyi değiştirin. Ekleme, eski çizgiyi indeks 2’ye kaydırır.

Bu, mevcut koordinatları düzenlemek yerine bir komut nesnesini değiştirmeyi gösterir. Eklemeden sonra koleksiyon geçici olarak: başlangıç komutu, yeni çizgi, eski çizgi ve bitiş komutu içerir. İndeks 2’yi kaldırmak, eski çizgiyi siler ve yeni rotayı bırakır.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Kaydedilen yol hâlâ üç komut içerir; yeni çizgi (0.2, 0.1)’de biter ve bitiş komutu en sonda yer alır.

## **Mevcut Bir Davranışı Değiştirip Doğrulamak**

Davranışın indeksi bilinmiyorsa, tipine göre seçin. Bu örnek `rotation.pptx` dosyasını açar, **[RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/)** bulur, açıyı değiştirir ve dosyayı yeniden açtıktan sonra kaydedilmiş değeri kontrol eder.

Tip kontrolü, döndürme olmayan davranışları atlamayı sağlar. İkinci yükleme, kaydedilmiş dosyayı ayrı bir sunum nesnesine okur; böylece karşılaştırma, bellekte hâlâ tutulan değeri değil, kalıcı veriyi denetler. Bu örnek, bilinen etkinin ana sekansın ilkinde olduğunu varsayar; tipine göre davranış seçmek, rastgele bir sunumda doğru etkiyi bulmayabilir.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

Çıktı `Rotation preserved: True` olur. Aynı tip‑kontrol desenini diğer davranışlar için de uygulayın. Tam bir koruma kontrolü için hedef şekil, efekt, davranış tipleri ve sırası, zamanlama ve yol komutları karşılaştırılmalıdır. Ondalıklı değerler için sayısal bir tolerans kullanın. Animasyon düzeni bilinmeyen bir sunum için, **[Şekil Animasyonlarını Oku](/slides/tr/python-java/shape-animation/#read-shape-animations)** bölümüne bakın.

## **Davranış Sırası, Ön Ayarlar ve Oynatma**

**[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/)** içindeki sıra, bir efektin işlemlerinin kaydedilen sırasıdır. Bu, her davranışın otomatik olarak öncekini beklediği bir çalma listesi değildir. Zamanlama ve kapsayan efekt planlamayı belirler. Davranışlar çakışabilir ve aynı özellik üzerindeki işlemler **[getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive)** ve **[getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate)** aracılığıyla etkileşebilir. “Taşı, sonra döndür” gibi bir zamanlama elde etmek için sadece koleksiyon sırasını değiştirmeyin; **[Şekil Animasyonu](/slides/tr/python-java/shape-animation/)** bölümünde açıklandığı gibi açık zamanlama ya da ayrı efektler kullanın.

Efektin **[getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType)** ve **[getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype)**, ön ayarını tanımlar. Bu, düzenlenmiş bir davranış ağacının tam açıklaması değildir. Davranışları özelleştirmeden önce ön ayarı ve alt türü seçin: ön ayarı değiştirmek, koleksiyonu yeniden oluşturup özel işlemlerinizi silebilir. Örneğin, özelleştirilmiş bir Spin efektini Fade’e değiştirirseniz, döndürme davranışı set ve filter davranışlarıyla değiştirilebilir. Ön ayar veya alt tür değiştirildikten sonra koleksiyonu yeniden inceleyin. Ön ayar davranışlarını temizlemek, ön ayarın ihtiyaç duyduğu görünürlük ya da başlatma işlemlerini de kaldırabilir. Örnekler, görünür şekiller kullanır ve davranışları değiştirir; her ön ayarın tüm uygulamasını yeniden oluşturmaz.

## **Biçim Uyumluluğu**

Korunan bir davranış ağacı, her görüntüleyici ya da dışa aktarma motorunda aynı oynatmayı garantilemez. Kayıtlı veriyi ve oluşturulan çıktıyı ayrı ayrı kontrol edin.

| Biçim veya çıktı | Kontrol Edilecekler |
| --- | --- |
| PPTX | Bu örneklerde birincil biçim olarak kullanın. Düzenlenebilir davranış ağacını doğrulamak için yeniden açın, ardından hedef PowerPoint sürümünde oynatmayı kontrol edin. |
| PPT | Eski ikili temsil PPTX’ten farklı olabilir. ayrı bir kaydet‑ve‑yeniden‑aç döngüsü ve oynatma testi yapın; PPTX çıktısının başarılı olması, her özel kombinasyonun desteklendiğini göstermez. |
| PDF, PNG, JPEG ve diğer statik slayt görüntüleri | Statik slayt temsili sağlar; oynatılabilir bir davranış zaman çizelgesi veya garanti bir son animasyon karesi içermez. |
| [HTML5](/slides/tr/python-java/export-to-html5/) | Dışa aktarma seçeneklerinde şekil animasyonu etkinleştirildiğinde desteklenen animasyonları oynatabilir. Tarayıcıda özel kombinasyonları deneyin. |
| [Animasyonlu GIF](/slides/tr/python-java/convert-powerpoint-to-animated-gif/) | Render edilmiş kareleri saklar; düzenlenebilir davranışlar ya da tıklama‑tetiklenen etkileşim içermez. Gerçek hareketi kontrol edin. |
| [Video](/slides/tr/python-java/convert-powerpoint-to-video/) | Animasyon karelerini render edip video olarak kodlar. Destek, renderlayıcının **[desteklenen animasyon ve efektleri](/slides/tr/python-java/convert-powerpoint-to-video/#supported-animations-and-effects)** ile sınırlıdır; komutlar ve etkileşimli olaylar düzenlenebilir bir zaman çizelgesine dönüşmez. |

## **SSS**

**Neden bir efekt, hiçbir davranış eklemeden önce bile davranışlar içeriyor?**

Önceden tanımlı bir efekt oluşturmak, temel işlemlerini yaratabilir. Uzantı eklemeden önce bunları inceleyin ve ön ayarı genişletmek mi yoksa davranışları değiştirmek mi istediğinize karar verin.

**Bir davranışı başa taşımak, ilk oynatılmasını sağlar mı?**

Zorunlu değildir. Koleksiyon sırası, zamanlamanın yerine geçmez. Gecikmeleri, süreleri ve aynı özellik üzerindeki işlemlerin etkileşimini kontrol edin.

**Neden bir end (bitiş) komutunun noktasızdır?**

Yolun sonunu işaret eder ve koordinat gerekmez. Dosyadan okunan bir yolda null nokta dizisi olup olmadığını kontrol edin.

**Başarılı bir döngü (round‑trip), oynatmayı onaylamak için yeterli mi?**

Hayır. Yeniden açmak, kontrol ettiğiniz özelliklerin korunmasını doğrular. Görsel davranışı onaylamak için slayt gösterisi oynatıcı ya da animasyonlu dışa aktarma ayrı ayrı test edilmelidir.