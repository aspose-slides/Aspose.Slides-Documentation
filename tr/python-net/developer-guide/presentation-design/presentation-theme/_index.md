---
title: "Python'da PowerPoint Sunum Temalarını Yönetme"
linktitle: "Sunum Teması"
type: docs
weight: 10
url: /tr/python-net/presentation-theme/
keywords:
- PowerPoint teması
- sunum teması
- slayt teması
- tema ayarla
- temayı değiştir
- temayı yönet
- harici tema
- THMX
- tema rengi
- ek palet
- tema yazı tipi
- tema stili
- tema efekti
- PowerPoint
- OpenDocument
- sunum
- Python
- Aspose.Slides
description: ".NET üzerinden Python için Aspose.Slides'te ana sunum temalarını yöneterek, tutarlı marka kimliği ile PowerPoint dosyalarını oluşturun, özelleştirin ve dönüştürün."
---
## **Giriş**

Bir sunum teması, renkler, yazı tipleri, arka plan stilleri, doldurucular, çizgiler ve efektlerden oluşan koordineli bir set tanımlar. Tema‑bilgili nesneler, her görsel özelliği sabit bir değer olarak saklamak yerine bu ortak tanımlara başvurur; böylece bir tema değişikliği bir anda birçok nesneyi güncelleyebilir.

Aspose.Slides içinde, sunum‑seviyesindeki tema, [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) özelliği aracılığıyla kullanılabilir. Bir sunum ayrıca daha düşük seviyelerde tema geçersiz kılmaları içerebilir. Bir master, [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/) aracılığıyla sunum temasını geçersiz kılabilir, bir yerleşim (layout) kendi devralınan temasını [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/) ile geçersiz kılabilir ve bireysel bir slayt aynı şeyi yapabilir. Pratikte, bir slayt için etkili tema, bu kalıtım zinciri üzerinden çözülür: sunum teması, master geçersiz kılma, yerleşim geçersiz kılma ve slayt geçersiz kılma.

![Tema bileşenleri: renkler, yazı tipleri, arka plan stilleri ve efektler](theme-constituents.png)

Aşağıdaki bölümler en yaygın tema iş akışlarını gösterir: bir temayı inceleme, renk ve yazı tiplerini değiştirme, temayı kopyalama veya uygulama, arka plan ve efekt stillerini güncelleme ve kalıtım ve geçersiz kılmalar çözülürken etkili değerleri okuma.

## **Bir Temayı İnceleme**

[MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) nesnesi, temanın [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/), [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/) ve [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) özelliklerini ortaya çıkarır. Bu koleksiyonları değiştirmeden önce incelemek, sunum harici bir kaynaktan geldiğinde stil girişlerinin sayısı ve içeriği değişebileceği için özellikle yararlıdır.

Aşağıdaki örnek ana tema özelliklerini okur ve temada saklanan arka plan, doldurucu, çizgi ve efekt stillerinin sayısını raporlar:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    theme = presentation.master_theme

    print(f"Theme name: {theme.name}")
    print(f"Accent 1: {theme.color_scheme.accent1.color}")
    print(f"Major Latin font: {theme.font_scheme.major.latin_font.font_name}")
    print(f"Minor Latin font: {theme.font_scheme.minor.latin_font.font_name}")
    print(f"Background fill styles: {len(theme.format_scheme.background_fill_styles)}")
    print(f"Fill styles: {len(theme.format_scheme.fill_styles)}")
    print(f"Line styles: {len(theme.format_scheme.line_styles)}")
    print(f"Effect styles: {len(theme.format_scheme.effect_styles)}")
```

Bir dosya birden fazla master kullanıyorsa, her slaytın aynı etkili temaya sahip olduğunu varsaymayın. Slaytla ilişkili masterı inceleyin ve yerleşim veya slayt geçersiz kılmaları mevcut olduğunda bu makalede daha sonra gösterilen etkili‑tema iş akışını kullanın.

### **Belirli Bir Renk İçin Etkili Doldurma ve Çizgi Stilllerini Almak**

Tema stillerini şekillere uygulamadan karşılaştırmak için slaytın tema yöneticisinde [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) çağırın. Ortaya çıkan temanın [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) özelliğini kullanarak [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) ve [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/) çağırın.

Her iki yöntem de, sağlanan değere bağlı renkleri çözmek için `style_color` kullanır. Tema, daha açık veya daha koyu tonlar üretmek için dönüşümler uygulayabilir. Sabit renkler değişmeden kalabilir.

Aşağıdaki örnek, yeni bir sunumun varsayılan temasının kırmızı ve mavi ile doldurma ve çizgi stillerini karşılaştırır:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.create_theme_effective()
    scheme = theme.format_scheme

    color_type = type(presentation.master_theme.color_scheme.accent1.color)
    for style_color in (color_type.red, color_type.blue):
        print(f"Style color: {style_color.name}")

        for fill in scheme.get_fill_styles(style_color):
            print(f"Fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")

        for line in scheme.get_line_styles(style_color):
            fill = line.fill_format
            print(f"Line width: {line.width} pt, fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")
```

Varsayılan temada, kırmızıdan maviye geçiş, katı doldurma renklerini, degrade durma renklerini ve çizgi renklerini değiştirir. Çizgi kalınlıkları 0.75, 2 ve 3 puanda aynı kalır. Diğer temalar farklı sonuçlar üretebilir.

Bu yöntemler, temayı değiştirmeden veya stilleri şekillere atamadan etkili tema stillerini inceler. Yerel biçimlendirme bu stilleri geçersiz kılabilir. Bir şeklin nihai görünümünü incelemek için [Şekil Etkili Özellikler](/slides/tr/python-net/shape-effective-properties/) bölümüne bakın.

## **Tema Renklerini Değiştirme**

Tema‑bilgili doldurmalar, çizgiler ve metin, [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumarasyonundan mantıksal bir renge referans verebilir. Tema’nın [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) içindeki ilgili girdiyi değiştirdiğinizde, hâlâ o tema rengini referans veren tüm nesneler yeni değere göre çözülür. Doğrudan RGB rengi kullanan nesneler tema‑renk güncellemesinden etkilenmez.

Aşağıdaki uçtan uca örnek, `ACCENT4` kullanan bir şekil oluşturur, temanın `accent4` rengini kırmızıya değiştirir, sunumu kaydeder, yeniden açar ve etkili doldurma rengini yazdırır:

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 100, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    presentation.master_theme.color_scheme.accent4.color = draw.Color.red

    presentation.save("theme-color.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("theme-color.pptx") as saved_presentation:
    saved_slide = saved_presentation.slides[0]
    saved_shape = saved_slide.shapes[0]
    effective_fill = saved_shape.fill_format.get_effective()
    print(f"Effective fill color: {effective_fill.solid_fill_color}")
```

Dikdörtgen `ACCENT4` ile bağlı kaldığı için, tema değiştirildiğinde görünen rengi kırmızı olur. Şekilde şema rengini doğrudan bir renkle değiştirirseniz, sonraki `accent4` değişiklikleri o doldurmayı etkilemez.

### **Ek Paletten Renk Kullanma**

PowerPoint, bir tema renginden daha açık ve daha koyu varyantlar üretmek için renk dönüşümleri uygular. Aspose.Slides bu dönüşümleri [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/) enumarasyonu aracılığıyla sunar.

![Ana tema renkleri ve ek paletten üretilen daha açık ve daha koyu renkler](additional-palette-colors.png)

**1** - Ana tema renkleri.

**2** - Ana tema renklerinden üretilen daha açık ve daha koyu varyantlar.

Aşağıdaki örnek, `ACCENT4` temelinde altı dikdörtgen oluşturur, beş tanesine parlaklık dönüşümleri uygular ve sonucu kaydeder:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape1 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 50, 50)
    shape1.fill_format.fill_type = slides.FillType.SOLID
    shape1.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    shape2 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 70, 50, 50)
    shape2.fill_format.fill_type = slides.FillType.SOLID
    shape2.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.2)
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.8)

    shape3 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 130, 50, 50)
    shape3.fill_format.fill_type = slides.FillType.SOLID
    shape3.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.4)
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.6)

    shape4 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 190, 50, 50)
    shape4.fill_format.fill_type = slides.FillType.SOLID
    shape4.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.6)
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.4)

    shape5 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 250, 50, 50)
    shape5.fill_format.fill_type = slides.FillType.SOLID
    shape5.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape5.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.75)

    shape6 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 310, 50, 50)
    shape6.fill_format.fill_type = slides.FillType.SOLID
    shape6.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape6.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.5)

    presentation.save("theme-color-palette.pptx", slides.export.SaveFormat.PPTX)
```

Bu varyantlar tema rengine dayanır. `accent4` daha sonra değişirse, dönüştürülmüş renkler yeni `accent4` değerinden yeniden hesaplanır.

### **`SchemeColor` Değerlerini `ColorScheme` Yuvalarına Eşleme**

[SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumarasyonu `TEXT1`, `BACKGROUND1`, `TEXT2` ve `BACKGROUND2` kullanırken, [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) aynı tema yuvalarını `dark1`, `light1`, `dark2` ve `light2` olarak ortaya çıkarır. Eşleme sabittir:

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

Bunlar aynı tema yuvalarının alternatif adlarıdır; bir formdan diğerine dinamik olarak dönüştürülen değerler değildir.

## **Tema Yazı Tiplerini Değiştirme**

Bir tema yazı tipi şeması, başlıklar için bir ana yazı tipi seti ve gövde metni için bir yan yazı tipi seti içerir. [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) ve [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) özellikleri bu setleri ortaya çıkarır.

PowerPoint‑uyumlu tema yazı tipi tanımlayıcıları metin biçimlendirmesinde kullanılabilir:

* `+mn-lt` - Gövde Yazı Tipi Latin (Minor Latin Font)
* `+mj-lt` - Başlık Yazı Tipi Latin (Major Latin Font)
* `+mn-ea` - Gövde Yazı Tipi Doğu Asya (Minor East Asian Font)
* `+mj-ea` - Başlık Yazı Tipi Doğu Asya (Major East Asian Font)
* `+mn-cs` - Gövde Yazı Tipi Karmaşık Betik (Minor Complex Script Font)
* `+mj-cs` - Başlık Yazı Tipi Karmaşık Betik (Major Complex Script Font)

Aşağıdaki örnek, ana Latin tema yazı tipini kullanan bir başlık ve yan Latin tema yazı tipini kullanan bir gövde satırı oluşturur. Ardından tema yazı tiplerini değiştirir ve sonucu kaydeder:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    heading = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 500, 60)
    heading.text_frame.text = "Theme heading"
    heading.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mj-lt")

    body = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 120, 500, 60)
    body.text_frame.text = "Theme body text"
    body.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mn-lt")

    presentation.master_theme.font_scheme.major.latin_font = slides.FontData("Aptos Display")
    presentation.master_theme.font_scheme.minor.latin_font = slides.FontData("Arial")

    presentation.save("theme-fonts.pptx", slides.export.SaveFormat.PPTX)
```

Başlık ana yazı tipini, gövde metni yan yazı tipini izler. Açık bir yazı tipi adı içeren metin, tema yazı tipi şeması değiştiğinde otomatik olarak değişmez.

Ana ve yan yazı tipi koleksiyonları, Kiril, Arapça, Japonca, Gürcüce ve Thaana gibi bireysel yazı sistemleri için yazı tipi eşlemeleri de içerebilir. Bu eşlemeleri incelemek, eklemek, değiştirmek veya kaldırmak için [Senaryo‑Özel Tema Yazı Tipleri](/slides/tr/python-net/script-specific-font-mappings/) bölümüne bakın.

{{% alert color="info" title="Tip" %}}

Sunum yazı tipleri hakkında daha fazla bilgi için [PowerPoint Yazı Tipleri](/slides/tr/python-net/powerpoint-fonts/) bölümüne bakın.

{{% /alert %}}

### **Tema Yazı Tipi Referanslarını Çözümleme**

Metni incelerken, [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) bir tema referansı (ör. `+mn-lt`) içerebilir. Bu referansı çözümlemek için uygun bir [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) ile [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) çağırın. `+mj` ve `+mn` önekleri ana ve yan yazı tipi setlerini seçer; `-lt`, `-ea` ve `-cs` ekleri sırasıyla Latin, Doğu Asya ve Karmaşık Betik yazı tiplerini seçer.

Etkili temayı, temanın uygulandığı nesnenin üzerinde [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) çağırarak elde edin. Bir slayttaki normal metin için, `slide.create_theme_effective` kullanın; böylece bağlam, o slaytın devralınan teması ve yerel geçersiz kılmaları içerir. Bir yerleşim veya master kendisini incelerken, kendi etkili temasını kullanın. İlk masterın temasının her slayta uygulandığını varsamıyın.

Aşağıdaki örnek, yan Latin yazı tipine açıkça referans veren bir metin bölümü oluşturur. [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) ile bir slayt yazı tipi şeması başlatır ve ana ve yan Latin ailelerini `Arial` ve `Calibri` olarak ayarlar; böylece sonuç giriş dosyası olmadan yinelemeli olur.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.override_theme
    theme.init_font_scheme_from_inherited()
    theme.font_scheme.major.latin_font = slides.FontData("Arial")
    theme.font_scheme.minor.latin_font = slides.FontData("Calibri")

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 60)
    shape.text_frame.text = "Text using the minor theme font"

    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.latin_font = slides.FontData("+mn-lt")

    font = portion.portion_format.latin_font
    effective_theme = slide.create_theme_effective()
    print(f"{font.font_name} -> {font.get_font_name(effective_theme)}")

    explicit_font = slides.FontData("Verdana")
    print(f"{explicit_font.font_name} -> {explicit_font.get_font_name(effective_theme)}")
```

Çıktı `+mn-lt -> Calibri` ardından `Verdana -> Verdana` şeklindedir. Saklanan referans değişmeden kalır, açık aile adı olduğu gibi döndürülür. Bölüm `+mj-lt` kullanmış olsaydı, bu temada `Arial` olarak çözülürdü.

Bir tema referansının çözülmesi, tema tarafından belirtilen yazı tipi ailesini tanımlar. Yazı tipi bulunabilirliğini veya render sırasında ikame ya da glif geri dönüşü sırasında kullanılan dosyayı kontrol etmez. Bu ayrı adımlar için [Yazı Tipi Seçim Sırası](/slides/tr/python-net/font-selection-sequence/) ve [Yazı Tipi İkamesi](/slides/tr/python-net/font-substitution/) bölümlerine bakın.

## **Bir Temayı Kopyalama veya Uygulama**

Aşağıdaki iş akışları farklı tema‑ilişkili sorunları çözer.

### **Bir Master’ın Bağlı Slaytlarına Harici Tema Uygulama**

Bir PowerPoint tema dosyanız (`.thmx`) var ve belirli bir master’a bağlı tüm slaytların stilini değiştirmek istiyorsanız, [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) kullanın. [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) koleksiyonundan ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)) masterı seçin ve tema dosyasının yolunu metoda geçirin.

Metod şu işlemleri yapar:

1. Seçilen master temelinde yeni bir master slaytı oluşturur.
1. Harici temayı yeni mastera uygular.
1. Daha önce seçilen mastera bağlı tüm slaytlara yeni masterı atar.
1. Yeni oluşturulan [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) nesnesini döndürür.

Aşağıdaki örnek, ilk mastera bağlı slaytlara harici bir tema uygular ve sunumu kaydeder:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

Geçersiz, bozuk veya desteklenmeyen bir tema, [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) ya da ona ait format‑ilişkili alt sınıflardan birine neden olabilir. Kullanıcıların sağladığı yolları doğrulayın, dosya sistemi erişim hatalarını yönetin ve temayı başarıyla uyguladıktan sonra sunumu kaydedin.

Yalnızca seçilen mastera bağlı slaytlar yeniden atanır. Diğer masterlar ile ilişkili slaytlar mevcut master ve temalarını korur. Tema‑bilgili renkler, yazı tipleri, doldurmalar, çizgiler, arka planlar ve efektler harici temaya göre çözülür. Doğrudan atanmış renkler, yazı tipleri, doldurmalar ve diğer açık biçimlendirmeler değişmemiş kalabilir. Yerleşim‑seviyesi ve slayt‑seviyesi geçersiz kılmalar, yeni masterdan devralınan değerler üzerinde öncelik kazanabilir.

Tema, çalışma ortamında bulunmayan yazı tiplerine referans verebilir. Tutarlı render ve dışa aktarma için gerekli yazı tiplerini kurun, [özel yazı tipi kaynakları](/slides/tr/python-net/custom-font/) aracılığıyla sağlayın veya [yazı tipi ikamesi](/slides/tr/python-net/font-substitution/) yapılandırın.

Bu doğrudan master‑seviyesi bir iş akışıdır: metod bir `.thmx` dosya yolunu alır ve slayt‑seviyesi ya da yerleşim‑seviyesi tema geçersiz kılmaları elle oluşturmayı gerektirmez.

### **Çok‑Masterlı Bir Sunumda Farklı Harici Temalar Uygulama**

İlgili master önceden bilinmiyorsa, [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) ve [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/) aracılığıyla temsili bir slayttan alın. Tema uygulamadan önce özgün master referanslarını saklayın; çünkü her çağrı sunumda başka bir master oluşturur.

Aşağıdaki örnek, iki bölümden slaytları alır, masterlarını bulur ve her grup için farklı bir harici tema uygular:

```python
import aspose.slides as slides

with slides.Presentation("multi-master-presentation.pptx") as presentation:
    if len(presentation.slides) < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.slides[0].layout_slide.master_slide
        second_group_master = presentation.slides[4].layout_slide.master_slide

        if first_group_master.slide_id == second_group_master.slide_id:
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.apply_external_theme_to_depending_slides("blue-theme.thmx")
            second_themed_master = second_group_master.apply_external_theme_to_depending_slides("green-theme.thmx")

            print(f"First themed master: {first_themed_master.name}")
            print(f"Second themed master: {second_themed_master.name}")

            presentation.save("multi-master-with-external-themes.pptx", slides.export.SaveFormat.PPTX)
```

İlk çağrı yalnızca `first_group_master`a bağlı slaytları etkiler, ikinci çağrı yalnızca `second_group_master`a bağlı slaytları etkiler. Diğer masterlara bağlı slaytlar yeniden stil verilmez.

### **Slaytları Taşırken Kaynak Temasını Korumak**

Bir slaytı başka bir sunuma taşımak ve özgün tasarımını korumak istiyorsanız, kaynak masterı hedef sunuma [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) ile klonlayın, ardından klonlanmış master ile birlikte slaytı [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) kullanarak klonlayın. Bu, masterı, yerleşimlerini ve ilişkili temayı birlikte taşır.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        source_slide = source.slides[0]

        source_master = source_slide.layout_slide.master_slide
        cloned_master = target.masters.add_clone(source_master)
        target.slides.add_clone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", slides.export.SaveFormat.PPTX)
```

Bu, kaynak slaytın hedefte aynı görünmesi gerektiğinde tercih edilen iş akışıdır. İçeriği ilişkili olmayan bir hedef mastera klonlamak, tema‑temelli renkleri, yazı tiplerini, arka planları ve efektleri değiştirebilir.

### **Mevcut Bir Slayta Tema Değerleri Uygulama**

Hedef slayt mevcut master ve yerleşiminde kalmalıysa, kaynak temadan bir slayt‑seviyesi geçersiz kılma başlatın. [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/), [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/) ve [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) yöntemleri üç ana tema bileşenini geçersiz kılamaya kopyalar.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]

        override_theme = target_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-slide.pptx", slides.export.SaveFormat.PPTX)
```

Bu, o slaytın kullandığı temayı diğer slaytların devraldığı temayı değiştirmeden değiştirir. Yerel geçersiz kılmayı kaldırmak ve devralınan değerlere dönmek için [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/) metodunu çağırın.

### **Bir Yerleşime Tema Geçersiz Kılması Uygulama**

Yerleşim‑seviyesi bir geçersiz kılma, o yerleşimi kullanan slaytlara uygulanır; ancak belirli bir slaytın kendi geçersiz kılması varsa o geçerli olur. Aynı başlatma yöntemleri, yerleşimin [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/) üzerinden kullanılabilir:

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]
        
        override_theme = target_slide.layout_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-layout.pptx", slides.export.SaveFormat.PPTX)
```

Birçok yerleşim ve slayt aynı temel tasarımı paylaşmalıysa master ya da sunum‑seviyesi tema kullanın; bir yerleşim ailesi farklı stil istiyorsa yerleşim geçersiz kılması; yalnızca gerçek istisnalar için slayt geçersiz kılması kullanın. Aşırı slayt‑seviyesi geçersiz kılmalar, daha sonraki global tema değişikliklerini tahmin etmeyi zorlaştırır.

## **Tema Arka Plan Stillerini Güncelleme**

Temanın arka plan doldurmaları, [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/) içinde saklanır. PowerPoint, UI’da fiziksel olarak bu koleksiyonda saklanan doldurma tanımlarından daha fazla arka plan seçeneği sunabilir; çünkü UI tema doldurmalarını tema renkleri ve diğer stil referanslarıyla birleştirebilir.

![PowerPoint sunum teması için arka plan stil galerisii](presentation-design_8.png)

Bir arka plan stilini kullanmadan önce, saklanan koleksiyonu ve geçerli [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/) değerini inceleyin. `style_index` temalı bir doldurma olmadığında `0` kullanır; pozitif değerler tema arka plan‑stil referanslarıdır. Bu, Python koleksiyonunu doğrudan indekslemekten (`[0]` ilk saklanan öğe demektir) farklıdır. Her sunumun aynı sayıda arka plan doldurma stiline sahip olduğunu varsaymayın.

Aşağıdaki örnek kullanılabilir arka plan doldurma sayısını raporlar, ilk mastera temalı bir arka plan referansı atar ve sunumu kaydeder:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:

    background_styles = presentation.master_theme.format_scheme.background_fill_styles
    print(f"Background fill styles: {len(background_styles)}")

    if len(background_styles) == 0:
        raise RuntimeError("The presentation theme does not contain background fill styles.")

    master_slide = presentation.masters[0]
    master_slide.background.type = slides.BackgroundType.THEMED
    master_slide.background.style_index = 1

    presentation.save("theme-background.pptx", slides.export.SaveFormat.PPTX)
```

Görünür sonuç, masterın referans verdiği tema girişi ve yerleşim ya da slayt seviyesindeki arka plan geçersiz kılmalarına bağlıdır. Bir slayt kendi arka planını kullanıyorsa, yalnızca master arka planını değiştirmek o slaytı etkilemez. Kalıtım uygulandıktan sonra nihai arka planı öğrenmek için [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) kullanın.

{{% alert color="warning" title="Uyarı" %}}

`style_index`i sıfır‑tabanlı bir koleksiyon indeksi gibi işlemeyin. Ayrıca bir dosyadan bir stil numarasını sabit kodlamak ve başka bir dosyada aynı görünüme sahip olacağını varsaymak da yanlıştır; tema stil tanımları sunuma özgüdür.

{{% /alert %}}

{{% alert color="info" title="Tip" %}}

Doğrudan arka plan biçimlendirme ve arka plan kalıtımı için [Sunum Arka Planı](/slides/tr/python-net/presentation-background/) bölümüne bakın.

{{% /alert %}}

## **Tema Efektlerini Güncelleme**

Bir tema format şeması, ayrı [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/), [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/) ve [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) koleksiyonlarını içerir. Tipik Office temaları, görsel olarak ince, orta ve yoğun biçimlendirmelere karşılık gelen üç temel stil girişi içerir; ancak kod sabit bir sayıyı varsaymak yerine her koleksiyonu incelemelidir.

![Aynı şekle uygulanan ince, orta ve yoğun tema efektleri](presentation-design_10.png)

Python’da bu koleksiyonlara eriştiğinizde, koleksiyon indeksi sıfır‑tabanlıdır: `[0]` ilk saklanan stil, `[2]` üçüncüdür. Bir şeklin stil‑referans indeksleri ayrı bir kavramdır ve [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/) aracılığıyla ortaya çıkar. Bir tema stilini değiştirmek, o tema stiline referans veren şekilleri etkiler; doğrudan biçimlendirilmiş şekiller değişmeden kalabilir.

Aşağıdaki örnek, gerekli stil girişlerinin varlığını denetler, ilk çizgi stilini değiştirir, üçüncü doldurma stilini değiştirir, üçüncü efekt stilinde dış gölgeyi etkinleştirir ve sonucu kaydeder:

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("Subtle_Moderate_Intense.pptx") as presentation:
    format_scheme = presentation.master_theme.format_scheme
    if len(format_scheme.line_styles) < 1 or len(format_scheme.fill_styles) < 3 or len(format_scheme.effect_styles) < 3:
        raise RuntimeError("The theme does not contain the style entries required by this example.")

    format_scheme.line_styles[0].fill_format.fill_type = slides.FillType.SOLID
    format_scheme.line_styles[0].fill_format.solid_fill_color.color = draw.Color.red
    format_scheme.fill_styles[2].fill_type = slides.FillType.SOLID
    format_scheme.fill_styles[2].solid_fill_color.color = draw.Color.forest_green
    format_scheme.effect_styles[2].effect_format.enable_outer_shadow_effect()
    format_scheme.effect_styles[2].effect_format.outer_shadow_effect.distance = 10

    presentation.save("theme-effects.pptx", slides.export.SaveFormat.PPTX)
```

Bu slotlara referans veren şekillerde, ilk tema çizgi stili kırmızı, üçüncü tema doldurma stili katı orman yeşili ve üçüncü efekt stili 10 puan uzaklıkta bir dış gölge kazanır. Tam görsel sonuç hâlâ hangi stil slotlarının her şekil tarafından referans alındığına ve doğrudan biçimlendirmelerin temayı geçersiz kılıp kılmadığına bağlıdır.

![Çizgi, doldurma ve gölge ayarları değiştirildikten sonra tema efekt stilleri](presentation-design_11.png)

## **Bir Şekil İçin Tema Doldurma ve Çizgi Stilini Seçme**

Bir şekil, doldurma ve dış kenarını [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) ve [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/) aracılığıyla bağımsız olarak seçebilir. Her iki özellik için `1` indeksi, ilgili tema koleksiyonundaki (`fill_styles[0]` veya `line_styles[0]`) ilk girişi seçer; `2` indeksi ikinci girişi seçer.

Aşağıdaki örnek, yeni bir sunumun varsayılan temasında iki doldurma (altın ve gökyüzü mavisi) ve iki dış kenar (6 pt’de koyu mavi ve 12 pt’de koyu kırmızı) tanımlar. Sonuçları üç aşamada slayta kaydeder, böylece PowerPoint’te karşılaştırabilirsiniz.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    styles = presentation.master_theme.format_scheme

    gold_fill = styles.fill_styles[0]
    gold_fill.fill_type = slides.FillType.SOLID
    gold_fill.solid_fill_color.preset_color = slides.PresetColor.GOLD
    blue_fill = styles.fill_styles[1]
    blue_fill.fill_type = slides.FillType.SOLID
    blue_fill.solid_fill_color.preset_color = slides.PresetColor.SKY_BLUE

    thin_line = styles.line_styles[0]
    thin_line.fill_format.fill_type = slides.FillType.SOLID
    thin_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_BLUE
    thin_line.width = 6
    thick_line = styles.line_styles[1]
    thick_line.fill_format.fill_type = slides.FillType.SOLID
    thick_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_RED
    thick_line.width = 12

    shapes = presentation.slides[0].shapes
    left = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 205, 200, 130)
    right = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 420, 205, 200, 130)
    left.shape_style.fill_style_index = 1
    right.shape_style.fill_style_index = 2
    left.shape_style.line_style_index = 1
    right.shape_style.line_style_index = 1
    presentation.save("01-initial.pptx", slides.export.SaveFormat.PPTX)

    right.shape_style.line_style_index = 2
    presentation.save("02-line-changed.pptx", slides.export.SaveFormat.PPTX)

    gold_fill.solid_fill_color.preset_color = slides.PresetColor.SEA_GREEN
    presentation.save("03-theme-changed.pptx", slides.export.SaveFormat.PPTX)
```

| İlk stiller | Sağ dış kenarı değiştir | İlk tema doldurmasını düzenle |
|:---:|:---:|:---:|
| ![Altın ve gökyüzü‑mavisi dikdörtgenler, eşleşen ince koyu mavi dış kenarlar](theme-style-initial.png) | ![Gökyüzü‑mavi dikdörtgen şimdi kalın koyu kırmızı dış kenara sahip](theme-style-line-changed.png) | ![Sol dikdörtgen şimdi yeşil, dış kenarlar değişmedi](theme-style-fill-changed.png) |

Farklı bir çizgi stili seçmek yalnızca sağ dikdörtgenin dış kenarını değiştirir. İlk tema doldurmasını düzenlemek, onu kullanan her şekli günceller. Bu örnekte yalnızca sol dikdörtgen yeşile döner.

Varolan bir şekil üzerinde, yerel bir doldurma rengi, çizgi rengi veya çizgi kalınlığı, tema stilinin o kısmını geçersiz kılabilir. Stil indeksi değiştirmek görünür bir etki yaratmazsa, şeklin [doğrudan biçimlendirmesini](/slides/tr/python-net/shape-formatting/) kontrol edin.

## **Etkili Katı Doldurmanın Tema Rengini Kullanıp Kullandığını Belirleme**

Bir doldurma nesne üzerinde doğrudan saklanabilir veya bir paragraftan, yerleşimden, masterdan, tema stilinden veya başka bir biçimlendirme seviyesinden devralınabilir. Bu hiyerarşiyi değişmez bir [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/) nesnesine dönüştürmek için [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) çağırın. İlk olarak [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/) kontrol edin. Yalnızca `FillType.SOLID` olduğunda katı‑doldurma özelliklerini okuyun.

Katı bir doldurma için, [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) kalıtım, tema araması ve renk dönüşümleri uygulandıktan sonra ortaya çıkan nihai RGB değerini döndürür. [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) ilgili mantıksal [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) yuvasını döndürür; örneğin `TEXT1` veya `ACCENT6`. `SchemeColor.NOT_DEFINED` değeri, etkili katı doldurmanın bir şema rengine dayanmadığını gösterir. Tema renkleri veya doğrudan RGB renkleri kullanan bir iş akışında, bu değer doğrudan RGB doldurmayı tanımlar.

Yerel [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) değerine yalnızca bakarak bir doldurmayı sınıflandırmayın. Örneğin, bir metin bölümü yerel olarak şema rengi tanımlamıyorsa, yerel değeri `NOT_DEFINED` olur; ancak etkili doldurması bir tema rengine devralınır ve `TEXT1` ya da `ACCENT6` olarak çözülür. Öte yandan, `solid_fill_scheme_color` hangi mantıksal tema yuvasının etkili rengi ürettiğini söyler, ancak bu yuvanın nesneden, paragraftan, yerleşimden, masterdan ya da başka bir seviyeden gelip gelmediğini göstermez.

Aşağıdaki örnek bir sunumu yükler, hem şekil doldurmalarını hem de metin‑parça doldurmalarını denetler, her bir son RGB değerini ve ilişkili şema rengini yazdırır ve tema rengi değişikliklerini takip etmeyecek katı doldurmaları işaretler:

```python
import aspose.slides as slides


def audit_fill(object_name, local_fill):
    effective_fill = local_fill.get_effective()

    if effective_fill.fill_type != slides.FillType.SOLID:
        print(f"{object_name}: fill type = {effective_fill.fill_type}; not a solid fill.")
        return

    rgb = effective_fill.solid_fill_color
    effective_scheme_color = effective_fill.solid_fill_scheme_color
    local_scheme_color = local_fill.solid_fill_color.scheme_color

    print(f"{object_name}: RGB = #{rgb.r:02X}{rgb.g:02X}{rgb.b:02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")

    if effective_scheme_color == slides.SchemeColor.NOT_DEFINED:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


with slides.Presentation("input.pptx") as presentation:
    for slide_index, slide in enumerate(presentation.slides):
        for shape_index, shape in enumerate(slide.shapes):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.fill_format)

            if isinstance(shape, slides.AutoShape):
                for paragraph_index, paragraph in enumerate(shape.text_frame.paragraphs):
                    for portion_index, portion in enumerate(paragraph.portions):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.portion_format.fill_format)
```

`NOT_DEFINED` dalı, tema renk yuvalarındaki değişikliklere yanıt vermeyecek katı doldurmaların bir denetim listesini sağlar. Sunumun yeni bir marka paletine uyması gerektiğinde bu nesneleri gözden geçirin. Raporlanan RGB değeri hâlâ geçerli görünümü gösterirken, şema değeri bu görünümün tema ile bağlantılı olup olmadığını açıklar.

Etkili‑format nesneleri anlık görüntüdür. Sunum temasını, bir tema geçersiz kılmasını veya herhangi bir devralınan biçimlendirmeyi değiştirdikten sonra, `get_effective`i tekrar çağırın ve yeni bir `IFillFormatEffectiveData` nesnesi okuyun; ardından renkleri karşılaştırın veya raporlayın.

## **Etkili Tema Değerlerini Okuma**

Ham tema nesneleri belirli bir seviyede tanımlananları gösterir. Etkili değerler ise kalıtım ve yerel geçersiz kılmalar çözülürken bir slayt ya da şeklin gerçekte ne kullandığını gösterir. Bir slayt için, [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) çağırın. Bir arka plan için [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/), bir doldurma için ise [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) kullanın.

Aşağıdaki örnek bir slayttan etkili temayı, arka planı ve ilk şekil doldurmasını okur:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    slide = presentation.slides[0]

    effective_theme = slide.theme_manager.create_theme_effective()
    effective_background = slide.background.get_effective()

    print(f"Effective major Latin font: {effective_theme.font_scheme.major.latin_font.font_name}")
    print(f"Effective minor Latin font: {effective_theme.font_scheme.minor.latin_font.font_name}")
    print(f"Effective background fill type: {effective_background.fill_format.fill_type}")

    if len(slide.shapes) > 0:
        effective_fill = slide.shapes[0].fill_format.get_effective()
        print(f"First shape effective fill type: {effective_fill.fill_type}")
        if effective_fill.fill_type == slides.FillType.SOLID:
            print(f"First shape effective fill color: {effective_fill.solid_fill_color}")
```

Render teşhisleri, doğrulama ve karşılaştırmalar için etkili verileri kullanın. Yalnızca [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) inceleyerek, final görünümü değiştiren bir master, yerleşim, slayt veya şekil geçersiz kılmasını kaçırabilirsiniz.

## **SSS**

**Harici bir tema uygulamak sunumdaki her slaytı etkiler mi?**

Hayır. [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) yalnızca seçili mastera bağlı slaytları yeniden atar. Diğer masterları kullanan slaytlar mevcut temalarını korur.

**Bir temayı sadece tek bir slayta, masterı değiştirmeden uygulayabilir miyim?**

Evet. Slaydın [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) kullanın ve onun geçersiz kılma temasını başlatın. Değişiklik yalnızca o slayta yerel kalır; diğer slaytlar mevcut temalarını devralmaya devam eder.

**Bir temayı bir sunumdan diğerine taşırken en güvenli yöntem nedir?**

Bir slaytı taşırken ve kaynak görünümünü korurken, kaynak masterı hedefe klonlayın ve ardından slaytı o masterla birlikte [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) ve [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) kullanarak klonlayın. Bu, masterı, yerleşimleri ve temayı birlikte tutar.

**Kalıtım ve geçersiz kılmalardan sonra etkili değerleri nasıl görebilirim?**

Bir slayt veya yerleşim teması için [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) ve format nesneleri için ilgili etkili‑veri metodlarını (ör. [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) ve [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/)) kullanın. Bu API’ler, kalıtım ve geçersiz kılmalar uygulandıktan sonra çözülmüş değerleri döndürür.