---
title: Python के साथ प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/python-net/shape-effect
keywords:
- आकार प्रभाव
- छाया प्रभाव
- प्रतिबिंब प्रभाव
- ग्लो प्रभाव
- नरम किनारे प्रभाव
- प्रभाव स्वरूप
- PowerPoint
- OpenDocument
- प्रस्तुति
- Python
- Aspose.Slides
description: "Aspose.Slides for Python का उपयोग करके उन्नत आकार प्रभावों के साथ अपने PPT, PPTX और ODP फ़ाइलों को बदलें—सेकंडों में प्रभावशाली, पेशेवर स्लाइड बनाएँ।"
---
## **परिचय**

PowerPoint में प्रभावों का उपयोग किसी आकार को प्रमुख बनाने के लिए किया जा सकता है, लेकिन ये [भरण](/slides/hi/python-net/shape-formatting/#gradient-fill) या रेखांकन से अलग होते हैं। PowerPoint प्रभावों का उपयोग करके आप किसी आकार पर वास्तविक प्रतिबिंब बना सकते हैं, आकार की चमक फैला सकते हैं, आदि।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह प्रभाव प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक आकार पर एक या अधिक प्रभाव लागू कर सकते हैं।

कुछ संयोजन अन्य की तुलना में बेहतर दिखते हैं। इसी कारण से, PowerPoint में **Preset** के तहत विकल्प होते हैं। Preset विकल्प मूलतः दो या अधिक प्रभावों का ज्ञात अच्छा संयोजन होता है। इस तरह, एक प्रीसेट चुनकर, आपको विभिन्न प्रभावों को परीक्षण करने या संयोजित करने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) वर्ग के तहत प्रॉपर्टी और मेथड प्रदान करता है जो आपको PowerPoint प्रस्तुतियों में आकारों पर समान प्रभाव लागू करने की अनुमति देता है।

## **छाया प्रभाव लागू करें**

Aspose.Slides for Python via .NET आकारों के लिए बाहरी और आंतरिक छायाएँ समर्थन करता है। आप उनके रंग, दिशा, दूरी और धुंध के त्रिज्या को अपनी प्रस्तुति की डिजाइन के अनुरूप अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

एक बाहरी छाया का उपयोग करके कार्ड या पैनल को स्लाइड पृष्ठभूमि के खिलाफ प्रमुख बनाएं। छाया आकार की किनारों से बाहर तक फैली होती है, जिससे ऐसा प्रभाव मिलता है कि आकार स्लाइड से ऊपर उठाया गया है। इसके रंग, दिशा, दूरी और धुंध त्रिज्या को टेम्पलेट की प्रकाश व्यवस्था और शैली के अनुरूप समायोजित करें।

यह Python कोड दिखाता है कि कैसे [बाहरी छाया प्रभाव](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) को एक आयत पर लागू किया जाए:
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

![छाया प्रभाव](shadow_effect.png)

#### **जब आकार घुमता है तो छाया दिशा को नियंत्रित करें**

डिफ़ॉल्ट रूप से, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True` है, इसलिए छाया आकार के साथ घूमती है। विभिन्न घूर्णन वाले आकारों को समान दिशा से प्रकाशित दिखाने के लिए, इस प्रॉपर्टी को `False` सेट करें और उनकी छायाओं को समान [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) दें।

यह उदाहरण दो तीर बनाता है जिनकी ग्रे छाया 42 पॉइंट दाएँ की ओर ऑफसेट है (`direction = 0`)। फिर यह स्लाइड को डुप्लिकेट करता है और दोनों तीरों को 90° घड़ी की दिशा में घुमाता है।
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

दूसरी स्लाइड में, बाएँ तीर की छाया नीचे की ओर डालती है, जबकि दाएँ तीर की छाया अभी भी दाएँ की ओर डालती है। दोनों छायाओं की कॉन्फ़िगर की गई दिशा दोनों के लिए 0° बनी रहती है।

![90° घूर्णन से पहले और बाद में PowerPoint रेंडरिंग। दोनों छायाएँ दाएँ से शुरू होती हैं। घूर्णन के बाद, बाएँ तीर की छाया नीचे चली जाती है और दाएँ तीर की छाया दाएँ बनी रहती है।](arrow-shadow-rotation.png)

### **अंतरिक छाया लागू करें**

किसी टेम्पलेट की दृश्य शैली को पुन: उत्पन्न करते हुए, एक अंतरिक छाया का उपयोग करके कार्ड या पैनल को बसे हुए जैसा दिखा सकते हैं। बाहरी छाया आकार के बाहर तक विस्तारित होती है और इसे उठे हुए बनाती है, जबकि अंतरिक छाया उसकी किनारों के भीतर का भाग शेड करती है।

[enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) को कॉल करें, फिर [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) को कॉन्फ़िगर करें। बड़े blur-radius मान नरम किनारे उत्पन्न करेंगे।

यह Python उदाहरण हल्के नीले कार्ड को गहरे ग्रे अंतरिक छाया के साथ बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है:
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

![आंतरिक छाया के साथ हल्का नीला आयत](inner_shadow_effect.png)

आंतरिक छाया को हटाने के लिए, आकार के effect format पर [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) को कॉल करें।

### **प्रीसेट छाया लागू करें, बदलें और हटाएँ**

[enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) को कॉल करें और छाया की [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) प्रॉपर्टी को एक [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) मान पर सेट करें। शैली बदलने के लिए, उसी आकार पर प्रीसेट बदलें। छाया को हटाने के लिए [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) को कॉल करें, जिससे fill और outline बनी रहती है।

यह उदाहरण एक स्लाइड पर चार चरणों को साइड बाय साइड दिखाता है। यह प्रत्येक परिवर्तन से पहले आयत को क्लोन करता है ताकि आप परिणामों की तुलना कर सकें। दोनों छायाएँ 10 पॉइंट ऑफसेट हैं। 225° की दिशा पहले छाया को आयत के ऊपर और बाएँ रखती है, और 45° की दिशा दूसरे को नीचे और दाएँ रखती है।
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

| मूल | पहला प्रीसेट | दूसरा प्रीसेट | हटाने के बाद |
| :---: | :---: | :---: | :---: |
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपर बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![नीचे दाएँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **प्रतिबिंब प्रभाव लागू करें**

Aspose.Slides for Python via .NET में प्रतिबिंब प्रभाव लागू करने के लिए, आप आकारों में दर्पण जैसी प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह प्रभाव आपके प्रस्तुतियों की सौंदर्यशास्त्र को बेहतर बनाता है, आकारों को अधिक polished और sophisticated दिखाता है। इसे सरल कोड के साथ लागू करना आसान है, जिससे कई तत्वों पर लगातार डिजाइन के लिए तेज़ी से लागू किया जा सके।

यह Python कोड दिखाता है कि कैसे [reflection effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) को एक आकार पर लागू किया जाए:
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

![प्रतिबिंब प्रभाव](reflection_effect.png)

### **प्रतिबिंब फ़ेड को नियंत्रित करें**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) और [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) **कहाँ** फ़ेड शुरू और समाप्त होता है, को ग्रेडिएंट के साथ दूरी के प्रतिशत के रूप में निर्दिष्ट करते हैं। [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) और [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) **कितनी अपारदर्शी** प्रतिबिंब है, को उन स्थानों पर निर्दिष्ट करते हैं। उदाहरण के लिए, 0% और 50% स्थितियों तथा 80% और 0% अपारदर्शिता के साथ, प्रतिबिंब 80% अपारदर्शिता से शुरू होता है और ग्रेडिएंट के आधे रास्ते पर पूरी तरह पारदर्शी हो जाता है।

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) आकार से प्रतिबिंब के ऑफसेट का कोण निर्धारित करता है। [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) अपरिच्छेदता परिवर्तन का कोण निर्धारित करता है। उदाहरण सभी पाँच प्रतिबिंबों को उनके आयतों के नीचे रखता है और उनके स्केल, दूरी और धुंध को समान रखता है।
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

![एक पंक्ति में पाँच लेबल वाले आयत। पहले चार प्रतिबिंब नीचे की ओर फ़ेड होते हैं और अंतिम दाएँ की ओर फ़ेड होता है।](reflection_fade.png)

आरेख बाएँ से दाएँ तक पाँच सेटिंग्स दिखाता है।

- **बेसलाइन।** अपारदर्शिता 80% से 0% तक पूरी प्रतिबिंब की ऊँचाई पर घटती है।
- **बाद में शुरुआत।** ऊपर का आधा भाग 80% अपारदर्शिता पर रहता है। फ़ेड आधे नीचे से शुरू होता है।
- **जल्दी समाप्त।** प्रतिबिंब आधे नीचे पहुँचते ही 0% अपारदर्शिता तक पहुँचता है, नीचे का आधा भाग पारदर्शी रहता है।
- **विभिन्न अपारदर्शिताएँ।** फ़ेड पूरी ऊँचाई को कवर करता है, 50% अपारदर्शिता से शुरू होकर 25% पर समाप्त होता है, इसलिए नीचे का किनारा दिखाई देता है।
- **क्षैतिज फ़ेड।** अंतिम आयत की तुलना बाएँ सबसे बाएँ बेसलाइन से करें। दोनों प्रतिबिंब 90° पर नीचे की ओर ऑफसेट हैं। फ़ेड का कोण 90° से 0° में बदलने से ग्रेडिएंट दाएँ की ओर जाता है।

## **ग्लो प्रभाव लागू करें**

Aspose.Slides for Python via .NET में आकार पर ग्लो प्रभाव लागू करने के लिए, आप आकारों के चारों ओर एक नरम, चमकीली आभा जोड़ सकते हैं, रंग और आकार जैसे गुणों को समायोजित कर सकते हैं। यह प्रभाव आकारों को प्रमुख बनाता है और आपके प्रस्तुतियों में आकर्षक, दृष्टिपूर्ण दृश्य तत्व जोड़ता है। इसे न्यूनतम कोड के साथ लागू करना आसान है, जो आपके स्लाइड्स की समग्र लुक को बढ़ाता है।

यह Python कोड दिखाता है कि कैसे [glow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) को एक आकार पर लागू किया जाए:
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

![ग्लो प्रभाव](glow_effect.png)

## **नरम किनारे प्रभाव लागू करें**

Aspose.Slides for Python via .NET में नरम किनारे प्रभाव लागू करने के लिए, आप आकार के किनारों के आसपास एक स्मूथ, धुंधला संक्रमण बना सकते हैं। यह प्रभाव अधिक सूक्ष्म और परिष्कृत लुक जोड़ता है, जो उन डिज़ाइनों के लिए उपयुक्त है जिन्हें कोमल, नरम उपस्थिति चाहिए। आप आसानी से त्रिज्या जैसे पैरामीटर समायोजित करके इच्छित प्रभाव विभिन्न आकारों में प्राप्त कर सकते हैं।

यह Python कोड दिखाता है कि कैसे [soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) को एक आकार पर लागू किया जाए:
```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![नरम किनारे प्रभाव](soft_edges_effect.png)

## **ब्लर प्रभाव लागू करें**

आकार ब्लर का उपयोग करके आप आकार की fill और outline को नरम कर सकते हैं जबकि आकार संपादन योग्य रहता है। आकार के effect format पर [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) को कॉल करें। त्रिज्या पॉइंट में मापी जाती है (1/72 इंच): एक गैर-नकारात्मक मान उपयोग करें, बड़े मान अधिक मजबूत ब्लर उत्पन्न करेंगे। शून्य त्रिज्या उपस्थिति को अपरिवर्तित रखती है।

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) सेटिंग प्रभाव की दिखाई देने वाली सीमा को नियंत्रित करती है। `False` होने पर, ब्लर मूल रंगित सीमा तक सीमित रहता है, जिसमें outline भी शामिल है। `True` होने पर, ब्लर उन सीमाओं से बाहर तक विस्तारित हो सकता है। कोई भी सेटिंग आकार की स्थिति या आयामों को नहीं बदलती।

नीचे दिया गया तुलना समान fill, outline और आकार आयामों का उपयोग करता है। शीर्ष पंक्ति `grow = False` उपयोग करती है; निचली पंक्ति `grow = True` उपयोग करती है।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर त्रिज्यों के साथ, जिसमें grow निष्क्रिय और सक्रिय है](shape_blur_comparison.png)

यह Python उदाहरण एक नारंगी आयत को काला नीला outline के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, और फिर इसे फिर से [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) कॉल करके 15‑पॉइंट ब्लर में अपडेट करता है। यह दोनों ब्लर स्थितियों को सहेजता है, फिर [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) को कॉल करके ब्लर के बिना आकार को सहेजता है।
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

आकार ब्लर fill और outline को साथ में प्रभावित करता है। नरम किनारे प्रभाव आकार के किनारों को फ़ेड करता है, जबकि छाया ब्लर केवल छाया को नरम करता है। छवि रूपांतरण प्रभाव छवि सामग्री पर काम करते हैं; यह उदाहरण आकार को छवि में बदलें बिना सीधे आकार के effect format पर ब्लर लागू करता है।

## **फिल ओवरले लागू करें**

एक आकार का [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) उसकी मूल fill को परिभाषित करता है। द्वितीयक fill जोड़ने के लिए [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) को कॉल करें। ओवरले रंग सेट करने के लिए [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) के [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) का उपयोग करें। इसका [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) प्रॉपर्टी एक [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) मान लेता है जो दो fills के संयोजन को नियंत्रित करता है।

उदाहरण तुलना के लिए मूल नीला आयत रखता है। यह एक कॉपी पर ठोस कोरल ओवरले लागू करता है, फिर अगले कॉपी पर केवल blend mode बदलता है। अंतिम कॉपी पर, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) ओवरले को हटाकर बेस fill को प्रकट करता है।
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

PowerPoint में, `MULTIPLY` नीले आयत को गहरा करता है और `SCREEN` इसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान रहती है।

![PowerPoint में चार आयत, बाएँ से दायाँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई प्रभाव लागू कर सकता हूँ?**

हाँ, आप एक ही आकार पर विभिन्न प्रभावों, जैसे छाया, प्रतिबिंब, और ग्लो, को संयोजित कर अधिक गतिशील रूप दे सकते हैं।

**मैं किन आकारों पर प्रभाव लागू कर सकता हूँ?**

आप विभिन्न आकारों पर प्रभाव लगा सकते हैं, जिसमें autoshapes, charts, tables, pictures, SmartArt objects, OLE objects, और कई अन्य शामिल हैं।

**क्या मैं समूहित आकारों पर प्रभाव लागू कर सकता हूँ?**

हाँ, आप समूहित आकारों पर प्रभाव लागू कर सकते हैं। प्रभाव पूरा समूह पर लागू होगा।