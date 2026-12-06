---
title: PHP'de Özel Animasyon Davranışlarını Oluşturma ve Değiştirme
linktitle: Özel Animasyon
type: docs
weight: 151
url: /tr/php-java/custom-animation/
keywords:
- özel animasyon
- animasyon davranışı
- hareket yolu
- PowerPoint
- sunum
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java ile PowerPoint sunumlarında özel animasyon davranışlarını ve düzenlenebilir hareket yollarını oluşturun, inceleyin ve değiştirin."
---
## **Genel Bakış**

Özel animasyon davranışları, bir animasyon etkisi içinde renk değiştirme, şekil döndürme veya düzenlenebilir bir hareket yolu izleme gibi bireysel işlemleri kontrol etmenizi sağlar. Bu kılavuz, davranışları nasıl oluşturup birleştireceğinizi, zamanlamalarını nasıl yapılandıracağınızı, mevcut animasyonları nasıl inceleyeceğinizi ve değiştireceğinizi ve özelliklerinin bir sunumu kaydedip yeniden açtıktan sonra da korunup korunmadığını nasıl doğrulayacağınızı gösterir.

Önceden tanımlı efektler ve tıklama tetikleyicileri için **[Şekil Animasyonu](/slides/tr/php-java/shape-animation/)** bölümüne bakın.

## **Animasyon Modelini Anlayın**

Bir animasyon **Zaman Çizelgesi → Sıra → Etki → Davranışlar** olarak düzenlenir:

- Her slayt, ana sırasını ve etkileşimli sıralarını içeren bir zaman çizelgesine sahiptir.
- Bir [Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) etkileri içerir; bu etkiler farklı şekilleri hedefleyebilir.
- Bir [Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) hedef şekli, ön ayarı, alt türü ve etki zamanlamasını tanımlar.
- [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) tarafından döndürülen koleksiyon, rengi değiştirme, taşıma, döndürme, özellik ayarlama gibi etkiyi uygulayan işlemleri içerir.

## **Tek Tek Davranışları Oluşturun**

Bir etki yaratmak ve [getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) koleksiyonuna erişmek için [Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect) çağırın. Bir ön ayar bu koleksiyonu otomatik olarak doldurabilir. Ön ayarı genişletirken işlemlerini tutun veya kasıtlı olarak değiştirecekseniz [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear) kullanın.

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) aşağıda gösterilen sekiz davranış türünü oluşturur. Hareket, **[Bir Hareket Yolu Oluştur](#build-a-motion-path)** bölümünde ele alınır. Her kod parçacığı gerekli `use` ifadelerini içerir ve PHP/Java Bridge ile Aspose.Slides PHP kitaplığının yüklendiğini varsayar. Sonraki düzenleme örnekleri hangi çıktı dosyasını kullandıklarını belirtir.

### **Döndürme**

Bir döndürme oluşturmak için [createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect) kullanın. [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) derece cinsinden göreceli bir açı belirtir; [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) ve [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) uç noktaları tanımlar.

Örnek, bir Spin etkisiyle başlar, ön ayar işlemlerini bir döndürme davranışıyla değiştirir ve bu işleme iki saniyelik bir süre verir. 90 derecelik göreceli açı, şeklin başlangıç yönünden çeyrek dönüş anlamına gelir; bu yüzden açık bir başlangıç açısına gerek yoktur.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Spin, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $rotation = $factory->createRotationEffect();
    $rotation->setBy(90);
    $rotation->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($rotation);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`rotation.pptx` bir şekil ve bir döndürme davranışı içerir. Aşağıdaki koleksiyon, zamanlama ve döndürme‑düzenleme örnekleri bu dosyayı kullanır.

### **Ölçeklendirme**

X/Y yüzde değerleriyle [createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) kullanın: [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) ve [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) başlangıç ve bitiş boyutlarını tanımlarken, [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) göreceli bir değişikliği tanımlar. Burada 100, özgün boyutu temsil eder.

Örnek, iki saniye içinde her iki boyutu %100'den %125'e yükseltir. Yatay ve düşey yüzde değerlerinin eşit olması şeklin oranını korur; farklı yüzde değerleri bir boyutu diğerine göre daha fazla uzatır.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::GrowShrink, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $initialSize = new Point2DFloat(100, 100);
    $scale->setFrom($initialSize);
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($scale);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "scale.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Renk**

[ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace) ile [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom) ve [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo) dolgu renkleri arasındaki geçişi PowerPoint'in nasıl yorumlayacağını seçin. [ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) kırmızı, yeşil ve mavi kanalları ara değer olarak alır. HSL, ton, doygunluk ve açıklık kullanır. HSL için [ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) [saat yönünde veya saat yönünün tersinde](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/) renk çarkı etrafındaki yolu seçer. Her iki yön de şekil yerinde kalırken başlangıç renginden bitiş rengine doğru oynar.

Örnek, üç dikdörtgenin dolgusunu kırmızıdan maviye animasyonlamak için [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect) kullanır. Üçü aynı anda başlar ve altı saniye sürer.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\ColorDirection;
use aspose\slides\ColorSpace;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$red = new Java("java.awt.Color", 255, 0, 0);
$blue = new Java("java.awt.Color", 0, 0, 255);

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $factory = new BehaviorFactory();

    $labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    $spaces = [ColorSpace::RGB, ColorSpace::HSL, ColorSpace::HSL];
    $directions = [ColorDirection::Clockwise, ColorDirection::Clockwise, ColorDirection::CounterClockwise];

    $x = 30;
    foreach ($labels as $i => $label) {
        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 190, 210, 120);
        $shape->addTextFrame($label);
        $shape->getFillFormat()->setFillType(FillType::Solid);
        $shape->getFillFormat()->getSolidFillColor()->setColor($red);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::ChangeFillColor, EffectSubtype::None, EffectTriggerType::WithPrevious);
        $effect->getBehaviors()->clear();

        $color = $factory->createColorEffect();
        $color->getProperties()->add(BehaviorProperty::getFillColor()->getValue());
        $color->getFrom()->setColor($red);
        $color->getTo()->setColor($blue);
        $color->setColorSpace($spaces[$i]);
        $color->setDirection($directions[$i]);
        $color->getTiming()->setDuration(6);
        $effect->getBehaviors()->add($color);

        $x += 225;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "color-spaces.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`color-spaces.pptx` dosyasını PowerPoint'te açın ve slayt gösterisini başlatmak için **F5** tuşuna basın. Dönüşüm ortasında dolgulara bakın. RGB dikdörtgeni koyu mor, saat yönündeki HSL dikdörtgeni yeşil ve saat yönünün tersindeki HSL dikdörtgeni parlak magenta üzerinden geçer.

![Üç dikdörtgenin PowerPoint'te sırasıyla koyu mor, yeşil ve magenta üzerinden kırmızıdan maviye değişmesi.](color-spaces.gif)

### **Filtre**

Bir silme (wipe) seçmek için [createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect) kullanın. [getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype) ve [getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) filtreyi, yönü ve şekli ortaya çıkarıp gizleyeceğini belirler.

Bu örnek, sağ yön alt türünü kullanarak şekli ortaya çıkaran iki saniyelik bir silme efekti yapılandırır. Filtre ayarları etki içindeki davranışa aittir; bu nedenle ön ayarın orijinal işlemleri kaldırıldıktan sonra ayarlanırlar.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FilterEffectRevealType;
use aspose\slides\FilterEffectSubtype;
use aspose\slides\FilterEffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Wipe, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $filter = $factory->createFilterEffect();
    $filter->setType(FilterEffectType::Wipe);
    $filter->setSubtype(FilterEffectSubtype::Right);
    $filter->setReveal(FilterEffectRevealType::In);
    $filter->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($filter);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "filter.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Özellik**

Şeffaflığı animasyonlamak için [createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect) kullanın. [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo) ve [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) üçü de [getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) ve [getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode) tarafından yorumlanan dize değerleridir. Üçünü de rastgele ayarlamaktan kaçının; uç noktaları ya da bir göreceli kaydırma seçin.

Burada seçilen özellik şeffaflıktır ve sayısal dizeler %25 şeffaflıktan tam şeffaflığa bir değişimi temsil eder. Doğrusal ara değer, bu değerler arasındaki yavaşça değişimi tanımlar. Başka bir özelliğe uyarlarken, o özelliğe uygun bir değer türü ve uç nokta değerleri seçin.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\PropertyCalcModeType;
use aspose\slides\PropertyValueType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Fade, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $property = $factory->createPropertyEffect();
    $property->getProperties()->add(BehaviorProperty::getStyleOpacity()->getValue());
    $property->setValueType(PropertyValueType::Number);
    $property->setCalcMode(PropertyCalcModeType::Linear);
    $property->setFrom("0.25");
    $property->setTo("1");
    $property->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($property);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "property.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Ata**

Görünürlüğü atamak için [createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect) kullanın ve [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo) ile değer atayın. Bir set davranışı uç noktalar arasında ara değer üretmez.

Örnek, görünürlük özelliğini seçer ve davranış çalıştığında dize `visible` atar. Dikdörtgen bu minimal sunumda zaten görünür olduğundan, atama tek başına belirgin bir görsel değişiklik üretmeyebilir. Bu tür bir işlem, şeklin ne zaman gizleneceğini ya da görüneceğini kontrol eden daha büyük bir etkinin parçası olarak faydalıdır.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Appear, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $set = $factory->createSetEffect();
    $set->getProperties()->add(BehaviorProperty::getStyleVisibility()->getValue());
    $set->setTo("visible");

    $effect->getBehaviors()->add($set);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "set.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Komut**

[createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) kullanın ve [getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString) ve [getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget) özelliklerini yapılandırın. Çalışma dizinine `sample.wav` adlı bir WAV kaydı koyun. Bu örnek, [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) ile gömülmüş ses çerçevesi ekler ve çalma komutunu bu çerçeveye bağlar.

Ses çerçevesi hem etkinin hem de komutun hedefidir. Bu, çalma isteğini gömülü kayda bağlar; yalnız bir komut dizesi hangi ortam nesnesinin kontrol edileceğini belirtmez. Etkin, slayt gösterisi sırasında bir tıklama ile başlayacak şekilde ayarlanır.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\CommandEffectType;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $audioPath = $baseDirectory . DIRECTORY_SEPARATOR . "sample.wav";
    $audioStream = new Java("java.io.FileInputStream", $audioPath);
    try {
        $audioFrame = $slide->getShapes()->addAudioFrameEmbedded(100, 100, 40, 40, $audioStream);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($audioFrame, EffectType::MediaPlay, EffectSubtype::None, EffectTriggerType::OnClick);
        $effect->getBehaviors()->clear();

        $factory = new BehaviorFactory();
        $command = $factory->createCommandEffect();
        $command->setType(CommandEffectType::Call);
        $command->setCommandString("play");
        $command->setShapeTarget($audioFrame);

        $effect->getBehaviors()->add($command);

        $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "command.pptx", SaveFormat::Pptx);
    } finally {
        $audioStream->close();
    }
} finally {
    $presentation->dispose();
}
```

Kaydetme, komutu `command.pptx` dosyasına yazar; kaydı oynatmaz. Oynatma, komutu ve medya hedefini destekleyen bir slayt gösterisi oynatıcı gerektirir.

## **Davranış Koleksiyonunu Yönetme**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) **[add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add)**, **[insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert)**, **[remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove)** ve **[removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt)** metodlarını destekler. Bu örnek, `rotation.pptx` dosyasını açar, ölçekleme ekler, döndürmeden önce taşır ve döndürmeyi kaldırır. Aynı nesneyi kaldırıp yeniden eklemek, bir kopya oluşturmaz; sadece saklanan konumu değiştirir.

Düzenlemeler dizisi koleksiyonu `rotation–scale`tan `scale–rotation`a, ardından yalnızca `scale`a dönüştürür. Dizindeki indisler mevcut koleksiyona göre değerlendirilir; kaldırma işlemi yeniden sıralamadan sonra döndürmenin yeni indeksini kullanır. Son sayma, hangi davranışın kaydedileceğini onaylar.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $behaviors = $effect->getBehaviors();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $behaviors->add($scale);

    $behaviors->remove($scale);
    $behaviors->insert(0, $scale);
    $behaviors->removeAt(1);

    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        echo java_values($behavior->getClass()->getSimpleName()) . PHP_EOL;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "collection-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Çıktı `ScaleEffect` olur: yalnızca ölçekleme kalır. Koleksiyon sırası tek başına davranışları birbiri ardına zamanlamaz. Tüm operasyonları değiştirdiğinizde koleksiyonu temizleyin.

## **Davranış Zamanlamasını Yapılandırma**

Bir davranış, **[Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/)** nesnesi aracılığıyla kendi zamanlamasına sahiptir; bu zamanlama, [Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming) tarafından döndürülen zamanlamadan bağımsızdır. Etki zamanlaması, kapsayan etkiyi planlarken; davranış zamanlaması, içinde gerçekleşen bir işlemi tanımlar.

### **Süre, Gecikme, Tekrar ve Hızlanma Ayarlama**

`rotation.pptx` dosyasını açın ve saniye cinsinden süreyi ([getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration)) ve tetikleme gecikmesini ([getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime)) ayarlayın; ardından **[setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount)** ile tekrar sayısını belirleyin. **[getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate)** ve **[getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate)**, sürenin kesirleridir; toplamları en fazla 1 olmalıdır.

Giriş dosyası, döndürme örneğinde oluşturulan dosyadır; ilk davranışın bir döndürme olduğu bilinir. Bu örnek yalnızca o davranışın zamanlamasını değiştirir; 90‑derecelik açı aynı kalır. Açıyı ve zamanlamayı ayrı tutmak, animasyonu yeniden oluşturmak zorunda kalmadan hızı ayarlamayı kolaylaştırır.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $rotation = $effect->getBehaviors()->get_Item(0);
    $rotation->getTiming()->setDuration(2);
    $rotation->getTiming()->setTriggerDelayTime(0.5);
    $rotation->getTiming()->setRepeatCount(3);
    $rotation->getTiming()->setAccelerate(0.2);
    $rotation->getTiming()->setDecelerate(0.2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "timing.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Davranış iki saniyelik bir süre, yarım saniyelik bir gecikme ve 3 tekrar sayısı kullanır. Süresinin ilk ve son %20’lik kısmı hızlanma ve yavaşlama için ayrılmıştır.

Diğer tekrar politikaları arasında **[getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration)**, **[getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide)** ve **[getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick)** bulunur; hepsini aynı anda etkinleştirmek yerine bir tanesini seçin. **[getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse)**, ileri geçişten sonra animasyonu tersine oynatır. Hızlanma ve yavaşlama, sürekli değişikliklere uygulanır; ayrık atamalar veya komutlar için geçerli değildir.

## **Bir Hareket Yolu Oluşturma**

[createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect) kullanarak hareket oluşturun. **[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom)**, **[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo)** ve **[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy)**, yüzde tabanlı koordinatlar ya da ofsetler tanımlar. Düzenlenebilir bir rota için bir **[MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/)** oluşturun ve **[MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath)** ile atayın. **[MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/)**, yol komutlarını saklar.

**[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/)** işlemi seçer:

| Komut | Noktalar | Anlam |
| --- | --- | --- |
| MoveTo | One | Başlangıç konumunu ayarlar. |
| LineTo | One | Düz bir segment boyunca uç noktasına taşır. |
| CurveTo | Three | İki kontrol noktası ve bir uç nokta ile tanımlanan kübik eğriyi izler. |
| CloseLoop | None | Başlangıç konumuna geri döner. |
| End | None | Yolu sonlandırır. |

**[MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/)** nokta düzenleme özelliklerini tanımlar; örneğin köşe veya yumuşak noktalar. Bu, komut türünün yerini almaz. Aşağıdaki eğri örneği için eğri nokta türü, düz segmentler için köşe nokta türü kullanın.

Yol koordinatları slayt boyutlarına göre normalize edilir: X yer değişimi 0.25, slayt genişliğinin çeyreğini temsil eder, 0.25 puan değildir. Y pozitif ise aşağı yönlüdür. Mutlak komutlar yol koordinat sistemindeki konumları belirtirken, göreceli komutlar mevcut konuma ofset ekler. Bu, **[getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin)** ile yolun referans çerçevesini, **[getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode)** ile şekil hareket ettirildiğinde yolun nasıl hareket edeceğini kontrol eder.

### **Düz Bir Yol Oluşturma**

Başlangıç noktası, bir düz segment ve bir bitiş komutu içeren bir hareket davranışı oluşturun. **[MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add)**, komut türünü, noktalarını, nokta türünü ve göreceli‑koordinat bayrağını alır.

Başlangıç komutu (0, 0) konumunu kurar; çizgi (0.25, 0)’da sona erer ve rotaya slayt genişliğinin çeyreği kadar yatay bir yer değiştirme verir. Bitiş komutunun koordinat noktası yoktur. Yol atandıktan sonra hareket davranışı etkine eklenirse, bu rota dikdörtgene bağlanır.

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionOriginType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::PathRight, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $motion = $factory->createMotionEffect();
    $motion->setOrigin(MotionOriginType::Layout);
    $motion->getTiming()->setDuration(2);

    $path = new MotionPath();
    $startPoints = [new Point2DFloat(0, 0)];
    $path->add(MotionCommandPathType::MoveTo, $startPoints, MotionPathPointsType::Auto, false);
    $endPoints = [new Point2DFloat(0.25, 0)];
    $path->add(MotionCommandPathType::LineTo, $endPoints, MotionPathPointsType::Corner, false);
    $path->add(MotionCommandPathType::End, [], MotionPathPointsType::None, false);

    $motion->setPath($path);
    $effect->getBehaviors()->add($motion);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion.pptx` üç yol komutlu bir hareket davranışı içerir. Aşağıdaki dosya‑düzenleme örnekleri bu yapıyı varsayar.

### **Mutlak ve Göreceli Koordinatları Karşılaştırma**

Bu iki yol nesnesi aynı rotayı tanımlar. Mutlak komut (0.3, 0.1)’de sona ererken, göreceli komut (0.1, 0.1)’i mevcut konuma (0.2, 0) ekler.

Her iki yol da aynı konumda başlar. Göreceli çizgi için X ve Y ofsetlerini mevcut konuma ekleyerek uç noktayı elde edin; mutlak çizgi için doğrudan uç noktayı okuyun. Bayrağı koordinatları dönüştürmeden değiştirmek farklı bir rota tanımlamaya yol açar.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;

$absolutePath = new MotionPath();
$absoluteStart = [new Point2DFloat(0.2, 0)];
$absolutePath->add(MotionCommandPathType::MoveTo, $absoluteStart, MotionPathPointsType::Auto, false);
$absoluteEnd = [new Point2DFloat(0.3, 0.1)];
$absolutePath->add(MotionCommandPathType::LineTo, $absoluteEnd, MotionPathPointsType::Corner, false);

$relativePath = new MotionPath();
$relativeStart = [new Point2DFloat(0.2, 0)];
$relativePath->add(MotionCommandPathType::MoveTo, $relativeStart, MotionPathPointsType::Auto, false);
$relativeOffset = [new Point2DFloat(0.1, 0.1)];
$relativePath->add(MotionCommandPathType::LineTo, $relativeOffset, MotionPathPointsType::Corner, true);
```

Her iki yolu da bir hareket davranışına atayarak sunumda kullanın. Son Boolean argüman, o komut için göreceli koordinatları seçer.


<!-- visual-explanation:custom-animation:start -->
[![Eşdeğer rotalar .2,0 noktasında başlayıp .3,.1 noktasında biter; biri mutlak uç nokta, diğeri göreceli .1,.1 ofset kullanır.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Her iki yol komutu da (0.3, 0.1)’de sona erer. Mutlak komut o uç noktayı belirtirken, göreceli komut (0.1, 0.1)’i mevcut konuma (0.2, 0) ekler. Diyagramlar yol‑koordinat aritmetiğini gösterir, slayt piksel ölçüsünü değil.*
<!-- visual-explanation:custom-animation:end -->

### **Bir Çizgiyi Eğriyle Değiştirme**

`motion.pptx` dosyasını açın ve çizgi komutunu bir kübik eğriyle değiştirin. Önce iki kontrol noktasını, ardından uç noktayı sağlayın.

Başlangıç konumu önceki komut tarafından sağlanır. İlk iki nokta eğriyi şekillendirirken üçüncü nokta hedefidir; üç ardışık hedef değildir. Komut türünü, nokta‑düzenleme türünü ve nokta dizisini birlikte güncellemek, segmentin yeni geometrisiyle tutarlı kalmasını sağlar.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $path->get_Item(1)->setCommandType(MotionCommandPathType::CurveTo);
    $path->get_Item(1)->setPointsType(MotionPathPointsType::CurveSmooth);
    $curvePoints = [new Point2DFloat(0.1, 0), new Point2DFloat(0.2, 0.1), new Point2DFloat(0.3, 0.1)];
    $path->get_Item(1)->setPoints($curvePoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "curve.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`curve.pptx` içindeki yol hâlâ üç komuta sahiptir; ortadaki komut artık bir eğri tanımlar.

## **Kaydedilmiş Bir Yolu İnceleme ve Düzenleme**

Her **[MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/)**, **[getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints)**, **[getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType)**, **[getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType)** ve **[isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative)** metodlarını açığa çıkar. Aşağıdaki örnekler `motion.pptx` içindeki bilinen üç‑komutlu yolu kullanır. Rastgele bir giriş dosyası için, düzenlemeden önce istenen etkiyi bulun ve komut türlerini ve nokta sayısını kontrol edin.

### **Komutları ve Koordinatları Okuma**

Yolu değiştirmeden okuyun. Bitiş ve kapanış‑döngü komutları nokta gerektirmez; bu yüzden boş bir nokta dizisine izin verin.

Çıktı, her sayısal komut türünü göreceli‑koordinat bayrağıyla eşleştirir ve ardından noktalarını listeler. Bu, bir uç nokta mı yoksa bir ofset mi olduğunu değişiklik yapmadan önce ayırt etmenizi sağlar. Eğri üç nokta listeler; bu dosyadaki düz çizgi yalnız bir nokta listeler.

```php
use aspose\slides\Presentation;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $commandCount = java_values($path->getCount());
    for ($i = 0; $i < $commandCount; $i++) {
        $segment = $path->get_Item($i);
        $commandType = java_values($segment->getCommandType());
        $relative = java_values($segment->isRelative()) ? "true" : "false";
        echo $commandType . ", relative: " . $relative . PHP_EOL;
        $points = $segment->getPoints();
        if (!java_is_null($points)) {
            foreach ($points as $point) {
                echo "X=" . java_values($point->getX()) . ", Y=" . java_values($point->getY()) . PHP_EOL;
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

Liste, bir başlangıç noktası, (0.25, 0)’da sona eren mutlak bir çizgi ve bir bitiş komutu içerir.

### **Bir Uç Noktayı Değiştirme**

`motion.pptx` dosyasını açın ve çizginin nokta dizisini değiştirerek uç noktasını taşıyın.

Girdi dosyasında indeks 0 başlangıç komutu, indeks 1 ise çizgidir. Çizginin tek noktasını değiştirmek, komut türünü, zamanlamasını veya koleksiyondaki konumunu etkilemeden hedefini değiştirir. Komut mutlak koordinatlar kullandığı için yeni çift bir konum belirtir, ek bir ofset değil.

```php
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $motion = $effect->getBehaviors()->get_Item(0);
    $endPoints = [new Point2DFloat(0.4, 0.1)];
    $motion->getPath()->get_Item(1)->setPoints($endPoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-endpoint.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion-endpoint.pptx` içindeki çizgi (0.4, 0.1)’de biter; orijinal dosya değişmemiştir.

### **Bir Segmenti Değiştirme**

[insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) ve [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt) kullanarak `motion.pptx` içindeki çizgiyi değiştirin. Ekleme, eski çizgiyi indeks 2’ye kaydırır.

Bu, mevcut koordinatları düzenlemek yerine bir komut nesnesini değiştirmeyi gösterir. Eklemeden sonra koleksiyon geçici olarak başlangıç komutu, yeni çizgi, eski çizgi ve bitiş komutunu içerir. İndeks 2‑yi kaldırmak eski çizgiyi siler ve yeni rotayı yerinde bırakır.

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $replacementPoints = [new Point2DFloat(0.2, 0.1)];
    $path->insert(1, MotionCommandPathType::LineTo, $replacementPoints, MotionPathPointsType::Corner, false);
    $path->removeAt(2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Kaydedilen yol hâlâ üç komuta sahiptir; yeni çizgi (0.2, 0.1)’de biter ve bitiş komutu son konumdadır.

## **Mevcut Bir Davranışı Değiştir ve Doğrula**

Davranışın indeksi bilinmiyorsa, türüne göre seçin. Bu örnek, `rotation.pptx` dosyasını açar, **[RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/)** nesnesini bulur, açıyı değiştirir ve yeniden açtıktan sonra kaydedilmiş değeri kontrol eder.

Tür kontrolü, döndürme olmayan davranışları atlamayı sağlar. İkinci yükleme, kaydedilmiş dosyayı ayrı bir sunum nesnesine okur; böylece karşılaştırma, bellekte hâlâ tutulan değerden ziyade kalıcı veriyi denetler. Bu örnek, bilinen etkinin ana sırada ilk olduğu varsayımını sürdürür; türüne göre davranış seçmek, rastgele bir sunumda doğru etkiyi bulmayabilir.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$rotationClass = new JavaClass("com.aspose.slides.IRotationEffect");

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $behaviors = $effect->getBehaviors();
    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        if (java_instanceof($behavior, $rotationClass)) {
            $rotation = $behavior;
            $rotation->setBy(180);
        }
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx", SaveFormat::Pptx);

    $reopened = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx");
    try {
        $savedEffect = $reopened->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

        $savedBehaviors = $savedEffect->getBehaviors();
        $savedBehaviorCount = java_values($savedBehaviors->getCount());
        for ($i = 0; $i < $savedBehaviorCount; $i++) {
            $behavior = $savedBehaviors->get_Item($i);
            if (java_instanceof($behavior, $rotationClass)) {
                $rotation = $behavior;
                $preserved = abs(java_values($rotation->getBy()) - 180) < 0.001;
                echo "Rotation preserved: " . ($preserved ? "true" : "false") . PHP_EOL;
            }
        }
    } finally {
        $reopened->dispose();
    }
} finally {
    $presentation->dispose();
}
```

Çıktı `Rotation preserved: true` olur. Aynı tür‑kontrol desenini diğer davranışlara da uygulayın. Tam bir koruma kontrolü için hedef şekil, etki, davranış türleri ve sırası, zamanlama ve yol komutları karşılaştırılmalı; kayan‑nokta değerleri için sayısal bir tolerans kullanılmalıdır. Animasyon yerleşimi bilinmeyen bir sunum için **[Şekil Animasyonlarını Oku](/slides/tr/php-java/shape-animation/#read-shape-animations)** bölümüne bakın.

## **Davranış Sırası, Ön Ayarlar ve Oynatma**

**[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/)** içindeki sıra, bir etkinin işlemlerinin saklanan sırasıdır. Bu, her davranışın otomatik olarak öncekini beklediği bir çalma listesi değildir. Zamanlama ve kapsayan etki planlamayı belirler. Davranışlar çakışabilir ve aynı özelliğe yönelik işlemler **[additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/)** ve **[accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/)** ayarlarıyla etkileşebilir. “Taşı, sonra döndür” gibi bir zamanlamayı yalnızca koleksiyon sırası ile sağlamaya çalışmayın; **[Şekil Animasyonu](/slides/tr/php-java/shape-animation/)** bölümünde açıklandığı gibi açık zamanlama veya ayrı etkiler kullanın.

Etkinin **[getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType)** ve **[getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype)** ön ayarını tanımlar; bunlar düzenlenmiş bir davranış ağacının tam açıklaması değildir. Ön ayar ve alt türü, davranışları özelleştirmeden önce seçin: ön ayarı değiştirmek koleksiyonu yeniden oluşturabilir ve özel işlemlerinizi silebilir. Örneğin, özelleştirilmiş bir Spin etkisini Fade’a değiştirirseniz, döndürme davranışı set ve filter davranışlarıyla değiştirilebilir. Bir ön ayar veya alt tür değiştirdikten sonra koleksiyonu yeniden inceleyin. Ön ayar davranışlarını temizlemek, ön ayarın ihtiyaç duyduğu görünürlük veya başlatma işlemlerini de kaldırabilir. Örneklerde kasıtlı olarak görünür şekiller kullanılmış ve davranışlar değiştirilmiştir; her ön ayarın tüm uygulamasını yeniden oluşturmazlar.

## **Biçim Uyumluluğu**

Korunan bir davranış ağacı, her görüntüleyici veya dışa aktarma motorunda aynı oynatımı garanti etmez. Kaydedilen veriyi ve oluşturulan çıktıyı ayrı ayrı kontrol edin.

| Format veya çıktı | Ne doğrulanmalı |
| --- | --- |
| PPTX | Bu örnekler için birincil biçim olarak kullanın. Düzenlenebilir davranış ağacını doğrulamak için yeniden açın, ardından hedef PowerPoint sürümünde oynatımı kontrol edin. |
| PPT | Eski ikili temsili PPTX’den farklı olabilir. Ayrı bir kaydet‑aç‑oynat döngüsü test edin; PPTX çıktısının başarılı olması, her özel kombinasyonun desteklendiği anlamına gelmez. |
| PDF, PNG, JPEG ve diğer statik slayt görselleri | Statik slayt temsili içerir; oynatılabilir bir davranış zaman çizelgesi veya kesin bir animasyon karesi garanti etmez. |
| [HTML5](/slides/tr/php-java/export-to-html5/) | Dışa aktarma seçeneklerinde şekil animasyonu etkinleştirildiğinde desteklenen animasyonları oynatabilir. Tarayıcıda özel kombinasyonları test edin. |
| [Animated GIF](/slides/tr/php-java/convert-powerpoint-to-animated-gif/) | Oluşturulmuş kareleri saklar; düzenlenebilir davranışları veya tıklama‑tetiklenen etkileşimleri içermez. Gerçek render edilmiş hareketi kontrol edin. |
| [Video](/slides/tr/php-java/convert-powerpoint-to-video/) | Animasyon karelerini render eder ve video olarak kodlar. Destek, renderlayıcının **[desteklediği animasyonlar ve efektler](/slides/tr/php-java/convert-powerpoint-to-video/#supported-animations-and-effects)** ile sınırlıdır; komutlar ve etkileşimli olaylar düzenlenebilir bir zaman çizelgesi oluşturmaz. |

## **SSS**

**Neden bir etki eklemeden önce davranışlar içeriyor?**

Önceden tanımlı bir etki, temel işlemlerini oluşturabilir. Ön ayarı genişletmek mi yoksa davranışlarını değiştirmek mi istediğinize karar vermeden önce bunları inceleyin.

**Bir davranışı başa taşımak, önce oynatılmasını sağlar mı?**

Zorunlu değil. Koleksiyon sırası zamanlamanın yerini tutmaz. Gecikmeleri, süreleri ve aynı özelliğe yönelik işlemler arasındaki etkileşimleri kontrol edin.

**Neden bir bitiş komutunun noktası yok?**

Yolun sonunu işaret eder ve koordinat gerekmez. Bir dosyadan okunan yolu incelerken boş bir nokta dizisi olup olmadığını kontrol edin.

**Başarılı bir tur dönüşü, oynatımı onaylamak için yeterli mi?**

Hayır. Yeniden açmak, kontrol ettiğiniz özelliklerin korunmasını teyit eder. Görsel davranışı doğrulamak için slayt gösterisi oynatıcısını ya da animasyonlu dışa aktarımı ayrı ayrı test edin.