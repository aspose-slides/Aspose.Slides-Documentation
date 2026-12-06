---
title: "JavaScript'te Özel Animasyon Davranışları Oluşturma ve Değiştirme"
linktitle: "Özel Animasyon"
type: docs
weight: 151
url: /tr/nodejs-java/custom-animation/
keywords:
- "özel animasyon"
- "animasyon davranışı"
- "hareket yolu"
- "PowerPoint"
- "sunum"
- "Node.js"
- "JavaScript"
- "Aspose.Slides"
description: "Aspose.Slides for Node.js via Java kullanarak PowerPoint sunumlarında özel animasyon davranışlarını ve düzenlenebilir hareket yollarını oluşturun, inceleyin ve değiştirin."
---
## **Genel Bakış**

Özel animasyon davranışları, bir animasyon etkisi içinde bir renk değiştirme, bir şekli döndürme veya düzenlenebilir bir hareket yolu izleme gibi bireysel işlemleri kontrol etmenizi sağlar. Bu kılavuz, davranışların nasıl oluşturulup birleştirileceğini, zamanlamalarının nasıl yapılandırılacağını, mevcut animasyonların nasıl inceleneceğini ve değiştirileceğini ve özelliklerinin bir sunumu kaydedip yeniden açtıktan sonra korunup korunmadığını doğrulamayı gösterir.

Önceden tanımlanmış efektler ve tıklama tetikleyicileri için, [Şekil Animasyonu](/slides/tr/nodejs-java/shape-animation/) adresine bakın.

## **Animasyon Modelini Anlama**

Bir animasyon, **Zaman Çizelgesi → Sıra → Etki → Davranışlar** şeklinde düzenlenir:

- The [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) yöntemi, ana sırasını ve etkileşimli sıraları içeren slayt zaman çizelgesini döndürür.
- Bir [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) farklı şekillere yönelik olabilen efektler içerir.
- Bir [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) hedef şekli, ön ayarı, alt türü ve etki zamanlamasını tanımlar.
- [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) tarafından döndürülen koleksiyon, rengi değiştirme, taşıma, döndürme, bir özelliği ayarlama vb. gibi efekti uygulayan işlemleri içerir.

## **Bireysel Davranışlar Oluşturma**

Bir efekt oluşturmak ve [getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) koleksiyonuna erişmek için [Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) yöntemini çağırın. Bir ön ayar bu koleksiyonu otomatik olarak doldurabilir. Ön ayarı genişletirken işlemlerini koruyun veya kasıtlı olarak değiştirmek istediğinizde [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) kullanın.

[BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) sekiz davranış türü oluşturur, aşağıda gösterildiği gibi. Hareket, [Build a Motion Path](#build-a-motion-path) bölümünde ele alınır. Her snippet modül içe aktarımlarını içerir ve `aspose.slides.via.java` ve `java` paketleri kurulu olduğunda bir Node.js betiği olarak çalıştırılabilir. Dosya‑oluşturma örneklerini, çıktılarını okuyan örneklerden önce çalıştırın. Sonraki düzenleme örnekleri hangi çıktı dosyasını kullandıklarını belirtir.

### **Döndürme**

Döndürme oluşturmak için [createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) kullanın. [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) derece cinsinden göreli bir açı belirtir; [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) ve [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) uç noktaları belirtir.

Örnek, bir Spin etkisiyle başlar, ön ayar işlemlerini bir döndürme davranışıyla değiştirir ve bu işleme iki saniyelik bir süre verir. 90 derece göreli açı, şeklin başlangıç yönünden bir çeyrek dönüş anlamına gelir; bu yüzden açık bir başlangıç açısına ihtiyaç yoktur.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` bir şekil ve bir döndürme davranışı içerir. Aşağıdaki koleksiyon, zamanlama ve döndürme‑düzenleme örnekleri bu dosuyu kullanır.

### **Ölçekleme**

[X/Y yüzde] değerleriyle [createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) kullanın: [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) ve [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) başlangıç ve bitiş boyutunu, [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) ise göreli bir değişikliği tanımlar. Burada 100, özgün boyutu ifade eder.

Örnek, iki saniye içinde her iki boyutu %100’den %125’e yükseltir. Yatay ve dikey yüzde değerlerinin eşit olması şeklin oranını korur; farklı yüzde değerleri bir boyutu diğerinden daha çok uzatır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Renk**

[ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace) ile [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) ve [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) doldurma renkleri arasındaki geçişin nasıl interpolasyon yapılacağını seçin. [ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) kırmızı, yeşil ve mavi kanalları üzerinden geçiş yapar. HSL, ton, doygunluk ve parlaklık (lightness) kullanır. HSL için [ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection), ton çarkı etrafında [clockwise or counterclockwise](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) yolu seçer. Her iki yön de şekil yerinde sabit kalırken başlangıç renginden bitiş rengine doğru oynar.

Örnek, [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) kullanarak üç dikdörtgenin doldurulmasını kırmızıdan maviye animasyonla değiştirir. Üçü aynı anda başlar ve altı saniye sürer.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`color-spaces.pptx` dosyasını PowerPoint’te açın ve slayt gösterisini başlatmak için **F5** tuşuna basın. Geçişin ortasında doldurmaları izleyin. RGB dikdörtgeni koyu mor üzerinden, saat yönünde HSL dikdörtgeni yeşil üzerinden, saat yönünün tersine HSL dikdörtgeni parlak magenta üzerinden geçer.

![Üç dikdörtgenin PowerPoint’te kırmızıdan maviye, sırasıyla koyu mor, yeşil ve parlak magenta üzerinden değişmesi.](color-spaces.gif)

### **Filtre**

[createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) kullanarak bir silme (wipe) seçin. [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype) ve [getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) sırasıyla filtreyi, yönü ve şekli ortaya çıkarma ya da gizleme durumunu belirler.

Bu örnek, sağ yön alt türüyle şekli iki saniyede ortaya çıkaran bir silme efekti yapılandırır. Filtre ayarları, efekt içindeki davranışa aittir; bu yüzden ön ayarın orijinal işlemleri kaldırıldıktan sonra yapılandırılır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Özellik**

[createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) kullanarak şeffaflığı (opacity) animasyonlayın. [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo) ve [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) string’ler, [getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) ve [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode) kullanılarak yorumlanır. Üç parametreyi rastgele ayarlamak yerine uç noktaları ya da göreli bir ofseti seçin.

Burada seçilen özellik şeffaflık ve sayısal string’ler %25 şeffaflıktan tam şeffaflığa bir değişimi temsil eder. Doğrusal interpolasyon bu değerler arasında kademeli bir değişim tanımlar. Başka bir özelliğe uyarlarken, o özelliğe uygun bir değer türü ve uç nokta değerleri seçin.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Ayarla**

[createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) kullanarak [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo) aracılığıyla görünürlük atayın. Bir ayar davranışı uç noktalar arasında interpolasyon yapmaz.

Örnek, görünürlük özelliğini seçer ve davranış çalıştığında `visible` string’ini atar. Bu dikdörtgen zaten minimal sunumda görünür olduğundan, atama tek başına belirgin bir görsel değişim üretmeyebilir. Bu tür bir işlem, şeklin ne zaman gizleneceğini ya da görüneceğini de kontrol eden daha büyük bir etkinin parçası olduğunda yararlıdır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Komut**

[createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) kullanın ve [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString) ve [getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget) yapılandırın. Çalışma dizinine `sample.wav` adlı bir WAV kaydı koyun. Bu örnek, [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) ile kaydı yerleştirir ve ses çerçevesine bir oynatma komutu ekler.

Ses çerçevesi hem etkinin hedefi hem de komutun hedefidir. Bu, oynatma isteğini gömülü kayda bağlar; tek başına bir komut string’i hangi medya nesnesinin kontrol edileceğini belirlemez. Etki, slayt gösterisi sırasında bir tıklama ile başlaması için yapılandırılır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

Kaydetmek, komutu `command.pptx` içinde saklar; kaydı çalmaz. Oynatma, komutu ve medya hedefini destekleyen bir slayt gösterisi oynatıcı gerektirir.

## **Davranış Koleksiyonunu Yönetme**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove) ve [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt) destekler. Bu örnek `rotation.pptx` dosyasını açar, ölçeklendirme ekler, bunu döndürmeden önce yerleştirir ve döndürmeyi kaldırır. Aynı nesneyi kaldırıp yeniden eklemek, bir kopya oluşturmadan konumunu değiştirir.

Düzenleme sırası koleksiyonu döndürme‑ölçeklemeden ölçek‑döndürmeye, ardından sadece ölçeğe değiştirir. İndeksler mevcut koleksiyona göre değerlendirilir; kaldırma işlemi yeniden sıralamadan sonra döndürmenin yeni indeksini kullanır. Son enumarasyon, kaydedilecek davranışı doğrular.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Çıktı `ScaleEffect` olur: sadece ölçekleme kalır. Koleksiyon sırası tek başına davranışları ardışık çalıştırmaz. Tüm işlemleri değiştirdiğinizde koleksiyonu temizleyin.

## **Davranış Zamanlamasını Yapılandırma**

[Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming), [Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming) bağımsız olarak [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/) nesnesini açığa çıkar. Etki zamanlaması kapsayan etkiyi planlarken, davranış zamanlaması içindeki bir işlemi tanımlar.

### **Süre, Gecikme, Tekrar ve Hızlandırma Ayarlama**

`rotation.pptx` dosyasını açın ve saniye cinsinden süreyi ([getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration)) ve tetikleme gecikmesini ([getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime)) ayarlayın, ardından [setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount) ile tekrar sayısını yapılandırın. [getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) ve [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) sürenin kesirleridir; toplamlarının en fazla 1 olmasını sağlayın.

Girdi dosyası, döndürme örneğinde oluşturulan dosyadır; burada ilk davranışın bir döndürme olduğu bilinmektedir. Bu örnek yalnızca o davranışın zamanlamasını değiştirir; 90 derecelik açı korunur. Açıyı ve zamanlamayı ayrı tutmak, animasyonu yeniden inşa etmeden hızı ayarlamayı kolaylaştırır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Davranış iki saniyelik bir süre, yarım saniyelik bir gecikme ve 3 tekrar sayısı kullanır. Süresinin ilk ve son %20’si hızlandırma ve yavaşlatma için ayrılmıştır.

Diğer tekrar politikaları arasında [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide) ve [getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick) bulunur; hepsini aynı anda etkinleştirmek yerine birini seçin. [getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) ileri geçişten sonra animasyonu geriye oynatır. Hızlandırma ve yavaşlatma, kesintisiz değişikliklere uygulanır; kesikli atamalara veya komutlara uygulanmaz.

## **Bir Hareket Yolu Oluşturma**

[createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) kullanarak hareket oluşturun. [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo) ve [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) yüzde tabanlı koordinatları veya ofsetleri tanımlar. Düzenlenebilir bir rota için bir [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) oluşturun ve [MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath) ile atayın. [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) yol komutlarını saklar.

[MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) işlemi seçer:

| Komut | Nokta Sayısı | Anlam |
| --- | --- | --- |
| MoveTo | Bir | Başlangıç konumunu ayarlar. |
| LineTo | Bir | Düz bir segment boyunca son noktasına hareket eder. |
| CurveTo | Üç | İki kontrol noktası ve bir son nokta ile tanımlanan kübik bir eğriyi izler. |
| CloseLoop | Yok | Başlangıç konumuna döner. |
| End | Yok | Yolu sonlandır. |

[MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) köşe veya pürüzsüz noktalar gibi nokta‑düzenleme özelliklerini tanımlar. Komut türünü değiştirmez. Aşağıdaki eğri örneği için bir eğri nokta türü, düz segmentler için bir köşe nokta türü kullanın.

Yol koordinatları slayt boyutlarına göre normalize edilir: X 0.25 birim, slayt genişliğinin çeyreğini temsil eder, 0.25 puan değil. Pozitif Y aşağı doğru ilerler. Mutlak komutlar yol koordinat sisteminde konumları belirtirken, göreli komutlar mevcut konumdan ofset belirtir. Bu, [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin) ile yolun referans çerçevesini, [getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode) ile şekil hareket ettirildiğinde yolun nasıl taşınacağını kontrol eder.

### **Düz Bir Yol Oluşturma**

Başlangıç noktası, bir düz segment ve bir son komut içeren bir hareket davranışı oluşturun. [MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) komut türünü, noktalarını, nokta türünü ve göreli‑koordinat bayrağını alır.

Başlangıç komutu (0, 0) oluşturur ve çizgi (0.25, 0)’da sona erer; böylece rota slayt genişliğinin çeyreği kadar yatay bir deplasman alır. Son komutun koordinat noktası yoktur. Yol atandıktan sonra, hareket davranışı efektiyle ilişkilendirilerek bu rota dikdörtgene bağlanır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` bir hareket davranışı ve üç yol komutu içerir. Aşağıdaki dosya‑düzenleme örnekleri bu yapıyı kullanır.

### **Mutlak ve Göreli Koordinatları Karşılaştırma**

Bu iki yol nesnesi aynı rotayı tanımlar. Mutlak komut (0.3, 0.1)’de biter; göreli komut mevcut konuma (0.1, 0.1) ekleyerek (0.2, 0)’a ulaşır.

Her iki yol da aynı konumda başlar. Göreli çizgi için X ve Y ofsetlerini mevcut konuma ekleyerek son noktayı elde edin; mutlak çizgi için doğrudan son noktayı okuyun. Bayrağı dönüştürmeden değiştirmek farklı bir rota tanımlar.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

Her iki yolu da bir hareket davranışına atayarak sunumda kullanın. Son Boolean argüman, o komut için göreli koordinatları seçer.

### **Bir Çizgiyi Eğriyle Değiştirme**

`motion.pptx` dosyasını açın ve çizgi komutunu kübik bir eğriyle değiştirin. İlk olarak iki kontrol noktasını, ardından son noktayı sağlayın.

Başlangıç konumu önceki komut tarafından sağlanır. İlk iki nokta eğriyi şekillendirir, üçüncü ise hedefidir; üç ardışık hedef değildir. Komut türünü, nokta‑düzenleme türünü ve nokta dizisini birlikte güncellemek, segmentin yeni geometrisiyle tutarlı kalmasını sağlar.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`curve.pptx` içindeki yol hâlâ üç komuta sahiptir; orta komut artık bir eğri tanımlar.


<!-- visual-explanation:custom-animation:start -->
[![Turuncu düz segment .25,0 noktasında biter; mavi kübik değişimi iki etiketli kontrol noktası kullanır ve .3,.1 noktasında biter.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Orijinal çizgi (0.25, 0) noktasında biter. Kübik değişimi, kontrol noktaları (0.1, 0) ve (0.2, 0.1) kullanır, ardından (0.3, 0.1) noktasında biter. Önceki komut başlangıcı sağlar; kontrol noktaları ardışık hedefler değildir.*
<!-- visual-explanation:custom-animation:end -->

## **Kaydedilmiş Bir Yolu İnceleme ve Düzenleme**

[MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) her biri [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType) ve [isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative) yöntemlerini sunar. Aşağıdaki örnekler `motion.pptx` içindeki üç‑komutluk yolu kullanır. Rastgele bir girdi için, düzenlemeden önce hedef efekti bulun, komut türlerini ve nokta sayılarını indeksle kontrol edin.

### **Komutları ve Koordinatları Okuma**

Yolu değiştirmeden okuyun. End ve close‑loop komutlarının noktaya ihtiyacı yoktur; bu yüzden null nokta dizisine izin verin.

Çıktı, her sayısal komut türünü göreli‑koordinat bayrağıyla eşleştirir, ardından noktalarını listeler. Bu, yolu değiştirmeden önce bir noktanın bir ofset mi yoksa bir konum mu olduğunu ayırt etmenizi sağlar. Eğri üç nokta listeler, bu dosyadaki düz çizgi ise yalnızca bir nokta listeler.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Liste bir başlangıç noktası, (0.25, 0)’da sona eren mutlak bir çizgi ve bir end komutu içerir.

### **Bir Uç Noktayı Değiştirme**

`motion.pptx` dosyasını açın ve çizginin nokta dizisini değiştirerek uç noktasını hareket ettirin.

Girdi dosyasında indeks 0 başlangıç komutu, indeks 1 ise çizgidir. Çizginin tek noktasını değiştirerek hedefini komut türünü, zamanlamasını veya koleksiyon içindeki konumunu etkilemeden değiştirirsiniz. Komut mutlak koordinat kullandığı için yeni çift bir konumu temsil eder, ek bir ofset değil.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion-endpoint.pptx` içindeki çizgi (0.4, 0.1)’de biter; orijinal dosya değişmemiştir.

### **Bir Segmenti Değiştirme**

[insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) ve [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) kullanarak `motion.pptx` içindeki çizgiyi değiştirin. Ekleme eski çizgiyi indeks 2’ye kaydırır.

Bu, mevcut koordinatları düzenlemek yerine bir komut nesnesini değiştirmeyi gösterir. Eklemeden sonra koleksiyon geçici olarak başlangıç komutu, yeni çizgi, eski çizgi ve end komutu içerir. İndeks 2’yi kaldırmak eski çizgiyi atar ve yeni rotayı bırakır.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Kaydedilen yol hâlâ üç komuta sahiptir; yeni çizgi (0.2, 0.1)’de biter ve end komutu en sonda yer alır.

## **Mevcut Bir Davranışı Değiştirme ve Doğrulama**

Davranışın indeksi bilinmiyorsa, türüne göre seçin. Bu örnek `rotation.pptx` dosyasını açar, [RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/) bulur, açıyı değiştirir ve yeniden açtıktan sonra kaydedilen değeri kontrol eder.

Tür kontrolü, döndürme olmayan davranışların atlanmasını sağlar. İkinci yükleme dosyayı ayrı bir sunum nesnesine okur; böylece karşılaştırma bellekte hâlâ tutulan değer yerine kalıcı veriyi test eder. Bu örnek hâlâ bilinen etkinin ana sırada ilk olduğu varsayımını yapar; türüne göre davranış seçmek, rastgele bir sunumda doğru efekti bulmayabilir.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Çıktı `Rotation preserved: true` olur. Aynı tür‑kontrol modelini diğer davranışlara da uygulayın. Tam bir koruma kontrolü için hedef şekli, etki, davranış türleri ve sırası, zamanlama ve yol komutlarını karşılaştırın. Ondalıklı değerler için sayısal bir tolerans kullanın. Animasyon düzeni bilinmeyen bir sunum için, ana ve etkileşimli sıraların taranması hakkında daha fazla bilgi için [Read Shape Animations](/slides/tr/nodejs-java/shape-animation/#read-shape-animations) sayfasına bakın.

## **Davranış Sırası, Ön Ayarlar ve Oynatma**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) içindeki sıra, bir etkinin işlemlerinin saklanan düzenidir. Bu, her davranışın otomatik olarak öncekini bekleyeceği bir çalma listesi değildir. Zamanlama ve kapsayan etki planlamayı belirler. Davranışlar çakışabilir ve aynı özelliğe yönelik işlemler [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) ve [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate) aracılığıyla etkileşime girebilir. “Taşı, ardından döndür” gibi bir planlama için yalnızca koleksiyon yeniden sıralaması kullanılmamalı; bunun yerine açık zamanlamalar ya da [Shape Animation](/slides/tr/nodejs-java/shape-animation/) bölümünde açıklanan ayrı efektler kullanılmalıdır.

Etkinin [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) ve [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) ön ayarını tanımlar. Bunlar, düzenlenmiş bir davranış ağacının tam bir açıklaması değildir. Davranışları özelleştirmeden önce ön ayarı ve alt türü seçin: ön ayarı değiştirmek koleksiyonu yeniden oluşturur ve özel işlemlerinizi silebilir. Örneğin, özelleştirilmiş bir Spin etkisini Fade’a değiştirirseniz, döndürme davranışı set ve filter davranışlarıyla değiştirilebilir. Ön ayar veya alt tür değiştirildikten sonra koleksiyonu tekrar inceleyin. Ön ayar davranışlarını temizlemek, ön ayarın gerektirdiği görünürlük veya başlatma işlemlerini de kaldırabilir. Örnekler, görünür şekiller kullanır ve davranışları değiştirir; her ön ayarın tüm uygulamasını yeniden inşa etmezler.

## **Biçim Uyumluluğu**

Bir korunmuş davranış ağacı, her görüntüleyicide veya dışa aktarım render’ında aynı oynatmayı garantilemez. Kaydedilen veriyi ve render edilmiş çıktıyı ayrı ayrı kontrol edin.

| Biçim veya çıktı | Ne kontrol edilmelidir |
| --- | --- |
| PPTX | Bu örneklerde birincil format olarak kullanın. Düzenlenebilir davranış ağacını doğrulamak için yeniden açın, ardından hedef PowerPoint sürümünde oynatmayı kontrol edin. |
| PPT | Eski ikili temsil PPTX’ten farklı olabilir. Ayrı bir kaydet‑yeniden‑aç döngüsü ve oynatma testi yapın; PPTX çıktısının başarılı olması, her özel kombinasyonun desteklendiği anlamına gelmez. |
| PDF, PNG, JPEG ve diğer statik slayt görüntüleri | Statik slayt temsili sağlar, oynanabilir bir davranış zaman çizelgesi veya garantili son animasyon karesi içermez. |
| [HTML5](/slides/tr/nodejs-java/export-to-html5/) | Dışa aktarma seçeneklerinde şekil animasyonu etkinleştirildiğinde desteklenen animasyonları oynatabilir. Tarayıcıda özel kombinasyonları test edin. |
| [Animated GIF](/slides/tr/nodejs-java/convert-powerpoint-to-animated-gif/) | Render edilmiş kareleri depolar, düzenlenebilir davranışları veya tıklama‑tetiklenmiş etkileşimi içermez. Gerçek render edilen hareketi kontrol edin. |
| [Video](/slides/tr/nodejs-java/convert-powerpoint-to-video/) | Animasyon karelerini render eder ve videoya kodlar. Destek, renderlayıcının [supported animations and effects](/slides/tr/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects) ile sınırlıdır; komutlar ve etkileşimli olaylar düzenlenebilir bir zaman çizelgesi haline gelmez. |

## **SSS**

**Neden bir efekt, herhangi bir davranış eklemediğim halde davranışlar içeriyor?**

Önceden tanımlanmış bir efekt oluşturmak, temel işlemlerini de oluşturabilir. Davranışları genişletmek mi yoksa değiştirmek mi istediğinize karar vermeden önce bunları inceleyin.

**Bir davranışı başa taşıdığımda önce mi oynatılır?**

Mutlaka değil. Koleksiyon sırası zamanlama yerine geçmez. Gecikmeleri, süreleri ve aynı özelliğe yönelik işlemler arasındaki etkileşimleri kontrol edin.

**Neden bir end komutunun noktası yok?**

Yolun sonunu işaret eder ve koordinat gerektirmez. Dosyadan okunan bir yolu incelerken null nokta dizisine bakın.

**Başarılı bir tur dönüş (round‑trip) oynatmayı onaylamak için yeterli mi?**

Hayır. Yeniden açmak, kontrol ettiğiniz özelliklerin korunup korunmadığını doğrular. Görsel davranışı onaylamak için slayt gösterisi oynatıcıyı veya animasyon dışa aktarımını ayrı ayrı test edin.