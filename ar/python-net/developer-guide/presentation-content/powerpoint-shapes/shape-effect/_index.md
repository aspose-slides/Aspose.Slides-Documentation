---
title: تطبيق تأثيرات الشكل في العروض التقديمية باستخدام بايثون
linktitle: تأثير الشكل
type: docs
weight: 30
url: /ar/python-net/shape-effect
keywords:
- تأثير الشكل
- تأثير الظل
- تأثير الانعكاس
- تأثير التوهج
- تأثير الحواف الناعمة
- تنسيق التأثير
- PowerPoint
- OpenDocument
- عرض تقديمي
- Python
- Aspose.Slides
description: "حوّل ملفات PPT و PPTX و ODP الخاصة بك باستخدام تأثيرات الشكل المتقدمة عبر Aspose.Slides for Python — أنشئ شرائح جذابة واحترافية في ثوانٍ."
---
## **المقدمة**

في حين يمكن استخدام التأثيرات في PowerPoint لجعل الشكل يبرز، فإنها تختلف عن [ملء](/slides/ar/python-net/shape-formatting/#gradient-fill) أو المخططات. باستخدام تأثيرات PowerPoint، يمكنك إنشاء انعكاسات مقنعة على الشكل، أو نشر توهج الشكل، إلخ.

![تأثير الشكل](shape-effect.png)

يقدم PowerPoint ستة تأثيرات يمكن تطبيقها على الأشكال. يمكنك تطبيق تأثير واحد أو أكثر على الشكل.

بعض تركيبات التأثيرات تبدو أفضل من غيرها. لهذا السبب، يحتوي PowerPoint على خيارات تحت **Preset**. خيارات Preset هي في الأساس تركيبة معروفة بمظهر جيد من تأثيرين أو أكثر. بهذه الطريقة، عند اختيار إعداد مسبق، لن تحتاج إلى إضاعة الوقت في اختبار أو دمج تأثيرات مختلفة للعثور على تركيبة مناسبة.

توفر Aspose.Slides خصائص وأساليب ضمن الفئة [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) التي تتيح لك تطبيق نفس التأثيرات على الأشكال في عروض PowerPoint التقديمية.

## **تطبيق تأثير الظل**

يدعم Aspose.Slides for Python عبر .NET الظلال الخارجية والداخلية للأشكال. يمكنك تخصيص اللون والاتجاه والمسافة ونصف قطر التشويش لتتناسب مع تصميم عرضك التقديمي.

### **تطبيق ظل خارجي**

استخدم الظل الخارجي لجعل بطاقة أو لوحة تبرز مقابل خلفية الشريحة. يمتد الظل خارج حواف الشكل، مما يخلق انطباعًا بأن الشكل مرتفع فوق الشريحة. عدل لونه واتجاهه ومسافته ونصف قطر التشويش ليتناسب مع إضاءة ونمط القالب الخاص بك.

يظهر هذا الكود بلغة Python كيفية تطبيق [تأثير الظل الخارجي](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) على مستطيل:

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

![تأثير الظل](shadow_effect.png)

#### **التحكم في اتجاه الظل عندما يدور الشكل**

افتراضيًا، تكون قيمة [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) `True`، لذا يدور الظل مع الشكل. لجعل الأشكال ذات الدورانات المختلفة تبدو مضاءة من نفس الاتجاه، اضبط هذه الخاصية إلى `False` ومنح ظلالها نفس الـ[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/).

ينشئ المثال سهمين بظلال رمادية إزاحة 42 نقطة إلى اليمين (`direction = 0`). ثم يكرر الشريحة وي دور كلا السهمين 90° باتجاه عقارب الساعة.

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

في الشريحة الثانية، يلقي السهم الأيسر ظله إلى الأسفل، بينما يظل السهم الأيمن يلقي ظله إلى اليمين. يظل الاتجاه المضبط 0° لكلا الظلين.

![عرض PowerPoint قبل وبعد دوران 90°. يبدأ الظلان على اليمين. بعد الدوران، يتحرك الظل أسفل السهم الأيسر ويبقى على يمين السهم الأيمن.](arrow-shadow-rotation.png)

### **تطبيق ظل داخلي**

عند إعادة إنتاج النمط البصري للقالب، استخدم الظل الداخلي لإعطاء البطاقة أو اللوحة مظهرًا غائرًا. الظل الخارجي يمتد خارج الشكل ويجعله يبدو مرتفعًا، بينما يظلل الظل الداخلي داخل حواف الشكل.

استدعِ [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/)، ثم قم بتهيئة [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/). تؤدي قيم نصف القطر الأكبر للتشويش إلى حواف أكثر نعومة.

هذا المثال بلغة Python ينشئ بطاقة زرقاء فاتحة بظل داخلي رمادي داكن ويحفظها كملف PPTX:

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

![مستطيل أزرق فاتح مع ظل داخلي](inner_shadow_effect.png)

لإزالة الظل الداخلي، استدعِ [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) على تنسيق تأثير الشكل.

### **تطبيق، تغيير وإزالة ظل مسبق**

استدعِ [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/)، ثم اضبط خاصية [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) للظل إلى قيمة من نوع [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/). لتبديل الأنماط، غير الإعداد المسبق على نفس الشكل. استدعِ [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) لإزالة الظل مع الحفاظ على التعبئة والمخطط.

يعرض هذا المثال أربع مراحل جنبًا إلى جنب في شريحة واحدة. ينسخ المستطيل قبل كل تعديل لتتمكن من مقارنة النتائج. كلا الظلين إزاحة 10 نقاط. اتجاه 225° يضع الظل الأول أعلى ويسار المستطيل، و45° يضع الظل الثاني أسفل ويسار المستطيل.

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

| الأصل | الإعداد المسبق الأول | الإعداد المسبق الثاني | بعد الإزالة |
| :---: | :---: | :---: | :---: |
| ![بدون ظل](preset_shadow_original.png) | ![ظل إسقاط أعلى إلى اليسار](preset_shadow_top_left.png) | ![ظل إسقاط أسفل إلى اليمين](preset_shadow_bottom_right.png) | ![بدون ظل بعد الإزالة](preset_shadow_removed.png) |

## **تطبيق تأثير الانعكاس**

لتطبيق تأثير الانعكاس في Aspose.Slides for Python عبر .NET، يمكنك إضافة انعكاس شبيه بالمرآة إلى الأشكال، مع تعديل معلمات مثل المسافة والشفافية والحجم. يعزز هذا التأثير الجمالية لعروضك التقديمية من خلال إعطاء الأشكال مظهرًا أكثر صقلًا وتطورًا. من السهل تنفيذه باستخدام كود بسيط، مما يتيح تطبيقًا سريعًا عبر عناصر متعددة لتصميم متسق.

يظهر هذا الكود بلغة Python كيفية تطبيق [تأثير الانعكاس](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) على شكل:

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

![تأثير الانعكاس](reflection_effect.png)

## **تطبيق تأثير التوهج**

لتطبيق تأثير التوهج على شكل في Aspose.Slides for Python عبر .NET، يمكنك إضافة هالة لامعة ناعمة حول الأشكال، مع تعديل خصائص مثل اللون والحجم. يساعد هذا التأثير على إبراز الأشكال ويضيف عنصرًا بصريًا جذابًا إلى عرضك. من السهل تنفيذه بكود بسيط، مما يعزز المظهر العام لشرائحك.

يظهر هذا الكود بلغة Python كيفية تطبيق [تأثير التوهج](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) على شكل:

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

![تأثير التوهج](glow_effect.png)

## **تطبيق تأثير الحواف الناعمة**

لتطبيق تأثير الحواف الناعمة في Aspose.Slides for Python عبر .NET، يمكنك إنشاء انتقال سلس ومشوش حول حواف الشكل. يضيف هذا التأثير مظهرًا أكثر رقة ودقة، مثالي للتصاميم التي تحتاج إلى مظهر ناعم. يمكنك بسهولة تعديل معلمات مثل نصف القطر لتحقيق التأثير المطلوب عبر أشكال مختلفة في عرضك.

يظهر هذا الكود بلغة Python كيفية تطبيق [الحواف الناعمة](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) على شكل:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![تأثير الحواف الناعمة](soft_edges_effect.png)

## **تطبيق تأثير التشويش**

استخدم تشويش الشكل لتنعيم تعبئة وشكل الحدود مع الحفاظ على إمكانية تعديل الشكل. استدعِ [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) على تنسيق تأثير الشكل. يتم قياس نصف القطر بالنقاط (1/72 بوصة): استخدم قيمة غير سلبية، مع قيم أكبر تُنتج تشويشًا أقوى. نصف القطر صفر يترك المظهر دون تغيير.

تحكم إعداد [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) في حدود التأثير المرئية. عند `False`، يُقَصّ التشويش إلى الحدود الأصلية المرسومة، بما في ذلك المخطط. عند `True`، يمكن للتشويش أن يمتد خارج تلك الحدود. لا يغيّر أي من الإعدادين موقع الشكل أو أبعادّه.

المقارنة أدناه تستخدم نفس التعبئة والمخطط وأبعاد الشكل طوال الوقت. الصف العلوي يستخدم `grow = False`؛ الصف السفلي يستخدم `grow = True`.

![مستطيل أصلي مقارنةً بنصف قطر تشويش 5 و15 نقطة، مع تعطيل وتمكين خاصية النمو](shape_blur_comparison.png)

ينشئ هذا المثال بلغة Python مستطيلًا برتقاليًا مع مخطط أزرق داكن، يطبق تشويشًا بـ5 نقاط، ثم يحدّثه إلى تشويش بـ15 نقطة باستدعاء [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) مرة أخرى. يحفظ كلا الحالتين المشوشتين، ثم يستدعي [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) ويحفظ الشكل بدون تشويش.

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

تؤثر تشويش الشكل على التعبئة والمخطط معًا. يخفف تأثير الحواف الناعمة حواف الشكل، بينما ينعّم تشويش الظل الظل فقط. تعمل تأثيرات تحويل الصورة على محتوى الصورة؛ يطبق هذا المثال التشويش مباشرة على تنسيق تأثير الشكل دون تحويله إلى صورة.

## **تطبيق تراكب التعبئة**

تحدد خاصية [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) لل形 شكل التعبئة الأساسية. استدعِ [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) لإضافة تعبئة ثانية. استخدم [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) الخاص بـ[fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) لتعيين لون التراكب. خاصية [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) تقبل قيمة من نوع [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) التي تتحكم في طريقة دمج التعبئتين.

يحافظ المثال على المستطيل الأزرق الأصلي للمقارنة. يضيف تراكبًا صلبًا بلون المرجان على نسخة، ثم يغيّر وضعية الدمج فقط على النسخة التالية. في النسخة الأخيرة، يزيل [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) التراكب ليظهر التعبئة الأساسية.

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

في PowerPoint، يُظلم `MULTIPLY` المستطيل الأزرق و`SCREEN` يضيئه. بعد إزالة التراكب، يتطابق المستطيل الأخير مع الأصلي.

![أربعة مستطيلات في PowerPoint من اليسار إلى اليمين: الأزرق الأصلي، مظلم بـ Multiply، مضاء بـ Screen، وأزرق مرة أخرى بعد إزالة التراكب](fill_overlay_comparison.png)

## **الأسئلة المتكررة**

**هل يمكنني تطبيق تأثيرات متعددة على نفس الشكل؟**

نعم، يمكنك دمج تأثيرات مختلفة، مثل الظل والانعكاس والتوهج، على شكل واحد لإنشاء مظهر أكثر ديناميكية.

**ما الأشكال التي يمكنني تطبيق التأثيرات عليها؟**

يمكنك تطبيق التأثيرات على أشكال مختلفة، بما في ذلك الأشكال التلقائية، المخططات، الجداول، الصور، كائنات SmartArt، كائنات OLE، وغيرها.

**هل يمكنني تطبيق التأثيرات على الأشكال المجمعة؟**

نعم، يمكنك تطبيق التأثيرات على الأشكال المجمعة. سيُطبق التأثير على المجموعة بأكملها.