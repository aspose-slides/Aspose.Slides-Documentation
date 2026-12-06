---
title: Java'da Özel Animasyon Davranışları Oluşturma ve Değiştirme
linktitle: Özel Animasyon
type: docs
weight: 151
url: /tr/java/custom-animation/
keywords:
- özel animasyon
- animasyon davranışı
- hareket yolu
- PowerPoint
- sunum
- Java
- Aspose.Slides
description: "Aspose.Slides for Java ile PowerPoint sunumlarında özel animasyon davranışları ve düzenlenebilir hareket yolları oluşturun, inceleyin ve değiştirin."
---
## **Genel Bakış**

Özel animasyon davranışları, bir animasyon efekti içinde renk değiştirme, şekil döndürme veya düzenlenebilir bir hareket yolu izleme gibi bireysel işlemleri kontrol etmenizi sağlar. Bu kılavuz, davranışların nasıl oluşturulup birleştirileceğini, zamanlamalarının nasıl yapılandırılacağını, mevcut animasyonların nasıl inceleneceğini ve değiştirileceğini ve özelliklerinin bir sunumu kaydedip yeniden açtıktan sonra da korunup korunmadığını gösterir.

Önceden tanımlı efektler ve tıklama tetikleyicileri için, **[Şekil Animasyonu](/slides/tr/java/shape-animation/)** bölümüne bakın.

## **Animasyon Modelini Anlamak**

Bir animasyon **Zaman Çizelgesi → Sıra → Efekt → Davranışlar** olarak düzenlenir:

- [getTimeline](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getTimeline--) yöntemi, ana sırasını ve etkileşimli sıralarını içeren slayt zaman çizelgesini döndürür.
- [ISequence](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/) farklı şekillere yönelik olabilecek efektleri içerir.
- [IEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/) hedef şekli, ön ayarı, alt türü ve efekt zamanlamasını tanımlar.
- [IEffect.getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) tarafından döndürülen koleksiyon, efekti uygulayan işlemleri (renk değiştirme, hareket, döndürme, bir özelliği ayarlama vb.) içerir.

## **Bireysel Davranışlar Oluşturma**

Bir efekt oluşturmak ve [getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) koleksiyonuna erişmek için [ISequence.addEffect](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) yöntemini çağırın. Bir ön ayar, bu koleksiyonu otomatik olarak doldurabilir. Ön ayarı genişletirken işlemlerini koruyun veya kasıtlı olarak değiştirmek istediğinizde [clear](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#clear--) yöntemini kullanın.

[IBehaviorFactory](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/) aşağıda gösterilen sekiz davranış türünü oluşturur. Hareket, **[Bir Hareket Yolu Oluşturma](#build-a-motion-path)** bölümünde ele alınır. Her snippet, gerekli importları içerir; yürütülebilir ifadelerini bir metoda yerleştirin. Sonraki düzenleme örnekleri hangi çıktı dosyasını kullandıklarını belirtir.

### **Döndürme**

Bir döndürme oluşturmak için [createRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) yöntemini kullanın. [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getBy--) göreceli açı (derece) belirler; [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getFrom--) ve [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getTo--) ise uç noktaları tanımlar.

Örnek, bir Spin efektiyle başlar, ön ayar işlemlerini tek bir döndürme davranışıyla değiştirir ve bu işleme iki saniyelik bir süre verir. 90 derece göreceli açı, şeklin başlangıç yönünden çeyrek dönüş anlamına gelir; bu nedenle açık bir başlangıç açısına gerek yoktur.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` bir şekil ve bir döndürme davranışı içerir. Aşağıdaki koleksiyon, zamanlama ve döndürme‑düzenleme örnekleri bu dosyayı kullanır.

### **Ölçekleme**

[X/Y] yüzde değerleriyle [createScaleEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) yöntemini kullanın: [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getFrom--) ve [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getTo--) başlangıç ve bitiş boyutunu, [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getBy--) ise göreceli değişimi tanımlar. Burada 100, özgün boyutu ifade eder.

Örnek, iki saniye içinde her iki boyutu %100’den %125’e büyütür. Yatay ve dikey yüzde değerleri eşit olduğunda şeklin oranı korunur; farklı yüzdeler bir boyutu diğerinden daha fazla uzatır.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new Point2D.Float(100, 100));
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Renk**

[İcolorEffect.setColorSpace](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setColorSpace-int-) ile [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getFrom--) ve [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getTo--) dolgu renkleri arasında PowerPoint’in nasıl ara değer üreteceğini seçin. [ColorSpace.RGB](https://reference.aspose.com/slides/java/com.aspose.slides/colorspace/#RGB) kırmızı, yeşil ve mavi kanalları arasında ara değer üretir. HSL ise renk tonu, doygunluk ve parlaklık kullanır. HSL için, [IColorEffect.setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setDirection-int-) yöntemi, renk tonu çarkı etrafında **[saat yönünde veya saat yönünün tersinde](https://reference.aspose.com/slides/java/com.aspose.slides/colordirection/)** yolu seçer. Her iki yön de şekil yerinde iken başlangıç rengine doğru bitiş rengine geçiş yapar.

Örnek, üç dikdörtgenin dolgusunu kırmızıdan maviye animasyonla değiştirmek için [createColorEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createColorEffect--) yöntemini kullanır. Üçü aynı anda başlar ve altı saniye sürer.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`color-spaces.pptx` dosyasını PowerPoint’te açın ve **F5** tuşuna basarak slayt gösterisini başlatın. Doldurmanın geçişin ortasındaki haline bakın. RGB dikdörtgeni koyu mor üzerinden, saat yönündeki HSL dikdörtgeni yeşil üzerinden, saat yönünün tersindeki HSL dikdörtgeni ise parlak macenta üzerinden geçer.

![Koyu mor, yeşil ve macenta üzerinden sırasıyla kırmızıdan maviye değişen üç dikdörtgen.](color-spaces.gif)

### **Filtre**

Bir silme efekti seçmek için [createFilterEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) yöntemini kullanın. [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getType--), [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getSubtype--) ve [getReveal](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getReveal--) sırasıyla filtrenin, yönün ve şeklin gösterilip gizleneceğini belirler.

Bu örnek, sağ yönde bir alt tür kullanarak şekli iki saniyelik bir silme efektiyle ortaya çıkarır. Filtre ayarları, efektin içindeki davranışa aittir; bu nedenle ön ayarın orijinal işlemleri kaldırıldıktan sonra yapılandırılır.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Özellik**

Şeffaflığı animasyonlamak için [createPropertyEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) yöntemini kullanın. [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getFrom--), [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getTo--) ve [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getBy--) dizeleri, [getValueType](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getValueType--) ve [getCalcMode](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getCalcMode--) ile yorumlanır. Üçünü aynı anda rastgele ayarlamak yerine uç noktaları ya da göreceli offset’i seçin.

Burada seçilen öznitelik şeffaflık olup, sayısal dizeler %25 şeffaflıktan tam şeffaflığa bir değişimi temsil eder. Doğrusal ara değer, bu iki değer arasında kademeli bir değişim tanımlar. Başka bir özniteliğe uyarlarken, o öznitelik için uygun bir değer türü ve uç değerleri seçin.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Ayarlama**

Görünürlüğü atamak için [createSetEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createSetEffect--) yöntemini kullanın ve [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iseteffect/#getTo--) ile değeri belirleyin. Bir set davranışı, uç noktalar arasında ara değer üretmez.

Örnek, görünürlük özniteliğini seçer ve davranış çalıştığında dize `visible` atar. Dikdörtgen bu minimal sunumda zaten görünür olduğundan, atama tek başına belirgin bir görsel değişiklik yaratmayabilir. Bu tür bir işlem, şeklin gizlenip gösterileceğini de kontrol eden daha büyük bir efektin parçası olarak yararlıdır.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Komut**

[createCommandEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) yöntemini kullanın ve [getType](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getType--), [getCommandString](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getCommandString--), [getShapeTarget](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getShapeTarget--) ayarlarını yapın. Çalışma dizinine `sample.wav` adlı bir WAV kaydı yerleştirin. Bu örnek, kaydı [addAudioFrameEmbedded](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) ile gömer ve ses çerçevesine bir oynatma komutu ekler.

Ses çerçevesi hem efektin hem de komutun hedefidir. Bu, oynatma isteğini gömülü kayda bağlar; yalnız bir komut dizesi hangi medya nesnesinin kontrol edileceğini belirtmez. Efekt, slayt gösterisi sırasında bir tıklama ile başlaması için yapılandırılır.

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

Kaydetme, komutu `command.pptx` içinde saklar; kayıt otomatik olarak çalınmaz. Oynatma, komutu ve medya hedefini destekleyen bir slayt gösterisi oynatıcı gerektirir.

## **Davranış Koleksiyonunu Yönetme**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) **[add](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-)**, **[insert](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-)**, **[remove](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-)** ve **[removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#removeAt-int-)** yöntemlerini destekler. Bu örnek, `rotation.pptx` dosyasını açar, ölçekleme ekler, ölçeklemeyi döndürmeden önce yerleştirir ve döndürmeyi kaldırır. Aynı nesneyi kaldırıp yeniden eklemek, kopya oluşturmadan konumunu değiştirir.

Düzenlemeler sırasıyla koleksiyonu **döndürme–ölçekleme** → **ölçekleme–döndürme** → **yalnız ölçekleme** şeklinde değiştirir. İndeksler geçerli koleksiyona göre değerlendirilir; kaldırma işlemi, yeniden sıralamadan sonraki döndürmenin yeni indeksini kullanır. Son sayma, kaydedilecek davranışı doğrular.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Çıktı `ScaleEffect`’tir: yalnızca ölçekleme kalır. Koleksiyon sırası, davranışları otomatik olarak birbiri ardına zamanlamaz; yalnız **clear** tüm işlemleri değiştirmek istediğinizde kullanılmalıdır.

## **Davranış Zamanlamasını Yapılandırma**

[IBehavior.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getTiming--) **[ITiming](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/)**’i **[IEffect.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getTiming--)**’den bağımsız olarak ortaya çıkar. Efekt zamanlaması kapsayan efekti planlarken, davranış zamanlaması içinde gerçekleşen bir işlemi tanımlar.

### **Süre, Gecikme, Tekrar ve İvme Ayarlama**

`rotation.pptx` dosyasını açın ve saniye cinsinden **[getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDuration--)** ile süreyi, **[getTriggerDelayTime](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getTriggerDelayTime--)** ile tetikleme gecikmesini ayarlayın; ardından **[setRepeatCount](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#setRepeatCount-float-)** ile tekrar sayısını belirleyin. **[getAccelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAccelerate--)** ve **[getDecelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDecelerate--)** değerleri sürenin kesirleridir; toplamları en fazla 1 olmalıdır.

Girdi dosyası, döndürme örneğinde oluşturulan dosyadır; ilk davranışın bir döndürme olduğu bilinir. Bu örnek yalnız o davranışın zamanlamasını değiştirir; 90‑derecelik açı aynı kalır. Açıyı ve zamanlamayı ayrı tutmak, animasyonu yeniden inşa etmeden hızı ayarlamayı kolaylaştırır.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Davranış iki saniyelik bir süre, yarım saniyelik bir gecikme ve 3 tekrar sayısı kullanır. Sürenin ilk ve son %20’lik kısmı ivme ve yavaşlama için ayrılmıştır.

Diğer tekrar politikaları **[getRepeatDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatDuration--)**, **[getRepeatUntilEndSlide](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilEndSlide--)**, **[getRepeatUntilNextClick](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilNextClick--)**; hepsini aynı anda etkinleştirmek yerine birini seçin. **[getAutoReverse](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAutoReverse--)** ileri geçişten sonra animasyonu tersine oynatır. İvme ve yavaşlama sürekli değişimlere uygulanır; kesikli atamaları veya komutları etkilemez.

## **Bir Hareket Yolu Oluşturma**

Hareket oluşturmak için [createMotionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) yöntemini kullanın. **[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getFrom--)**, **[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getTo--)** ve **[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getBy--)**, yüzde‑tabanlı koordinatları veya offset’leri tanımlar. Düzenlenebilir bir rota için **[MotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/motionpath/)** oluşturun ve **[IMotionEffect.setPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-)** ile atayın. **[IMotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/)** yol komutlarını saklar.

**[MotionCommandPathType](https://reference.aspose.com/slides/java/com.aspose.slides/motioncommandpathtype/)** işlemi seçer:

| Komut | Nokta Sayısı | Anlamı |
| --- | --- | --- |
| MoveTo | One | Başlangıç konumunu ayarlar. |
| LineTo | One | Düz bir segment boyunca son noktasına hareket eder. |
| CurveTo | Three | İki kontrol noktası ve bir son nokta tarafından tanımlanan kübik bir eğriyi izler. |
| CloseLoop | None | Başlangıç konumuna geri döner. |
| End | None | Yolu sonlandırır. |

**[MotionPathPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/motionpathpointstype/)** nokta‑düzenleme özelliklerini (köşe veya yumuşak nokta) tanımlar; komut türünün yerini tutmaz. Aşağıdaki eğri örneği için bir eğri nokta türü, düz segmentler için bir köşe nokta türü kullanın.

Yol koordinatları slayt boyutlarına göre normalleştirilir: X eksenindeki 0.25 kaydırma, slayt genişliğinin dörtte birini temsil eder, 0.25 puan değil. Pozitif Y aşağı doğru gider. **Absolute** komutlar yol koordinat sisteminde konum belirler; **relative** komutlar geçerli konuma offset ekler. Bu, **[getOrigin](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getOrigin--)** ile yolun referans çerçevesini, **[getPathEditMode](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getPathEditMode--)** ile şekil hareket ettirildiğinde yolun nasıl hareket edeceğini belirlemekten farklıdır.

### **Doğru Bir Yol Oluşturma**

Başlangıç noktası, bir düz segment ve bir **End** komutu içeren bir hareket davranışı oluşturun. **[IMotionPath.add](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#add-int-java.awt.geom.Point2D.Float---int-boolean-)** komut tipini, noktalarını, nokta tipini ve göreceli‑koordinat bayrağını alır.

Başlangıç komutu **(0, 0)** oluşturur ve çizgi **(0.25, 0)** noktasında sona erer; bu, rotanın slayt genişliğinin dörtte birine yatay bir kaydırma yapması demektir. **End** komutunun koordinat noktası yoktur. Yol atandıktan sonra, hareket davranışı efekte eklenerek bu rotayı dikdörtgene bağlar.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new Point2D.Float[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` bir hareket davranışı ve üç yol komutu içerir. Aşağıdaki dosya‑düzenleme örnekleri bu yapı üzerine kuruludur.

### **Mutlak ve Göreceli Koordinatları Karşılaştırma**

Bu iki yol nesnesi aynı rotayı tanımlar. Mutlak komut **(0.3, 0.1)** noktasında biter; göreceli komut mevcut konuma **(0.1, 0.1)** ekleyerek **(0.2, 0)** noktasına ulaşır.

Her iki yol da aynı konumdan başlar. Göreceli çizgi için, X ve Y offset’lerini mevcut konuma ekleyerek son noktayı elde edin; mutlak çizgi için son noktayı doğrudan okuyun. Bayrağı dönüştürmeden değiştirmek farklı bir rota tanımlar.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Her iki yolu da bir hareket davranışına atayarak bir sunumda kullanabilirsiniz. Son **Boolean** argüman, o komut için göreceli koordinatları seçer.

### **Bir Çizgiyi Eğriyle Değiştirme**

`motion.pptx` dosyasını açın ve çizgi komutunu bir kübik eğriyle değiştirin. Önce iki kontrol noktasını, ardından son noktayı sağlayın.

Başlangıç konumu, önceki komut tarafından sağlanır. İlk iki nokta eğriyi şekillendirirken, üçüncü nokta hedefidir; üçü de ardışık hedefler değildir. Komut tipini, nokta‑düzenleme tipini ve nokta dizisini birlikte güncellemek, segmentin yeni geometrisiyle tutarlı kalmasını sağlar.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.1f, 0), new Point2D.Float(0.2f, 0.1f), new Point2D.Float(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`curve.pptx` içindeki yol hâlâ üç komut içerir; orta komut artık bir eğri tanımlar.

<!-- visual-explanation:custom-animation:start -->
[![Turuncu düz segment .25,0’da sona erer; mavi kübik ikame iki işaretli kontrol noktasını ve .3,.1’de sona erer.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Orijinal çizgi (0.25, 0) noktasında biter. Kübik ikamesi (0.1, 0) ve (0.2, 0.1) kontrol noktalarını kullanır, ardından (0.3, 0.1)’de sona erer. Önceki komut başlangıcı sağlar; kontrol noktaları ardışık hedefler değildir.*
<!-- visual-explanation:custom-animation:end -->

## **Kaydedilmiş Bir Yolu İnceleme ve Düzenleme**

Her **[IMotionCmdPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/)**, **[getPoints](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPoints--)**, **[getCommandType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getCommandType--)**, **[getPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPointsType--)** ve **[isRelative](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#isRelative--)** metodlarını ortaya çıkarır. Aşağıdaki örnekler `motion.pptx` içindeki üç‑komutlu yolu kullanır. Rastgele bir girdi için, düzenlemeden önce hedef efekti bulun, komut türlerini ve nokta sayılarını kontrol edin.

### **Komutları ve Koordinatları Okuma**

Yolu değiştirmeden okuyun. **End** ve **CloseLoop** komutları nokta gerektirmez; bu nedenle null nokta dizisine izin verin.

Çıktı, her sayısal komut türünü göreceli‑koordinat bayrağıyla eşleştirir ve ardından noktalarını listeler. Bu, bir noktanın uç değer mi yoksa offset mi olduğunu değişiklik yapmadan önce ayırt etmenizi sağlar. Eğri üç nokta listeler; bu dosyadaki düz çizgi yalnız bir nokta listeler.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (Point2D.Float point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

Liste bir başlangıç noktası, **(0.25, 0)**’da biten mutlak bir çizgi ve bir **End** komutu içerir.

### **Uç Noktayı Değiştirme**

`motion.pptx` dosyasını açın ve çizginin nokta dizisini değiştirerek uç noktasını taşıyın.

Girdi dosyasında, indeks 0 başlangıç komutu, indeks 1 çizgidir. Çizginin tek noktasını değiştirmek, komut türünü, zamanlamasını veya koleksiyondaki konumunu etkilemeden hedefi değiştirir. Komut mutlak koordinat kullandığından, yeni çift bir konumu (offset değil) belirtir.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion-endpoint.pptx` içindeki çizgi **(0.4, 0.1)** noktasında biter; orijinal dosya değişmeden kalır.

### **Bir Segmenti Değiştirme**

`motion.pptx` içinde çizgiyi değiştirmek için **[insert](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#insert-int-int-java.awt.geom.Point2D.Float---int-boolean-)** ve **[removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#removeAt-int-)** yöntemlerini kullanın. Ekleme, eski çizgiyi indeks 2’ye kaydırır.

Bu, mevcut koordinatları düzenlemek yerine bir komut nesnesini değiştirmeyi gösterir. Eklemeden sonra koleksiyon geçici olarak **başlangıç komutu, yeni çizgi, eski çizgi, End** içerir. İndeks 2’yi kaldırmak eski çizgiyi atar ve yeni rotayı yerinde bırakır.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Kaydedilmiş yol hâlâ üç komut içerir; yeni çizgi **(0.2, 0.1)** noktasında biter ve **End** komutu son konumdadır.

## **Mevcut Bir Davranışı Değiştirip Doğrulama**

Davranışın indeksi bilinmiyorsa, tipine göre seçin. Bu örnek `rotation.pptx` dosyasını açar, **[IRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/)** bulur, açıyı değiştirir ve yeniden açtıktan sonra kaydedilen değeri kontrol eder.

Tip kontrolü, döndürme olmayan davranışları atlayarak döngünün yalnızca döndürme davranışlarını işlemesini sağlar. İkinci yükleme, dosyayı ayrı bir sunum nesnesine okur; böylece karşılaştırma bellekte hâlen tutulan değeri değil, kalıcı veriyi denetler. Bu örnek, bilinen etkinin ana sırada ilk olduğu varsayımını sürdürür; tip‑bazlı seçim, rastgele bir sunumda doğru etkinin bulunmasını garantilemez.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Çıktı `Rotation preserved: true` olur. Aynı tip‑kontrol desenini diğer davranışlara da uygulayın. Tam bir korunma denetimi için hedef şekil, efekt, davranış tipleri ve sırası, zamanlama ve yol komutlarını karşılaştırın. Ondalık değerler için sayısal bir tolerans kullanın. Animasyon düzeni bilinmeyen bir sunum için **[Şekil Animasyonlarını Oku](/slides/tr/java/shape-animation/#read-shape-animations)** bölümüne bakın.

## **Davranış Sırası, Ön Ayarlar ve Oynatma**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) içindeki sıra, bir efektin işlemlerinin saklanan sırasıdır. Bu, her davranışın otomatik olarak öncekini beklediği bir çalma listesi değildir; zamanlama ve kapsayan efekt planlamayı belirler. Davranışlar üst‑üstüne binerek çalışabilir ve aynı özelliğe yönelik işlemler **[getAdditive](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAdditive--)** ve **[getAccumulate](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAccumulate--)** ile etkileşebilir. “Taşı, sonra döndür” gibi bir sıralama için yalnız koleksiyon yeniden sıralaması yeterli değildir; **[Şekil Animasyonu](/slides/tr/java/shape-animation/)** bölümünde açıklandığı gibi açık zamanlama ya da ayrı efektler kullanın.

Efektin **[getType](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getType--)** ve **[getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getSubtype--)** ön ayarını tanımlar; bu, düzenlenmiş bir davranış ağacının tam açıklaması değildir. Ön ayar ve alt türü, davranışları özelleştirmeden önce seçin: ön ayarı değiştirmek koleksiyonu yeniden oluşturur ve özel işlemlerinizi silebilir. Örneğin, özelleştirilmiş bir Spin efektini Fade’a dönüştürmek, döndürme davranışını set ve filter davranışlarıyla değiştirebilir. Bir ön ayar veya alt tür değiştirildikten sonra koleksiyonu tekrar inceleyin. Ön ayar davranışlarını temizlemek, ön ayarın gerektirdiği görünürlük veya başlatma işlemlerini de kaldırabilir. Örnekler, görünür şekiller kullanır ve davranışları değiştirir; her ön ayarın bütün uygulamasını yeniden oluşturmaz.

## **Biçim Uyumluluğu**

Korunan bir davranış ağacı, her görüntüleyicide veya dışa aktarım render’ında aynı oynatmayı garantilemez. Kaydedilen veriyi ve render edilen çıktıyı ayrı ayrı kontrol edin.

| Biçim veya çıktı | Doğrulanması gereken |
| --- | --- |
| PPTX | Bu örneklerde birincil biçim olarak kullanılır. Düzenlenebilir davranış ağacını doğrulamak için yeniden açın, ardından hedef PowerPoint sürümünde oynatmayı test edin. |
| PPT | Eski ikili temsili PPTX’ten farklı olabilir. Ayrı bir kaydet‑aç‑oynat döngüsü test edin; PPTX çıktısının başarılı olması, her özel kombinasyonun desteklendiği anlamına gelmez. |
| PDF, PNG, JPEG ve diğer statik slayt görüntüleri | Statik slayt temsilidir; oynatılabilir bir zaman çizelgesi veya garantili bir nihai animasyon çerçevesi içermez. |
| [HTML5](/slides/tr/java/export-to-html5/) | Dışa aktarım seçeneklerinde **şekil animasyonu** etkinleştirildiğinde desteklenen animasyonları oynatabilir. Tarayıcıda özel kombinasyonları test edin. |
| [Animasyonlu GIF](/slides/tr/java/convert-powerpoint-to-animated-gif/) | İşlenmiş kareleri saklar; düzenlenebilir davranışları veya tıklama‑tetiklemeli etkileşimi içermez. Gerçek render edilen hareketi kontrol edin. |
| [Video](/slides/tr/java/convert-powerpoint-to-video/) | Animasyon karelerini render eder ve video olarak kodlar. Destek, renderlayıcının **[desteklenen animasyonlar ve efektler](/slides/tr/java/convert-powerpoint-to-video/#supported-animations-and-effects)** ile sınırlıdır; komutlar ve etkileşimli olaylar düzenlenebilir bir zaman çizelgesi haline gelmez. |

## **SSS**

**Neden bir efekt, herhangi bir davranış eklemeden önce zaten davranışlar içeriyor?**  
Önceden tanımlı bir efekt, temel işlemlerini otomatik olarak oluşturabilir. Ön ayarı genişletmek mi yoksa davranışlarını değiştirmek mi istediğinize karar vermeden önce bunları inceleyin.

**Bir davranışı başa taşımak, önce oynatılmasını sağlar mı?**  
Gerekli değildir. Koleksiyon sırası zamanlamanın yerini tutmaz. Gecikmeleri, süreleri ve aynı özelliğe yönelik işlemler arasındaki etkileşimleri kontrol edin.

**Neden bir **End** komutunun nokta yoktur?**  
Yolun sonunu işaret eder ve koordinat gerekmez. Dosyadan okunan bir yolu incelerken null nokta dizisine izin verin.

**Başarılı bir tur dönüş, oynatmayı onaylamak için yeterli mi?**  
Hayır. Yeniden açmak, kontrol ettiğiniz özelliklerin korunmasını teyit eder. Görsel davranışı onaylamak için slayt gösterisi oynatıcıyı veya animasyon‑dışı dışa aktarımları ayrı ayrı test edin.