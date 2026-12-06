---
title: Manage PowerPoint Presentation Themes in Python
linktitle: Presentation Theme
type: docs
weight: 10
url: /hi/python-net/presentation-theme/
keywords:
- PowerPoint थीम
- प्रस्तुति थीम
- स्लाइड थीम
- थीम सेट करें
- थीम बदलें
- थीम प्रबंधित करें
- बाहरी थीम
- THMX
- थीम रंग
- अतिरिक्त पैलेट
- थीम फ़ॉन्ट
- थीम शैली
- थीम प्रभाव
- PowerPoint
- OpenDocument
- प्रस्तुति
- Python
- Aspose.Slides
description: "Aspose.Slides for Python के माध्यम से .NET का उपयोग करके प्रस्तुति थीम को मास्टर करें, जिससे निरंतर ब्रांडिंग के साथ PowerPoint फ़ाइलें बनाना, अनुकूलित करना और परिवर्तित करना संभव हो।"
---
## **परिचय**

एक प्रस्तुति थीम रंगों, फ़ॉन्ट्स, पृष्ठभूमि शैलियों, फ़िल्स, लाइनों और प्रभावों का समन्वित सेट परिभाषित करती है। थीम-समझ वस्तुएँ इन साझा परिभाषाओं को संदर्भित करती हैं, न कि प्रत्येक दृश्य गुण को स्थिर मान के रूप में संग्रहीत करती हैं, इसलिए एक थीम परिवर्तन कई वस्तुओं को एक साथ अपडेट कर सकता है।

Aspose.Slides में, प्रस्तुति‑स्तरीय थीम को [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) गुण के माध्यम से उपलब्ध कराया जाता है। एक प्रस्तुति में निचले स्तरों पर भी थीम ओवरराइड हो सकते हैं। एक मास्टर थीम को [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/) के माध्यम से ओवरराइड कर सकता है, एक लेआउट अपनी विरासत में मिली थीम को [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/) के माध्यम से ओवरराइड कर सकता है, और एक व्यक्तिगत स्लाइड भी यही कर सकता है। व्यावहारिक रूप से, स्लाइड के लिए प्रभावी थीम इस विरासत श्रृंखला के माध्यम से हल की जाती है: प्रस्तुति थीम, मास्टर ओवरराइड, लेआउट ओवरराइड और स्लाइड ओवरराइड।

![थीम घटक: रंग, फ़ॉन्ट, पृष्ठभूमि शैलियाँ और प्रभाव](theme-constituents.png)

नीचे के अनुभागों में सबसे सामान्य थीम कार्य‑प्रवाह दिखाए गए हैं: थीम का निरीक्षण, रंग और फ़ॉन्ट बदलना, थीम को कॉपी या लागू करना, पृष्ठभूमि और प्रभाव शैलियों को अद्यतन करना, तथा विरासत और ओवरराइड को हल करने के बाद प्रभावी मान पढ़ना।

## **थीम का निरीक्षण करें**

[MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) वस्तु थीम के [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/), [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/), और [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) गुणों को उजागर करती है। इन्हें बदलने से पहले इन संग्रहों का निरीक्षण करना विशेष रूप से उपयोगी होता है जब प्रस्तुति बाहरी स्रोत से आती है क्योंकि शैली प्रविष्टियों की संख्या और सामग्री भिन्न हो सकती है।

निम्न उदाहरण मुख्य थीम गुणों को पढ़ता है और रिपोर्ट करता है कि थीम में कितनी पृष्ठभूमि, फ़िल, लाइन और प्रभाव शैलियाँ संग्रहीत हैं:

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

यदि एक फ़ाइल कई मास्टर उपयोग करती है, तो यह न मानें कि हर स्लाइड का वही प्रभावी थीम है। स्लाइड से संबद्ध मास्टर का निरीक्षण करें, और लेआउट या स्लाइड ओवरराइड मौजूद होने पर इस लेख में बाद में दिखाए गए प्रभावी‑थीम कार्य‑प्रवाह का उपयोग करें।

### **किसी विशिष्ट रंग के लिए प्रभावी फ़िल और लाइन शैलियाँ प्राप्त करें**

थीम शैलियों की तुलना करने के लिए उन्हें शैलियों पर लागू किए बिना, स्लाइड के थीम मैनेजर पर [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) को कॉल करें। प्राप्त थीम के [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) का उपयोग करके [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) और [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/) को कॉल करें।

दोनों विधियाँ `style_color` का उपयोग करके उन रंगों को हल करती हैं जो प्रदान किए गए मान पर निर्भर होते हैं। थीम हल्के या गहरे शेड उत्पन्न करने के लिए परिवर्तन लागू कर सकता है। निश्चित रंग अपरिवर्तित रह सकते हैं।

निम्न उदाहरण नए प्रस्तुति की डिफ़ॉल्ट थीम में रेड और ब्लू का उपयोग करके फ़िल और लाइन शैलियों की तुलना करता है:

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

डिफ़ॉल्ट थीम में, लाल से नीले में बदलने से ठोस फ़िल रंग, ग्रेडिएंट स्टॉप रंग और लाइन रंग बदलते हैं। लाइन चौड़ाइयाँ 0.75, 2 और 3 पॉइंट पर समान रहती हैं। अन्य थीम अलग परिणाम दे सकती हैं।

ये विधियाँ थीम शैलियों को बदले बिना निरीक्षण करती हैं। स्थानीय स्वरूपण उन शैलियों को ओवरराइड कर सकता है। किसी शैप की अंतिम उपस्थिति का निरीक्षण करने के लिए देखें [Shape Effective Properties](/slides/hi/python-net/shape-effective-properties/)।

## **थीम रंग बदलें**

थीम‑समझ फ़िल, लाइन और टेक्स्ट एक तर्कसंगत रंग का संदर्भ ले सकते हैं जो [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumeration से आता है। जब आप थीम के [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) में संबंधित प्रविष्टि बदलते हैं, तो सभी वस्तुएँ जो अभी भी उस थीम रंग को संदर्भित करती हैं, नए मान के विरुद्ध हल हो जाती हैं। जिन वस्तुओं ने सीधे RGB रंग प्रयोग किया है, वे थीम‑रंग अपडेट से नहीं बदलतीं।

निम्न अंत‑से‑अंत उदाहरण एक शैप बनाता है जो `ACCENT4` का उपयोग करता है, थीम के `accent4` रंग को लाल में बदलता है, प्रस्तुति को सहेजता है, उसे पुनः खोलता है, और प्रभावी फ़िल रंग को प्रिंट करता है:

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

चूँकि आयत `ACCENT4` से जुड़ी रहती है, थीम बदलने पर उसका दृश्य रंग लाल हो जाता है। यदि आप शैप पर सीधे रंग के साथ स्कीम रंग को बदलते हैं, तो बाद में `accent4` में परिवर्तन वह फ़िल नहीं बदलेंगे।

### **अतिरिक्त पैलेट से रंगों का उपयोग करें**

PowerPoint थीम रंग से हल्के और गहरे विविधताएँ उत्पन्न करने के लिए रंग परिवर्तन लागू करता है। Aspose.Slides इन परिवर्तन को [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/) enumeration के माध्यम से उजागर करता है।

![मुख्य थीम रंग और अतिरिक्त पैलेट से उत्पन्न हल्के और गहरे रंग](additional-palette-colors.png)

**1** – मुख्य थीम रंग।  
**2** – मुख्य थीम रंग से उत्पन्न हल्के और गहरे विविधताएँ।

निम्न उदाहरण `ACCENT4` पर आधारित छह आयत बनाता है, उनमें से पाँच पर ल्यूमिनेंस परिवर्तन लागू करता है, और परिणाम सहेजता है:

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

ये विविधताएँ अभी भी थीम रंग पर आधारित रहती हैं। यदि `accent4` बाद में बदलता है, तो बदला गया रंग नए `accent4` मान से पुनः गणना किया जाता है।

### **`SchemeColor` मानों को `ColorScheme` स्लॉट्स से मिलाएँ**

[SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumeration `TEXT1`, `BACKGROUND1`, `TEXT2` और `BACKGROUND2` का उपयोग करता है, जबकि [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) समान थीम स्लॉट को `dark1`, `light1`, `dark2` और `light2` के रूप में उजागर करता है। मैपिंग स्थिर है:

* `TEXT1` = `dark1`  
* `BACKGROUND1` = `light1`  
* `TEXT2` = `dark2`  
* `BACKGROUND2` = `light2`

इनका उपयोग समान थीम स्लॉट के वैकल्पिक नामों के रूप में किया जाता है; ये वे मान नहीं हैं जो गतिशील रूप से एक रूप से दूसरे में परिवर्तित होते हैं।

## **थीम फ़ॉन्ट बदलें**

एक थीम फ़ॉन्ट स्कीम में शीर्षकों के लिए प्रमुख फ़ॉन्ट सेट और बॉडी टेक्स्ट के लिए गौण फ़ॉन्ट सेट होता है। [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) और [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) गुण इन सेटों को उजागर करते हैं।

PowerPoint‑अनुकूल थीम फ़ॉन्ट पहचानकर्ताओं का उपयोग टेक्स्ट स्वरूपण में किया जा सकता है:

* `+mn‑lt` – बॉडी फ़ॉन्ट लैटिन (Minor Latin Font)  
* `+mj‑lt` – शीर्षक फ़ॉन्ट लैटिन (Major Latin Font)  
* `+mn‑ea` – बॉडी फ़ॉन्ट ईस्ट एशियन (Minor East Asian Font)  
* `+mj‑ea` – शीर्षक फ़ॉन्ट ईस्ट एशियन (Major East Asian Font)  
* `+mn‑cs` – बॉडी फ़ॉन्ट कॉम्प्लेक्स स्क्रिप्ट (Minor Complex Script Font)  
* `+mj‑cs` – शीर्षक फ़ॉन्ट कॉम्प्लेक्स स्क्रिप्ट (Major Complex Script Font)

निम्न उदाहरण एक शीर्षक बनाता है जो प्रमुख लैटिन थीम फ़ॉन्ट का उपयोग करता है और एक बॉडी लाइन जो गौण लैटिन थीम फ़ॉन्ट का उपयोग करती है। फिर यह थीम फ़ॉन्ट बदलता है और परिणाम सहेजता है:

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

शीर्षक प्रमुख फ़ॉन्ट का अनुसरण करता है और बॉडी टेक्स्ट गौण फ़ॉन्ट का। यदि फ़ॉन्ट नाम स्पष्ट रूप से दिए गए हैं, तो थीम फ़ॉन्ट स्कीम बदलने पर वह स्वचालित रूप से नहीं बदलेगा।

महत्वपूर्ण और गौण फ़ॉन्ट संग्रह व्यक्तिगत लेखन प्रणालियों जैसे सिरिलिक, अरबी, जापानी, जॉर्जियन और थाना के लिए फ़ॉन्ट मैपिंग भी रख सकते हैं। निरीक्षण, जोड़, बदल या हटाने के लिए देखें [Script‑Specific Theme Fonts](/slides/hi/python-net/script-specific-font-mappings/)।

{{% alert color="info" title="Tip" %}}
अधिक जानकारी के लिए देखें [PowerPoint Fonts](/slides/hi/python-net/powerpoint-fonts/)।
{{% /alert %}}

### **थीम फ़ॉन्ट संदर्भों को हल करें**

टेक्स्ट का निरीक्षण करते समय, [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) में `+mn‑lt` जैसी थीम संदर्भ हो सकता है। इसे हल करने के लिए उचित [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) के साथ [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) कॉल करें। `+mj` और `+mn` उपसर्ग क्रमशः प्रमुख और गौण फ़ॉन्ट सेट चुनते हैं; `-lt`, `-ea` और `-cs` प्रत्यय उनके लैटिन, ईस्ट एशियन और कॉम्प्लेक्स स्क्रिप्ट फ़ॉन्ट चुनते हैं।

उचित शैप या स्लाइड पर [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) के माध्यम से प्रभावी थीम प्राप्त करें। लेआउट या मास्टर का निरीक्षण करते समय उनके स्वयं के प्रभावी थीम का उपयोग करें। यह न मानें कि पहले मास्टर की थीम सभी स्लाइड्स पर लागू होती है।

निम्न उदाहरण एक टेक्स्ट भाग बनाता है जो स्पष्ट रूप से गौण लैटिन फ़ॉन्ट का संदर्भ देता है। यह लेआउट के [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) के माध्यम से स्लाइड फ़ॉन्ट स्कीम आरम्भ करता है और प्रमुख व गौण लैटिन फ़ॉन्ट को क्रमशः `Arial` और `Calibri` सेट करता है, जिससे इनपुट फ़ाइल के बिना परिणाम पुनरुत्पादित किया जा सके।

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

आउटपुट `+mn‑lt -> Calibri` के बाद `Verdana -> Verdana` है। संग्रहीत संदर्भ अपरिवर्तित रहता है, जबकि स्पष्ट फ़ॉन्ट नाम जैसा है वैसा ही लौटाया जाता है। यदि भाग ने `+mj‑lt` उपयोग किया होता, तो यह इस थीम में `Arial` में हल होता।

थीम संदर्भ को हल करने से पता चलता है कि फ़ॉन्ट परिवार थीम द्वारा निर्धारित है। यह फ़ॉन्ट उपलब्धता या रेंडरिंग के दौरान फ़ॉन्ट फ़ॉलबैक की जाँच नहीं करता। संबंधित चरणों के लिए देखें [Font Selection Sequence](/slides/hi/python-net/font-selection-sequence/) और [Font Substitution](/slides/hi/python-net/font-substitution/)।

## **थीम कॉपी या लागू करें**

नीचे के कार्य‑प्रवाह विभिन्न थीम‑संबंधी समस्याओं को हल करते हैं।

### **बाहरी थीम को मास्टर‑निर्भर स्लाइड्स पर लागू करें**

जब आपके पास PowerPoint थीम फ़ाइल (`.thmx`) हो और आप किसी विशिष्ट मास्टर पर निर्भर सभी स्लाइड्स को पुनःशैली देना चाहते हों, तो [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) का उपयोग करें। चयनित मास्टर को [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) संग्रह ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)) से चुनें और थीम फ़ाइल पथ को विधि में पास करें।

विधि निम्न कार्य करती है:

1. चयनित मास्टर के आधार पर नया मास्टर स्लाइड बनाती है।  
1. बाहरी थीम को नए मास्टर पर लागू करती है।  
1. पहले चयनित मास्टर पर निर्भर सभी स्लाइड्स को नए मास्टर से जोड़ती है।  
1. नवीन निर्मित [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) लौटाती है।

निम्न उदाहरण पहले मास्टर पर निर्भर स्लाइड्स पर बाहरी थीम लागू करता है और प्रस्तुति सहेजता है:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

एक अमान्य, भ्रष्ट या असमर्थित थीम से [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) या उसके फॉर्मेट‑संबंधी उपवर्ग उत्पन्न हो सकते हैं। उपयोगकर्ता द्वारा प्रदान किए गए पथ की वैधता जांचें, फ़ाइल‑सिस्टम एक्सेस त्रुटियों को संभालें, और केवल थीम सफलतापूर्वक लागू होने के बाद ही प्रस्तुति सहेजें।

केवल उन स्लाइड्स को पुनःनिर्धारित किया जाता है जो चयनित मास्टर पर निर्भर थीं। अन्य मास्टरों से जुड़ी स्लाइड्स अपनी मौजूदा मास्टर और थीम बनाए रखती हैं। थीम‑समझ रंग, फ़ॉन्ट, फ़िल, लाइन, पृष्ठभूमि और प्रभाव बाहरी थीम के विरुद्ध हल होते हैं। सीधे असाइन किए गए रंग, फ़ॉन्ट, फ़िल और अन्य स्पष्ट स्वरूपण अपरिवर्तित रह सकते हैं। लेआउट‑स्तर और स्लाइड‑स्तर ओवरराइड भी नए मास्टर से विरासित मान पर अधिकार रख सकते हैं।

थीम ऐसी फ़ॉन्ट का संदर्भ दे सकती है जो रन‑टाइम पर्यावरण में उपलब्ध नहीं हैं। निरंतर रेंडरिंग और निर्यात के लिए आवश्यक फ़ॉन्ट स्थापित करें, उन्हें [कस्टम फ़ॉन्ट स्रोतों](/slides/hi/python-net/custom-font/) के माध्यम से उपलब्ध कराएँ, या [फ़ॉन्ट सब्स्टिट्यूशन](/slides/hi/python-net/font-substitution/) विन्यस्त करें।

यह प्रत्यक्ष मास्टर‑स्तर कार्य‑प्रवाह है: विधि एक `.thmx` फ़ाइल पथ को स्वीकार करती है और स्लाइड‑स्तर या लेआउट‑स्तर थीम ओवरराइड को मैन्युअल रूप से बनाने की आवश्यकता नहीं होती।

### **बहु‑मास्टर प्रस्तुति में विभिन्न बाहरी थीम लागू करें**

जब संबंधित मास्टर पहले से ज्ञात नहीं हो, तो इसे प्रतिनिधि स्लाइड से [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) और [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/) के माध्यम से प्राप्त करें। थीम लागू करने से पहले मूल मास्टर संदर्भों को संग्रहीत करें, क्योंकि प्रत्येक कॉल प्रस्तुति में एक नया मास्टर बनाता है।

निम्न उदाहरण दो अनुभागों की स्लाइड्स का उपयोग करके उनके मास्टर का पता लगाता है और प्रत्येक समूह पर अलग‑अलग बाहरी थीम लागू करता है:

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

पहला कॉल केवल `first_group_master` पर निर्भर स्लाइड्स को प्रभावित करता है, और दूसरा कॉल केवल `second_group_master` पर निर्भर स्लाइड्स को। अन्य किसी भी मास्टर की स्लाइड्स पुनःशैली नहीं की जातीं।

### **स्लाइड्स को स्थानांतरित करते समय स्रोत थीम संरक्षित रखें**

यदि आप स्लाइड को किसी अन्य प्रस्तुति में ले जाना चाहते हैं और उसकी मूल डिज़ाइन संरक्षित रखना चाहते हैं, तो [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) के साथ स्रोत मास्टर को लक्ष्य प्रस्तुति में क्लोन करें, फिर उस क्लोन किए गए मास्टर के साथ [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) से स्लाइड क्लोन करें। इससे मास्टर, उसके लेआउट और सम्बद्ध थीम एक साथ स्थानांतरित होते हैं।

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

यह वह अनुशंसित कार्य‑प्रवाह है जब स्रोत स्लाइड को लक्ष्य में समान दिखना अनिवार्य हो। केवल सामग्री को असंबंधित लक्ष्य मास्टर पर क्लोन करने से थीम‑आधारित रंग, फ़ॉन्ट, पृष्ठभूमि और प्रभाव बदल सकते हैं।

### **मौजूदा स्लाइड पर थीम मान लागू करें**

यदि लक्ष्य स्लाइड को उसके वर्तमान मास्टर और लेआउट पर रहना है, तो स्रोत थीम से स्लाइड‑स्तर ओवरराइड आरम्भ करें। [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/), [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/), और [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) विधियाँ तीन मुख्य थीम घटकों को ओवरराइड में कॉपी करती हैं।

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

यह स्लाइड द्वारा उपयोग की गई थीम को अन्य स्लाइड्स की विरासत वाली थीम बदले बिना बदलता है। स्थानीय ओवरराइड को हटाने और विरासत मानों पर लौटने के लिए [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/) को कॉल करें।

### **लेआउट पर थीम ओवरराइड लागू करें**

लेआउट‑स्तर ओवरराइड उन स्लाइड्स पर लागू होता है जो उस लेआउट को उपयोग करती हैं, जब तक कि कोई विशिष्ट स्लाइड अपना स्वयं का ओवरराइड न रखे। वही आरम्भ विधियाँ लेआउट के [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/) के माध्यम से उपयोग की जा सकती हैं:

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

जब कई लेआउट और स्लाइड को समान बेस डिज़ाइन साझा करना हो, तो मास्टर या प्रस्तुति‑स्तरीय थीम उपयोग करें; जब किसी एक लेआउट परिवार को अलग शैली चाहिए, तो लेआउट ओवरराइड उपयोग करें; और केवल वास्तविक अपवादों के लिए स्लाइड ओवरराइड लागू करें। अत्यधिक स्लाइड‑स्तर ओवरराइड बाद में वैश्विक थीम परिवर्तन को पूर्वानुमानित करना कठिन बना देते हैं।

## **थीम पृष्ठभूमि शैलियों को अद्यतन करें**

थीम की पृष्ठभूमि फ़िल्स [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/) में संग्रहीत होती हैं। PowerPoint UI में भंडारित फ़िल परिभाषाओं से अधिक पृष्ठभूमि विकल्प प्रस्तुत कर सकता है क्योंकि UI थीम फ़िल को थीम रंग और अन्य शैली संदर्भों के साथ संयोजित कर सकता है।

![प्रेजेंटेशन थीम के लिए PowerPoint पृष्ठभूमि शैली गैलरी](presentation-design_8.png)

पृष्ठभूमि शैली का उपयोग करने से पहले, संग्रहीत संग्रह और वर्तमान [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/) का निरीक्षण करें। `style_index` `0` का उपयोग थीम‑फ़िल नहीं होने के लिए करता है; सकारात्मक मान थीम पृष्ठभूमि‑शैली संदर्भ होते हैं। यह Python संग्रह के शून्य‑आधारित अनुक्रमण से अलग है, जहाँ `[0]` पहला संग्रहीत आइटम दर्शाता है। यह न मानें कि हर प्रस्तुति में समान संख्या में पृष्ठभूमि फ़िल शैलियाँ होती हैं।

निम्न उदाहरण उपलब्ध पृष्ठभूमि फ़िल गिनती रिपोर्ट करता है, पहले मास्टर को थीम‑पृष्ठभूमि संदर्भ असाइन करता है, और प्रस्तुति सहेजता है:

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

दृश्य परिणाम मास्टर द्वारा संदर्भित थीम प्रविष्टि और लेआउट या स्लाइड‑स्तर पर कोई पृष्ठभूमि ओवरराइड पर निर्भर करता है। यदि स्लाइड अपनी स्वयं की पृष्ठभूमि उपयोग करती है, तो केवल मास्टर पृष्ठभूमि बदलने से वह स्लाइड नहीं बदलेगी। अंत‑विरासत पृष्ठभूमि जानने के लिए [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) प्रयोग करें।

{{% alert color="warning" title="Warning" %}}
`style_index` को शून्य‑आधारित संग्रह अनुक्रमण न मानें। एक फ़ाइल से शैली संख्या हार्ड‑कोड करने और इसे दूसरी फ़ाइल में समान उपस्थिति मानने से बचें; थीम शैली परिभाषाएँ प्रस्तुति‑विशिष्ट होती हैं।
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
सीधे पृष्ठभूमि स्वरूपण और पृष्ठभूमि विरासत के लिए देखें [Presentation Background](/slides/hi/python-net/presentation-background/)।
{{% /alert %}}

## **थीम प्रभावों को अद्यतन करें**

एक थीम फ़ॉर्मेट स्कीम में अलग‑अलग [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/), [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/), और [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) संग्रह होते हैं। सामान्य Office थीम में अक्सर तीन प्रमुख शैली प्रविष्टियाँ होती हैं जो दृश्य रूप से सूक्ष्म, मध्यम और तीव्र स्वरूपण से मेल खाती हैं, लेकिन कोड को प्रत्येक संग्रह को निरीक्षण करना चाहिए, न कि स्थिर संख्या मानना चाहिए।

![एक ही शैप पर लागू सूक्ष्म, मध्यम और तीव्र थीम प्रभाव](presentation-design_10.png)

Python में इन संग्रहों को एक्सेस करने पर अनुक्रमण शून्य‑आधारित होता है: `[0]` पहला संग्रहीत शैली और `[2]` तीसरा। शैप की शैली‑संदर्भ अनुक्रमण एक अलग अवधारणा है, जिसे [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/) द्वारा उजागर किया जाता है। थीम शैली को बदलने से उन शैप्स पर असर पड़ेगा जो उस थीम शैली को संदर्भित करती हैं; सीधे स्वरूपित शैप्स अपरिवर्तित रह सकते हैं।

निम्न उदाहरण जाँचता है कि आवश्यक शैली प्रविष्टियाँ मौजूद हैं, पहली लाइन शैली बदलता है, तीसरी फ़िल शैली बदलता है, तीसरी प्रभाव शैली में बाहरी छाया सक्षम करता है, और परिणाम सहेजता है:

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

इन स्लॉट्स को संदर्भित शैप्स के लिए, पहली थीम लाइन शैली लाल हो जाती है, तीसरी थीम फ़िल शैली ठोस फ़ॉरेस्ट ग्रीन हो जाती है, और तीसरी प्रभाव शैली 10 पॉइंट दूरी के साथ बाहरी छाया प्राप्त करती है। अंतिम दृश्य परिणाम अभी भी इस बात पर निर्भर करता है कि प्रत्येक शैप किन स्लॉट्स को संदर्भित करता है और क्या सीधे स्वरूपण थीम को ओवरराइड करता है।

![लाइन, फ़िल और छाया सेटिंग्स बदलने के बाद थीम प्रभाव शैलियाँ](presentation-design_11.png)

## **शैप के लिए थीम फ़िल और लाइन शैलियों का चयन करें**

एक शैप अपनी फ़िल और रूपरेखा को स्वतंत्र रूप से [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) और [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/) के माध्यम से चुन सकता है। दोनों गुणों के लिए, अनुक्रमण `1` संबंधित थीम संग्रह में पहली प्रविष्टि (`fill_styles[0]` या `line_styles[0]`) चुनता है, तथा अनुक्रमण `2` दूसरी प्रविष्टि चुनता है।

निम्न उदाहरण दो फ़िल (गोल्ड और स्काई ब्लू) और दो रूपरेखा (6 पॉइंट पर गहरा नीला और 12 पॉइंट पर गहरा लाल) को नई प्रस्तुति की डिफ़ॉल्ट थीम में परिभाषित करता है। यह स्लाइड को तीन चरणों में सहेजता है ताकि आप परिणाम PowerPoint में तुलना कर सकें।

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

| प्रारम्भिक शैलियाँ | दाहिनी रूपरेखा बदलें | पहली थीम फ़िल संपादित करें |
|:---:|:---:|:---:|
| ![गोल्ड और स्काई‑ब्लू आयतें समान पतली गहरी नीली रूपरेखा के साथ](theme-style-initial.png) | ![स्काई‑ब्लू आयत अब मोटी गहरी लाल रूपरेखा रखती है](theme-style-line-changed.png) | ![बाएँ आयत अब हरा है और दोनों रूपरेखाएँ अपरिवर्तित रहती हैं](theme-style-fill-changed.png) |

विभिन्न लाइन शैली चुनने से केवल दाएँ आयत की रूपरेखा बदलती है। पहली थीम फ़िल को संपादित करने से वह हर शैप अपडेट होता है जो इसे उपयोग करता है। यहाँ केवल बाएँ आयत हरा हो जाता है।

किसी मौजूदा शैप पर, स्थानीय फ़िल रंग, लाइन रंग या लाइन चौड़ाई थीम शैली के उस भाग को ओवरराइड कर सकती है। यदि शैली अनुक्रमण बदलने से कोई दृश्य प्रभाव नहीं दिखता, तो शैप के [direct formatting](/slides/hi/python-net/shape-formatting/) की जाँच करें।

## **निर्धारित करें कि प्रभावी ठोस फ़िल थीम रंग का उपयोग करता है या नहीं**

फ़िल वस्तु पर सीधे संग्रहीत हो सकता है या पैराग्राफ, लेआउट, मास्टर, थीम शैली या अन्य स्वरूपण स्तर से विरासत में मिल सकता है। इसे हल करने के लिए [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) को कॉल करें, जिससे यह पदानुक्रम अपरिवर्तनीय [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/) में परिवर्तित हो जाता है। पहले [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/) जाँचें। केवल जब यह `FillType.SOLID` हो, तभी ठोस‑फ़िल गुण पढ़ें।

ठोस फ़िल के लिए, [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) विरासत, थीम लुक‑अप और रंग परिवर्तन लागू होने के बाद अंतिम रेंडर किया गया RGB मान लौटाता है। [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) संबंधित तर्कसंगत [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) स्लॉट लौटाता है, जैसे `TEXT1` या `ACCENT6`। मान `SchemeColor.NOT_DEFINED` का अर्थ है कि प्रभावी ठोस फ़िल स्कीम रंग पर आधारित नहीं है। ऐसी कार्य‑प्रवाह में जहाँ फ़िल केवल थीम रंग या सीधे RGB रंग होते हैं, यह मान सीधे RGB फ़िल की पहचान करता है।

केवल स्थानीय [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) मान को फ़िल वर्गीकरण के लिए उपयोग न करें। उदाहरण के लिए, कोई टेक्स्ट भाग स्थानीय रूप से कोई स्कीम रंग नहीं रखता, इसलिए उसका स्थानीय मान `NOT_DEFINED` है, जबकि उसका प्रभावी फ़िल थीम रंग विरासत में लेकर `TEXT1` या `ACCENT6` में हल हो सकता है। विपरीत रूप में, `solid_fill_scheme_color` आपको बताता है कि कौन सा तर्कसंगत थीम स्लॉट प्रभावी रंग उत्पन्न करता है, पर यह नहीं बताता कि वह स्लॉट वस्तु, पैराग्राफ, लेआउट, मास्टर या अन्य स्तर से आया है।

निम्न उदाहरण एक प्रस्तुति लोड करता है, शैप फ़िल और टेक्स्ट‑पार्शियन फ़िल दोनों का ऑडिट करता है, प्रत्येक अंतिम RGB मान और संबद्ध स्कीम रंग को प्रिंट करता है, तथा उन ठोस फ़िल को फ़्लैग करता है जो थीम रंग परिवर्तन को ट्रैक नहीं करेंगे:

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

`NOT_DEFINED` शाखा उन ठोस फ़िल की ऑडिट सूची प्रदान करती है जो थीम रंग स्लॉट परिवर्तन पर प्रतिक्रिया नहीं देंगे। जब प्रस्तुति को नई ब्रांड पैलेट का पालन करना हो, तब इन वस्तुओं की समीक्षा करें। रिपोर्ट किया गया RGB मान अभी भी वर्तमान उपस्थिति दिखाता है, जबकि स्कीम मान यह बताता है कि वह उपस्थिति थीम से जुड़ी है या नहीं।

प्रभावी‑फ़ॉर्मेट वस्तुएँ स्नैपशॉट होती हैं। प्रस्तुति थीम, थीम‑ओवरराइड या कोई भी विरासत स्वरूपण बदलने के बाद, फिर से `get_effective` कॉल करें और नई `IFillFormatEffectiveData` वस्तु पढ़ें, फिर रंगों की तुलना या रिपोर्ट करें।

## **प्रभावी थीम मान पढ़ें**

कच्ची थीम वस्तुएँ बताती हैं कि किसी विशेष स्तर पर क्या परिभाषित है। प्रभावी मान बताते हैं कि स्लाइड या शैप वास्तव में विरासत और स्थानीय ओवरराइड हल होने के बाद क्या उपयोग करता है। स्लाइड के लिए, [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) को कॉल करें। पृष्ठभूमि के लिए, [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) और फ़िल के लिए, [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) का उपयोग करें।

निम्न उदाहरण स्लाइड से प्रभावी थीम, पृष्ठभूमि और पहली शैप फ़िल को पढ़ता है:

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

रेंडरिंग निदान, वैधता और तुलनाओं के लिए प्रभावी डेटा का उपयोग करें। यदि आप केवल [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) का निरीक्षण करते हैं, तो आप किसी मास्टर, लेआउट, स्लाइड या शैप ओवरराइड को छोड़ सकते हैं जो अंतिम उपस्थिति बदलता है।

## **FAQ**

**क्या बाहरी थीम लागू करने से प्रस्तुति की हर स्लाइड प्रभावित होती है?**

नहीं। [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) केवल उन स्लाइड्स को पुनःनिर्धारित करता है जो चयनित मास्टर पर निर्भर थीं। अन्य मास्टर उपयोग करने वाली स्लाइड्स अपनी मौजूदा थीम बनाए रखती हैं।

**क्या मैं एकल स्लाइड पर थीम लागू कर सकता हूँ बिना मास्टर बदले?**

हाँ। स्लाइड के [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) का उपयोग करके उसकी ओवरराइड थीम को आरम्भ करें। परिवर्तन केवल उस स्लाइड तक सीमित रहेगा; अन्य स्लाइड्स अपने मौजूदा थीम विरासत में लेती रहेंगी।

**एक प्रस्तुति से दूसरी में थीम ले जाने का सबसे सुरक्षित तरीका क्या है?**

जब आप स्लाइड को स्थानांतरित करते हैं और उसकी स्रोत उपस्थिति संरक्षित रखना चाहते हैं, तो स्रोत मास्टर को लक्ष्य में क्लोन करें और उस मास्टर के साथ स्लाइड को क्लोन करें, जैसा कि [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) और [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) द्वारा किया जाता है। इससे मास्टर, लेआउट और थीम एक साथ रखे जाते हैं।

**विरासत और ओवरराइड के बाद प्रभावी मान कैसे देखें?**

स्लाइड या लेआउट थीम के लिए [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) और फ़ॉर्मेट ऑब्जेक्ट्स जैसे [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) तथा [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) का उपयोग करें। ये API विरासत और ओवरराइड लागू होने के बाद हल किए गए मान लौटाते हैं।