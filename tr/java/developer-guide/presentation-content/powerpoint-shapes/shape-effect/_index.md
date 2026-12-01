---
title: Java Kullanarak Sunumlarda Şekil Efektleri Uygulama
linktitle: Şekil Efekti
type: docs
weight: 30
url: /tr/java/shape-effect/
keywords:
- şekil efekti
- gölge efekti
- yansıma efekti
- parıltı efekti
- yumuşak kenarlar efekti
- efekt formatı
- PowerPoint
- sunum
- Java
- Aspose.Slides
description: "Aspose.Slides for Java kullanarak gelişmiş şekil efektleriyle PPT ve PPTX dosyalarınızı dönüştürün—saniyeler içinde çarpıcı, profesyonel slaytlar oluşturun."
---
## **Giriş**

PowerPoint'teki efektler bir şekli öne çıkarmak için kullanılabilirken, [dolgular](/slides/tr/java/shape-formatting/#gradient-fill) veya konturlardan farklıdır. PowerPoint efektlerini kullanarak bir şekil üzerinde ikna edici yansımalar oluşturabilir, şeklin parıltısını yayabilirsiniz, vb.

![Şekil efekti](shape-effect.png)

PowerPoint, şekillere uygulanabilen altı efekt sağlar. Bir şekle bir veya birden fazla efekt uygulayabilirsiniz.

Bazı efekt kombinasyonlarından bazıları diğerlerinden daha iyi görünür. Bu nedenle, PowerPoint **Preset** altında seçenekler sunar. Preset seçenekleri, iyi görünmesi bilinen iki veya daha fazla efektin kombinasyonlarıdır. Böylece, bir preset seçerek, güzel bir kombinasyon bulmak için farklı efektleri denemek ya da birleştirmek için zaman kaybetmezsiniz.

Aspose.Slides, PowerPoint sunumlarındaki şekillere aynı efektleri uygulamanızı sağlayan [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) sınıfı altında özellikler ve yöntemler sunar.

## **Gölge Efekti Uygulama**

Aspose.Slides for Java, şekiller için dış ve iç gölgeleri destekler. Renk, yön, mesafe ve bulanıklık yarıçapını sunum tasarımınıza uygun şekilde özelleştirebilirsiniz.

### **Dış Gölge Uygulama**

Bir kartın veya panelin slayt arka planına karşı öne çıkmasını sağlamak için dış gölge kullanın. Gölge, şeklin kenarlarının ötesine uzanarak şeklin slayt üzerinde yükselmiş gibi görünmesini sağlar. Renk, yön, mesafe ve bulanıklık yarıçapını şablonunuzun aydınlatması ve stiline uygun şekilde ayarlayın.

Bu Java kodu, bir dikdörtgene [dış gölge efekti](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) nasıl uygulanacağını gösterir:
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Gölge efekti](shadow_effect.png)

#### **Şekil Döndürüldüğünde Gölge Yönünü Kontrol Etme**

Varsayılan olarak, dış gölge şekil ile birlikte döner. Farklı döndürmelere sahip şekillerin aynı yönden aydınlatılmış görünmesi için [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) metodunu `false` ile çağırın ve gölgelerine aynı yönü vermek için [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) metodunu kullanın.

Örnek, 42 puan sağa kaymış (0°) gri gölgeli iki mavi ok oluşturur. Ardından slaytı çoğaltır ve her iki oku da saat yönünde 90° döndürür.
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

İkinci slaytta, sol ok gölgesini aşağı doğru verirken, sağ ok hâlâ gölgesini sağa verir. Ayarlanan yön her iki gölge için de 0° olarak kalır.

![PowerPoint renderi 90° rotasyondan önce ve sonra. Her iki gölge de sağdan başlar. Rotasyondan sonra gölge sol okun altında konumlanır ve sağ okun sağında kalır.](arrow-shadow-rotation.png)

### **İç Gölge Uygulama**

Bir şablonun görsel stilini yeniden üretirken, karta veya paneline gömülmüş bir görünüm vermek için iç gölge kullanın. Dış gölge şeklin dışına uzanarak yükselmiş görünürken, iç gölge kenarlarının iç kısmını gölgeler.

[enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--) metodunu çağırın, ardından [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) tarafından döndürülen gölgeyi yapılandırın. Daha büyük bulanıklık yarıçapı değerleri daha yumuşak kenarlar üretir.

Bu Java örneği, koyu gri bir iç gölgeli açık mavi bir kart oluşturur ve PPTX dosyası olarak kaydeder. Gölge yönü 225 derecedir, mesafesi 7 puan ve bulanıklık yarıçapı 6 puandır:
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![İç gölgeli açık mavi dikdörtgen](inner_shadow_effect.png)

İç gölgeyi kaldırmak için şeklin effect formatında [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) metodunu çağırın.

### **Hazır Gölge Uygulama, Değiştirme ve Kaldırma**

[enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) metodunu çağırın ve bir [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) seçmek için [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) metodunu kullanın. Stilleri değiştirmek için aynı şekil üzerindeki preset'i değiştirin. Doldurmayı ve konturu koruyarak gölgeyi kaldırmak için [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) metodunu çağırın.

Bu örnek tek bir slaytta yan yana dört aşamayı gösterir. Her iki gölge de 10 puan kaydırılmıştır. 225° yönü ilk gölgeyi dikdörtgenin üst sol tarafına konumlandırırken, 45° yönü ikinci gölgeyi alt sağ tarafa yerleştirir.
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Orijinal | İlk preset | İkinci preset | Kaldırma Sonrası |
| :---: | :---: | :---: | :---: |
| ![Gölge Yok](preset_shadow_original.png) | ![ÜstSol Düşen Gölge](preset_shadow_top_left.png) | ![AltSağ Düşen Gölge](preset_shadow_bottom_right.png) | ![Kaldırma Sonrası Gölge Yok](preset_shadow_removed.png) |

## **Yansıma Efekti Uygulama**

Aspose.Slides for Java'da bir yansıma efekti uygulamak için, şekillere ayna benzeri bir yansıma ekleyebilir, mesafe, şeffaflık ve boyut gibi parametreleri ayarlayabilirsiniz. Bu efekt, şekillere daha cilalı ve sofistike bir görünüm kazandırarak sunumlarınızın estetiğini artırır. Basit kodla kolayca uygulanabilir ve tutarlı bir tasarım için birden çok öğeye hızlıca uygulanmasını sağlar.

Bu Java kodu, bir şekle [yansıma efekti](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) nasıl uygulanacağını gösterir:
```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Yansıma efekti](reflection_effect.png)

### **Yansıma Solmasını Kontrol Etme**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) ve [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) metodları, solmanın nerede başlayıp bittiğini, gradyan boyunca yüzde olarak belirler. [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) ve [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) metodları ise yansımanın bu konumlardaki **ne kadar opak** olduğunu belirler. Örneğin, konumları %0 ve %50, opaklıkları %80 ve %0 olduğunda, yansıma %80 opaklıkta başlar ve gradyanın ortasında tamamen şeffaf olur.

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) yansımanın şekilden ne açıyla kaydırılacağını ayarlar. [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) ise opaklığın hangi açı boyunca değişeceğini ayarlar. Örnekte beş yansıma da dikdörtgenlerin altında konumlandırılır ve ölçekleri, mesafeleri ve bulanıklıkları aynı tutulur.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Başlangıç konumu (%), bitiş konumu (%), başlangıç opaklığı (%), bitiş opaklığı (%), solma açısı (derece).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Bir satırda beş etiketli dikdörtgen. İlk dört yansıma aşağı doğru solarken, sonuncusu sağa soluyor.](reflection_fade.png)

İllüstrasyon, beş ayarı soldan sağa gösterir.

- **Temel.** Opaklık, yansımanın tam yüksekliği boyunca %80'den %0'a düşer.  
- **Daha Geç Başlangıç.** Üst yarı %80 opaklıkta kalır. Solma yarısında başlar.  
- **Erken Bitiş.** Yansıma yarıya indiğinde %0 opaklığa ulaşır, alt yarı şeffaf kalır.  
- **Farklı Opaklıklar.** Solma tam yüksekliği kapsar, %50 opaklıkla başlar ve %25'te biter, böylece alt kenar görünür kalır.  
- **Yatay Solma.** En soldaki temel dikdörtgenle son dikdörtgeni karşılaştırın. Her iki yansıma da 90° aşağı kaydırılmıştır. Solma açısını 90°'den 0°'ye değiştirmek gradyanı sağa çevirir.

## **Parıltı Efekti Uygulama**

Aspose.Slides for Java'da bir şekle parıltı efekti uygulamak için, şeklin etrafına yumuşak, ışıldayan bir aura ekleyebilir, renk ve boyut gibi özellikleri ayarlayabilirsiniz. Bu efekt, şekilleri öne çıkarmaya yardımcı olur ve sunumunuza çekici, göz alıcı bir görsel öğe ekler. Minimum kodla kolayca uygulanabilir ve slaytlarınızın genel görünümünü iyileştirir.

Bu Java kodu, bir şekle [parıltı efekti](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) nasıl uygulanacağını gösterir:
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Parıltı efekti](glow_effect.png)

## **Yumuşak Kenarlar Efekti Uygulama**

Aspose.Slides for Java'da yumuşak kenarlar efekti uygulamak için, bir şeklin kenarları etrafında düzgün, bulanık bir geçiş oluşturabilirsiniz. Bu efekt, daha ince ve zarif bir görünüm katar; nazik, daha yumuşak bir görünüm gerektiren tasarımlar için mükemmeldir. Sunumunuzdaki çeşitli şekillerde istediğiniz etkiyi elde etmek için yarıçap gibi parametreleri kolayca ayarlayabilirsiniz.

Bu Java kodu, bir şekle [yumuşak kenarlar efekti](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) nasıl uygulanacağını gösterir:
```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Yumuşak kenarlar efekti](soft_edges_effect.png)

## **Bulanıklaştırma Efekti Uygulama**

Şekil bulanıklığını, şeklin doldurulmasını ve konturunu yumuşatmak ancak şekli düzenlenebilir tutmak için kullanın. Şeklin effect formatında [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) metodunu çağırın. Yarıçap, puan cinsinden ölçülür (1/72 inç): negatif olmayan bir değer kullanın; daha büyük değerler daha güçlü bulanıklık üretir. Sıfır yarıçap görünümü değiştirmez.

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) ayarı, etkinin görünen sınırlarını kontrol eder. `false` ile bulanıklık orijinal çizili sınırlara, kontur dahil, kırpılır. `true` ile bulanıklık bu sınırların ötesine uzanabilir. Hiçbir ayar şeklin konumunu veya boyutlarını değiştirmez.

Aşağıdaki karşılaştırma aynı doldurma, kontur ve şekil boyutlarını tüm boyunca kullanır. Üst satır `grow = false` kullanır; alt satır `grow = true` kullanır.

![Büyütme kapalı ve açık iken 5 ve 15 puan bulanıklık yarıçaplarıyla karşılaştırılan orijinal dikdörtgen](shape_blur_comparison.png)

Bu Java örneği, koyu mavi bir konturlu turuncu bir dikdörtgen oluşturur, 5 puanlık bir bulanıklık uygular ve ardından [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) metodunu tekrar çağırarak 15 puana günceller. Her iki bulanık durumu kaydeder, ardından [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) metodunu çağırarak şekli bulanıklık olmadan kaydeder.
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Şekil bulanıklığı, doldurmayı ve konturu birlikte etkiler. Yumuşak kenarlar efekti şeklin kenarlarını solarken, gölge bulanıklığı sadece gölgeyi yumuşatır. Görüntü dönüşüm efektleri görüntü içeriği üzerinde çalışır; bu örnek şekli bir görsele dönüştürmeden doğrudan şeklin effect formatına bulanıklık uygular.

## **Doldurma Kaplaması Uygulama**

Bir şeklin [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) metodu, temel doldurma ayarlarını döndürür. İkinci bir doldurma eklemek için [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) metodunu çağırın. [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) tarafından döndürülen kaplamada [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) metodunu kullanarak kaplama rengini ayarlayın. Bu kaplamanın [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) metodu, iki doldurmanın nasıl birleştirileceğini kontrol eden bir [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) değeri alır.

Örnek, karşılaştırma için orijinal mavi dikdörtgeni korur. Bir kopyaya katı mercan rengi kaplama uygular, ardından sonraki kopyada yalnızca karışım modunu değiştirir. Son kopyada, [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) kaplamayı kaldırarak temel doldurmayı gösterir.
```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint'ta `Multiply` mavi dikdörtgeni karartır ve `Screen` aydınlatır. Kaplama kaldırıldıktan sonra son dikdörtgen orijinaliyle aynı olur.

![PowerPoint'te soldan sağa dört dikdörtgen: orijinal mavi, `Multiply` ile karartılmış, `Screen` ile aydınlatılmış ve kaplama kaldırıldıktan sonra tekrar mavi](fill_overlay_comparison.png)

## **SSS**

**Aynı şekle birden fazla efekt uygulayabilir miyim?**

Evet, gölge, yansıma ve parıltı gibi farklı efektleri tek bir şekle birleştirerek daha dinamik bir görünüm oluşturabilirsiniz.

**Hangi şekillere efekt uygulayabilirim?**

Otomo şekiller, grafikler, tablolar, resimler, SmartArt nesneleri, OLE nesneleri ve daha fazlası dahil olmak üzere çeşitli şekillere efekt uygulayabilirsiniz.

**Gruplandırılmış şekillere efekt uygulayabilir miyim?**

Evet, gruplandırılmış şekillere efekt uygulayabilirsiniz. Efekt tüm grup üzerinde uygulanır.