---
title: إنشاء وتطبيق تأثيرات WordArt في بايثون
linktitle: WordArt
type: docs
weight: 110
url: /ar/python-net/wordart/
keywords:
- WordArt
- إنشاء WordArt
- قالب WordArt
- تأثير WordArt
- تأثير الظل
- تأثير الانعكاس
- تأثير التوهج
- تحويل WordArt
- تأثير ثلاثي الأبعاد
- تأثير الظل الخارجي
- تأثير الظل الداخلي
- Python
- Aspose.Slides
description: "إنشاء وتخصيص تأثيرات WordArt في Aspose.Slides for Python عبر .NET. يساعد هذا الدليل خطوة بخطوة المطورين على تحسين العروض التقديمية بنص احترافي في بايثون."
---
## **نظرة عامة**

تسمح لك تأثيرات WordArt بتنسيق النص باستخدام التعبئات، والحدود، والظلال، والانعكاسات، والتوهج، والتحولات، وتنسيق ثلاثي الأبعاد. توضح هذه المقالة كيفية إنشاء وتخصيص هذه التأثيرات في عروض PowerPoint باستخدام Aspose.Slides for Python عبر .NET، دون الحاجة لتثبيت Microsoft Office.

## **إنشاء قالب WordArt بسيط وتطبيقه على النص**

الأمثلة التالية تُنشئ نمط WordArt بسيط عن طريق تعيين النص، الخط، تعبئة النمط، والحد.

كل مثال ينشئ عرضًا تقديميًا جديدًا ويضيف مستطيلًا إلى الشريحة الأولى؛ لا يلزم ملف إدخال. المثال الأول يضبط النص على "Aspose.Slides". يتم قياس موضع الشكل وأبعاده بالنقاط:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame

    portion = text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
```

عيّن الخط إلى Arial Black بحجم 36 نقطة لجعل التنسيق أكثر وضوحًا:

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

طبق نمط [SMALL_GRID](https://reference.aspose.com/slides/python-net/aspose.slides/patternstyle/) بخلفية أمامية برتقالية داكنة وخلفية بيضاء، ثم أضف حد نص أسود بسمك نقطة واحدة:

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

النص الناتج:

![القالب البسيط لـ WordArt](WordArt_template.png)

## **تطبيق تأثيرات WordArt الأخرى**

تظهر الأمثلة التالية كيفية تطبيق الظلال، والانعكاسات، والتوهج، والتحولات، وتأثيرات ثلاثية الأبعاد على النص.

### **تطبيق تأثيرات الظل الخارجي**

يضيف الظل الخارجي عمقًا عن طريق وضع ظل خلف النص. يمكنك تخصيص لونه، واتجاهه، وبعده، ونصف قطر الضباب، والمقياس، والازدواج.

هذا المثال يستدعي [enable_outer_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_outer_shadow_effect/) ويضبط ظلًا أسود بنصف قطر ضباب 4 نقاط، واتجاه 230 درجة، وبعد 30 نقطة. قيم المقياس 100 تحافظ على حجم الظل، بينما يميل الازدواج الأفقي بزاوية 20 درجة. تحويل ألفا يضع الشفافية إلى 32٪:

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

النص الناتج:

![تأثير الظل الخارجي](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- عندما يتم استخدام الظلال الخارجية والمسبقة معًا، يُطبق الظل الخارجي فقط.
- إذا تم استخدام الظلال الخارجية والداخلية في آن واحد، يتوقف التأثير الناتج على إصدار PowerPoint. على سبيل المثال، في PowerPoint 2013 يضاعف التأثير، بينما في PowerPoint 2007 يُطبق الظل الخارجي فقط.
{{% /alert %}}

### **تطبيق تأثيرات الانعكاس**

يُنشئ الانعكاس نسخةً مقلوبة من النص. اضبط موضعه، مقياسه، ضبابه، وشفافيته للتحكم في مظهره.

هذا المثال يستدعي [enable_reflection_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_reflection_effect/) ويقلب الانعكاس عموديًا بمقياس -100٪. يستخدم نصف قطر ضباب 0.5 نقطة وبعد 4.72 نقطة. تتناقص الشفافية من 60٪ إلى 0.9٪ بين المواضع 0٪ و60٪ على طول الانعكاس:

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

النص الناتج:

![تأثير الانعكاس](reflection_effect.png)

للمقارنة البصرية بين مواضع التدرج، قيم الشفافية، وزوايا التلاشي، راجع [التحكم في تلاشي الانعكاس](/slides/ar/python-net/shape-effect/#control-the-reflection-fade).

### **تطبيق تأثيرات التوهج**

يضيف التوهج حدودًا ملونة ناعمة حول النص. اضبط لونه، شفافته، ونصف قطره للتحكم في التأثير.

هذا المثال يستدعي [enable_glow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_glow_effect/) ويطبق توهجًا أحمر بشفافية 54٪ ونصف قطر 7 نقاط:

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

النص الناتج:

![تأثير التوهج](glow_effect.png)

### **تطبيق تحولات WordArt**

تحولات WordArt تنحني أو تمطّ أو تشوه كتلة من النص.

عيّن [transform](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/transform/) إلى [ARCH_UP_POUR](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) لتقويس إطار النص بأكمله إلى الأعلى:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"
    text_frame.text_frame_format.transform = slides.TextShapeType.ARCH_UP_POUR
```

النص الناتج:

![تحول WordArt](transform_effect.png)

{{% alert color="info" title="Note" %}}
يوفر Aspose.Slides for Python عبر .NET مجموعة من [transformation types](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) المحددة مسبقًا.
{{% /alert %}}

### **تطبيق تأثيرات ثلاثية الأبعاد على الأشكال والنص**

يمكنك تطبيق تأثيرات ثلاثية الأبعاد على الشكل أو على نصه. تتحكم الحواف القطعية، والبثق، والإضاءة، وإعدادات الكاميرا في المظهر النهائي.

المثال التالي يستخدم [ThreeDFormat](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/) لإضافة حواف قطعية دائرية، وبثق برتقالي، وتفاف أحمر داكن إلى المستطيل. تُقاس أبعاد الحافة، ارتفاع البثق، عرض الحافة، والعمق بالنقاط. مادة بلاستيكية، إضاءة متوازنة تدور بزاوية 40 درجة حول المحور Z، وكاميرا منظور تحدد مظهره:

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

النص الناتج:

![تأثير الشكل ثلاثي الأبعاد](shape_3D_effect.png)

هذا المثال يطبق تنسيقًا ثلاثيًا أبعادًا مماثلًا على النص عبر [TextFrameFormat.three_d_format](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/three_d_format/). الحواف الصغيرة تشكل حواف الحروف، بينما يمنح البثق والإضاءة النص عمقًا:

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

النص الناتج:

![تأثير النص ثلاثي الأبعاد](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
تطبيق تأثيرات ثلاثية الأبعاد على النص أو أشكاله — والتفاعل بين هذه التأثيرات — يخضع لقواعد محددة. ضع في الاعتبار مشهدًا يشمل كلًا من النص والشكل الذي يحتويه. تشمل تأثيرات ثلاثية الأبعاد تمثيل الكائن ثلاثي الأبعاد والمشهد الذي يوضع فيه.

- إذا تم تعيين مشهد لكلٍ من الشكل والنص، يكون مشهد الشكل هو القائد ويتم تجاهل مشهد النص.
- إذا كان الشكل يفتقد مشهدًا خاصًا به لكنه يمتلك تمثيلًا ثلاثيًا الأبعاد، يُستخدم مشهد النص.
- إذا لم يكن لدى الشكل أي تأثير ثلاثي الأبعاد، يُعامل كمسطح، ويتم تطبيق التأثير الثلاثي الأبعاد فقط على النص.

هذه السلوكيات تتعلق بخواص [ThreeDFormat.light_rig](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/light_rig/) و[ThreeDFormat.camera](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/camera/).
{{% /alert %}}

للحفاظ على النص مسطحًا وقابلًا للقراءة مع الاحتفاظ بتنسيق ثلاثي الأبعاد للشكل، راجع [اجعل النص مسطحًا على شكل ثلاثي الأبعاد](/slides/ar/python-net/3d-presentation/) للمقارنة بين الإعدادين ومثال Python كامل.

## **الأسئلة الشائعة**

**هل يمكنني استخدام تأثيرات WordArt مع خطوط أو نصوص مختلفة (مثل العربية، الصينية)؟**

نعم، يدعم Aspose.Slides for Python عبر .NET Unicode ويعمل مع جميع الخطوط والأنظمة النصية الرئيسية. يمكن تطبيق تأثيرات WordArt مثل الظل، التعبئة، والحد بغض النظر عن اللغة، على الرغم من أن توفر الخطوط وعرضها قد يعتمد على خطوط النظام.

**هل يمكنني تطبيق تأثيرات WordArt على عناصر شريحة القالب (master)؟**

نعم، يمكنك تطبيق تأثيرات WordArt على الأشكال في شرائح القالب، بما في ذلك عناصر النشرة العنوانية، وتذييلات الصفحات، أو نص الخلفية. ستنعكس التغييرات التي تجريها على تخطيط القالب على جميع الشرائح المرتبطة.

**هل تؤثر تأثيرات WordArt على حجم ملف العرض التقديمي؟**

قليلًا. قد تزيد تأثيرات WordArt مثل الظلال، التوهج، وتعبئات التدرج حجم الملف قليلًا بسبب إضافة بيانات تنسيق إضافية، لكن الفرق عادةً ما يكون ضئيلًا.

**هل يمكنني معاينة نتيجة تأثيرات WordArt دون حفظ العرض التقديمي؟**

نعم، يمكنك تحويل الشرائح التي تحتوي على WordArt إلى صور (مثل PNG أو JPEG) باستخدام [Slide.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/slide/get_image/)، أو تحويل الأشكال الفردية باستخدام [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/). يتيح لك ذلك معاينة النتيجة في الذاكرة أو على الشاشة قبل حفظ أو تصدير العرض التقديمي بالكامل.