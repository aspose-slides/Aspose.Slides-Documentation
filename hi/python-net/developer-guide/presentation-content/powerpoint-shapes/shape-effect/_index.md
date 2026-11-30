---
title: Python के साथ प्रस्तुतियों में आकार प्रभाव लागू करें
linktitle: आकार प्रभाव
type: docs
weight: 30
url: /hi/python-net/shape-effect
keywords:
- आकार प्रभाव
- छाया प्रभाव
- परावर्तक प्रभाव
- ग्लो प्रभाव
- नरम किनारा प्रभाव
- इफ़ेक्ट फ़ॉर्मेट
- PowerPoint
- OpenDocument
- प्रस्तुति
- Python
- Aspose.Slides
description: "Aspose.Slides for Python का उपयोग करके उन्नत आकार प्रभावों के साथ अपने PPT, PPTX और ODP फ़ाइलों को बदलें—सेकंड में प्रभावशाली, पेशेवर स्लाइड बनाएं।"
---
## **परिचय**

जबकि PowerPoint में इफ़ेक्ट्स का उपयोग किसी आकार को उभारा जा सकता है, वे [भरण](/slides/hi/python-net/shape-formatting/#gradient-fill) या रूपरेखा से अलग होते हैं। PowerPoint इफ़ेक्ट्स का उपयोग करके आप किसी आकार पर विश्वसनीय प्रतिबिंब, आकार की चमक आदि बना सकते हैं।

![आकार प्रभाव](shape-effect.png)

PowerPoint छह इफ़ेक्ट्स प्रदान करता है जिन्हें आकारों पर लागू किया जा सकता है। आप एक या अधिक इफ़ेक्ट्स को आकार पर लागू कर सकते हैं।

कुछ इफ़ेक्ट संयोजन दूसरों से बेहतर दिखते हैं। इस कारण से, PowerPoint में **Preset** के तहत विकल्प होते हैं। प्रीसेट विकल्प मूल रूप से दो या अधिक इफ़ेक्ट्स के एक ज्ञात सुंदर संयोजन होते हैं। इस तरह, एक प्रीसेट चुनकर, आपको विभिन्न इफ़ेक्ट्स को परीक्षण या मिलाने में समय बर्बाद नहीं करना पड़ेगा।

Aspose.Slides में [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) क्लास के तहत प्रॉपर्टीज़ और मेथड्स हैं जो आपको PowerPoint प्रस्तुतियों में आकारों पर वही इफ़ेक्ट्स लागू करने की अनुमति देते हैं।

## **एक छाया इफ़ेक्ट लागू करें**

Aspose.Slides for Python via .NET आकारों के लिए बाहरी और आंतरिक छायाओं का समर्थन करता है। आप उनके रंग, दिशा, दूरी, और ब्लर त्रिज्या को अपनी प्रस्तुति के डिज़ाइन के अनुसार अनुकूलित कर सकते हैं।

### **बाहरी छाया लागू करें**

बाहरी छाया का उपयोग करके आप एक कार्ड या पैनल को स्लाइड पृष्ठभूमि के खिलाफ उभार सकते हैं। छाया आकार की किनारों से परे विस्तारित होती है, जिससे ऐसा प्रभाव मिलता है कि आकार स्लाइड से ऊपर उठा हुआ है। रंग, दिशा, दूरी, और ब्लर त्रिज्या को अपने टेम्पलेट की रोशनी और शैली के अनुसार समायोजित करें।

यह Python कोड दिखाता है कि कैसे एक आयत पर [बाहरी छाया इफ़ेक्ट](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) लागू किया जाए:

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

![छाया इफ़ेक्ट](shadow_effect.png)

#### **आकार घूमने पर छाया दिशा नियंत्रित करें**

डिफ़ॉल्ट रूप से, [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True` होती है, इसलिए छाया आकार के साथ घूमती है। समान दिशा से प्रकाशित दिखाने के लिए विभिन्न घुमाव वाले आकारों की छाया को समान बनाना चाहते हैं, तो इस प्रॉपर्टी को `False` सेट करें और उनकी छाया को समान [दिशा](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) दें।

यह उदाहरण दो तीर बनाता है जिनकी धूसर छाया 42 पॉइंट दाएँ (`direction = 0`) ऑफ़सेट है। फिर यह स्लाइड को डुप्लिकेट करता है और दोनों तीरों को 90° clockwise घुमाता है।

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

दूसरी स्लाइड में, बायाँ तीर अपनी छाया नीचे की ओर डालता है, जबकि दायाँ तीर अभी भी अपनी छाया दाएँ की ओर डालता है। कॉन्फ़िगर की गई दिशा दोनों छायाओं के लिए 0° बनी रहती है।

![PowerPoint रेंडरिंग पहले और बाद में 90° घुमाव के बाद। दोनों छायाएँ दाएँ से शुरू होती हैं। घुमाव के बाद, बाएँ तीर के नीचे छाया आती है और दाएँ तीर के दाएँ बनी रहती है।](arrow-shadow-rotation.png)

### **आंतरिक छाया लागू करें**

टेम्पलेट की दृश्य शैली को पुनः निर्मित करते समय, एक आंतरिक छाया का उपयोग करके कार्ड या पैनल को अवतल दिखा सकते हैं। बाहरी छाया आकार के बाहर विस्तारित होती है और इसे उठाया हुआ दिखाती है, जबकि आंतरिक छाया इसके किनारों के भीतर शेड देती है।

[enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) को कॉल करें, फिर [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) को कॉन्फ़िगर करें। बड़ी ब्लर‑त्रिज्या मान नरम किनारे बनाते हैं।

यह Python उदाहरण एक हल्के नीले कार्ड पर गहरी धूसर आंतरिक छाया बनाता है और इसे PPTX फ़ाइल के रूप में सहेजता है:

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

आंतरिक छाया हटाने के लिए, आकार के इफ़ेक्ट फ़ॉर्मेट पर [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) को कॉल करें।

### **प्रीसेट छाया लागू करें, बदलें और हटाएँ**

[enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) को कॉल करें और छाया के [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) प्रॉपर्टी को किसी [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) मान पर सेट करें। शैली बदलने के लिए, उसी आकार पर प्रीसेट बदलें। छाया को हटाने के लिए, जबकि भरण और रूपरेखा बरकरार रखे, [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) को कॉल करें।

यह उदाहरण एक स्लाइड पर चार चरणों को साइड‑बाय‑साइड दिखाता है। प्रत्येक परिवर्तन से पहले आयत को क्लोन किया जाता है ताकि आप परिणामों की तुलना कर सकें। दोनों छायाएँ 10 पॉइंट ऑफ़सेट हैं। 225° दिशा पहली छाया को आयत के ऊपर‑बाएँ रखती है, और 45° दिशा दूसरी छाया को नीचे‑दाएँ रखती है।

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
| ![कोई छाया नहीं](preset_shadow_original.png) | ![ऊपर‑बाएँ ड्रॉप छाया](preset_shadow_top_left.png) | ![नीचे‑दाएँ ड्रॉप छाया](preset_shadow_bottom_right.png) | ![हटाने के बाद कोई छाया नहीं](preset_shadow_removed.png) |

## **परावर्तक इफ़ेक्ट लागू करें**

Aspose.Slides for Python via .NET में परावर्तक इफ़ेक्ट लागू करने के लिए, आप आकारों में एक दर्पण‑समान प्रतिबिंब जोड़ सकते हैं, दूरी, पारदर्शिता, और आकार जैसे पैरामीटर समायोजित कर सकते हैं। यह इफ़ेक्ट आपकी प्रस्तुतियों की सौंदर्यशास्त्र को अधिक परिष्कृत बनाता है। इसे सरल कोड के साथ लागू करना आसान है, जिससे कई तत्वों पर समान डिज़ाइन तेज़ी से लागू किया जा सके।

यह Python कोड दिखाता है कि कैसे एक आकार पर [परावर्तक इफ़ेक्ट](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) लागू किया जाए:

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

![परावर्तक इफ़ेक्ट](reflection_effect.png)

## **ग्लो इफ़ेक्ट लागू करें**

Aspose.Slides for Python via .NET में किसी आकार पर ग्लो इफ़ेक्ट लागू करने के लिए, आप आकार के चारों ओर एक मुलायम, चमकदार आभा जोड़ सकते हैं, रंग और आकार जैसी प्रॉपर्टीज़ को समायोजित कर सकते हैं। यह इफ़ेक्ट आकारों को प्रमुख बनाता है और आपके प्रस्तुति को आकर्षक दृश्य तत्व देता है। न्यूनतम कोड के साथ इसे लागू करना आसान है, जिससे आपके स्लाइड्स की समग्र रूपरेखा सुधरती है।

यह Python कोड दिखाता है कि कैसे एक आकार पर [ग्लो इफ़ेक्ट](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) लागू किया जाए:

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

![ग्लो इफ़ेक्ट](glow_effect.png)

## **सॉफ्ट एजेज इफ़ेक्ट लागू करें**

Aspose.Slides for Python via .NET में सॉफ्ट एजेज इफ़ेक्ट लागू करने के लिए, आप आकार के किनारों के आसपास एक स्मूद, धुंधला संक्रमण बना सकते हैं। यह इफ़ेक्ट अधिक सूक्ष्म और परिष्कृत दिखावट जोड़ता है, खासकर उन डिज़ाइनों के लिए जिनमें कोमल, नरम रूप चाहिए। आप विभिन्न आकारों पर समान प्रभाव प्राप्त करने के लिए त्रिज्या जैसे पैरामीटर आसानी से समायोजित कर सकते हैं।

यह Python कोड दिखाता है कि कैसे एक आकार पर [सॉफ्ट एजेज](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) लागू किया जाए:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![सॉफ्ट एजेज इफ़ेक्ट](soft_edges_effect.png)

## **ब्लर इफ़ेक्ट लागू करें**

आकार ब्लर का उपयोग करके आप आकार के भरण और रूपरेखा को नरम कर सकते हैं जबकि आकार को संपादन योग्य रख सकते हैं। आकार के इफ़ेक्ट फ़ॉर्मेट पर [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) को कॉल करें। त्रिज्या पॉइंट्स (1/72 इंच) में मापी जाती है: एक गैर‑नकारात्मक मान उपयोग करें, बड़ी मान अधिक मजबूत ब्लर पैदा करती हैं। शून्य त्रिज्या दिखावट को अनछुआ छोड़ देती है।

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) सेटिंग प्रभाव की दृश्यमान सीमा को नियंत्रित करती है। `False` होने पर, ब्लर मूल पेंटेड सीमा, जिसमें रूपरेखा शामिल है, तक सीमित रहता है। `True` होने पर, ब्लर उन सीमाओं से बाहर भी फैल सकता है। दोनों सेटिंग्स आकार की स्थिति या आयामों को नहीं बदलतीं।

नीचे की तुलना समान भरण, रूपरेखा, और आकार आयामों को पूरे समय उपयोग करती है। ऊपर की पंक्ति `grow = False` में है; नीचे की पंक्ति `grow = True` में।

![मूल आयत की तुलना 5 और 15 पॉइंट ब्लर त्रिज्या के साथ, grow अक्षम और सक्षम दोनों स्थितियों में](shape_blur_comparison.png)

यह Python उदाहरण एक नारंगी आयत को गहरी नीली रूपरेखा के साथ बनाता है, 5‑पॉइंट ब्लर लागू करता है, फिर फिर से [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) को कॉल करके 15‑पॉइंट ब्लर अपडेट करता है। यह दोनों ब्लर वाले अवस्थाओं को सहेजता है, फिर [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) को कॉल करके ब्लर के बिना आकार को सहेजता है।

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

आकार ब्लर भरण और रूपरेखा दोनों को प्रभावित करता है। सॉफ्ट एजेज इफ़ेक्ट आकार के किनारों को फेड करता है, जबकि शैडो ब्लर केवल छाया को नरम करता है। इमेज ट्रांसफ़ॉर्मेशन इफ़ेक्ट चित्र सामग्री पर काम करते हैं; यह उदाहरण सीधे आकार के इफ़ेक्ट फ़ॉर्मेट पर ब्लर लागू करता है बिना आकार को इमेज में परिवर्तित किए।

## **फ़िल ओवरले लागू करें**

एक आकार का [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) उसकी बेस फ़िल परिभाषित करता है। [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) को कॉल करके दूसरा फ़िल जोड़ें। [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) के [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) का उपयोग करके ओवरले रंग सेट करें। इसका [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) प्रॉपर्टी एक [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) मान लेता है जो दो फ़िलों के संयोजन को नियंत्रित करता है।

उदाहरण मूल नीले आयत को तुलना के लिए रखता है। यह एक कॉपी पर ठोस कोरल ओवरले लागू करता है, फिर अगली कॉपी पर केवल ब्लेंड मोड बदलता है। अंतिम कॉपी पर, [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) ओवरले को हटाता है जिससे बेस फ़िल प्रदर्शित हो।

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

PowerPoint में, `MULTIPLY` नीले आयत को गहरा करता है और `SCREEN` इसे हल्का करता है। ओवरले हटाने के बाद, अंतिम आयत मूल के समान हो जाती है।

![PowerPoint में चार आयतें, बाएँ से दाएँ: मूल नीला, Multiply से गहरा, Screen से हल्का, और ओवरले हटाने के बाद फिर से नीला](fill_overlay_comparison.png)

## **अक्सर पूछे जाने वाले प्रश्न**

**क्या मैं एक ही आकार पर कई इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप एक ही आकार पर छाया, परावर्तक, और ग्लो जैसे विभिन्न इफ़ेक्ट्स को मिलाकर अधिक गतिशील दिखावट बना सकते हैं।

**मैं किन आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

आप ऑटोशेप्स, चार्ट, टेबल, चित्र, SmartArt ऑब्जेक्ट्स, OLE ऑब्जेक्ट्स, आदि सहित विभिन्न आकारों पर इफ़ेक्ट्स लागू कर सकते हैं।

**क्या मैं समूहबद्ध आकारों पर इफ़ेक्ट्स लागू कर सकता हूँ?**

हाँ, आप समूहबद्ध आकारों पर इफ़ेक्ट्स लागू कर सकते हैं। इफ़ेक्ट पूरे समूह पर लागू होगा।