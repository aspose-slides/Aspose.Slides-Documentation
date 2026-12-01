---
title: Python ile Sunumlarda Şekil Efektleri Uygulama
linktitle: Şekil Efekti
type: docs
weight: 30
url: /tr/python-net/shape-effect
keywords:
- şekil efekti
- gölge efekti
- yansıma efekti
- parıltı efekti
- yumuşak kenarlar efekti
- efekt formatı
- PowerPoint
- OpenDocument
- sunum
- Python
- Aspose.Slides
description: "Aspose.Slides for Python kullanarak gelişmiş şekil efektleriyle PPT, PPTX ve ODP dosyalarınızı dönüştürün—saniyeler içinde çarpıcı, profesyonel slaytlar oluşturun."
---
## **Giriş**

PowerPoint'teki efektler bir şekli öne çıkarmak için kullanılabilirken, [doldurular](/slides/tr/python-net/shape-formatting/#gradient-fill) veya kenar çizgilerinden farklıdır. PowerPoint efektlerini kullanarak bir şekle ikna edici yansımalar, şeklin parıltısını yayma gibi etkiler ekleyebilirsiniz.

![Şekil efekti](shape-effect.png)

PowerPoint, şekillere uygulanabilen altı efekt sunar. Bir şekle bir veya daha fazla efekt uygulayabilirsiniz.

Bazı efekt kombinasyonları diğerlerinden daha iyi görünür. Bu nedenle PowerPoint, **Ön Tanımlı** seçenekleri altında önceden iyi bir görünüme sahip iki veya daha fazla efekti bir araya getiren kombinasyonlar sunar. Böylece bir ön tanımlı seçerek farklı efektleri deneme veya birleştirme zahmetinden kaçınırsınız.

Aspose.Slides, PowerPoint sunumlarındaki şekillere aynı efektleri uygulamanızı sağlayan [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) sınıfı altında özellikler ve yöntemler sunar.

## **Gölge Efekti Uygulama**

Aspose.Slides for Python via .NET, şekiller için dış ve iç gölgeleri destekler. Renk, yön, mesafe ve bulanıklık yarıçapını sunum tasarımınıza uygun şekilde özelleştirebilirsiniz.

### **Dış Gölge Uygulama**

Dış gölge, bir kartın veya panelin slayt arka planına karşı öne çıkmasını sağlar. Gölge, şeklin kenarlarının ötesine uzanarak şeklin slayt üzerinde yükselmiş izlenimini verir. Renk, yön, mesafe ve bulanıklık yarıçapını şablonunuzun aydınlatması ve stiline göre ayarlayın.

Bu Python kodu, bir dikdörtgene [dış gölge efekti](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) nasıl uygulanacağını gösterir:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Gölge efekti](shadow_effect.png)

#### **Şekil Döndürüldüğünde Gölge Yönünü Kontrol Et**

Varsayılan olarak, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True` olduğundan gölge şekille birlikte döner. Farklı dönüş açılarına sahip şekillerin aynı yönden aydınlatılmış gibi görünmesini istiyorsanız bu özelliği `False` olarak ayarlayın ve gölgelerine aynı [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) değerini verin.

Örnek, gri gölgeli iki ok oluşturur ve gölgeler 42 puan sağa kaydırılmıştır (`direction = 0`). Daha sonra slaytı çoğaltır ve iki oku da 90° saat yönünde döndürür.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

İkinci slaytta, sol ok gölgesini aşağıya doğru verirken sağ ok hâlâ gölgesini sağa verir. Ayarlanan yön her iki gölge için de 0° olarak kalır.

![PowerPoint renderi 90° dönüş öncesi ve sonrası. Her iki gölge de sağda başlıyor. Dönüşten sonra gölge sol okun altında ve sağ okun sağında kalıyor.](arrow-shadow-rotation.png)

### **İç Gölge Uygulama**

Bir şablonun görsel stilini yeniden üretirken, karta veya panele gömülü bir görünüm kazandırmak için iç gölge kullanın. Dış gölge şeklin dışına uzanarak yükselmiş izlenimi verirken, iç gölge kenarlarının iç kısmını gölgeler.

[enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) çağırın, ardından [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) yapılandırın. Daha büyük bulanıklık yarıçapı değerleri daha yumuşak kenarlar üretir.

Bu Python örneği, açık mavi bir kart oluşturur, koyu gri bir iç gölge ekler ve PPTX dosyası olarak kaydeder:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![İç gölgeli açık mavi dikdörtgen](inner_shadow_effect.png)

İç gölgeyi kaldırmak için, şeklin effect formatı üzerinde [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) çağırın.

### **Ön Tanımlı Gölgeyi Uygulama, Değiştirme ve Kaldırma**

[enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) çağırın ve gölgenin [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) özelliğini bir [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) değeriyle ayarlayın. Stil değiştirmek için aynı şeklin ön tanımlısını değiştirin. Gölgeyi, doldurma ve kenar çizgisini koruyarak kaldırmak için [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) çağırın.

Bu örnek, bir slaytta yan yana dört aşamayı gösterir. Her değişiklikten önce dikdörtgeni çoğaltır, böylece sonuçları karşılaştırabilirsiniz. Her iki gölge de 10 puan kaydırılmıştır. 225° yönü, ilk gölgeyi dikdörtgenin sol üstüne yerleştirirken, 45° yönü ikinci gölgeyi sağ altına yerleştirir.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| Orijinal | İlk ön tanımlı | İkinci ön tanımlı | Kaldırma sonrası |
| :---: | :---: | :---: | :---: |
| ![Gölge yok](preset_shadow_original.png) | ![Sol üst köşe gölgesi](preset_shadow_top_left.png) | ![Sağ alt köşe gölgesi](preset_shadow_bottom_right.png) | ![Kaldırma sonrası gölge yok](preset_shadow_removed.png) |

## **Yansıma Efekti Uygulama**

Aspose.Slides for Python via .NET içinde bir yansıma efekti uygulamak için şekillere ayna benzeri bir yansıma ekleyebilir, mesafe, şeffaflık ve boyut gibi parametreleri ayarlayabilirsiniz. Bu efekt, şekillere daha şık ve sofistike bir görünüm kazandırarak sunumlarınızın estetiğini artırır. Basit kodla kolayca uygulanır ve birden fazla öğeye tutarlı tasarım sağlar.

Bu Python kodu, bir şekle [yansıma efekti](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) nasıl uygulanacağını gösterir:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Yansıma efekti](reflection_effect.png)

### **Yansıma Solmasını Kontrol Et**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) ve [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) solmanın **nereden** başladığını ve bittiğini yüzde olarak belirler. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) ve [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) ise o konumlardaki yansımanın **ne kadar opak** olduğunu tanımlar. Örneğin, konumlar %0 ve %50, opaklıklar %80 ve %0 ise yansıma %80 opaklıkta başlar ve gradientin yarısında tamamen şeffaf olur.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) yansımanın şekilden ne açıyla kaydırılacağını ayarlar. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) ise opaklığın hangi açıyla değişeceğini belirler. Örnek, beş yansımayı dikdörtgenlerinin altına yerleştirir ve ölçek, mesafe ve bulanıklığı aynı tutar.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![Bir satırda beş etiketli dikdörtgen. İlk dört yansıma aşağıya doğru solarken sonuncusu sağa doğru soluyor.](reflection_fade.png)

Ayarların soldan sağa sıralı gösterimi:

- **Temel.** Opaklık, yansımanın tam yüksekliği boyunca %80'den %0'a düşer.
- **Daha Geç Başlangıç.** Üst yarı %80 opaklıkta kalır. Solma yarısında başlar.
- **Erken Bitiş.** Yansıma, yüksekliğin ortasında %0 opaklığa ulaşır, alt yarı şeffaf olur.
- **Farklı Opaklıklar.** Solma, tam yüksekliği kapsar; %50 opaklıkta başlar ve %25'te biter, böylece alt kenar hâlâ görülür.
- **Yatay Solma.** En soldaki temel dikdörtgenle karşılaştırın. Her iki yansıma da 90° aşağıya kaydırılmıştır. Solma açısını 90°'den 0°'ye değiştirerek gradienti sağa çevirin.

## **Parıltı Efekti Uygulama**

Aspose.Slides for Python via .NET içinde bir şekle parıltı efekti uygulamak için şekillerin etrafına yumuşak, ışıklı bir aura ekleyebilir, renk ve boyut gibi özellikleri ayarlayabilirsiniz. Bu efekt, şekilleri öne çıkarmaya yardımcı olur ve sunumunuza çekici bir görsel öğe ekler. Minimum kodla kolayca uygulanır ve slaytlarınızın genel görünümünü iyileştirir.

Bu Python kodu, bir şekle [parıltı efekti](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) nasıl uygulanacağını gösterir:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Parıltı efekti](glow_effect.png)

## **Yumuşak Kenarlar Efekti Uygulama**

Aspose.Slides for Python via .NET içinde bir yumuşak kenarlar efekti uygulayarak bir şeklin kenarları etrafında pürüzsüz, bulanık bir geçiş oluşturabilirsiniz. Bu efekt, daha ince ve zarif bir görünüm katar; özel olarak nazik bir tasarım isteyen projeler için idealdir. Yarıçap gibi parametreleri kolayca ayarlayarak istediğiniz etkiyi elde edebilirsiniz.

Bu Python kodu, bir şekle [yumuşak kenarlar](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) nasıl uygulanacağını gösterir:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![Yumuşak kenarlar efekti](soft_edges_effect.png)

## **Bulanıklık Efekti Uygulama**

Şekil bulanıklığı, bir şeklin doldurma ve kenar çizgisini yumuşatarak şekli düzenlenebilir tutar. Şeklin effect formatı üzerinde [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) çağırın. Yarıçap, puan cinsinden ölçülür (1/72 inç): negatif olmayan bir değer kullanın; daha büyük değerler daha güçlü bulanıklık üretir. Yarıçap sıfır olduğunda görünüm değişmez.

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) ayarı, etkinin görünür sınırlarını kontrol eder. `False` ise bulanıklık, orijinal boyanmış sınırlar dahil kenar çizgisine kadar kırpılır. `True` ise bulanıklık bu sınırların dışına uzanabilir. Hiçbiri şeklin konumunu veya boyutlarını değiştirmez.

Aşağıdaki karşılaştırma, aynı doldurma, kenar çizgisi ve şekil boyutlarıyla yapılmıştır. Üst satır `grow = False`; alt satır `grow = True` kullanır.

![Orijinal dikdörtgen, 5 ve 15 puan bulanıklık yarıçaplarıyla, büyüme devre dışı ve etkin olarak karşılaştırılıyor](shape_blur_comparison.png)

Bu Python örneği, turuncu bir dikdörtgen oluşturur, koyu mavi bir kenar ekler, 5 puan bulanıklık uygular ve ardından aynı şekle [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) tekrar çağırarak 15 puan bulanıklık verir. İki bulanık durumu kaydeder, ardından [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) çağırıp şekli bulanıklık olmadan kaydeder.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

Şekil bulanıklığı, doldurma ve kenar çizgisini birlikte etkiler. Yumuşak kenarlar efekti şeklin kenarlarını soluklaştırırken, gölge bulanıklığı yalnızca gölgeyi yumuşatır. Görüntü dönüşüm etkileri görüntü içeriğine uygulanır; bu örnek, şekli bir görüntüye dönüştürmeden doğrudan şeklin effect formatına bulanıklık ekler.

## **Dolgu Üst Kaplaması Uygula**

Bir şeklin [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) temel doldurmasını tanımlar. İkinci bir doldurma eklemek için [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) çağırın. [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) üzerindeki [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) aracılığıyla üst kaplama rengini ayarlayın. Bu üst kaplamanın [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) özelliği, iki doldurmanın nasıl birleştirileceğini kontrol eden bir [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) değeri alır.

Örnek, karşılaştırma için orijinal mavi dikdörtgeni tutar. Bir kopyasına katı mercan bir üst kaplama uygular, sonraki kopyada yalnızca karışım modunu değiştirir. Son kopyada, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) üst kaplamayı kaldırarak temel dolduruyu gösterir.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

PowerPoint'te `MULTIPLY` mavi dikdörtgeni karartır, `SCREEN` ise aydınlatır. Üst kaplama kaldırıldıktan sonra son dikdörtgen orijinaliyle aynı olur.

![PowerPoint'teki dört dikdörtgen, soldan sağa: orijinal mavi, Multiply ile karartılmış, Screen ile aydınlatılmış ve üst kaplama kaldırıldıktan sonra tekrar mavi](fill_overlay_comparison.png)

## **SSS**

**Aynı şekle birden fazla efekt uygulayabilir miyim?**

Evet, gölge, yansıma ve parıltı gibi farklı efektleri tek bir şekle birleştirerek daha dinamik bir görünüm elde edebilirsiniz.

**Hangi şekillere efekt uygulayabilirim?**

Otomatik şekiller, grafikler, tablolar, resimler, SmartArt nesneleri, OLE nesneleri ve daha fazlası dahil olmak üzere çeşitli şekillere efekt uygulayabilirsiniz.

**Gruplanmış şekillere efekt uygulayabilir miyim?**

Evet, grup halindeki şekillere efekt uygulayabilirsiniz. Efekt tüm grup üzerine uygulanır.