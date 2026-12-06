---
title: إدارة سمات عروض PowerPoint التقديمية في Python
linktitle: سمة العرض
type: docs
weight: 10
url: /ar/python-net/presentation-theme/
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
- عرض
- Python
- Aspose.Slides
description: "التحكم في سمات العروض التقديمية في Aspose.Slides للغة Python عبر .NET لإنشاء وتخصيص وتحويل ملفات PowerPoint مع الحفاظ على العلامة التجارية المتسقة."
---
## **المقدمة**

موضوع العرض يعرف مجموعة منسقة من الألوان، الخطوط، أنماط الخلفية، التعبئات، الخطوط، والتأثيرات. الكائنات المدركة للموضوع تشير إلى هذه التعريفات المشتركة بدلاً من تخزين كل خاصية بصرية كقيمة ثابتة، لذا تغيير الموضوع يمكنه تحديث العديد من الكائنات مرة واحدة.

في Aspose.Slides، الموضوع على مستوى العرض متاح عبر الخاصية [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/). يمكن للعرض أيضًا أن يحتوي على تجاوزات للموضوع على مستويات أدنى. يمكن للماستر تجاوز موضوع العرض عبر [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/)، يمكن للتخطيط تجاوز موضوعه الموروث عبر [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/)، ويمكن للشرائح الفردية فعل ذلك كذلك. عمليًا، يتم حل الموضوع الفعّال للشفرة من خلال سلسلة الميراث هذه: موضوع العرض، تجاوز الماستر، تجاوز التخطيط، وتجاوز الشريحة.

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

الأقسام أدناه تُظهر أكثر سير عمل للموضوع شيوعًا: فحص موضوع، تغيير الألوان والخطوط، نسخ أو تطبيق موضوع، تحديث أنماط الخلفية والتأثيرات، وقراءة القيم الفعّالة بعد حل الميراث والتجاوزات.

## **فحص سمة**

الكائن [MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) يكشف عن خصائص [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/)، [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/)، و[format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/). فحص هذه التجميعات قبل تعديلها مفيد خصوصًا عندما يأتي العرض من مصدر خارجي لأن عدد ومحتوى إدخالات النمط قد يختلف.

المثال التالي يقرأ خصائص الموضوع الرئيسية ويبلغ عن عدد أنماط الخلفية، التعبئة، الخط، والتأثير المخزنة في الموضوع:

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

إذا كان الملف يستخدم عدة ماسترات، لا تفترض أن كل شريحة لها نفس الموضوع الفعّال. افحص الماستر المرتبط بالشفرة، واستخدم سير عمل الموضوع الفعّال الموضح لاحقًا في هذه المقالة عندما قد تكون هناك تجاوزات للتخطيط أو الشريحة.

### **الحصول على أنماط التعبئة والخط الفعّالة للون محدد**

لمقارنة أنماط الموضوع دون تطبيقها على الأشكال، استدعِ [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) على مدير موضوع الشريحة. استخدم [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) للموضوع الناتج لاستدعاء [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) و[get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/).

كلا الطريقتين تستخدم `style_color` لحل الألوان التي تعتمد على القيمة المقدمة. يمكن للموضوع تطبيق تحويلات لإنتاج ظلال أفتح أو أغمق. الألوان الثابتة يمكن أن تبقى بدون تغيير.

المثال التالي يقارن أنماط التعبئة والخط للموضوع الافتراضي لعرض جديد باستخدام الأحمر والأزرق.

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

في الموضوع الافتراضي، التحويل من الأحمر إلى الأزرق يغيّر ألوان التعبئة الصلبة، ألوان وقفات التدرج، وألوان الخط. عرض الخط يبقى نفسه عند 0.75 و2 و3 نقاط. قد تنتج موضوعات أخرى نتائج مختلفة.

هذه الطرائق تفحص أنماط الموضوع الفعّالة دون تغيير الموضوع أو تعيين الأنماط للأشكال. التنسيق المحلي يمكن أن يتجاوز تلك الأنماط. لفحص الشكل النهائي، راجع [Shape Effective Properties](/slides/ar/python-net/shape-effective-properties/).

## **تغيير ألوان الموضوع**

التعبئات، الخطوط، والنصوص المدركة للموضوع يمكن أن تشير إلى لون منطقي من تعداد [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/). عندما تغير المدخل المقابل في [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) للموضوع، جميع الكائنات التي لا تزال تشير إلى ذلك اللون يتم حلها ضد القيمة الجديدة. الكائنات التي تستخدم لون RGB مباشر لا تتغير بتحديث لون الموضوع.

المثال الشامل التالي ينشئ شكلاً يستخدم `ACCENT4`، يغيّر لون `accent4` في الموضوع إلى الأحمر، يحفظ العرض، يعيده للفتح، ويطبع لون التعبئة الفعّال:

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

لأن المستطيل ما يزال مرتبطًا بـ `ACCENT4`، يصبح لونه الظاهر أحمر بعد تغيير الموضوع. إذا استبدلت لون المخطط بلون مباشر على الشكل، فإن التغييرات اللاحقة لـ `accent4` لن تؤثر على تلك التعبئة.

### **استخدام الألوان من اللوحة الإضافية**

PowerPoint يولد متغيرات أفتح وأغمق من لون الموضوع بتطبيق تحويلات اللون. Aspose.Slides يكشف عن هذه التحويلات عبر تعداد [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/).

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** - ألوان الموضوع الرئيسية.

**2** - المتغيرات الأفتح والأغمق المنتجة من ألوان الموضوع الرئيسية.

المثال التالي ينشئ ستة مستطيلات تعتمد على `ACCENT4`، يطبق تحويلات اللمعان على خمسة منها، ويحفظ النتيجة:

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

هذه المتغيرات ما زالت تعتمد على لون الموضوع. إذا تغير `accent4` لاحقًا، تُعاد حساب الألوان المحوّلة من القيمة الجديدة لـ `accent4`.

### **تعيين قيم `SchemeColor` إلى خانات `ColorScheme`**

تعداد [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) يستخدم `TEXT1`، `BACKGROUND1`، `TEXT2`، و`BACKGROUND2`، بينما يَظهر [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) نفس خانات الموضوع كـ `dark1`، `light1`, `dark2`, `light2`. التعيين ثابت:

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

هذه أسماء بديلة لنفس خانات الموضوع؛ ليست قيمًا تُحوَّل ديناميكيًا من شكل إلى آخر.

## **تغيير خطوط الموضوع**

مخطط خطوط الموضوع يحتوي على مجموعة خطوط رئيسية للعناوين ومجموعة خطوط فرعية للنص الأساسي. الخصائص [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) و[FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) تكشف عن تلك المجموعات.

معرفات خطوط الموضوع المتوافقة مع PowerPoint يمكن استخدامها في تنسيق النص:

* `+mn-lt` - خط النص الأساسي اللاتيني (Minor Latin Font)
* `+mj-lt` - خط العنوان اللاتيني (Major Latin Font)
* `+mn-ea` - خط النص الأساسي الآسيوي الشرقي (Minor East Asian Font)
* `+mj-ea` - خط العنوان الآسيوي الشرقي (Major East Asian Font)
* `+mn-cs` - خط النص الأساسي للخط المعقد (Minor Complex Script Font)
* `+mj-cs` - خط العنوان للخط المعقد (Major Complex Script Font)

المثال التالي ينشئ عنوانًا يستخدم خط الموضوع اللاتيني الرئيسي وسطرًا نصيًا يستخدم خط الموضوع اللاتيني الفرعي. ثم يغيّر خطوط الموضوع ويحفظ النتيجة:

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

العنوان يتبع الخط الرئيسي والنص الأساسي يتبع الخط الفرعي. النص الذي يحتوي على اسم خط صريح بدلاً من معرف موضوع لن يتبدل تلقائيًا عندما يتغيّر مخطط خطوط الموضوع.

مجموعات الخطوط الرئيسية والفرعية يمكن أن تحتوي أيضًا على تعيينات خطوط لأنظمة كتابة فردية، مثل السيريلي، العربية، اليابانية، الجورجية، والثانا. للفحص أو الإضافة أو الاستبدال أو الإزالة، راجع [Script-Specific Theme Fonts](/slides/ar/python-net/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
لمزيد من المعلومات حول خطوط العرض، شاهد [PowerPoint Fonts](/slides/ar/python-net/powerpoint-fonts/).
{{% /alert %}}

### **حل مراجع خطوط الموضوع**

عند فحص النص، قد يحتوي [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) على مرجع موضوع مثل `+mn-lt` بدلًا من اسم خط عائلة. استدعِ [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) مع [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) المناسب لحل هذا المرجع. البادئات `+mj` و`+mn` تختار مجموعة الخطوط الرئيسية والفرعية؛ واللاحقات `-lt`، `-ea`، و`-cs` تختار خطوط اللاتينية، الآسيوية الشرقية، والخط المعقد على التوالي.

احصل على الموضوع الفعّال عبر [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) على الكائن الذي ينطبق موضوعه على النص المفحوص. للنص العادي على شريحة، استخدم `slide.create_theme_effective` بحيث يتضمن السياق موضوع الشريحة الموروث وتجاوزاته المحلية. عند فحص تخطيط أو ماستر نفسه، استخدم موضوعه الفعّال الخاص. لا تفترض أن موضوع الماستر الأول ينطبق على كل شريحة.

المثال التالي ينشئ جزء نص يراجع صراحةً الخط اللاتيني الفرعي. يهيئ مخطط خطوط الشريحة عبر [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) ويضبط عائلات الخطوط اللاتينية الرئيسية والفرعية إلى `Arial` و`Calibri`، لجعل النتيجة قابلة لإعادة الإنتاج دون ملف إدخال.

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

الناتج هو `+mn-lt -> Calibri` ثم `Verdana -> Verdana`. المرجع المخزن يبقى دون تغيير، بينما اسم العائلة الصريح يُعاد كما هو. إذا كان الجزء يستخدم `+mj-lt`، لكان يحل إلى `Arial` في هذا الموضوع.

حل مرجع الموضوع يحدد عائلة الخط المحددة بواسطة الموضوع. لا يتحقق من توفر الخط ولا يحدد ملف الخط الفعلي المستخدم بعد الاستبدال أو fallback أثناء التصيير. راجع [Font Selection Sequence](/slides/ar/python-net/font-selection-sequence/) و[Font Substitution](/slides/ar/python-net/font-substitution/) لتلك الخطوات المنفصلة.

## **نسخ أو تطبيق موضوع**

تُحل تدفقات العمل أدناه مشاكل مختلفة متعلقة بالموضوع.

### **تطبيق موضوع خارجي على شرائح تعتمد على ماستر**

استخدم [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) عندما يكون لديك ملف موضوع PowerPoint (`.thmx`) وتريد إعادة تنسيق كل شريحة تعتمد على ماستر معين. اختر الماستر من مجموعة [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/))، ومرّر مسار ملف الموضوع إلى الطريقة.

تقوم الطريقة بالعمليات التالية:

1. تنشئ ماستر شريحة جديد بناءً على الماستر المختار.
1. تطبق الموضوع الخارجي على الماستر الجديد.
1. تُعيّن الماستر الجديد لجميع الشرائح التي كانت تعتمد على الماستر المختار.
1. تُعيد ماستر الشريحة الجديد [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/).

المثال التالي يطبق موضوعًا خارجيًا على الشرائح التي تعتمد على الماستر الأول ويحفظ العرض:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

موضوع غير صالح، فاسد، أو غير مدعوم قد يسبب [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) أو أحد فروعه المتعلقة بالتنسيق. تحقق من المسارات التي يزودها المستخدمون، عالج فشل الوصول إلى نظام الملفات، واحفظ العرض فقط بعد تطبيق الموضوع بنجاح.

فقط الشرائح التي اعتمدت على الماستر المختار تُعاد تعيينها. الشرائح المرتبطة بماسترات أخرى تحتفظ بالماستر والموضوع الحالي. الألوان، الخطوط، التعبئات، الخطوط، الخلفيات، والتأثيرات المدركة للموضوع تُحل ضد الموضوع الخارجي. قد يبقى التنسيق المباشر للألوان، الخطوط، التعبئات، وغيرها دون تغيير. تجاوزات المستوى التخطيطي والمستوى الشريحة قد تتفوق أيضًا على القيم الموروثة من الماستر الجديد.

قد يشير الموضوع إلى خطوط غير متوفرة في بيئة التشغيل. للحصول على تصيير وتصدير متسق، ثبّت الخطوط المطلوبة، قدّمها عبر [custom font sources](/slides/ar/python-net/custom-font/)، أو اضبط [font substitution](/slides/ar/python-net/font-substitution/).

هذا تدفق عمل مباشر على مستوى الماستر: الطريقة تقبل مسار ملف `.thmx` ولا تتطلب إنشاء تجاوزات موضوعية يدوياً على مستوى الشريحة أو التخطيط.

### **تطبيق موضوعات خارجية مختلفة في عرض متعدد الماسترات**

عندما لا يُعرف الماستر المناسب مسبقًا، احصل عليه من شريحة تمثيلية عبر [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) و[LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/). احفظ مراجع الماسترات الأصلية قبل تطبيق أي موضوع لأن كل استدعاء يُنشئ ماسترًا آخر في العرض.

المثال التالي يستخدم شرائح من قسمين لتحديد ماستراتهما ويطبق موضوعًا خارجيًا مختلفًا لكل مجموعة:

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

الاستدعاء الأول يؤثر فقط على الشرائح التي تعتمد على `first_group_master`، والثاني يؤثر فقط على الشرائح التي تعتمد على `second_group_master`. الشرائح المرتبطة بأي ماستر آخر لا تُعيد تنسيقها.

### **الحفاظ على موضوع المصدر عند نقل الشرائح**

إذا رغبت بنقل شريحة إلى عرض آخر مع الحفاظ على تصميمها الأصلي، انسخ الماستر المصدر إلى العرض الهدف باستخدام [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/)، ثم انسخ الشريحة باستخدام [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) والماستر المنسوخ. هذا يحمل الماستر، تخطيطاته، والموضوع المرتبط معه معًا.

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

هذا هو سير العمل المفضّل عندما يجب أن تبدو الشريحة المصدرية نفسها في الوجهة. مجرد نسخ المحتوى إلى ماستر هدف غير مرتبط قد يغيّر الألوان، الخطوط، الخلفيات، والتأثيرات المدفوعة بالموضوع.

### **تطبيق قيم الموضوع على شريحة موجودة**

إذا كان من الضروري أن تبقى الشريحة المستهدفة على الماستر والتخطيط الحالي، ابدأ تجاوزًا على مستوى الشريحة من موضوع المصدر. طرق [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/)، [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/)، و[OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) تنسخ المكوّنات الثلاثة الرئيسية للموضوع إلى التجاوز.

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

هذا يغيّر الموضوع المستخدم لتلك الشريحة دون تغيير الموضوع الموروث من الشرائح الأخرى. لإزالة التجاوز المحلي والعودة إلى القيم الموروثة، استدعِ [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/).

### **تطبيق تجاوز موضوع على تخطيط**

تجاوز على مستوى التخطيط يُطبق على الشرائح التي تستخدم هذا التخطيط، إلا إذا كان للشفرة نفسها تجاوز خاص. يمكن استخدام نفس طرق التهيئة عبر [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/):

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

استخدم موضوع على مستوى الماستر أو العرض عندما يجب أن تشترك العديد من التخطيطات والشرائح في نفس التصميم الأساسي، واستخدم تجاوز التخطيط عندما يحتاج عائلة تخطيط واحدة إلى تنسيق مختلف، واستخدم تجاوز الشريحة فقط للاستثناءات الحقيقية. تجاوزات كثيرة على مستوى الشريحة تجعل تغييرات الموضوع العالمية لاحقًا أصعب في التنبؤ.

## **تحديث أنماط خلفية الموضوع**

أنماط تعبئة الخلفية للموضوع مخزنة في [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/). PowerPoint يمكنه تقديم خيارات خلفية أكثر في واجهته مقارنة بعدد تعريفات التعبئة المخزنة فعليًا في هذا التجميع لأن الواجهة يمكنها دمج تعبئات الموضوع مع ألوان الموضوع وإشارات نمط أخرى.

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

قبل استخدام نمط خلفية، افحص التجميع المخزن و[Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/) الحالي. `style_index` يستخدم `0` لعدم وجود تعبئة موضوعية؛ القيم الموجبة تشير إلى مراجع أنماط خلفية الموضوع. هذا يختلف عن فهرسة مجموعة بايثون مباشرةً حيث `[0]` يعني العنصر الأول المخزن. لا تفترض أن كل عرض يحتوي على نفس عدد أنماط تعبئة الخلفية.

المثال التالي يبلغ عن عدد تعبئات الخلفية المتاحة، يعيّن مرجع خلفية موضوعية للماستر الأول، ويحفظ العرض:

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

النتيجة الظاهرة تعتمد على المدخل الموضوعي الذي يشير إليه الماستر وعلى أي تجاوزات خلفية على مستوى التخطيط أو الشريحة. إذا استخدمت شريحة خلفية خاصة بها، قد لا يغيّر تغيير خلفية الماستر تلك الشريحة. استخدم [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) عندما تحتاج معرفة الخلفية النهائية بعد تطبيق الميراث.

{{% alert color="warning" title="Warning" %}}
لا تعتبر `style_index` كفهرس مجموعة يبدأ من الصفر. أيضًا تجنّب ترميز رقم نمط من ملف واحد وافتراض أن له نفس المظهر في ملف آخر؛ تعريفات أنماط الموضوع خاصة بالعرض.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
للتنسيق المباشر للخلفية وميراث الخلفية، راجع [Presentation Background](/slides/ar/python-net/presentation-background/).
{{% /alert %}}

## **تحديث تأثيرات الموضوع**

مخطط تنسيق الموضوع يحتوي على تجميعات منفصلة لـ [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/)، [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/)، و[FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/). عادةً ما تحتوي موضوعات Office على ثلاث مدخلات نمط رئيسية تمثل بصريًا تنسيق خافت، متوسط، ومكثف، لكن يجب على الكود فحص كل تجميع بدلاً من افتراض عدد ثابت.

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

عند الوصول إلى هذه التجميعات في بايثون، الفهرس في التجميع يبدأ من الصفر: `[0]` هو أول نمط مخزن و`[2]` هو الثالث. مؤشرات مرجع النمط للشكل مفهوم منفصل، يُعرَف عبر [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/). تعديل نمط موضوع يؤثر على الأشكال التي تشير إلى ذلك النمط؛ الأشكال ذات التنسيق المباشر قد تبقى بدون تغيير.

المثال التالي يتحقق من وجود مدخلات النمط المطلوبة، يغيّر النمط الخط الأول، يغيّر النمط التعبئة الثالث، يُفعِّل ظلًا خارجيًا في النمط التأثير الثالث، ويحفظ النتيجة:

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

للأشكال التي تشير إلى هذه الخانات، يصبح نمط الخط الموضوعي الأول أحمر، ونمط التعبئة الموضوعي الثالث صلب أخضر غابة، ويضاف ظل خارجي للنمط التأثير الثالث بمسافة 10 نقاط. النتيجة البصرية الدقيقة ما زالت تعتمد على أي خانات نمط كل شكل يشير إليها وما إذا كان التنسيق المباشر يتجاوز الموضوع.

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **اختيار أنماط تعبئة وخط موضوع لشكل**

يمكن للشكل اختيار تعبئته وخطه بشكل مستقل عبر [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) و[ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/). لكل خاصية، الفهرس `1` يختار أول مدخل في التجميع الموضوعي المقابل (`fill_styles[0]` أو `line_styles[0]`)، والفهرس `2` يختار الثاني.

المثال التالي يعرّف تعبئتين (ذهب وزرقاء سماوية) وخطين (أزرق داكن بـ 6 pt وأحمر داكن بـ 12 pt) في الموضوع الافتراضي لعرض جديد. يحفظ الشريحة في ثلاث مراحل بحيث يمكنك مقارنة النتائج في PowerPoint.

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

| الأنماط الأولية | تغيير الخط الأيمن | تعديل أول تعبئة موضوع |
|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) |

اختيار نمط خط مختلف يغيّر فقط حدود المستطيل الأيمن. تعديل أول تعبئة موضوع يحدث كل شكل يستخدمها. هنا، فقط المستطيل الأيسر يصبح أخضر.

على شكل موجود، يمكن للون تعبئة محلي أو لون خط أو عرض خط محلي أن يتجاوز ذلك الجزء من نمط الموضوع. إذا لم ينتج عن تغيير فهرس النمط أي تأثير مرئي، تحقق من [direct formatting](/slides/ar/python-net/shape-formatting/) الخاص بالشكل.

## **تحديد ما إذا كانت تعبئة صلبة فعّالة تستخدم لون موضوع**

يمكن أن تُخزن التعبئة مباشرةً على كائن أو موروثة من فقرة، تخطيط، ماستر، نمط موضوع، أو مستوى تنسيق آخر. استدعِ [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) لحل تلك الهرمية إلى [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/) غير قابل للتغيير. ابدأ بفحص [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/). فقط عندما يكون `FillType.SOLID` يجب قراءة خصائص التعبئة الصلبة.

للتعبئة الصلبة، يرجع [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) القيمة النهائية RGB بعد الميراث، البحث في الموضوع، وتطبيق تحويلات اللون. يرجع [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) الخانة المنطقية [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) المقابلة، مثل `TEXT1` أو `ACCENT6`. قيمة `SchemeColor.NOT_DEFINED` تعني أن التعبئة الصلبة الفعّالة ليست مبنية على لون مخطط. في سير عمل حيث تكون التعبئات إما ألوان موضوع أو ألوان RGB مباشرة، تُحدد هذه القيمة تعبئة RGB مباشرة.

لا تستخدم قيمة [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) المحلية وحدها لتصنيف تعبئة. على سبيل المثال، قد لا يحتوي جزء نص على لون مخطط معرف محليًا، لذا تكون قيمته المحلية `NOT_DEFINED`، بينما تعبئته الفعّالة تورث لون موضوع وتُحل إلى `TEXT1` أو `ACCENT6`. بالمقابل، يُظهر `solid_fill_scheme_color` أي خانة موضوع منطقية أنتجت اللون الفعّال، لكنه لا يُظهر ما إذا كانت تلك الخانة جاءت من الكائن، الفقرة، التخطيط، الماستر، أو مستوى آخر.

المثال التالي يحمل عرضًا، يراجع تعبئات الأشكال وتعبئات أجزاء النص، يطبع كل قيمة RGB نهائية والخطة المرتبطة، ويُعلِّم التعبئات الصلبة التي لن تتبع تغييرات ألوان الموضوع:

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

فرع `NOT_DEFINED` يقدم قائمة مراجعة للتعبئات الصلبة التي لن تستجيب لتغييرات خانات ألوان الموضوع. راجع هذه الكائنات عندما يجب على العرض اتباع لوحة علامة تجارية جديدة. لا تزال قيمة RGB المعروضة تُظهر المظهر الحالي، بينما تشرح قيمة المخطط ما إذا كان هذا المظهر مرتبطًا بالموضوع.

كائنات التنسيق الفعّالة هي لقطات. بعد تغيير موضوع العرض، أو تجاوز موضوع، أو أي تنسيق موروث، استدعِ `get_effective` مرة أخرى واقرأ كائن `IFillFormatEffectiveData` جديد قبل المقارنة أو الإبلاغ عن الألوان.

## **قراءة قيم الموضوع الفعّالة**

الكائنات الموضوعية الخام تُظهر ما تم تعريفه على مستوى معين. القيم الفعّالة تُظهر ما تستخدمه الشريحة أو الشكل فعليًا بعد حل الميراث والتجاوزات المحلية. لشفرة، استدعِ [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/). للخلفية، استخدم [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/)، وللتعبئة، استخدم [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/).

المثال التالي يقرأ الموضوع الفعّال، الخلفية، وتعبئة الشكل الأول من شريحة:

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

استخدم البيانات الفعّالة للتشخيص، التحقق، والمقارنات. إذا فحصت فقط [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/)، قد تفوتك تجاوزات ماستر، تخطيط، شريحة، أو شكل تُغيّر المظهر النهائي.

## **الأسئلة المتكررة**

**هل تطبيق موضوع خارجي يؤثر على كل شريحة في العرض؟**

لا. [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) يعيد تعيين فقط الشرائح التي تعتمد على الماستر المختار. الشرائح التي تستخدم ماسترات أخرى تحتفظ بموضوعاتها الحالية.

**هل يمكنني تطبيق موضوع على شريحة واحدة دون تغيير الماستر؟**

نعم. استخدم [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) للشريحة وابدأ موضوع التجاوز الخاص بها. التغيير يبقى محليًا لتلك الشريحة؛ الشرائح الأخرى تستمر في وراثة موضوعاتها الحالية.

**ما هي الطريقة الأكثر أمانًا لنقل موضوع من عرض إلى آخر؟**

عند نقل شريحة والحفاظ على مظهرها الأصلي، انسخ ماستر المصدر إلى الوجهة باستخدام [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) ثم انسخ الشريحة باستخدام [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/). هذا يحافظ على الماستر، التخطيطات، والموضوع معًا.

**كيف يمكنني رؤية القيم الفعّالة بعد الميراث والتجاوزات؟**

استخدم [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) لموضوع شريحة أو تخطيط والطرق المقابلة للبيانات الفعّالة لكائنات التنسيق مثل [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) و[FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/). تُعيد هذه الـ API القيم المحلولة بعد تطبيق الميراث والتجاوزات.