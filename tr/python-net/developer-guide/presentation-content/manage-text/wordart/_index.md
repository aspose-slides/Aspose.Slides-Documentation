---
title: Python'da WordArt Efektlerini Oluşturma ve Uygulama
linktitle: WordArt
type: docs
weight: 110
url: /tr/python-net/wordart/
keywords:
- WordArt
- WordArt Oluştur
- WordArt Şablonu
- WordArt Efekti
- Gölge Efekti
- Yansıma Efekti
- Parıltı Efekti
- WordArt Dönüşümü
- 3B Efekti
- Dış Gölge Efekti
- İç Gölge Efekti
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET içinde WordArt efektlerini oluşturun ve özelleştirin. Bu adım adım rehber, geliştiricilerin Python'da profesyonel metinle sunumları geliştirmelerine yardımcı olur."
---
## **Genel Bakış**

WordArt efektleri, metni doldurma, kenarlık, gölge, yansıma, parıltı, dönüşüm ve 3B biçimlendirme ile stilize etmenizi sağlar. Bu makale, Microsoft Office yüklü olmadan Aspose.Slides for Python via .NET kullanarak PowerPoint sunumlarında bu efektleri nasıl oluşturup özelleştireceğinizi açıklar.

## **Basit bir WordArt Şablonu Oluşturma ve Metne Uygulama**

Aşağıdaki örnekler, metni, yazı tipini, desen dolgusunu ve kenarlığı ayarlayarak basit bir WordArt stili oluşturur.

Her örnek yeni bir sunum oluşturur ve ilk slaytına bir dikdörtgen ekler; herhangi bir giriş dosyasına gerek yoktur. İlk örnek, metni “Aspose.Slides” olarak ayarlar. Şekil konumu ve boyutları puan cinsindendir:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame

    portion = text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
```

Yazı tipini 36 puan boyutunda Arial Black olarak ayarlayın, böylece biçimlendirme daha belirgin olur:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36
```

Bir [SMALL_GRID](https://reference.aspose.com/slides/python-net/aspose.slides/patternstyle/) deseni, koyu turuncu ön plan ve beyaz arka plan ile uygulayın, ardından 1 puan genişliğinde siyah bir metin kenarlığı ekleyin:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.fill_format.fill_type = slides.FillType.PATTERN
    portion.portion_format.fill_format.pattern_format.fore_color.color = draw.Color.dark_orange
    portion.portion_format.fill_format.pattern_format.back_color.color = draw.Color.white
    portion.portion_format.fill_format.pattern_format.pattern_style = slides.PatternStyle.SMALL_GRID

    portion.portion_format.line_format.width = 1
    portion.portion_format.line_format.fill_format.fill_type = slides.FillType.SOLID
    portion.portion_format.line_format.fill_format.solid_fill_color.color = draw.Color.black
```

Elde edilen metin:

![Basit WordArt şablonu](WordArt_template.png)

## **Diğer WordArt Efektlerini Uygulama**

Aşağıdaki örnekler, metne gölge, yansıma, parıltı, dönüşüm ve 3B efektlerin nasıl uygulanacağını gösterir.

### **Dış Gölge Efektlerini Uygulama**

Dış gölge, metnin arkasına bir gölge ekleyerek derinlik kazandırır. Rengini, yönünü, mesafesini, bulanıklaştırma yarıçapını, ölçeğini ve eğimini özelleştirebilirsiniz.

Bu örnek, [enable_outer_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_outer_shadow_effect/) metodunu çağırır ve 4 puan bulanıklaştırma yarıçapı, 230 derece yön ve 30 puan mesafe ile siyah bir gölge ayarlar. Ölçek değeri 100 gölgenin boyutunu korur, yatay eğim ise 20 derece döndürür. Alfa dönüşümü opaklığı %32 olarak ayarlar:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_outer_shadow_effect()
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color = draw.Color.black
    portion.portion_format.effect_format.outer_shadow_effect.scale_horizontal = 100
    portion.portion_format.effect_format.outer_shadow_effect.scale_vertical = 100
    portion.portion_format.effect_format.outer_shadow_effect.blur_radius = 4
    portion.portion_format.effect_format.outer_shadow_effect.direction = 230
    portion.portion_format.effect_format.outer_shadow_effect.distance = 30
    portion.portion_format.effect_format.outer_shadow_effect.skew_horizontal = 20
    portion.portion_format.effect_format.outer_shadow_effect.skew_vertical = 0
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.32)
```

Elde edilen metin:

![Dış Gölge etkisi](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- Dış ve önceden tanımlı gölgeler aynı anda kullanıldığında yalnızca dış gölge uygulanır.
- Dış ve iç gölgeler aynı anda kullanılırsa, sonuç PowerPoint sürümüne bağlıdır. Örneğin PowerPoint 2013’te efekt iki kat artarken, PowerPoint 2007’de yalnızca dış gölge uygulanır.
{{% /alert %}}

### **Yansıma Efektlerini Uygulama**

Yansıma, metnin aynalanmış bir kopyasını oluşturur. Konumunu, ölçeğini, bulanıklığını ve opaklığını ayarlayarak görünümünü kontrol edebilirsiniz.

Bu örnek, [enable_reflection_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_reflection_effect/) metodunu çağırır ve ölçeği -%100 olarak yansıma dikey olarak ters çevirir. 0,5 puan bulanıklaştırma yarıçapı ve 4,72 puan mesafe kullanır. Opaklık, yansımanın %0 konumundan %60 konumuna geçerken %60’tan %0,9’a düşer:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_reflection_effect()
    portion.portion_format.effect_format.reflection_effect.blur_radius = 0.5
    portion.portion_format.effect_format.reflection_effect.distance = 4.72
    portion.portion_format.effect_format.reflection_effect.start_pos_alpha = 0
    portion.portion_format.effect_format.reflection_effect.end_pos_alpha = 60
    portion.portion_format.effect_format.reflection_effect.direction = 90
    portion.portion_format.effect_format.reflection_effect.scale_horizontal = 100
    portion.portion_format.effect_format.reflection_effect.scale_vertical = -100
    portion.portion_format.effect_format.reflection_effect.start_reflection_opacity = 60
    portion.portion_format.effect_format.reflection_effect.end_reflection_opacity = 0.9
    portion.portion_format.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM_LEFT
```

Elde edilen metin:

![Yansıma etkisi](reflection_effect.png)

Gradient konumları, opaklık değerleri ve solma açıları için görsel karşılaştırmaya bakın: [Control the Reflection Fade](/slides/tr/python-net/shape-effect/#control-the-reflection-fade).

### **Parıltı Efektlerini Uygulama**

Parıltı, metnin etrafına yumuşak renkli bir kenarlık ekler. Rengini, opaklığını ve yarıçapını ayarlayarak efekti kontrol edebilirsiniz.

Bu örnek, [enable_glow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_glow_effect/) metodunu çağırır ve %54 opaklıkta kırmızı bir parıltı, 7 puan yarıçapla uygular:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_glow_effect()
    portion.portion_format.effect_format.glow_effect.color.color = draw.Color.red
    portion.portion_format.effect_format.glow_effect.color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.54)
    portion.portion_format.effect_format.glow_effect.radius = 7
```

Elde edilen metin:

![Parıltı etkisi](glow_effect.png)

### **WordArt Dönüşümlerini Uygulama**

WordArt dönüşümleri, bir metin bloğunu bükebilir, uzatabilir veya deforme edebilir.

[transform](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/transform/) ayarını [ARCH_UP_POUR](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) olarak belirleyin ve tüm metin çerçevesini yukarı doğru eğriltin:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"
    text_frame.text_frame_format.transform = slides.TextShapeType.ARCH_UP_POUR
```

Elde edilen metin:

![WordArt dönüşümü](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for Python via .NET, önceden tanımlanmış bir dizi [transformation types](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) sağlar.
{{% /alert %}}

### **Şekillere ve Metne 3D Efektleri Uygulama**

Bir şekle veya metnine 3D efektler uygulayabilirsiniz. Kaval, itme, aydınlatma ve kamera ayarları sonuç görünümünü kontrol eder.

Aşağıdaki örnek, [ThreeDFormat](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/) kullanarak dikdörtgene dairesel kaval, turuncu itme ve koyu kırmızı kontur ekler. Kaval boyutları, itme yüksekliği, kontur genişliği ve derinlik puan cinsindendir. Plastik bir malzeme, Z ekseni etrafında 40 derece döndürülmüş dengeli aydınlatma ve bir perspektif kamera görünümünü tanımlar:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    auto_shape.text_frame.text = "Aspose.Slides"

    auto_shape.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_bottom.height = 10.5
    auto_shape.three_d_format.bevel_bottom.width = 10.5

    auto_shape.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_top.height = 12.5
    auto_shape.three_d_format.bevel_top.width = 11

    auto_shape.three_d_format.extrusion_color.color = draw.Color.orange
    auto_shape.three_d_format.extrusion_height = 6

    auto_shape.three_d_format.contour_color.color = draw.Color.dark_red
    auto_shape.three_d_format.contour_width = 1.5

    auto_shape.three_d_format.depth = 3

    auto_shape.three_d_format.material = slides.MaterialPresetType.PLASTIC

    auto_shape.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    auto_shape.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    auto_shape.three_d_format.light_rig.set_rotation(0, 0, 40)

    auto_shape.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

Elde edilen şekil:

![Şeklin 3D etkisi](shape_3D_effect.png)

Bu örnek, [TextFrameFormat.three_d_format](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/three_d_format/) aracılığıyla metne benzer 3D biçimlendirme uygular. Daha küçük kavalar harf kenarlarını şekillendirirken, itme ve aydınlatma metne derinlik kazandırır:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"

    text_frame.text_frame_format.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_bottom.height = 3.5
    text_frame.text_frame_format.three_d_format.bevel_bottom.width = 3.5

    text_frame.text_frame_format.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_top.height = 4
    text_frame.text_frame_format.three_d_format.bevel_top.width = 4

    text_frame.text_frame_format.three_d_format.extrusion_color.color = draw.Color.orange
    text_frame.text_frame_format.three_d_format.extrusion_height = 6

    text_frame.text_frame_format.three_d_format.contour_color.color = draw.Color.dark_red
    text_frame.text_frame_format.three_d_format.contour_width = 1.5

    text_frame.text_frame_format.three_d_format.depth = 3

    text_frame.text_frame_format.three_d_format.material = slides.MaterialPresetType.PLASTIC

    text_frame.text_frame_format.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    text_frame.text_frame_format.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    text_frame.text_frame_format.three_d_format.light_rig.set_rotation(0, 0, 40)

    text_frame.text_frame_format.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

Elde edilen metin:

![Metnin 3D etkisi](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
Metne veya şekline 3D efektlerin uygulanması ve bu efektlerin etkileşimi belirli kurallara tabidir. Metin ve onu içeren şekil için bir sahne düşünün. Bir 3D efekt, nesnenin 3D temsili ve yerleştirildiği sahneyi içerir.

- Eğer sahne hem şekil hem de metin için ayarlanmışsa, şeklin sahnesi öncelikli olur ve metnin sahnesi yok sayılır.
- Şeklin kendi sahnesi yoksa ancak 3D temsili varsa, metnin sahnesi kullanılır.
- Şeklin hiç 3D efekti yoksa, düz bir nesne olarak kabul edilir ve 3D efekt yalnızca metne uygulanır.

Bu davranışlar, [ThreeDFormat.light_rig](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/light_rig/) ve [ThreeDFormat.camera](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/camera/) özellikleriyle ilgilidir.
{{% /alert %}}

Metnin düz ve okunabilir kalmasını sağlarken şeklin 3D biçimlendirmesini korumak için, hem ayarların hem de tam bir Python örneğinin karşılaştırmasını görmek üzere [Keep Text Flat on a 3D Shape](/slides/tr/python-net/3d-presentation/) bölümüne bakın.

## **SSS**

**Farklı yazı tipleri veya diller (ör. Arapça, Çince) ile WordArt efektleri kullanabilir miyim?**

Evet, Aspose.Slides for Python via .NET Unicode desteği sunar ve tüm büyük yazı tipleri ve dillerle çalışır. Gölge, dolgu ve kenarlık gibi WordArt efektleri dil bağımsızdır, ancak yazı tipi bulunabilirliği ve render işlemi sistem yazı tiplerine bağlı olabilir.

**WordArt efektlerini slayt şablonu öğelerine uygulayabilir miyim?**

Evet, başlık yer tutucuları, alt bilgi alanları veya arka plan metni gibi ana slayt üzerindeki şekillere WordArt efektleri ekleyebilirsiniz. Ana slayt düzeninde yapılan değişiklikler ilgili tüm slaytlara yansır.

**WordArt efektleri sunum dosya boyutunu etkiler mi?**

Biraz. Gölge, parıltı ve degrade dolgu gibi WordArt efektleri ek formatlama meta verileri nedeniyle dosya boyutunu hafifçe artırabilir, ancak fark genellikle ihmal edilebilir düzeydedir.

**Sunumu kaydetmeden WordArt efektlerinin sonucunu önizleyebilir miyim?**

Evet, [Slide.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/slide/get_image/) ile WordArt içeren slaytları görüntülere (PNG, JPEG vb.) dönüştürebilir veya [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) ile tek tek şekilleri görüntüleyebilirsiniz. Bu sayede tam sunumu kaydetmeden veya dışa aktarmadan önce bellekte veya ekranda önizleme yapabilirsiniz.