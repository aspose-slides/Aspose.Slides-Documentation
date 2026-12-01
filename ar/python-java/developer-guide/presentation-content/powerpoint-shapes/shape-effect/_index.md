---
title: تطبيق تأثيرات الشكل في العروض التقديمية باستخدام Python عبر Java
linktitle: تأثير الشكل
type: docs
weight: 30
url: /ar/python-java/shape-effect/
keywords:
- تأثير الشكل
- تأثير الظل
- تأثير الانعكاس
- تأثير التوهج
- تأثير الحواف الناعمة
- تنسيق التأثير
- PowerPoint
- عرض تقديمي
- Python
- Java
- Aspose.Slides
description: "حوّل ملفات PPT و PPTX الخاصة بك باستخدام تأثيرات الشكل المتقدمة عبر Aspose.Slides for Python via Java — أنشئ شرائح مبهرة واحترافية في ثوانٍ."
---
## **المقدمة**

بينما يمكن استخدام التأثيرات في PowerPoint لجعل الشكل يبرز، فإنها تختلف عن [التعبئات](/slides/ar/python-java/shape-formatting/#gradient-fill) أو المخططات. باستخدام تأثيرات PowerPoint، يمكنك إنشاء انعكاسات مقنعة على الشكل، أو توزيع توهج الشكل، إلخ.

![تأثير الشكل](shape-effect.png)

يوفر PowerPoint ستة تأثيرات يمكن تطبيقها على الأشكال. يمكنك تطبيق تأثير واحد أو أكثر على الشكل.

بعض تركيبات التأثيرات تبدو أفضل من غيرها. لهذا السبب، يوفر PowerPoint خيارات تحت **Preset**. خيارات Preset هي تركيبات من اثنين أو أكثر من التأثيرات المعروفة بأنها تبدو جيدة. بهذه الطريقة، عند اختيار إعداد مسبق، لن تحتاج إلى إضاعة الوقت في اختبار أو دمج تأثيرات مختلفة للعثور على تركيبة جيدة.

توفر Aspose.Slides خصائص وأساليب تحت الفئة [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) التي تسمح لك بتطبيق نفس التأثيرات على الأشكال في عروض PowerPoint التقديمية.

## **تطبيق تأثير الظل**

يدعم Aspose.Slides for Python via Java الظلال الخارجية والداخلية للأشكال. يمكنك تخصيص لونها، واتجاهها، والمسافة، ونصف قطر الضباب لتتناسب مع تصميم عرضك التقديمي.

### **تطبيق ظل خارجي**

استخدم ظلًا خارجيًا لجعل بطاقة أو لوحة تبرز مقابل خلفية الشريحة. يمتد الظل خارج حدود الشكل، مما يخلق انطباعًا بأن الشكل مرتفع فوق الشريحة. اضبط لونه، واتجاهه، ومسافته، ونصف قطر الضباب ليتناسب مع الإضاءة وأسلوب القالب الخاص بك.

هذا الرمز Python يوضح كيفية تطبيق [outer shadow effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) على مستطيل:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![تأثير الظل](shadow_effect.png)

#### **التحكم في اتجاه الظل عند تدوير الشكل**

بشكل افتراضي، يدور الظل الخارجي مع الشكل. لجعل الأشكال ذات التدويرات المختلفة تبدو مضاءة من نفس الاتجاه، استدعِ [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) بـ `False` واستخدم [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) لمنح ظلالها نفس الاتجاه.

يقوم المثال بإنشاء سهمين أزرقين مع ظلال رمادية إزاحة 42 نقطة إلى اليمين (0°). ثم يكرر الشريحة ويُدير السهمين 90° مع اتجاه عقلي.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

في الشريحة الثانية، يلقي السهم الأيسر ظله إلى الأسفل، بينما يظل السهم الأيمن يلقي ظله إلى اليمين. يظل الاتجاه المُعدّ 0° للظلال الاثنين.

![عرض PowerPoint قبل وبعد تدوير 90°. يبدأ الظلان على اليمين. بعد التدوير، ينتقل الظل إلى أسفل السهم الأيسر ويبقى إلى يمين السهم الأيمن.](arrow-shadow-rotation.png)

### **تطبيق ظل داخلي**

عند إعادة إنتاج نمط القالب البصري، استخدم ظلًا داخليًا لإعطاء بطاقة أو لوحة مظهرًا متردًًّا. الظل الخارجي يمد خارج حدود الشكل ويجعله يبدو مرتفعًا، بينما الظل الداخلي يظلّل داخل حواف الشكل.

استدعِ [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect)، ثم اضبط الظل الذي تعيده [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect). القيم الأكبر لنصف قطر الضباب تُنتج حوافًا أكثر نعومة.

هذا المثال Python يخلق بطاقة زرقاء فاتحة مع ظل داخلي رمادي داكن ويحفظها كملف PPTX. اتجاه الظل 225 درجة، مسافته 7 نقاط، ونصف قطر الضباب 6 نقاط:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![مستطيل أزرق فاتح مع ظل داخلي](inner_shadow_effect.png)

لإزالة الظل الداخلي، استدعِ [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) على تنسيق تأثير الشكل.

### **تطبيق، تغيير وإزالة ظل مسبق**

استدعِ [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect)، ثم استخدم [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) لاختيار [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/). لتبديل الأنماط، غيّر الإعداد المسبق على نفس الشكل. استدعِ [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) لإزالة الظل مع الحفاظ على التعبئة والحد.

يستنسخ المثال المستطيل في كل مرحلة لتتمكن من مقارنة الحالات الأربع جنبًا إلى جنب على شريحة واحدة. كلا الظلين إزاحة 10 نقاط. اتجاه 225° يضع الظل الأول فوق ويسار المستطيل. اتجاه 45° يضع الظل الثاني أسفل ويمين المستطيل.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| الأصل | الإعداد المسبق الأول | الإعداد المسبق الثاني | بعد الإزالة |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **تطبيق تأثير الانعكاس**

لتطبيق تأثير انعكاس في Aspose.Slides for Python via Java، يمكنك إضافة انعكاس مثل المرآة إلى الأشكال، مع تعديل معلمات مثل المسافة والشفافية والحجم. يعزز هذا التأثير جمالية عروضك التقديمية بمنح الأشكال مظهرًا أكثر صقلًا ورقيًا. من السهل تنفيذه بكود بسيط، مما يتيح التطبيق السريع عبر عناصر متعددة لتصميم متناسق.

هذا الرمز Python يوضح كيفية تطبيق [reflection effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) على شكل:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![تأثير الانعكاس](reflection_effect.png)

### **التحكم في تلاشي الانعكاس**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) و[setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) يحددان **مكان** بدء وانتهاء التلاشي، كنسب مئوية من المسافة على التدرج. [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) و[setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) يحددان **مدى شفافية** الانعكاس في تلك المواضع. على سبيل المثال، مع مواضع 0% و50% وشفافية 80% و0%، يبدأ الانعكاس بشفافية 80% ويصبح شفافًا بالكامل عند منتصف التدرج.

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) يحدد الزاوية التي يُزاح فيها الانعكاس عن الشكل. [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) يحدد الزاوية التي يتغير فيها مستوى الشفافية. يضع المثال جميع الانعكاسات الخمسة أسفل مستطيلاتها مع الحفاظ على مقياسها ومسافتها والضبابية متطابقة.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # موضع البداية (%)، موضع النهاية (%), شفافية البداية (%)، شفافية النهاية (%), زاوية التلاشي (بالدرجات).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![خمسة مستطيلات معنونة في صف واحد. أول أربعة انعكاسات تتلاشى إلى الأسفل وآخرها يتلاشى إلى اليمين.](reflection_fade.png)

المخطط يوضح الإعدادات الخمسة من اليسار إلى اليمين.

- **الخط الأساسي.** تتناقص الشفافية من 80% إلى 0% على كامل ارتفاع الانعكاس.
- **بدء متأخر.** النصف العلوي يبقى بشفافية 80%. يبدأ التلاشي في منتصف الارتفاع.
- **انتهاء مبكر.** يصل الانعكاس إلى شفافية 0% في منتصف الارتفاع، مما يجعل النصف السفلي شفافًا.
- **شفافيات مختلفة.** يمتد التلاشي على كامل الارتفاع، يبدأ بشفافية 50% وينتهي بـ 25%، بحيث يظل الحافة السفلية مرئية.
- **تلاشي أفقي.** قارن المستطيل الأخير مع الخط الأساسي في أقصى اليسار. كلا الانعكاسين مُزاحان إلى الأسفل بزاوية 90°. تغيير زاوية التلاشي من 90° إلى 0° يحول التدرج إلى اليمين.

## **تطبيق تأثير التوهج**

لتطبيق تأثير توهج على شكل في Aspose.Slides for Python via Java، يمكنك إضافة هالة ناعمة ومضيئة حول الأشكال، مع تعديل خصائص مثل اللون والحجم. يساعد هذا التأثير على إبراز الأشكال وإضافة عنصر بصري جذاب إلى عرضك التقديمي. من السهل تنفيذه بقليل من الشيفرة، مما يحسن المظهر العام للشرائح.

هذا الرمز Python يوضح كيفية تطبيق [glow effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) على شكل:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![تأثير التوهج](glow_effect.png)

## **تطبيق تأثير الحواف الناعمة**

لتطبيق تأثير الحواف الناعمة في Aspose.Slides for Python via Java، يمكنك إنشاء انتقال سلس ومُبهَم حول حواف الشكل. يضيف هذا التأثير مظهرًا أكثر رقةً وتفصيلًا، مثاليًا للتصاميم التي تتطلب مظهرًا ناعمًا. يمكنك بسهولة ضبط معلمات مثل نصف القطر لتحقيق التأثير المطلوب عبر أشكال متعددة في عرضك التقديمي.

هذا الرمز Python يوضح كيفية تطبيق [soft edges effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) على شكل:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![تأثير الحواف الناعمة](soft_edges_effect.png)

## **تطبيق تأثير الضبابية**

استخدم ضبابية الشكل لتنعيم تعبئة الشكل وحدوده مع الحفاظ على قابلية تعديل الشكل. استدعِ [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) على تنسيق تأثير الشكل. يُقاس نصف القطر بالنقاط (1/72 بوصة): استخدم قيمة غير سالبة، فالقيم الأكبر تُنتج ضبابية أقوى. نصف قطر صفر يترك المظهر دون تغيير.

إعداد [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) يتحكم في حدود التأثير المرئية. مع `False`، تُقَص الضبابية إلى الحدود المرسومة الأصلية، بما في ذلك الحد. مع `True`، يمكن للضبابية أن تمتد خارج تلك الحدود. لا يغيّر أي من الإعدادين موضع أو أبعاد الشكل.

المقارنة أدناه تستخدم نفس التعبئة، الحد، وأبعاد الشكل في جميع الأحيان. الصف العلوي يستخدم `grow = False`؛ الصف السفلي يستخدم `grow = True`.

![مقارنة المستطيل الأصلي مع أقطار ضبابية 5 و 15 نقطة، مع تعطيل وتمكين النمو](shape_blur_comparison.png)

هذا المثال Python يخلق مستطيلًا برتقاليًا بحد أزرق غامق، يطبق ضبابية 5 نقاط، ثم يحدّثه إلى ضبابية 15 نقطة باستدعاء [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) مرة أخرى. يحفظ الحالتين الضبابيتين، ثم يستدعي [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) ويحفظ الشكل بدون ضبابية.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

تؤثر ضبابية الشكل على التعبئة والحد معًا. تأثير الحواف الناعمة يخفف حواف الشكل، بينما ضبابية الظل تخفف الظل فقط. تأثيرات تحويل الصورة تعمل على محتوى الصورة؛ يطبق هذا المثال الضبابية مباشرةً على تنسيق تأثير الشكل دون تحويله إلى صورة.

## **تطبيق تغطية تعبئة**

طريقة [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) للشكل تُعيد إعدادات التعبئة الأساسية. استدعِ [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) لإضافة تعبئة ثانية. استخدم [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) على التغطية التي تُعيدها [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) لضبط لون التغطية. تُقبل طريقة [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) قيمة من [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) التي تتحكم في كيفية دمج التعبئتين.

يحافظ المثال على المستطيل الأزرق الأصلي للمقارنة. يطبق تغطية صلبة من اللون المرجاني على نسخة، ثم يغيّر وضع الدمج فقط على النسخة التالية. في النسخة الأخيرة، يستدعي [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) لإزالة التغطية وكشف التعبئة الأساسية.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

في PowerPoint، يغمق `Multiply` المستطيل الأزرق ويُفتّح `Screen` اللون. بعد إزالة التغطية، يطابق المستطيل الأخير الأصلي.

![أربعة مستطيلات في PowerPoint من اليسار إلى اليمين: الأصلي أزرق، مظلَّم بـ Multiply، مضاء بـ Screen، وأزرق مرة أخرى بعد إزالة التغطية](fill_overlay_comparison.png)

## **الأسئلة الشائعة**

**هل يمكنني تطبيق تأثيرات متعددة على نفس الشكل؟**

نعم، يمكنك الجمع بين تأثيرات مختلفة مثل الظل، الانعكاس، والتوهج على شكل واحد لإنشاء مظهر أكثر ديناميكية.

**ما هي الأشكال التي يمكنني تطبيق التأثيرات عليها؟**

يمكنك تطبيق التأثيرات على أشكال متنوعة بما فيها الأشكال التلقائية، المخططات، الجداول، الصور، كائنات SmartArt، كائنات OLE، وغيرها.

**هل يمكنني تطبيق التأثيرات على الأشكال المجمعة؟**

نعم، يمكنك تطبيق التأثيرات على الأشكال المجمعة. سيُطبق التأثير على المجموعة بأكملها.