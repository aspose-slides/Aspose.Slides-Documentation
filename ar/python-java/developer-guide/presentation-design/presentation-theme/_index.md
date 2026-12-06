---
title: إدارة سمات العروض التقديمية في بايثون عبر جافا
linktitle: سمة العرض التقديمي
type: docs
weight: 10
url: /ar/python-java/presentation-theme/
keywords:
- سمة PowerPoint
- سمة العرض
- سمة الشريحة
- تعيين سمة
- تغيير سمة
- إدارة سمة
- سمة خارجية
- THMX
- لون السمة
- لوحة ألوان إضافية
- خط السمة
- نمط السمة
- تأثير السمة
- PowerPoint
- OpenDocument
- عرض تقديمي
- Python
- Java
- Aspose.Slides
description: "إدارة سمات العروض التقديمية في Aspose.Slides لبايثون عبر جافا لإنشاء وتخصيص وتحويل ملفات PowerPoint مع هوية تجارية متسقة."
---
## **المقدمة**

يُعرّف سمة العرض مجموعة منسقة من الألوان والخطوط وأنماط الخلفية والملء والحدود والمؤثرات. تُشير الكائنات المدركة للثيم إلى هذه التعريفات المشتركة بدلاً من تخزين كل خاصية بصرية كقيمة ثابتة، لذلك يمكن لتغيير السمة أن يُحدّث العديد من الكائنات دفعة واحدة.

في Aspose.Slides، تتوفر سمة مستوى العرض عبر [Presentation.getMasterTheme](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasterTheme). يمكن للعرض أيضًا أن يحتوي على تجاوزات للثيم في مستويات أدنى. يمكن للماستر أن يتجاوز سمة العرض عبر [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/python-java/aspose.slides/masterthememanager/#getOverrideTheme)، بينما يمكن للتخطيط أو الشريحة الفردية أن يتجاوز السمة الموروثة عبر [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#getOverrideTheme). عمليًا، يتم حل السمة الفعّالة لشريحة عبر سلسلة الوراثة هذه: سمة العرض، تجاوز الماستر، تجاوز التخطيط، وتجاوز الشريحة.

![مكوّنات السمة: الألوان، الخطوط، أنماط الخلفية، والمؤثرات](theme-constituents.png)

تظهر الأقسام أدناه أكثر سير عمل شائع للثيمات: فحص سمة، تغيير الألوان والخطوط، نسخ أو تطبيق سمة، تحديث أنماط الخلفية والمؤثرات، وقراءة القيم الفعّالة بعد حل الوراثة والتجاوزات.

## **فحص سمة**

يُظهر كائن [MasterTheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/) مخطط ألوان السمة، مخطط الخطوط، ومخطط الصيغة عبر [MasterTheme.getColorScheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/#getColorScheme)، [MasterTheme.getFontScheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/#getFontScheme)، و[MasterTheme.getFormatScheme](https://reference.aspose.com/slides/python-java/aspose.slides/mastertheme/#getFormatScheme). فحص هذه المجموعات قبل تعديلها مفيد خاصة عندما يأتي العرض من مصدر خارجي لأن عدد ومحتوى بنود الأنماط قد يختلف.

المثال التالي يقرأ خصائص السمة الرئيسية ويبلغ عن عدد أنماط الخلفية والملء والخط والمؤثرات المخزنة في السمة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("input.pptx")
try:
    theme = presentation.getMasterTheme()

    print("Theme name:", theme.getName())
    print("Accent 1:", theme.getColorScheme().getAccent1().getColor())
    print("Major Latin font:", theme.getFontScheme().getMajor().getLatinFont().getFontName())
    print("Minor Latin font:", theme.getFontScheme().getMinor().getLatinFont().getFontName())
    print("Background fill styles:", theme.getFormatScheme().getBackgroundFillStyles().size())
    print("Fill styles:", theme.getFormatScheme().getFillStyles().size())
    print("Line styles:", theme.getFormatScheme().getLineStyles().size())
    print("Effect styles:", theme.getFormatScheme().getEffectStyles().size())
finally:
    presentation.dispose()
```

إذا كان الملف يستخدم عدة ماسترات، لا تفترض أن كل شريحة لها نفس السمة الفعّالة. افحص الماستر المرتبط بالشريحة، واستخدم سير عمل السمة الفعّالة المذكور لاحقًا في هذا المقال عندما تكون هناك تجاوزات للتخطيط أو الشريحة.

### **الحصول على أنماط الملء والخط الفعّالية للون محدد**

لمقارنة أنماط السمة دون تطبيقها على الأشكال، استدعِ [createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) على مدير سمة الشريحة. استخدم `getFormatScheme` للسمة الناتجة لاستدعاء `getFillStyles` و`getLineStyles`.

كلا الطريقتين يستخدمان `style_color` لحل الألوان التي تعتمد على القيمة المقدمة. يمكن للسمة تطبيق تحولات لإنتاج ظلال أفتح أو أغمق. يمكن أن تظل الألوان الثابتة دون تغيير.

المثال التالي يقارن أنماط الملء والخط لسمة العرض الافتراضية الجديدة باستخدام الأحمر والأزرق.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    theme = slide.getThemeManager().createThemeEffective()
    scheme = theme.getFormatScheme()

    for style_color in (Color.RED, Color.BLUE):
        print(f"Style color: {style_color}")

        for fill in scheme.getFillStyles(style_color):
            print(f"Fill type: {fill.getFillType()}")

            if fill.getFillType() == FillType.Solid:
                print(f"  Color: {fill.getSolidFillColor()}")
            elif fill.getFillType() == FillType.Gradient:
                for stop in fill.getGradientFormat().getGradientStops():
                    print(f"  Gradient stop color: {stop.getColor()}")

        for line in scheme.getLineStyles(style_color):
            fill = line.getFillFormat()
            print(f"Line width: {line.getWidth()} pt, fill type: {fill.getFillType()}")

            if fill.getFillType() == FillType.Solid:
                print(f"  Color: {fill.getSolidFillColor()}")
            elif fill.getFillType() == FillType.Gradient:
                for stop in fill.getGradientFormat().getGradientStops():
                    print(f"  Gradient stop color: {stop.getColor()}")
finally:
    presentation.dispose()
```

في السمة الافتراضية، يغيّر التحويل من الأحمر إلى الأزرق ألوان الملء الصلب، ألوان نقاط التدرج، وألوان الخط. تبقى سماكات الخط ثابتة عند 0.75 و2 و3 نقاط. قد تنتج سمات أخرى نتائج مختلفة.

تقوم هذه الطرق بفحص أنماط السمة الفعّالة دون تغيير السمة أو تعيين الأنماط للأشكال. يمكن للتنسيق المحلي أن يتجاوز تلك الأنماط. لفحص المظهر النهائي لشكل، راجع [Shape Effective Properties](/slides/ar/python-java/shape-effective-properties/).

## **تغيير ألوان السمة**

يمكن للملء والخط والنص المدركين للثيم الإشارة إلى لون منطقي من تعداد [SchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/schemecolor/). عندما تغير الإدخال المقابل في [ColorScheme](https://reference.aspose.com/slides/python-java/aspose.slides/colorscheme/)، يتم حل جميع الكائنات التي لا تزال تشير إلى ذلك اللون وفقًا للقيمة الجديدة. الكائنات التي تستخدم لون RGB مباشر لا تتغير بتحديث لون السمة.

المثال الشامل التالي ينشئ شكلًا يستخدم `Accent4`، يغيّر لون السمة `Accent4` إلى الأحمر، يحفظ العرض، يعيد فتحه، ويطبع لون الملء الفعّال:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, SchemeColor, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 100, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(Color.RED)

    presentation.save("theme-color.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()

saved_presentation = Presentation("theme-color.pptx")
try:
    saved_slide = saved_presentation.getSlides().get_Item(0)
    saved_shape = saved_slide.getShapes().get_Item(0)
    effective_fill = saved_shape.getFillFormat().getEffective()
    print("Effective fill color:", effective_fill.getSolidFillColor())
finally:
    saved_presentation.dispose()
```

نظرًا لأن المستطيل لا يزال مرتبطًا بـ `Accent4`، يصبح لونه الظاهر أحمر بعد تغيير السمة. إذا استبدلت لون المخطط بلون مباشر على الشكل، فلن تؤثر التغييرات اللاحقة على `Accent4` على ذلك الملء.

### **استخدام الألوان من لوحة الألوان الإضافية**

تستخلص PowerPoint إصدارات أفتح وأغمق من لون السمة عبر تطبيق تحولات لونية. تكشف Aspose.Slides عن هذه التحولات من خلال تعداد [ColorTransformOperation](https://reference.aspose.com/slides/python-java/aspose.slides/colortransformoperation/).

![الألوان الرئيسية للسمة والألوان الأفتح والأغمق المولدة من لوحة الألوان الإضافية](additional-palette-colors.png)

**1** - ألوان السمة الرئيسية.

**2** - الإصدارات الأفتح والأغمق المنتجة من ألوان السمة الرئيسية.

المثال التالي ينشئ ستة مستطيلات بناءً على `Accent4`، يطبق تحولات الإضاءة على خمسة منها، ويحفظ النتيجة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import ColorTransformOperation, FillType, Presentation, SaveFormat, SchemeColor, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    base_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 50, 50)
    base_shape.getFillFormat().setFillType(FillType.Solid)
    base_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)

    lightest_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 70, 50, 50)
    lightest_shape.getFillFormat().setFillType(FillType.Solid)
    lightest_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    lightest_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.2)
    lightest_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.8)

    lighter_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 130, 50, 50)
    lighter_shape.getFillFormat().setFillType(FillType.Solid)
    lighter_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    lighter_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.4)
    lighter_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.6)

    light_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 190, 50, 50)
    light_shape.getFillFormat().setFillType(FillType.Solid)
    light_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    light_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.6)
    light_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.4)

    dark_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 250, 50, 50)
    dark_shape.getFillFormat().setFillType(FillType.Solid)
    dark_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    dark_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.75)

    darker_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 310, 50, 50)
    darker_shape.getFillFormat().setFillType(FillType.Solid)
    darker_shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4)
    darker_shape.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.5)

    presentation.save("theme-color-palette.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

تظل هذه الإصدارات مبنية على لون السمة. إذا تغير `Accent4` لاحقًا، تُعاد حساب الألوان المحوّلة من القيمة الجديدة لـ `Accent4`.

### **رسم خريطة قيم `SchemeColor` إلى خانات `ColorScheme`**

يستخدم تعداد [SchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/schemecolor/) القيم `Text1` و`Background1` و`Text2` و`Background2`، بينما يكشف [ColorScheme](https://reference.aspose.com/slides/python-java/aspose.slides/colorscheme/) عن نفس خانات السمة كـ `Dark1` و`Light1` و`Dark2` و`Light2`. الخريطة ثابتة:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

هذه أسماء بديلة لنفس خانات السمة؛ ليست قيمًا تُحوَّل ديناميكيًا من شكل إلى آخر.

## **تغيير خطوط السمة**

تحتوي مخطط خطوط السمة على مجموعة خطوط رئيسية للعناوين ومجموعة خطوط فرعية للنص الأساسي. تكشف طريقتا [FontScheme.getMajor](https://reference.aspose.com/slides/python-java/aspose.slides/fontscheme/#getMajor) و[FontScheme.getMinor](https://reference.aspose.com/slides/python-java/aspose.slides/fontscheme/#getMinor) تلك المجموعات.

يمكن استخدام معرفات خطوط السمة المتوافقة مع PowerPoint في تنسيق النص:

* `+mn-lt` - خط النص الأساسي اللاتيني (Minor Latin Font)
* `+mj-lt` - خط العنوان اللاتيني (Major Latin Font)
* `+mn-ea` - خط النص الأساسي الآسيوي الشرقي (Minor East Asian Font)
* `+mj-ea` - خط العنوان الآسيوي الشرقي (Major East Asian Font)
* `+mn-cs` - خط النص الأساسي للنص المعقّد (Minor Complex Script Font)
* `+mj-cs` - خط العنوان للنص المعقّد (Major Complex Script Font)

المثال التالي ينشئ عنوانًا يستخدم خط السمة اللاتيني الرئيسي وسطرًا نصيًا يستخدم الخط اللاتيني الفرعي. ثم يغيّر خطوط السمة ويحفظ النتيجة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FontData, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    heading = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 60)
    heading.getTextFrame().setText("Theme heading")
    font_data = FontData("+mj-lt")
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(font_data)

    body = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 120, 500, 60)
    body.getTextFrame().setText("Theme body text")
    font_data = FontData("+mn-lt")
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(font_data)

    font_data = FontData("Aptos Display")
    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(font_data)
    font_data = FontData("Arial")
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(font_data)
    presentation.save("theme-fonts.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

يتبع العنوان الخط الرئيسي ويتبع النص الأساسي الخط الفرعي. النص الذي يحتوي على اسم خط صريح بدلاً من معرف سمة لن يتحول تلقائيًا عندما تتغيّر مخطّط خطوط السمة.

يمكن لمجموعات الخطوط الرئيسية والفرعية أيضًا أن تحتوي على تعيينات خطوط للأنظمة الكتابية الفردية، مثل السيريالية، العربية، اليابانية، الجورجية، والثعنا. لفحصها أو إضافتها أو استبدالها أو إزالتها، راجع [Script-Specific Theme Fonts](/slides/ar/python-java/script-specific-font-mappings/).

{{% alert color="success" title="Tip" %}}
لمزيد من المعلومات حول خطوط العروض التقديمية، راجع [PowerPoint Fonts](/slides/ar/python-java/powerpoint-fonts/).
{{% /alert %}}

### **حل مراجع خطوط السمة**

عند فحص النص، قد تُعيد [FontData.getFontName](https://reference.aspose.com/slides/python-java/aspose.slides/fontdata/#getFontName) مرجع سمة مثل `+mn-lt` بدلًا من اسم عائلة الخط. استدعِ [FontData.getFontName](https://reference.aspose.com/slides/python-java/aspose.slides/fontdata/#getFontName) مع بيانات السمة الفعّالة المناسبة لحل هذا المرجع. تحدد البادئات `+mj` و`+mn` مجموعات الخط الرئيسي والفرعي؛ وتحدد اللاحقات `-lt` و`-ea` و`-cs` الخطوط اللاتينية والآسيوية الشرقية والمعقّدة على التوالي.

احصل على السمة الفعّالة عبر [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) على مدير سمة الكائن الذي تطبق سمة عليه النص المفحوص. بالنسبة للنص العادي على شريحة، استخدم مدير سمة الشريحة بحيث يشتمل السياق على السمة الموروثة لتلك الشريحة وتجاوزاتها المحلية. عند فحص تخطيط أو ماستر نفسه، استخدم سمةه الفعّالة. لا تفترض أن سمة أول ماستر تنطبق على كل شريحة.

المثال التالي ينشئ جزء نصي يشير صراحة إلى الخط اللاتيني الفرعي. يتهيء مخطط خطوط الشريحة عبر [OverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initFontSchemeFromInherited) ويضبط عائلات الخطوط اللاتينية الرئيسة والفرعية إلى `Arial` و`Calibri`، مما يجعل النتيجة قابلة لإعادة الإنتاج دون ملف إدخال.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpapi.startJVM()

from asposeslides.api import FontData, Presentation, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    theme = slide.getThemeManager().getOverrideTheme()
    theme.initFontSchemeFromInherited()
    major_font = FontData("Arial")
    theme.getFontScheme().getMajor().setLatinFont(major_font)
    minor_font = FontData("Calibri")
    theme.getFontScheme().getMinor().setLatinFont(minor_font)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 60)
    shape.getTextFrame().setText("Text using the minor theme font")

    portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0)
    theme_font = FontData("+mn-lt")
    portion.getPortionFormat().setLatinFont(theme_font)

    font = portion.getPortionFormat().getLatinFont()
    effective_theme = slide.getThemeManager().createThemeEffective()
    print(f"{font.getFontName()} -> {font.getFontName(effective_theme)}")

    explicit_font = FontData("Verdana")
    print(f"{explicit_font.getFontName()} -> {explicit_font.getFontName(effective_theme)}")
finally:
    presentation.dispose()
```

الناتج هو `+mn-lt -> Calibri` يتبعها `Verdana -> Verdana`. يظل المرجع المخزن دون تغيير، بينما يُعاد إرجاع اسم العائلة الصريح كما هو. إذا كان الجزء يستخدم `+mj-lt`، لكان قد حُل إلى `Arial` في هذه السمة.

تحديد مرجع السمة يحدد عائلة الخط المحددة بواسطة السمة. لا يتحقق من توفر الخط أو يحدد ملف الخط الذي سيُستخدم في النهاية بعد الاستبدال أو fallback عند العرض. راجع [Font Selection Sequence](/slides/ar/python-java/font-selection-sequence/) و[Font Substitution](/slides/ar/python-java/font-substitution/) لتلك الخطوات المنفصلة.

## **نسخ أو تطبيق سمة**

تحل سير العمل أدناه مشكلات مختلفة متعلقة بالثيمات.

### **تطبيق سمة خارجية على الشرائح التابعة للماستر**

استخدم [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#applyExternalThemeToDependingSlides) عندما يكون لديك ملف سمة PowerPoint (`.thmx`) وتريد إعادة تصميم كل شريحة تعتمد على ماستر معين. اختر الماستر من مجموعة [Presentation.getMasters](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasters) الممثلة بـ [MasterSlideCollection](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/)، ومرّر مسار ملف السمة إلى الطريقة.

تقوم الطريقة بالعمليات التالية:

1. تنشئ ماستر شريحة جديد استنادًا إلى الماستر المختار.
1. تطبق السمة الخارجية على الماستر الجديد.
1. تُعيّن الماستر الجديد لجميع الشرائح التي كانت تعتمد مسبقًا على الماستر المختار.
1. تُعيد الماستر الشريحة الجديد [MasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/).

المثال التالي يطبق سمة خارجية على الشرائح التي تعتمد على أول ماستر ويحفظ العرض:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("presentation.pptx")
try:
    selected_master = presentation.getMasters().get_Item(0)
    themed_master = selected_master.applyExternalThemeToDependingSlides("corporate-theme.thmx")
    print("Created master:", themed_master.getName())

    presentation.save("presentation-with-external-theme.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

قد يتسبب سمة غير صالحة أو فاسدة أو غير مدعومة في حدوث [PptxReadException](https://reference.aspose.com/slides/python-java/aspose.slides/pptxreadexception/). تحقق من المسارات التي يزودها المستخدمون، وتعامل مع فشل الوصول إلى نظام الملفات، واحفظ العرض فقط بعد تطبيق السمة بنجاح.

يُعاد تعيين الشرائح التي كانت تعتمد على الماستر المختار فقط. الشرائح المرتبطة بماسترات أخرى تحتفظ بالماسترات والسمات الحالية. تُحل الألوان والخطوط والملء والحدود والخلفيات والمؤثرات المدركة للثيم مقابل السمة الخارجية. قد تظل الألوان والخطوط والملء والتنسيق الصريح غير متغيّرة. يمكن لتجاوزات المستوى التخطيطي أو مستوى الشريحة أيضًا أن تتفوّق على القيم الموروثة من الماستر الجديد.

قد تُشير السمة إلى خطوط غير متوفرة في بيئة التشغيل. للحصول على عرض وتصدير ثابتين، قم بتثبيت الخطوط المطلوبة، قدّمها عبر [custom font sources](/slides/ar/python-java/custom-font/)، أو اضبط [font substitution](/slides/ar/python-java/font-substitution/).

هذا سير عمل مباشر على مستوى الماستر: تُقبل الطريقة مسار ملف `.thmx` ولا تتطلب إنشاء تجاوزات سمة على مستوى الشريحة أو التخطيط يدويًا.

### **تطبيق سمات خارجية مختلفة في عرض متعدد ماسترات**

عندما لا يُعرف الماستر المعني مسبقًا، احصل عليه من شريحة تمثيلية عبر [Slide.getLayoutSlide](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#getLayoutSlide) و[LayoutSlide.getMasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/layoutslide/#getMasterSlide). احفظ مراجع الماسترات الأصلية قبل تطبيق أي سمات لأن كل استدعاء يُنشئ ماسترًا آخر في العرض.

المثال التالي يستخدم شرائح من قسمين لتحديد ماستراتهما ويطبق سمة خارجية مختلفة على كل مجموعة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("multi-master-presentation.pptx")
try:
    if presentation.getSlides().size() < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide()
        second_group_master = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide()

        if first_group_master.getSlideId() == second_group_master.getSlideId():
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.applyExternalThemeToDependingSlides("blue-theme.thmx")
            second_themed_master = second_group_master.applyExternalThemeToDependingSlides("green-theme.thmx")

            print("First themed master:", first_themed_master.getName())
            print("Second themed master:", second_themed_master.getName())

            presentation.save("multi-master-with-external-themes.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

الاستدعاء الأول يؤثّر فقط على الشرائح التي كانت تعتمد على `first_group_master`، والستدعاء الثاني يؤثّر فقط على الشرائح التي كانت تعتمد على `second_group_master`. الشرائح التابعة لأي ماستر آخر لا تُعاد تصميمها.

### **الحفاظ على سمة المصدر عند نقل الشرائح**

إذا رغبت في نقل شريحة إلى عرض آخر مع الحفاظ على تصميمها الأصلي، استنسخ الماستر المصدر إلى العرض الهدف عبر [MasterSlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/#addClone)، ثم استنسخ الشريحة عبر [SlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/slidecollection/#addClone) مع الماستر المستنسخ. يحمل ذلك الماستر وتخطيطاتَه والسمة المرتبطة به معًا.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

source = Presentation("source-theme.pptx")
try:
    target = Presentation("target.pptx")
    try:
        source_slide = source.getSlides().get_Item(0)

        source_master = source_slide.getLayoutSlide().getMasterSlide()
        cloned_master = target.getMasters().addClone(source_master)
        target.getSlides().addClone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", SaveFormat.Pptx)
    finally:
        target.dispose()
finally:
    source.dispose()
```

هذا هو سير العمل المفضَّل عندما يجب أن تبدو الشريحة المصدرية نفسها في الوجهة. مجرد استنساخ المحتوى على ماستر وجهة غير مرتبط قد يغيّر الألوان والخطوط والخلفيات والمؤثرات المدفوعة بالثيم.

### **تطبيق قيم السمة على شريحة موجودة**

إذا كان يجب أن تبقى الشريحة الهدف على ماسترها وتخطيطها الحالي، ابدء تجاوزًا على مستوى الشريحة من سمة المصدر. تنسخ طرق [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initColorSchemeFrom)، [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initFontSchemeFrom)، و[OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#initFormatSchemeFrom) المكوّنات الثلاثة الرئيسية للسمة إلى التجاوز.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

source = Presentation("source-theme.pptx")
try:
    target = Presentation("target.pptx")
    try:
        target_slide = target.getSlides().get_Item(0)

        override_theme = target_slide.getThemeManager().getOverrideTheme()
        override_theme.initColorSchemeFrom(source.getMasterTheme().getColorScheme())
        override_theme.initFontSchemeFrom(source.getMasterTheme().getFontScheme())
        override_theme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme())

        target.save("theme-applied-to-slide.pptx", SaveFormat.Pptx)
    finally:
        target.dispose()
finally:
    source.dispose()
```

يُغيّر هذا السمة المستخدمة لتلك الشريحة دون تغيير السمة الموروثة للشرائح الأخرى. لإزالة التجاوز المحلي والعودة إلى القيم الموروثة، استدعِ [OverrideTheme.clear](https://reference.aspose.com/slides/python-java/aspose.slides/overridetheme/#clear).

### **تطبيق تجاوز سمة على تخطيط**

يتطبيق تجاوز على مستوى التخطيط على الشرائح التي تستخدم ذلك التخطيط، ما لم تُنشئ شريحة معينة تجاوزًا خاصًا بها. يمكن استخدام نفس طرق التهيئة عبر [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-java/aspose.slides/layoutslidethememanager/):

```python
import jpime
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

source = Presentation("source-theme.pptx")
try:
    target = Presentation("target.pptx")
    try:
        target_slide = target.getSlides().get_Item(0)

        target_layout = target_slide.getLayoutSlide()
        override_theme = target_layout.getThemeManager().getOverrideTheme()
        override_theme.initColorSchemeFrom(source.getMasterTheme().getColorScheme())
        override_theme.initFontSchemeFrom(source.getMasterTheme().getFontScheme())
        override_theme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme())

        target.save("theme-applied-to-layout.pptx", SaveFormat.Pptx)
    finally:
        target.dispose()
finally:
    source.dispose()
```

استخدم سمة ماستر أو سمة على مستوى العرض عندما تحتاج العديد من التخطيطات والشرائح إلى مشاركة نفس التصميم الأساسي، واستخدم تجاوز التخطيط عندما تحتاج عائلة تخطيط واحدة إلى تنسيق مختلف، واستخدم تجاوز الشريحة فقط للاستثناءات الحقيقية. تجعل التجاوزات المفرطة على مستوى الشريحة تغييرات السمة العامة لاحقًا أصعب في التنبؤ.

<!-- visual-explanation:presentation-theme:start -->
[![يُغذّي سمة ماستر تخطيطين؛ يؤثّر تجاوز التخطيط على شرائحه باستثناء شريحة ذات تجاوز محلي أكثر.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*تجاوز التخطيط يطبّق على الشرائح التي تستخدم ذلك التخطيط ما لم تزود شريحة بتجاوز خاص بها. تتبع القيم المستندة إلى السمة مخططها المحلول؛ يمكن للكائنات المشكّلة صراحةً الاحتفاظ بمظهرها المحلي. حافظ على الالتفافات ضيّقة بقدر الاستثناء التصميمي المقصود.*
<!-- visual-explanation:presentation-theme:end -->

## **تحديث أنماط خلفية السمة**

يتم تخزين ملء خلفية السمة في [FormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getBackgroundFillStyles). يمكن لبرنامج PowerPoint عرض خيارات خلفية أكثر في واجهته مقارنة بعدد تعريفات الملء المخزنة فعليًا في هذه المجموعة لأن الواجهة يمكنها دمج ملء السمة مع ألوان السمة ومراجع الأنماط الأخرى.

![معرض أنماط خلفية PowerPoint لسمة عرض تقديمي](presentation-design_8.png)

قبل استخدام نمط خلفية، افحص المجموعة المخزنة و[Background.getStyleIndex](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getStyleIndex) الحالي. يشير فهرس النمط `0` إلى عدم وجود ملء themed؛ القيم الموجبة تشير إلى مراجع أنماط خلفية سمة. هذا يختلف عن فهرسة المجموعة مباشرةً، حيث يعني `get_Item(0)` العنصر الأول المخزن. لا تفترض أن كل عرض يحتوي على نفس عدد أنماط ملء الخلفية.

المثال التالي يُبلغ عن عدد ملء الخلفية المتاحة، يُعيّن مرجع خلفية themed إلى أول ماستر، ويحفظ العرض:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, Presentation, SaveFormat

presentation = Presentation("input.pptx")
try:
    background_styles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles()
    print("Background fill styles:", background_styles.size())
    if background_styles.size() == 0:
        print("The presentation theme does not contain background fill styles.")
    else:
        master_slide = presentation.getMasters().get_Item(0)
        master_slide.getBackground().setType(BackgroundType.Themed)
        master_slide.getBackground().setStyleIndex(1)

        presentation.save("theme-background.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

الناتج المرئي يعتمد على إدخال السمة الذي يشير إليه الماستر وأي تجاوزات خلفية على مستوى التخطيط أو الشريحة. إذا استخدمت شريحة خلفية خاصة بها، قد لا يغيّر تغيير خلفية الماستر تلك الشريحة. استخدم [Background.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getEffective) عندما تحتاج إلى معرفة الخلفية النهائية بعد تطبيق الوراثة.

{{% alert color="warning" title="Warning" %}}
لا تُعامل فهرس النمط كفهرس مجموعة يبدأ من الصفر. كما تجنّب ترميز رقم نمط من ملف واحد وافتراض أن له نفس المظهر في ملف آخر؛ تعريفات أنماط السمة خاصة بالعرض.
{{% /alert %}}

{{% alert color="success" title="Tip" %}}
للتنسيق الخلفي المباشر والوراثة الخلفية، راجع [Presentation Background](/slides/ar/python-java/presentation-background/).
{{% /alert %}}

## **تحديث مؤثرات السمة**

تحتوي مخطّط صيغة السمة على مجموعات منفصلة للملء والخط والمؤثرات تُعرَض عبر [FormatScheme.getFillStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getFillStyles)، [FormatScheme.getLineStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getLineStyles)، و[FormatScheme.getEffectStyles](https://reference.aspose.com/slides/python-java/aspose.slides/formatscheme/#getEffectStyles). غالبًا ما تحتوي سمات Office على ثلاث إدخالات أساسية تتطابق بصريًا مع تنسيقات subtle وmoderate وintense، لكن يجب على الشيفرة فحص كل مجموعة بدلاً من افتراض عدد ثابت.

![مؤثرات سمة subtle، moderate، وintense مطبّقة على نفس الشكل](presentation-design_10.png)

عند الوصول إلى هذه المجموعات في Python عبر Java، يكون فهرس المجموعة بدءًا من الصفر: `get_Item(0)` هو أول نمط مخزن و`get_Item(2)` هو الثالث. فهرسات مرجع نمط الشكل مفهوم منفصل، يُعرَض عبر [ShapeStyle](https://reference.aspose.com/slides/python-java/aspose.slides/shapestyle/). تعديل نمط سمة يؤثّر على الأشكال التي تشير إلى ذلك النمط؛ قد تظل الأشكال ذات تنسيق مباشر دون تغيير.

المثال التالي يتحقق من وجود إدخالات النمط المطلوبة، يغيّر أول نمط خط، يغيّر ثالث نمط ملء، يُفعّل ظلًا خارجيًا في ثالث نمط مؤثر، ويحفظ النتيجة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat
from java.awt import Color

presentation = Presentation("Subtle_Moderate_Intense.pptx")
try:
    format_scheme = presentation.getMasterTheme().getFormatScheme()
    if format_scheme.getLineStyles().size() < 1 or format_scheme.getFillStyles().size() < 3 or format_scheme.getEffectStyles().size() < 3:
        print("The theme does not contain the style entries required by this example.")
    else:
        format_scheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid)
        format_scheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED)
        format_scheme.getFillStyles().get_Item(2).setFillType(FillType.Solid)
        forest_green = Color(34, 139, 34)
        format_scheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(forest_green)
        effect_format = format_scheme.getEffectStyles().get_Item(2).getEffectFormat()
        effect_format.enableOuterShadowEffect()
        effect_format.getOuterShadowEffect().setDistance(10)

        presentation.save("theme-effects.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

للأشكال التي تشير إلى هذه الخانات، يصبح أول نمط خط سمة باللون الأحمر، ثالث نمط ملء سمة صلبًا بلون أخضر غابي، ويضيف ثالث نمط مؤثر ظلًا خارجيًا ببعد 10 نقاط. لا يزال المظهر البصري الدقيق يعتمد على الخانات التي تشير إليها كل شكل وما إذا كان التنسيق المباشر يتجاوز السمة.

![أنماط مؤثرات السمة بعد تغيير الخط، الملء، وإعدادات الظل](presentation-design_11.png)

## **اختيار أنماط ملء وخط السمة لشكل**

يمكن للشكل اختيار ملءه وحدوده بشكل مستقل عبر [ShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/python-java/aspose.slides/shapestyle/#setFillStyleIndex) و[ShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/python-java/aspose.slides/shapestyle/#setLineStyleIndex). لكل طريقة، يختار الفهرس `1` أول إدخال في مجموعة السمة المقابلة (`get_Item(0)`)، والفهرس `2` يختار الثاني (`get_Item(1)`).

المثال التالي يُعدّ نمطين للملء (ذهبي وأزرق سماوي) ونمطين للخط (أزرق داكن بسمك 6 pt وأحمر داكن بسمك 12 pt) في سمة العرض الافتراضية لعرض جديد. يحفظ الشريحة في ثلاث مراحل لتتمكن من مقارنة النتائج في PowerPoint.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    styles = presentation.getMasterTheme().getFormatScheme()

    gold_fill = styles.getFillStyles().get_Item(0)
    gold_fill.setFillType(FillType.Solid)
    gold_fill.getSolidFillColor().setColor(Color(255, 215, 0))
    blue_fill = styles.getFillStyles().get_Item(1)
    blue_fill.setFillType(FillType.Solid)
    blue_fill.getSolidFillColor().setColor(Color(135, 206, 235))

    thin_line = styles.getLineStyles().get_Item(0)
    thin_line.getFillFormat().setFillType(FillType.Solid)
    thin_line.getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    thin_line.setWidth(6)
    thick_line = styles.getLineStyles().get_Item(1)
    thick_line.getFillFormat().setFillType(FillType.Solid)
    thick_line.getFillFormat().getSolidFillColor().setColor(Color(139, 0, 0))
    thick_line.setWidth(12)

    shapes = presentation.getSlides().get_Item(0).getShapes()
    left = shapes.addAutoShape(ShapeType.Rectangle, 100, 205, 200, 130)
    right = shapes.addAutoShape(ShapeType.Rectangle, 420, 205, 200, 130)
    left.getShapeStyle().setFillStyleIndex(1)
    right.getShapeStyle().setFillStyleIndex(2)
    left.getShapeStyle().setLineStyleIndex(1)
    right.getShapeStyle().setLineStyleIndex(1)
    presentation.save("01-initial.pptx", SaveFormat.Pptx)

    right.getShapeStyle().setLineStyleIndex(2)
    presentation.save("02-line-changed.pptx", SaveFormat.Pptx)

    gold_fill.getSolidFillColor().setColor(Color(46, 139, 87))
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| الأنماط الأولية | تغيير الحد الأيمن | تحرير أول ملء سمة |
|:---:|:---:|:---:|
| ![مستطيلات ذهبية وزرقاء سماوية مع حدود رقيقة أزرق داكن متطابقة](theme-style-initial.png) | ![المستطيل الأزرق السماوي الآن له حد سميك أحمر داكن](theme-style-line-changed.png) | ![المستطيل الأيسر الآن أخضر وكلا الحدين دون تغيير](theme-style-fill-changed.png) |

اختيار نمط خط مختلف يغيّر الحد فقط للمستطيل الأيمن. تعديل أول ملء سمة يُحدّث كل شكل يستخدمه. هنا، يتحوّل المستطيل الأيسر فقط إلى اللون الأخضر.

على شكل موجود، يمكن للون ملء محلي أو لون خط أو سمك خط أن يتجاوز ذلك الجزء من نمط السمة. إذا لم يُظهر تغيير فهرس النمط أي تأثير مرئي، فتحقق من [التنسيق المباشر](/slides/ar/python-java/shape-formatting/) الخاص بالشكل.

## **تحديد ما إذا كان الملء الصلب الفعّال يستخدم لون سمة**

يمكن تخزين الملء مباشرةً على كائن أو وراثته من فقرة أو تخطيط أو ماستر أو نمط سمة أو مستوى تنسيق آخر. استدعِ [FillFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/fillformat/#getEffective) لحل تلك السلسلة إلى بيانات ملء صلبة غير قابلة للتغيير. أولًا افحص `getFillType` على كائن البيانات الفعّالية. فقط عندما يكون `FillType.Solid` يجب قراءة خصائص الملء الصلب.

لملء صلب، تُعيد `getSolidFillColor` القيمة RGB النهائية بعد الوراثة والبحث في السمة وتطبيق تحولات الألوان. تُعيد `getSolidFillSchemeColor` خانة [SchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/schemecolor/) المنطقي المقابلة، مثل `Text1` أو `Accent6`. قيمة `SchemeColor.NotDefined` تعني أن الملء الصلب الفعّالي ليس مبنيًا على لون مخطط. في سير عمل حيث تكون الملء إما بألوان سمة أو ألوان RGB مباشرة، تُحدِّد هذه القيمة ملء RGB مباشر.

لا تستخدم قيمة [ColorFormat.getSchemeColor](https://reference.aspose.com/slides/python-java/aspose.slides/colorformat/#getSchemeColor) المحلية بمفردها لتصنيف ملء. على سبيل المثال، قد لا يكون للجزء النصي لون مخطط معرف محليًا، لذا تكون قيمته المحلية `NotDefined`، بينما يرث ملءه الفعّالي لون سمة وينحل إلى `Text1` أو `Accent6`. بالمقابل، تُخبرك `getSolidFillSchemeColor` أي خانة سمة منطقية أنتجت اللون الفعّالي، لكنها لا تُحدّد ما إذا كانت تلك الخانة جاءت من الكائن أو الفقرة أو التخطيط أو الماستر أو مستوى تنسيق آخر.

المثال التالي يحمل عرضًا، يُدقق كل ملء شكل وملء جزء نصي، يطبع كل قيمة RGB نهائية واللون المخطط المرتبط، ويُشير إلى الملء الصلب الذي لن يتتبع تغييرات ألوان السمة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import AutoShape, FillType, Presentation, SchemeColor

def audit_fill(object_name, local_fill):
    effective_fill = local_fill.getEffective()
    if effective_fill.getFillType() != FillType.Solid:
        print(f"{object_name}: fill type = {effective_fill.getFillType()}; not a solid fill.")
        return

    rgb = effective_fill.getSolidFillColor()
    effective_scheme_color = effective_fill.getSolidFillSchemeColor()
    local_scheme_color = local_fill.getSolidFillColor().getSchemeColor()
    print(f"{object_name}: RGB = #{rgb.getRed():02X}{rgb.getGreen():02X}{rgb.getBlue():02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")
    if effective_scheme_color == SchemeColor.NotDefined:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


presentation = Presentation("input.pptx")
try:
    for slide_index, slide in enumerate(presentation.getSlides()):
        for shape_index, shape in enumerate(slide.getShapes()):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.getFillFormat())
            if isinstance(shape, AutoShape):
                for paragraph_index, paragraph in enumerate(shape.getTextFrame().getParagraphs()):
                    for portion_index, portion in enumerate(paragraph.getPortions()):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.getPortionFormat().getFillFormat())
finally:
    presentation.dispose()
```

فرع `NotDefined` يُقدِّم قائمة تدقيق للملـئ الصلب الذي لن يستجيب لتغييرات خانات لون السمة. راجع تلك الكائنات عندما يجب على عرض ما أن يتبع لوحة ألوان علامة تجارية جديدة. لا يزال قيمة RGB المُبلَغ عنها تُظهر المظهر الحالي، بينما يوضح قيمة المخطط ما إذا كان ذلك المظهر مرتبطًا بالسمة.

كائنات الصيغة الفعّالة هي لقطات. بعد تغيير سمة العرض أو تجاوز سمة أو أي تنسيق وراثي، استدعِ `getEffective` مرة أخرى واقرأ كائن ملء فعّالي جديد قبل المقارنة أو الإبلاغ عن الألوان.

## **قراءة قيم السمة الفعّالية**

تُظهر كائنات السمة الخام ما تم تعريفه على مستوى معين. تُظهر القيم الفعّالية ما يستخدمه الشريحة أو الشكل فعليًا بعد حل الوراثة والتجاوزات المحلية. لشريحة، استدعِ [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective). للخلفية، استخدم [Background.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getEffective)، وللملء استخدم [FillFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/fillformat/#getEffective).

المثال التالي يقرأ السمة الفعّالية، الخلفية، والملء الأول للشكل من شريحة:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation

presentation = Presentation("input.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    effective_theme = slide.getThemeManager().createThemeEffective()
    effective_background = slide.getBackground().getEffective()
    
    print("Effective major Latin font:", effective_theme.getFontScheme().getMajor().getLatinFont().getFontName())
    print("Effective minor Latin font:", effective_theme.getFontScheme().getMinor().getLatinFont().getFontName())
    print("Effective background fill type:", effective_background.getFillFormat().getFillType())
    if slide.getShapes().size() > 0:
        effective_fill = slide.getShapes().get_Item(0).getFillFormat().getEffective()
        print("First shape effective fill type:", effective_fill.getFillType())
        if effective_fill.getFillType() == FillType.Solid:
            print("First shape effective fill color:", effective_fill.getSolidFillColor())
finally:
    presentation.dispose()
```

استخدم البيانات الفعّالية للتشخيصات الرسومية، والتحقق، والمقارنات. إذا فحصت فقط [Presentation.getMasterTheme](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasterTheme)، فقد تفوتك تجاوزات ماستر أو تخطيط أو شريحة أو شكل تُغيّر المظهر النهائي.

## **الأسئلة المتكررة**

**هل يؤثر تطبيق سمة خارجية على كل شريحة في العرض؟**

لا. تُعيد [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#applyExternalThemeToDependingSlides) تعيين الشرائح التي تعتمد فقط على الماستر المختار. الشرائح التي تستخدم ماسترات أخرى تحتفظ بسماتها الحالية.

**هل يمكنني تطبيق سمة على شريحة واحدة دون تغيير الماستر؟**

نعم. استخدم [SlideThemeManager](https://reference.aspose.com/slides/python-java/aspose.slides/slidethememanager/) للشريحة وابدأ سمة التجاوز الخاصة بها. يبقى التغيير محليًا لتلك الشريحة؛ تستمر الشرائح الأخرى في وراثة سماتها الحالية.

**ما هي الطريقة الأكثر أمانًا لنقل سمة من عرض إلى آخر؟**

عند نقل شريحة والحفاظ على مظهرها الأصلي، استنسخ الماستر المصدر إلى الوجهة واستنسخ الشريحة مع ذلك الماستر باستخدام [MasterSlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/#addClone) و[SlideCollection.addClone](https://reference.aspose.com/slides/python-java/aspose.slides/slidecollection/#addClone). يُبقي ذلك الماستر والتخطيطات والسمة معًا.

**كيف يمكنني رؤية القيم الفعّالية بعد الوراثة والتجاوزات؟**

استخدم [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/python-java/aspose.slides/baseoverridethememanager/#createThemeEffective) لسمة شريحة أو تخطيط، واستخدم طرق البيانات الفعّالية المقابلة لكائنات الصيغة مثل [Background.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/background/#getEffective) و[FillFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/fillformat/#getEffective). تُعيد هذه الواجهات القيم المحلولة بعد تطبيق الوراثة والتجاوزات.