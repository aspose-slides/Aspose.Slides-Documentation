---
title: إدارة سمات العرض في JavaScript
linktitle: سمة العرض
type: docs
weight: 10
url: /ar/nodejs-java/presentation-theme/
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
- لوحة إضافية
- خط السمة
- نمط السمة
- تأثير السمة
- PowerPoint
- OpenDocument
- عرض تقديمي
- Node.js
- JavaScript
- Aspose.Slides
description: "إدارة سمات العرض في JavaScript باستخدام Aspose.Slides لـ Node.js لإنشاء وتخصيص وتحويل ملفات PowerPoint مع الحفاظ على الهوية البصرية المتسقة."
---
## **مقدمة**

تحدد سمة العرض مجموعة منسقة من الألوان والخطوط وأنماط الخلفية والملء والخطوط والتأثيرات. تُشير الكائنات الواعية بالسمة إلى هذه التعريفات المشتركة بدلاً من تخزين كل خاصية بصرية كقيمة ثابتة، وبالتالي يمكن لتغيير السمة تحديث العديد من الكائنات دفعة واحدة.

في Aspose.Slides، تتوفر سمة مستوى العرض عبر [Presentation.getMasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasterTheme). يمكن للعرض أيضاً أن يحتوي على تجاوزات السمة في مستويات أدنى. يمكن للماستر تجاوز سمة العرض عبر [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterthememanager/)، بينما يمكن للتخطيط أو الشريحة الفردية تجاوز سمتها الموروثة عبر [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/). عملياً، يتم حل السمة الفعالة للشريحة عبر سلسلة الوراثة هذه: سمة العرض، تجاوز الماستر، تجاوز التخطيط، وتجاوز الشريحة.

![مكونات السمة: الألوان والخطوط وأنماط الخلفية والتأثيرات](theme-constituents.png)

تُظهر الأقسام أدناه أكثر عمليات سير العمل شيوعاً مع السمة: فحص سمة، تغيير الألوان والخطوط، نسخ أو تطبيق سمة، تحديث أنماط الخلفية والتأثير، وقراءة القيم الفعالة بعد حل الوراثة والتجاوزات.

## **فحص سمة**

كائن [MasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) يكشف عن مخطط ألوان السمة، مخطط الخطوط، ومخطط الصيغة عبر [MasterTheme.getColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/)، [MasterTheme.getFontScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/)، و[MasterTheme.getFormatScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/). فحص هذه المجموعات قبل تعديلها مفيد بشكل خاص عندما يأتي العرض من مصدر خارجي لأن عدد ومحتوى مدخلات النمط يمكن أن يختلف.

المثال التالي يقرأ الخصائص الرئيسية للسمة ويُبلغ عن عدد أنماط الخلفية والملء والخط والتأثير المخزنة في السمة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const theme = presentation.getMasterTheme();
    
    console.log("Theme name: " + theme.getName());
    console.log("Accent 1: " + theme.getColorScheme().getAccent1().getColor());
    console.log("Major Latin font: " + theme.getFontScheme().getMajor().getLatinFont().getFontName());
    console.log("Minor Latin font: " + theme.getFontScheme().getMinor().getLatinFont().getFontName());
    console.log("Background fill styles: " + theme.getFormatScheme().getBackgroundFillStyles().size());
    console.log("Fill styles: " + theme.getFormatScheme().getFillStyles().size());
    console.log("Line styles: " + theme.getFormatScheme().getLineStyles().size());
    console.log("Effect styles: " + theme.getFormatScheme().getEffectStyles().size());
} finally {
    presentation.dispose();
}
```

إذا كان الملف يستخدم عدة ماسترس، لا تفترض أن كل شريحة لها نفس السمة الفعالة. افحص الماستر المرتبط بالشريحة، واستخدم سير عمل السمة الفعالة الموضح لاحقاً في هذه المقالة عندما قد تكون هناك تجاوزات للتخطيط أو الشريحة.

### **احصل على أنماط الملء والخط الفعالة للون معين**

لمقارنة أنماط السمة دون تطبيقها على الأشكال، استدعِ [createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/#createThemeEffective) على مدير سمة الشريحة. استخدم [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) للثيم الناتج لاستدعاء [getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) و[getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-).

كلا الطريقتين يستخدمان `styleColor` لحل الألوان التي تعتمد على القيمة المُعطاة. يمكن للسمة تطبيق تحولات لإنتاج درجات أفتح أو أغمق. يمكن للألوان الثابتة أن تبقى دون تغيير.

المثال التالي يقارن أنماط الملء والخط للثيم الافتراضي لعرض جديد باستخدام الأحمر والأزرق.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const theme = slide.getThemeManager().createThemeEffective();
    const scheme = theme.getFormatScheme();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    for (const styleColor of [red, blue]) {
        console.log("Style color: " + styleColor);

        const fills = scheme.getFillStyles(styleColor);
        for (let i = 0; i < fills.size(); i++) {
            const fill = fills.get_Item(i);
            console.log("Fill type: " + fill.getFillType());

            if (fill.getFillType() === aspose.slides.FillType.Solid) {
                console.log("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() === aspose.slides.FillType.Gradient) {
                const stops = fill.getGradientFormat().getGradientStops();
                for (let i = 0; i < stops.size(); i++) {
                    const stop = stops.get_Item(i);
                    console.log("  Gradient stop color: " + stop.getColor());
                }
            }
        }

        const lines = scheme.getLineStyles(styleColor);
        for (let i = 0; i < lines.size(); i++) {
            const line = lines.get_Item(i);
            const fill = line.getFillFormat();
            console.log("Line width: " + line.getWidth() + " pt, fill type: " + fill.getFillType());

            if (fill.getFillType() === aspose.slides.FillType.Solid) {
                console.log("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() === aspose.slides.FillType.Gradient) {
                const stops = fill.getGradientFormat().getGradientStops();
                for (let i = 0; i < stops.size(); i++) {
                    const stop = stops.get_Item(i);
                    console.log("  Gradient stop color: " + stop.getColor());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

في السمة الافتراضية، يؤدي التحول من الأحمر إلى الأزرق إلى تغيير ألوان الملء الصلبة، ألوان تقاطع التدرج، وألوان الخط. تبقى أعرض الخط ثابتة عند 0.75 و2 و3 نقاط. قد تنتج سمات أخرى نتائج مختلفة.

هذه الطرق تفحص أنماط السمة الفعالة دون تغيير السمة أو تعيين الأنماط للأشكال. يمكن للتنسيق المحلي أن يتجاوز تلك الأنماط. لتفحص المظهر النهائي لشكل، راجع [خصائص الشكل الفعالة](/slides/ar/nodejs-java/shape-effective-properties/).

## **تغيير ألوان السمة**

يمكن للملء والخط والنص الواعي بالسمة الإشارة إلى لون منطقي من تعداد [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/). عندما تغير المدخل المقابل في [ColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorscheme/)، تُحل جميع الكائنات التي لا تزال تشير إلى ذلك اللون السُمي مقابل القيمة الجديدة. الكائنات التي تستخدم لون RGB مباشر لا تتأثر بتحديث لون السمة.

المثال الشامل التالي يُنشئ شكلاً يستخدم `Accent4`، يغير لون السمة `Accent4` إلى الأحمر، يحفظ العرض، يعيده للفتح، ويطبع لون الملء الفعلي:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));

    presentation.save("theme-color.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

const savedPresentation = new aspose.slides.Presentation("theme-color.pptx");
try {
    const savedSlide = savedPresentation.getSlides().get_Item(0);

    const savedShape = savedSlide.getShapes().get_Item(0);
    const effectiveFill = savedShape.getFillFormat().getEffective();
    console.log("Effective fill color: " + effectiveFill.getSolidFillColor());
} finally {
    savedPresentation.dispose();
}
```

لأن المستطيل لا يزال مرتبطاً بـ `Accent4`، يصبح لونه المرئي أحمر بعد تغيير السمة. إذا استبدلت لون المخطط بلون مباشر على الشكل، فلن تؤثر التغييرات اللاحقة على `Accent4` على ذلك الملء.

### **استخدام الألوان من اللوحة الإضافية**

يُستمد PowerPoint ألواناً أفتح وأغمق من لون السمة عبر تطبيق تحولات اللون. تعرض Aspose.Slides هذه التحولات عبر تعداد [ColorTransformOperation](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colortransformoperation/).

![الألوان الرئيسية للسمة والألوان الأفتح والأغمق المُنتجة من اللوحة الإضافية](additional-palette-colors.png)

**1** - الألوان الرئيسية للسمة.  
**2** - المتغيرات الأفتح والأغمق المُنتجة من الألوان الرئيسية للسمة.

المثال التالي يُنشئ ستة مستطيلات تعتمد على `Accent4`، يطبق تحولات الإضاءة على خمسة منها، ويحفظ النتيجة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape1 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);

    const shape2 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.2));
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.8));

    const shape3 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.4));
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.6));

    const shape4 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.6));
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.4));

    const shape5 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.75));

    const shape6 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.5));

    presentation.save("theme-color-palette.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

تظل هذه المتغيرات مبنية على لون السمة. إذا تغير `Accent4` لاحقاً، تُعاد حساب الألوان المحوّلة من القيمة الجديدة لـ `Accent4`.

### **ربط قيم SchemeColor بفتحات ColorScheme**

يستخدم تعداد [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) القيم `Text1` و`Background1` و`Text2` و`Background2`، بينما يُظهر [ColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorscheme/) نفس فتحات السمة كـ `Dark1` و`Light1` و`Dark2` و`Light2`. الترابط ثابت:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

هذه أسماء بديلة لنفس فتحات السمة؛ ليست قيمًا تُحوَّل ديناميكياً من شكل إلى آخر.

## **تغيير خطوط السمة**

يحتوي مخطط خطوط السمة على مجموعة خطوط رئيسية للعناوين ومجموعة خطوط ثانوية للنص الأساسي. تَكشف طُرق [FontScheme.getMajor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontscheme/) و[FontScheme.getMinor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontscheme/) تلك المجموعات.

يمكن استخدام معرفات خطوط السمة المتوافقة مع PowerPoint في تنسيق النص:

* `+mn-lt` - خط النص الأساسي لاتيني (Minor Latin Font)
* `+mj-lt` - خط العنوان لاتيني (Major Latin Font)
* `+mn-ea` - خط النص الأساسي شرق آسيوي (Minor East Asian Font)
* `+mj-ea` - خط العنوان شرق آسيوي (Major East Asian Font)
* `+mn-cs` - خط النص الأساسي نص معقد (Minor Complex Script Font)
* `+mj-cs` - خط العنوان نص معقد (Major Complex Script Font)

المثال التالي يُنشئ عنوانًا يستخدم خط السمة اللاتيني الرئيسي وخطًا أساسيًا يستخدم خط السمة اللاتيني الثانوي. ثم يغيّر خطوط السمة ويحفظ النتيجة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const heading = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new aspose.slides.FontData("+mj-lt"));

    const body = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new aspose.slides.FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new aspose.slides.FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new aspose.slides.FontData("Arial"));

    presentation.save("theme-fonts.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

العنوان يتبع الخط الرئيسي والنص الأساسي يتبع الخط الثانوي. النص الذي يحتوي على اسم خط صريح بدلاً من معرف سمة لن يتحول تلقائياً عندما يتغير مخطط خطوط السمة.

يمكن لمجموعات الخطوط الرئيسة والثانوية أن تحتوي أيضاً على تعيينات خطوط لأنظمة كتابة معينة مثل السيريالية، العربية، اليابانية، الجورجية، وثانا. لتفحص أو إضافة أو استبدال أو إزالة هذه التعيينات، راجع [خطوط السمة الخاصة بالسكريبت](/slides/ar/nodejs-java/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
لمزيد من المعلومات حول خطوط العرض، راجع [PowerPoint Fonts](/slides/ar/nodejs-java/powerpoint-fonts/).
{{% /alert %}}

### **حل مراجع خطوط السمة**

عند فحص النص، قد تُعيد [FontData.getFontName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontdata/) مرجع سمة مثل `+mn-lt` بدلاً من اسم عائلة الخط. استدعِ [FontData.getFontName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontdata/) مع السمة الفعالة المناسبة لحل ذلك المرجع. البادئان `+mj` و`+mn` يحددان مجموعتي الخطوط الرئيسة والثانوية؛ اللاحقان `-lt` و`-ea` و`-cs` يحددان الخطوط اللاتينية، الشرق آسيوية، والنصوص المعقدة على التوالي.

احصل على السمة الفعالة عبر [Slide.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/) على الكائن الذي تُطبق سمة له النص المفحوص. للنص العادي على شريحة، استدعِ هذه الطريقة على الشريحة بحيث يشمل السياق سمة الشريحة الموروثة والتجاوزات المحلية. عند فحص تخطيط أو ماستر نفسه، استخدم سمةه الفعالة. لا تفترض أن سمة الماستر الأول تنطبق على كل الشريحة.

المثال التالي يُنشئ جزء نص صريح يربط بخط اللاتيني الثانوي. يتهيئ مخطط خطوط الشريحة عبر [OverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) ويضبط عائلتي الخطوط الرئيسة والثانوية اللاتينيتين إلى `Arial` و`Calibri`، مما يجعل النتيجة قابلة للتكرار دون ملف إدخال.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const theme = slide.getThemeManager().getOverrideTheme();
    theme.initFontSchemeFromInherited();
    theme.getFontScheme().getMajor().setLatinFont(new aspose.slides.FontData("Arial"));
    theme.getFontScheme().getMinor().setLatinFont(new aspose.slides.FontData("Calibri"));

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 60);
    shape.getTextFrame().setText("Text using the minor theme font");

    const portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.getPortionFormat().setLatinFont(new aspose.slides.FontData("+mn-lt"));

    const font = portion.getPortionFormat().getLatinFont();
    const effectiveTheme = slide.createThemeEffective();
    console.log(font.getFontName() + " -> " + font.getFontName(effectiveTheme));

    const explicitFont = new aspose.slides.FontData("Verdana");
    console.log(explicitFont.getFontName() + " -> " + explicitFont.getFontName(effectiveTheme));
} finally {
    presentation.dispose();
}
```

الناتج هو `+mn-lt -> Calibri` متبوعًا بـ `Verdana -> Verdana`. يبقى المرجع المخزن دون تغيير، بينما يُعاد إرجاع اسم عائلة الخط الصريح كما هو. إذا استُخدم الجزء `+mj-lt`، كان سيُحل إلى `Arial` في هذه السمة.

حل مرجع السمة يحدد عائلة الخط المحددة من قبل السمة. لا يتحقق من توفر الخط ولا يحدد ملف الخط المستخدم نهائيًا بعد الاستبدال أو fallback الأحرف أثناء العرض. راجع [سلسلة اختيار الخط](/slides/ar/nodejs-java/font-selection-sequence/) و[استبدال الخط](/slides/ar/nodejs-java/font-substitution/) لتلك الخطوات المنفصلة.

## **نسخ أو تطبيق سمة**

تحل سير عمل الأسفل مشاكل مختلفة مرتبطة بالسمة.

### **تطبيق سمة خارجية على شرائح تعتمد الماستر**

استخدم [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/) عندما يكون لديك ملف سمة PowerPoint (`.thmx`) وتريد إعادة تنسيق كل شريحة تعتمد على ماستر معين. اختر الماستر من مجموعة [Presentation.getMasters](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/)، والتي تمثلها [MasterSlideCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/)، ومرّر مسار ملف السمة إلى الطريقة.

تنفذ الطريقة العمليات التالية:

1. تنشئ ماستر شريحة جديد بناءً على الماستر المحدد.  
1. تطبق السمة الخارجية على الماستر الجديد.  
1. تُعيّن الماستر الجديد لجميع الشرائح التي كانت تعتمد على الماستر المحدد.  
1. تُعيد كائن [MasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/) المُنشأ حديثاً.

المثال التالي يُطبق سمة خارجية على الشرائح التي تعتمد على الماستر الأول ويحفظ العرض:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    const selectedMaster = presentation.getMasters().get_Item(0);
    const themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");

    console.log("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

قد يتسبب سمة غير صالحة أو مُCorrupt أو غير مدعومة في رفع استثناء [PptxReadException](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pptxreadexception/). تحقق من صحة المسارات التي يقدمها المستخدمون، وتعامل مع فشل الوصول إلى نظام الملفات، واحفظ العرض فقط بعد تطبيق السمة بنجاح.

تُعيد فقط الشرائح التي كانت تعتمد على الماستر المحدد. الشرائح المرتبطة بماسترات أخرى تحتفظ بماستراتها وسيماتها الحالية. تُحل الألوان، الخطوط، الملء، الخطوط، الخلفيات، والتأثيرات الواعية بالسمة مقابل السمة الخارجية. قد تظل الألوان، الخطوط، الملء وغير ذلك من التنسيق الصريح كما هي. قد تتفوق التجاوزات على مستوى التخطيط أو الشريحة على القيم الموروثة من الماستر الجديد.

قد تشير السمة إلى خطوط غير موجودة في بيئة التشغيل. لضمان عرض وتصدير متسق، ثبّت الخطوط المطلوبة، وفرّها عبر [مصادر الخطوط المخصصة](/slides/ar/nodejs-java/custom-font/)، أو اضبط [استبدال الخط](/slides/ar/nodejs-java/font-substitution/).

هذه سير عمل مباشر على مستوى الماستر: تقبل الطريقة مسار ملف `.thmx` ولا تتطلب إنشاء تجاوزات سمة يدوية على مستوى الشريحة أو التخطيط.

### **تطبيق سمات خارجية مختلفة في عرض متعدد ماسترات**

عندما لا يُعرف الماستر المناسب مسبقاً، احصل عليه من شريحة تمثيلية عبر [Slide.getLayoutSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/) و[LayoutSlide.getMasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslide/). احفظ مراجع الماسترات الأصلية قبل تطبيق أي سمات لأن كل استدعاء يُنشئ ماستر آخر في العرض.

المثال التالي يستخدم شرائح من قسمين لتحديد ماستراتهما ويطبق سمة خارجية مختلفة على كل مجموعة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        console.log("The presentation does not contain the expected representative slides.");
    } else {
        const firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        const secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() === secondGroupMaster.getSlideId()) {
            console.log("The representative slides use the same master.");
        } else {
            const firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            const secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            console.log("First themed master: " + firstThemedMaster.getName());
            console.log("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", aspose.slides.SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

الاستدعاء الأول يؤثر فقط على الشرائح التي تعتمد على `firstGroupMaster`، والاستدعاء الثاني يؤثر فقط على الشرائح التي تعتمد على `secondGroupMaster`. الشرائح التابعة لأي ماستر آخر لا تُعيد تنسيق.

### **الحفاظ على سمة المصدر عند نقل الشرائح**

إذا رغبت في نقل شريحة إلى عرض آخر مع الحفاظ على تصميمها الأصلي، انسخ الماستر المصدر إلى العرض الهدف عبر [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/)، ثم انسخ الشريحة عبر [SlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidecollection/) مع الماستر المستنسخ. هذا ينقل الماستر وتخطيطاته والسمة المرتبطة به معاً.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceSlide = source.getSlides().get_Item(0);

        const clonedMaster = target.getMasters().addClone(sourceSlide.getLayoutSlide().getMasterSlide());

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

هذا هو سير العمل المفضَّل عندما يجب أن تظهر الشريحة المصدرية نفسها في الوجهة. مجرد نسخ المحتوى إلى ماستر غير مرتبط قد يغيّر الألوان، الخطوط، الخلفيات، والتأثيرات التي تُقَدَّم بواسطة السمة.

### **تطبيق قيم السمة على شريحة موجودة**

إذا كان على الشريحة الهدف البقاء على الماستر والتخطيط الحاليين، ابدء تجاوزًا على مستوى الشريحة من السمة المصدر. تنسخ الطرق [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/)، [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/)، و[OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) المكونات الثلاثة الرئيسية للسمة إلى التجاوز.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceTheme = source.getMasterTheme();
        const targetSlide = target.getSlides().get_Item(0);

        const overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(sourceTheme.getColorScheme());
        overrideTheme.initFontSchemeFrom(sourceTheme.getFontScheme());
        overrideTheme.initFormatSchemeFrom(sourceTheme.getFormatScheme());

        target.save("theme-applied-to-slide.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

هذا يغيّر السمة المستخدمة لتلك الشريحة دون تغيير السمة الموروثة من باقي الشرائح. لإزالة التجاوز المحلي والعودة إلى القيم الموروثة، استدعِ [OverrideTheme.clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/).

### **تطبيق تجاوز سمة على تخطيط**

تجاوز على مستوى التخطيط يُطبق على الشرائح التي تستخدم ذلك التخطيط، ما لم تُحدد شريحة معينة تجاوزًا خاصًا بها. يمكن استخدام نفس طرق التهيئة عبر [LayoutSlideThemeManager](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslidethememanager/):

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceTheme = source.getMasterTheme();
        const targetSlide = target.getSlides().get_Item(0);

        const overrideTheme = targetSlide.getLayoutSlide().getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(sourceTheme.getColorScheme());
        overrideTheme.initFontSchemeFrom(sourceTheme.getFontScheme());
        overrideTheme.initFormatSchemeFrom(sourceTheme.getFormatScheme());

        target.save("theme-applied-to-layout.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

استخدم سمة على مستوى الماستر أو العرض عندما يجب أن تشترك العديد من التخطيطات والشرائح في نفس التصميم الأساسي، واستخدم تجاوز التخطيط عندما يحتاج عائلة تخطيط واحدة إلى تنسيق مختلف، واستخدم تجاوز الشريحة فقط للانحرافات الحقيقية. تجعل التجاوزات المفرطة على مستوى الشريحة تغييرات السمة العالمية المستقبلية أصعب في التنبؤ.

<!-- visual-explanation:presentation-theme:start -->
[![A master theme feeds two layouts; a layout override affects its slides except a slide with a more local override.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*تجاوز التخطيط يُطبق على الشرائح التي تستخدم ذلك التخطيط ما لم تُوفر الشريحة تجاوزًا محليًا أكثر. قيم السمة تُتبع مخططها المحلول؛ الكائنات المُنسَّقة صراحةً قد تحتفظ بمظهرها المحلي. حافظ على التجاوزات ضيقة بحسب استثناء التصميم المقصود.*
<!-- visual-explanation:presentation-theme:end -->

## **تحديث أنماط خلفية السمة**

تُخزن ملء الخلفيات في السمة عبر [FormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/). يمكن لـ PowerPoint عرض خيارات خلفية أكثر في واجهته مقارنةً بعدد تعريفات الملء المخزنة فعليًا في هذه المجموعة لأن الواجهة يمكنها دمج ملء السمة مع ألوان السمة ومراجع الأنماط الأخرى.

![معرض أنماط خلفية PowerPoint لسمة عرض](presentation-design_8.png)

قبل استخدام نمط خلفية، افحص المجموعة المخزنة و[Background.getStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/). يشير فهرس النمط `0` إلى عدم وجود ملء سمة؛ القيم الموجبة هي مراجع أسلوب خلفية سمة. هذا يختلف عن فهرسة مجموعة JavaScript مباشرةً حيث يعني `0` أول عنصر مخزن. لا تفترض أن كل عرض يحتوي على نفس عدد أنماط ملء الخلفية.

المثال التالي يُبلغ عن عدد ملء الخلفية المتاح، يُعيّن مرجع خلفية سمة للماستر الأول، ويحفظ العرض:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    console.log("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() === 0) {
        throw new Error("The presentation theme does not contain background fill styles.");
    }

    const masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(java.newByte(aspose.slides.BackgroundType.Themed));
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

النتيجة المرئية تعتمد على مدخل سمة الخلفية الذي يُشير إليه الماستر وأي تجاوزات خلفية على مستوى التخطيط أو الشريحة. إذا استخدمت شريحة خلفيتها الخاصة، قد لا يغيّر تغيير خلفية الماستر تلك الشريحة. استخدم [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/) عندما تحتاج إلى معرفة الخلفية النهائية بعد تطبيق الوراثة.

{{% alert color="warning" title="Warning" %}}
لا تعامل فهرس النمط كفهرس مجموعة يبدأ من الصفر. كما تجنّب الترميز الصلب لرقم نمط من ملف واحد والافتراض أنه سيظهر بنفس الشكل في ملف آخر؛ تعريفات أنماط السمة خاصة بالعرض.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
للتنسيق المباشر للخلفية ووراثة الخلفية، راجع [Presentation Background](/slides/ar/nodejs-java/presentation-background/).
{{% /alert %}}

## **تحديث تأثيرات السمة**

يحتوي مخطط صيغ السمة على مجموعات منفصلة للملء، الخط، وتأثيرات النمط تُعرض عبر [FormatScheme.getFillStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/)، [FormatScheme.getLineStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/)، و[FormatScheme.getEffectStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/). غالباً ما تحتوي سمات Office على ثلاثة مداخل نمط رئيسية تمثل بصرياً تنسيقًا خفيفاً ومتوسَّطاً وشديداً، لكن يجب على الكود فحص كل مجموعة بدلاً من افتراض عدد ثابت.

![تأثيرات سمة خفيفة، متوسطة، وشديدة مطبقة على نفس الشكل](presentation-design_10.png)

عند الوصول إلى هذه المجموعات في JavaScript، يكون فهرس المجموعة صفرياً: الفهرس `0` هو أول نمط مخزن والفهرس `2` هو الثالث. فهارس مراجع نمط الشكل مفهوم منفصل يُعرض عبر [ShapeStyle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/). تعديل نمط سمة يؤثر على الأشكال التي تشير إلى ذلك النمط؛ الأشكال ذات التنسيق المباشر قد تظل دون تغيير.

المثال التالي يتحقق من وجود مداخل النمط المطلوبة، يغيّر النمط الخط الأول، يغيّر نمط الملء الثالث، يفعّل ظلًا خارجيًا في نمط التأثير الثالث، ويحفظ النتيجة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("Subtle_Moderate_Intense.pptx");
try {
    const formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new Error("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));
    formatScheme.getFillStyles().get_Item(2).setFillType(java.newByte(aspose.slides.FillType.Solid));
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 34, 139, 34));
    const effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10);

    presentation.save("theme-effects.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

للأشكال التي تشير إلى هذه الفتحات، يصبح أول نمط خط سمة أحمر، ويصبح ثالث نمط ملء سمة أخضر غابي صلب، ويضيف النمط التأثير الثالث ظلًا خارجيًا بارتفاع 10 نقاط. لا يزال النتيجة البصرية الدقيقة تعتمد على الفتحات التي يشير إليها كل شكل وما إذا كان التنسيق المباشر يتجاوز السمة.

![أنماط تأثير السمة بعد تغيير الخط والملء وإعدادات الظل](presentation-design_11.png)

## **اختيار أنماط ملء الخط للسمة لشكل**

يمكن للشكل اختيار الملء والحدود بشكل مستقل عبر [ShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setFillStyleIndex) و[ShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setLineStyleIndex). لكل طريقة، الفهرس `1` يختار أول مدخل في مجموعة السمة المقابلة (`get_Item(0)`)، والفهرس `2` يختار الثاني (`get_Item(1)`).

المثال التالي يُعدّ نمطين للملء (ذهب وأزرق سماوي) ونمطين للخط (أزرق غامق 6 نقطة وأحمر غامق 12 نقطة) في السمة الافتراضية لعرض جديد. يحفظ الشريحة في ثلاث مراحل لتتمكن من مقارنة النتائج في PowerPoint.

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const styles = presentation.getMasterTheme().getFormatScheme();

    const goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    goldFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 255, 215, 0));
    const blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    blueFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 135, 206, 235));

    const thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    thinLine.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 0, 0, 139));
    thinLine.setWidth(6);
    const thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    thickLine.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 139, 0, 0));
    thickLine.setWidth(12);

    const shapes = presentation.getSlides().get_Item(0).getShapes();
    const left = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 205, 200, 130);
    const right = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex(java.newShort(1));
    right.getShapeStyle().setFillStyleIndex(java.newShort(2));
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", aspose.slides.SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", aspose.slides.SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 46, 139, 87));
    presentation.save("03-theme-changed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| **الأنماط الأولية** | **تغيير الإطار الأيمن** | **تحرير أول ملء سمة** |
|:---:|:---:|:---:|
| ![مستطيلات ذهبية وزرقاء سماوية مع حدود رقيقة أزرق غامق متطابقة](theme-style-initial.png) | ![المستطيل الأزرق السماوي الآن له حد أحمر غامق سميك](theme-style-line-changed.png) | ![المستطيل الأيسر الآن أخضر والحدود لا تزال دون تغيير](theme-style-fill-changed.png) |

تغيير نمط الخط يغيّر فقط حد المستطيل الأيمن. تحرير أول ملء سمة يحدّث كل شكل يستخدمه. هنا، يتحول المستطيل الأيسر فقط إلى اللون الأخضر.

على شكل موجود، يمكن للون ملء محلي أو لون خط أو عرض خط محلي أن يتجاوز ذلك الجزء من نمط السمة. إذا لم يُظهر تغيير فهرس النمط أي تأثير مرئي، افحص [التنسيق المباشر](/slides/ar/nodejs-java/shape-formatting/) للشكل.

## **تحديد ما إذا كان الملء الصلب الفعلي يستخدم لون سمة**

يمكن أن يُخزن الملء مباشرة على كائن أو يُورّث من فقرة أو تخطيط أو ماستر أو نمط سمة أو مستوى تنسيق آخر. استدعِ [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/) لحل تلك الشجرة إلى لقطة ثابتة للملء الفعلي. افحص أولاً قيمة `getFillType`. فقط عندما تكون `FillType.Solid` يجب قراءة خصائص الملء الصلب.

للملء الصلب، تُعيد `getSolidFillColor` القيمة RGB النهائية بعد الوراثة، بحث السمة، وتطبيق تحولات اللون. تُعيد طريقة `getSolidFillSchemeColor` الفتحة المنطقية من [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) المقابلة، مثل `Text1` أو `Accent6`. قيمة `SchemeColor.NotDefined` تعني أن الملء الصلب الفعلي ليس مبنياً على لون مخطط. في سير عمل حيث تكون الملء إما ألوان سمة أو ألوان RGB مباشرة، تحدد هذه القيمة ملء RGB مباشر.

لا تستخدم قيمة [ColorFormat.getSchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorformat/) المحلية وحدها لتصنيف ملء. على سبيل المثال، قد لا يحتوي جزء نص على لون مخطط معرف محلياً، لذا تكون قيمته المحلية `NotDefined`، بينما يرث الملء الفعلي لون سمة ويحل إلى `Text1` أو `Accent6`. بالمقابل، تُظهر `getSolidFillSchemeColor` أي فتحة سمة منطقية أنتجت اللون الفعلي، لكنها لا تُظهر ما إذا كانت تلك الفتحة جاءت من الكائن أو الفقرة أو التخطيط أو الماستر أو مستوى آخر.

المثال التالي يحمل عرضاً، يراجَع كل ملء شكل وملء جزء نص، يطبع كل قيمة RGB نهائية والفتحة المخططية المرتبطة، ويُعلِّم الملء الصلب الذي لن يتتبّع تغييرات ألوان السمة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

function toHexColor(color) {
    const red = color.getRed().toString(16).padStart(2, "0");
    const green = color.getGreen().toString(16).padStart(2, "0");
    const blue = color.getBlue().toString(16).padStart(2, "0");
    return `#${red}${green}${blue}`.toUpperCase();
}

function auditFill(objectName, localFill) {
    const effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() !== aspose.slides.FillType.Solid) {
        console.log(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    const rgb = effectiveFill.getSolidFillColor();
    const effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    const localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    console.log(objectName + ": RGB = " + toHexColor(rgb));
    console.log(objectName + ": local scheme = " + localSchemeColor + ", effective scheme = " + effectiveSchemeColor);

    if (effectiveSchemeColor === aspose.slides.SchemeColor.NotDefined) {
        console.log(objectName + ": direct RGB or another non-scheme fill; audit as theme-independent.");
    } else {
        console.log(objectName + ": theme-dependent through " + effectiveSchemeColor + ".");
    }
}

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const slideCount = presentation.getSlides().size();
    for (let slideIndex = 0; slideIndex < slideCount; slideIndex++) {
        const slide = presentation.getSlides().get_Item(slideIndex);

        const shapeCount = slide.getShapes().size();
        for (let shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++) {
            const shape = slide.getShapes().get_Item(shapeIndex);
            const shapeName = "Slide " + (slideIndex + 1) + ", shape " + (shapeIndex + 1);
            auditFill(shapeName, shape.getFillFormat());

            if (java.instanceOf(shape, "com.aspose.slides.IAutoShape")) {
                const paragraphCount = shape.getTextFrame().getParagraphs().getCount();
                for (let paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++) {
                    const paragraph = shape.getTextFrame().getParagraphs().get_Item(paragraphIndex);

                    const portionCount = paragraph.getPortions().getCount();
                    for (let portionIndex = 0; portionIndex < portionCount; portionIndex++) {
                        const portion = paragraph.getPortions().get_Item(portionIndex);
                        const portionName = shapeName + ", paragraph " + (paragraphIndex + 1) + ", portion " + (portionIndex + 1);
                        auditFill(portionName, portion.getPortionFormat().getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

الفرع `NotDefined` يُوفر قائمة تدقيق للملء الصلب التي لن تستجيب لتغييرات فتحة لون السمة. راجع تلك الكائنات عندما يجب أن يتبع العرض لوحة ألوان علامة تجارية جديدة. لا يزال قيمة RGB المُبلَّغ عنها تُظهر المظهر الحالي، بينما تُوضح قيمة المخطط ما إذا كان هذا المظهر مرتبطاً بالسمة.

كائنات الصيغة الفعالة هي لقطات. بعد تغيير سمة العرض أو تجاوز سمة أو أي تنسيق مورّث، استدعِ `getEffective` مرة أخرى واقرأ كائن ملء فعلي جديد قبل المقارنة أو الإبلاغ عن الألوان.

## **قراءة قيم السمة الفعالة**

تُخبرك كائنات السمة الخام بما هو معرّف في مستوى معين. تُظهر القيم الفعالة ما يستخدمه الشكل أو الشريحة فعلياً بعد حل الوراثة والتجاوزات المحلية. للشريحة، استدعِ [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/). للخلفية، استخدم [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/)، وللملء استخدم [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/).

المثال التالي يقرأ السمة الفعالة، الخلفية، والملء الأول للشكل من شريحة:

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const slide = presentation.getSlides().get_Item(0);

    const effectiveTheme = slide.getThemeManager().createThemeEffective();
    const effectiveBackground = slide.getBackground().getEffective();

    console.log("Effective major Latin font: " + effectiveTheme.getFontScheme().getMajor().getLatinFont().getFontName());
    console.log("Effective minor Latin font: " + effectiveTheme.getFontScheme().getMinor().getLatinFont().getFontName());
    console.log("Effective background fill type: " + effectiveBackground.getFillFormat().getFillType());

    if (slide.getShapes().size() > 0) {
        const effectiveFill = slide.getShapes().get_Item(0).getFillFormat().getEffective();
        console.log("First shape effective fill type: " + effectiveFill.getFillType());
        if (effectiveFill.getFillType() === aspose.slides.FillType.Solid) {
            console.log("First shape effective fill color: " + effectiveFill.getSolidFillColor());
        }
    }
} finally {
    presentation.dispose();
}
```

استخدم البيانات الفعالة لتشخيص العرض، التحقق من الصحة، وإجراء المقارنات. إذا فحصت فقط [Presentation.getMasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasterTheme)، قد تفوتك تجاوزات الماستر أو التخطيط أو الشريحة أو الشكل التي تغير المظهر النهائي.

## **الأسئلة المتكررة**

**هل تطبيق سمة خارجية يؤثر على كل شريحة في العرض؟**

لا. [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/) يعيد تعيين الشرائط التي تعتمد فقط على الماستر المختار. الشرائح التي تستخدم ماسترات أخرى تحتفظ بسيماتها الحالية.

**هل يمكنني تطبيق سمة على شريحة واحدة دون تغيير الماستر؟**

نعم. استخدم [SlideThemeManager](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidethememanager/) الخاص بالشريحة وابدأ سمة التجاوز الخاصة به. يبقى التغيير محليًا لتلك الشريحة؛ تستمر الشرائح الأخرى في وراثة السمة الحالية.

**ما هي الطريقة الأكثر أمانًا لنقل سمة من عرض إلى آخر؟**

عند نقل شريحة والحفاظ على مظهرها الأصلي، انسخ الماستر المصدر إلى الوجهة واستخدم [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) و[SlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidecollection/) لنسخ الشريحة مع ذلك الماستر. يبقي هذا الماستر، التخطيطات، والسمة معًا.

**كيف يمكنني رؤية القيم الفعالة بعد الوراثة والتجاوزات؟**

استخدم [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/) لسمة شريحة أو تخطيط، واستخدم طرق البيانات الفعالة المقابلة لكائنات الصيغة مثل [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/) و[FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/). تُعيد هذه الواجهات القيم المحلولة بعد تطبيق الوراثة والتجاوزات.