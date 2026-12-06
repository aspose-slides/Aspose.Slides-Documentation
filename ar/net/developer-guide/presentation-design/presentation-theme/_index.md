---
title: إدارة سمات العروض التقديمية في .NET
linktitle: سمة العرض
type: docs
weight: 10
url: /ar/net/presentation-theme/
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
- .NET
- C#
- Aspose.Slides
description: "تحكم في سمات العروض التقديمية باستخدام Aspose.Slides لـ .NET لإنشاء وتخصيص وتحويل ملفات PowerPoint مع الحفاظ على هوية العلامة التجارية المتسقة."
---
## **المقدمة**

يمثل سمة العرض مجموعة منسقة من الألوان والخطوط وأنماط الخلفية والملء والخطوط والتأثيرات. تشير الكائنات المتوافقة مع السمة إلى هذه التعريفات المشتركة بدلاً من تخزين كل خاصية بصرية كقيمة ثابتة، وبالتالي يمكن لتغيير السمة تحديث العديد من الكائنات دفعة واحدة.

في Aspose.Slides، تتوفر سمة مستوى العرض من خلال الخاصية [Presentation.MasterTheme](https://reference.aspose.com/slides/net/aspose.slides/presentation/mastertheme/). يمكن للعرض أيضًا أن يحتوي على تجاوزات سمة في مستويات أدنى. يمكن للماستر أن يتجاوز سمة العرض عبر [MasterThemeManager.OverrideTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/masterthememanager/overridetheme/)، ويمكن للتخطيط أن يتجاوز سمة الموروثة عبر [BaseOverrideThemeManager.OverrideTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/overridetheme/)، ويمكن للشريحة الفردية أن تفعل الشيء نفسه. عمليًا، تُحل السمة الفعّالة لشريحة ما من خلال سلسلة الوراثة هذه: سمة العرض، تجاوز الماستر، تجاوز التخطيط، وتجاوز الشريحة.

![مكونات السمة: الألوان، الخطوط، أنماط الخلفية، والتأثيرات](theme-constituents.png)

تُظهر الأقسام أدناه أكثر سير عمل السمة شيوعًا: فحص السمة، تغيير الألوان والخطوط، نسخ أو تطبيق سمة، تحديث أنماط الخلفية والتأثير، وقراءة القيم الفعّالة بعد حل الوراثة والتجاوزات.

## **فحص سمة**

الكائن [MasterTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/) يكشف عن سمة العرض’s [ColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/colorscheme/)، [FontScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/fontscheme/)، و[FormatScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/formatscheme/). يكون فحص هذه التجمعات قبل تعديلها مفيدًا بشكل خاص عندما يأتي العرض من مصدر خارجي لأن عدد ومحتوى مداخل الأنماط قد يختلف.

المثال التالي يقرأ خصائص السمة الرئيسية ويُبلغ عن عدد أنماط الخلفية والملء والخط والتأثير المخزنة في السمة:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var theme = presentation.MasterTheme;

Console.WriteLine($"Theme name: {theme.Name}");
Console.WriteLine($"Accent 1: {theme.ColorScheme.Accent1.Color}");
Console.WriteLine($"Major Latin font: {theme.FontScheme.Major.LatinFont.FontName}");
Console.WriteLine($"Minor Latin font: {theme.FontScheme.Minor.LatinFont.FontName}");
Console.WriteLine($"Background fill styles: {theme.FormatScheme.BackgroundFillStyles.Count}");
Console.WriteLine($"Fill styles: {theme.FormatScheme.FillStyles.Count}");
Console.WriteLine($"Line styles: {theme.FormatScheme.LineStyles.Count}");
Console.WriteLine($"Effect styles: {theme.FormatScheme.EffectStyles.Count}");
```

إذا كان الملف يستخدم عدة ماسترات، لا تُفترض أن كل شريحة لديها نفس السمة الفعّالة. افحص الماستر المرتبط بالشريحة، واستخدم سير عمل السمة الفعّالة الموضح لاحقًا في هذه المقالة عندما قد تكون هناك تجاوزات تخطيط أو شريحة.

### **الحصول على أنماط الملء والخط الفعّالة للون محدد**

لمقارنة أنماط السمة دون تطبيقها على الأشكال، استدعِ [CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/) على مدير سمة الشريحة. استخدم [FormatScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeeffectivedata/formatscheme/) للسمة الناتجة لاستدعاء [GetFillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/iformatschemeeffectivedata/getfillstyles/) و[GetLineStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/iformatschemeeffectivedata/getlinestyles/).

كلا الطريقتين تستخدمان `styleColor` لحل الألوان التي تعتمد على القيمة المُزودة. يمكن للسمة أن تُطبق تحولات لإنتاج درجات أفتح أو أغمق. الألوان الثابتة يمكن أن تظل دون تغيير.

المثال التالي يقارن أنماط الملء والخط لسمة العرض الافتراضية الجديدة باستخدام الأحمر والأزرق.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var theme = slide.ThemeManager.CreateThemeEffective();
var scheme = theme.FormatScheme;

foreach (var styleColor in new[] { Color.Red, Color.Blue })
{
    Console.WriteLine($"Style color: {styleColor.Name}");

    foreach (var fill in scheme.GetFillStyles(styleColor))
    {
        Console.WriteLine($"Fill type: {fill.FillType}");

        if (fill.FillType == FillType.Solid)
            Console.WriteLine($"  Color: {fill.SolidFillColor}");
        else if (fill.FillType == FillType.Gradient)
        {
            foreach (var stop in fill.GradientFormat.GradientStops)
                Console.WriteLine($"  Gradient stop color: {stop.Color}");
        }
    }

    foreach (var line in scheme.GetLineStyles(styleColor))
    {
        var fill = line.FillFormat;
        Console.WriteLine($"Line width: {line.Width} pt, fill type: {fill.FillType}");

        if (fill.FillType == FillType.Solid)
            Console.WriteLine($"  Color: {fill.SolidFillColor}");
        else if (fill.FillType == FillType.Gradient)
        {
            foreach (var stop in fill.GradientFormat.GradientStops)
                Console.WriteLine($"  Gradient stop color: {stop.Color}");
        }
    }
}
```

في السمة الافتراضية، التحويل من الأحمر إلى الأزرق يغيّر ألوان الملء الصلبة، ألوان توقف التدرج، وألوان الخط. تبقى سماكات الخط ثابتة عند 0.75 و2 و3 نقاط. قد تُنتج سمات أخرى نتائج مختلفة.

هذه الطرق تفحص أنماط السمة الفعّالة دون تغيير السمة أو تعيين أنماط للأشكال. يمكن للتنسيق المحلي أن يتجاوز تلك الأنماط. لفحص المظهر النهائي لشكل، راجع [Shape Effective Properties](/slides/ar/net/shape-effective-properties/).

## **تغيير ألوان السمة**

الملء، الخط، والنص المتوافق مع السمة يمكن أن يشير إلى لون منطقي من تعداد [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/). عندما تُغيّر الإدخال المقابل في [IColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/icolorscheme/)، تُحل جميع الكائنات التي لا تزال تشير إلى ذلك اللون السُمِّي ضد القيمة الجديدة. الكائنات التي تستخدم لون RGB مباشر لا تتأثر بتحديث لون السمة.

المثال المتكامل التالي ينشئ شكلاً يستخدم `Accent4`، يغيّر لون السمة `Accent4` إلى أحمر، يحفظ العرض، يعيد فتحه، ويطبع لون الملء الفعّالي:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, 100, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;

presentation.MasterTheme.ColorScheme.Accent4.Color = Color.Red;
presentation.Save("theme-color.pptx", SaveFormat.Pptx);

using var savedPresentation = new Presentation("theme-color.pptx");
var savedSlide = savedPresentation.Slides[0];
var savedShape = savedSlide.Shapes[0];
var effectiveFill = savedShape.FillFormat.GetEffective();
Console.WriteLine($"Effective fill color: {effectiveFill.SolidFillColor}");
```

لأن المستطيل لا يزال مرتبطًا بـ `Accent4`، يصبح لونه المرئي أحمر بعد تغيير السمة. إذا استبدلت لون المخطط بلون مباشر على الشكل، فإن التغييرات اللاحقة على `Accent4` لن تؤثر على ذلك الملء.

### **استخدام الألوان من اللوحة الإضافية**

يستخرج PowerPoint تدرجات أفتح وأغمق من لون السمة بتطبيق تحولات لونية. تُظهر Aspose.Slides هذه التحولات عبر [ColorTransformOperation](https://reference.aspose.com/slides/net/aspose.slides/colortransformoperation/).

![الألوان الرئيسية للسمة والألوان الأفتح والأغمق المولدة من اللوحة الإضافية](additional-palette-colors.png)

**1** - ألوان السمة الرئيسية.

**2** - تدرجات أفتح وأغمق مُنتجة من ألوان السمة الرئيسية.

المثال التالي ينشئ ستة مستطيلات تستند إلى `Accent4`، يطبّق تحولات الإضاءة على خمسة منها، ويحفظ النتيجة:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape1 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, 50, 50);
shape1.FillFormat.FillType = FillType.Solid;
shape1.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;

var shape2 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 70, 50, 50);
shape2.FillFormat.FillType = FillType.Solid;
shape2.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape2.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.2f);
shape2.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.AddLuminance, 0.8f);

var shape3 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 130, 50, 50);
shape3.FillFormat.FillType = FillType.Solid;
shape3.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape3.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.4f);
shape3.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.AddLuminance, 0.6f);

var shape4 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 190, 50, 50);
shape4.FillFormat.FillType = FillType.Solid;
shape4.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape4.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.6f);
shape4.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.AddLuminance, 0.4f);

var shape5 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 250, 50, 50);
shape5.FillFormat.FillType = FillType.Solid;
shape5.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape5.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.75f);

var shape6 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 310, 50, 50);
shape6.FillFormat.FillType = FillType.Solid;
shape6.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape6.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.5f);

presentation.Save("theme-color-palette.pptx", SaveFormat.Pptx);
```

هذه المتغيرات تبقى مستندة إلى لون السمة. إذا تغيّر `Accent4` لاحقًا، تُعاد حساب الألوان المُحوَّلة من القيمة الجديدة لـ `Accent4`.

### **تعيين قيم `SchemeColor` إلى فواصل `IColorScheme`**

يستخدم تعداد [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/) القيم `Text1` و`Background1` و`Text2` و`Background2`، بينما يُظهر [IColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/icolorscheme/) نفس فواصل السمة كـ `Dark1` و`Light1` و`Dark2` و`Light2`. التعيين ثابت:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

هذه أسماء بديلة لنفس فواصل السمة؛ ليست قيمًا تُحوَّل ديناميكيًا من شكل إلى آخر.

## **تغيير خطوط السمة**

يتضمن مخطط خطوط السمة مجموعة خطوط رئيسية للعناوين ومجموعة خطوط فرعية للنص الأساسي. تُظهر الخصائص [FontScheme.Major](https://reference.aspose.com/slides/net/aspose.slides.theme/fontscheme/major/) و[FontScheme.Minor](https://reference.aspose.com/slides/net/aspose.slides.theme/fontscheme/minor/) تلك المجموعات.

يمكن استخدام معرفات خطوط سمة متوافقة مع PowerPoint في تنسيق النص:

* `+mn-lt` - خط النص الأساسي اللاتيني (Minor Latin Font)
* `+mj-lt` - خط العنوان اللاتيني (Major Latin Font)
* `+mn-ea` - خط النص الأساسي الآسيوي الشرقي (Minor East Asian Font)
* `+mj-ea` - خط العنوان الآسيوي الشرقي (Major East Asian Font)
* `+mn-cs` - خط النص الأساسي للكتابة المعقدة (Minor Complex Script Font)
* `+mj-cs` - خط العنوان للكتابة المعقدة (Major Complex Script Font)

المثال التالي ينشئ عنوانًا واحدًا يستخدم خط السمة اللاتيني الرئيسي وخطًا أساسيًا يستخدم الخط اللاتيني الفرعي. ثم يغيّر خطوط السمة ويحفظ النتيجة:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var heading = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 40, 40, 500, 60);
heading.TextFrame.Text = "Theme heading";
heading.TextFrame.Paragraphs[0].Portions[0].PortionFormat.LatinFont = new FontData("+mj-lt");

var body = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 40, 120, 500, 60);
body.TextFrame.Text = "Theme body text";
body.TextFrame.Paragraphs[0].Portions[0].PortionFormat.LatinFont = new FontData("+mn-lt");

presentation.MasterTheme.FontScheme.Major.LatinFont = new FontData("Aptos Display");
presentation.MasterTheme.FontScheme.Minor.LatinFont = new FontData("Arial");

presentation.Save("theme-fonts.pptx", SaveFormat.Pptx);
```

العنوان يتبع الخط الرئيسي والنص الأساسي يتبع الخط الفرعي. النص الذي يحتوي على اسم خط صريح بدلاً من معرف سمة لن يتبدل تلقائيًا عندما تتغيّر مخططات خطوط السمة.

يمكن لمجموعات الخطوط الرئيسية والفرعية أيضًا أن تحتوي على تعيينات خطوط لأنظمة كتابة فردية، مثل السيريلية والعربية واليابانية والجورجية والثاانا. لفحص هذه التعيينات أو إضافتها أو استبدالها أو إزالتها، راجع [Script-Specific Theme Fonts](/slides/ar/net/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
لمزيد من المعلومات حول خطوط العرض، راجع [PowerPoint Fonts](/slides/ar/net/powerpoint-fonts/).
{{% /alert %}}

### **حل مراجع خطوط السمة**

عند فحص النص، قد يحتوي [IFontData.FontName](https://reference.aspose.com/slides/net/aspose.slides/ifontdata/fontname/) على إشارة سمة مثل `+mn-lt` بدلًا من اسم عائلة الخط. استدعِ [IFontData.GetFontName](https://reference.aspose.com/slides/net/aspose.slides/ifontdata/getfontname/) مع [IThemeEffectiveData](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeeffectivedata/) المناسب لحل تلك الإشارة. تُحدد البادئات `+mj` و`+mn` مجموعات الخطوط الرئيسة والفرعية؛ وتحدد اللواحق `-lt` و`-ea` و`-cs` خطوط اللاتينية والآسيوية الشرقية والكتابة المعقدة على التوالي.

احصل على السمة الفعّالة عبر [IThemeable.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeable/createthemeeffective/) على الكائن الذي تُطبق سمة عليه النص المفحوص. للنص العادي على شريحة، استخدم `slide.CreateThemeEffective()` بحيث يتضمن السياق السمة الموروثة لتلك الشريحة وتجاوزاتها المحلية. عند فحص تخطيط أو ماستر نفسه، استخدم سمةه الفعّالة. لا تُفترض أن سمة الماستر الأول تنطبق على كل شريحة.

المثال التالي ينشئ جزء نص يُشير صراحةً إلى الخط اللاتيني الفرعي. يهيئ مخطط خطوط شريحة عبر [IOverrideTheme.InitFontSchemeFromInherited](https://reference.aspose.com/slides/net/aspose.slides.theme/ioverridetheme/initfontschemefrominherited/) ويضبط عائلات الخطوط اللاتينية الرئيسة والفرعية إلى `Arial` و`Calibri`، مما يجعل النتيجة قابلة لإعادة الإنتاج دون ملف إدخال.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var theme = slide.ThemeManager.OverrideTheme;
theme.InitFontSchemeFromInherited();
theme.FontScheme.Major.LatinFont = new FontData("Arial");
theme.FontScheme.Minor.LatinFont = new FontData("Calibri");

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 60);
shape.TextFrame.Text = "Text using the minor theme font";

var portion = shape.TextFrame.Paragraphs[0].Portions[0];
portion.PortionFormat.LatinFont = new FontData("+mn-lt");

var font = portion.PortionFormat.LatinFont;
var effectiveTheme = slide.CreateThemeEffective();
Console.WriteLine($"{font.FontName} -> {font.GetFontName(effectiveTheme)}");

var explicitFont = new FontData("Verdana");
Console.WriteLine($"{explicitFont.FontName} -> {explicitFont.GetFontName(effectiveTheme)}");
```

الناتج هو `+mn-lt -> Calibri` متبوعًا بـ `Verdana -> Verdana`. تبقى الإشارة المخزنة دون تغيير، بينما يُعاد إرجاع اسم العائلة الصريح كما هو. إذا كان الجزء يستخدم `+mj-lt`، لكان قد حُل إلى `Arial` في هذه السمة.

حل إشارة السمة يُحدِّد عائلة الخط التي حددتها السمة. لا يتحقق من توفر الخط أو يحدد ملف الخط الفعلي المستخدم بعد الاستبدال أو اللجوء إلى خط بديل أثناء العرض. راجع [Font Selection Sequence](/slides/ar/net/font-selection-sequence/) و[Font Substitution](/slides/ar/net/font-substitution/) لتلك الخطوات المنفصلة.

## **نسخ أو تطبيق سمة**

تحل سير عمل الأسفل مشاكل مختلفة متعلقة بالسمة.

### **تطبيق سمة خارجية على شرائح تعتمد على ماستر**

استخدم [IMasterSlide.ApplyExternalThemeToDependingSlides](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/applyexternalthemetodependingslides/) عندما يكون لديك ملف سمة PowerPoint (`.thmx`) وتريد إعادة تنسيق كل شريحة تعتمد على ماستر معين. اختر الماستر من مجموعة [Presentation.Masters](https://reference.aspose.com/slides/net/aspose.slides/presentation/masters/) التي تُطبق [IMasterSlideCollection](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/)، ومرّر مسار ملف السمة إلى الطريقة.

تنفّذ الطريقة العمليات التالية:

1. تنشئ ماستر شريحة جديد بناءً على الماستر المحدد.
1. تُطبق السمة الخارجية على الماستر الجديد.
1. تُعيّن الماستر الجديد لجميع الشرائح التي كانت تعتمد على الماستر المحدد مسبقًا.
1. تُعيد ماستر الشريحة الجديد [IMasterSlide](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/).

المثال التالي يُطبق سمة خارجية على الشرائح التي تعتمد على الماستر الأول، يحفظ العرض، ويعيد فتح النتيجة:

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");
var selectedMaster = presentation.Masters[0];

var themedMaster = selectedMaster.ApplyExternalThemeToDependingSlides("corporate-theme.thmx");
Console.WriteLine($"Created master: {themedMaster.Name}");

presentation.Save("presentation-with-external-theme.pptx", SaveFormat.Pptx);
```

قد يتسبب سمة غير صالحة أو تالفة أو غير مدعومة في رفع استثناء [PptxException](https://reference.aspose.com/slides/net/aspose.slides/pptxexception/) أو أحد الفئات الفرعية المتعلقة بالتنسيق. تحقق من صحة المسارات التي يقدمها المستخدمون، وتعامل مع فشل الوصول إلى نظام الملفات، واحفظ العرض فقط بعد تطبيق السمة بنجاح.

يُعاد تعيين الشرائح التي كانت تعتمد على الماستر المحدد فقط. تحتفظ الشرائح المرتبطة بماسترات أخرى بماستراتها الحالية وسياقها السمة. تُحل الألوان، الخطوط، الملء، الخطوط، الخلفيات، والتأثيرات المتوافقة مع السمة مقابل السمة الخارجية. قد تظل الألوان، الخطوط، الملء، وتنسيق آخر مخصصًة غير متغيّرة. يمكن لتجاوزات مستوى التخطيط أو الشريحة أن تتفوّق أيضًا على القيم الموروثة من الماستر الجديد.

قد تُشير السمة إلى خطوط غير متوفرة في بيئة التشغيل. لضمان عرض وتصدير متسق، ثبّت الخطوط المطلوبة، قدّمها عبر [مصادر الخطوط المخصصة](/slides/ar/net/custom-font/)، أو اضبط [استبدال الخطوط](/slides/ar/net/font-substitution/).

هذا سير عمل مباشر على مستوى الماستر: الطريقة تقبل مسار ملف `.thmx` ولا تتطلب إنشاء تجاوزات سمة يدوية على مستوى الشريحة أو التخطيط.

### **تطبيق سمات خارجية مختلفة في عرض متعدد ماسترات**

عندما لا يُعرف الماستر المناسب مسبقًا، احصل عليه من شريحة تمثيلية عبر [ISlide.LayoutSlide](https://reference.aspose.com/slides/net/aspose.slides/islide/layoutslide/) و[ILayoutSlide.MasterSlide](https://reference.aspose.com/slides/net/aspose.slides/ilayoutslide/masterslide/). احفظ مراجع الماسترات الأصلية قبل تطبيق أي سمات لأن كل استدعاء يخلق ماسترًا آخر في العرض.

المثال التالي يستخدم شرائح من قسمين لتحديد ماستراتهما ويُطبق سمة خارجية مختلفة على كل مجموعة:

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("multi-master-presentation.pptx");

if (presentation.Slides.Count < 5)
{
    Console.WriteLine("The presentation does not contain the expected representative slides.");
}
else
{
    var firstGroupMaster = presentation.Slides[0].LayoutSlide.MasterSlide;
    var secondGroupMaster = presentation.Slides[4].LayoutSlide.MasterSlide;

    if (ReferenceEquals(firstGroupMaster, secondGroupMaster))
    {
        Console.WriteLine("The representative slides use the same master.");
    }
    else
    {
        var firstThemedMaster = firstGroupMaster.ApplyExternalThemeToDependingSlides("blue-theme.thmx");
        var secondThemedMaster = secondGroupMaster.ApplyExternalThemeToDependingSlides("green-theme.thmx");

        Console.WriteLine($"First themed master: {firstThemedMaster.Name}");
        Console.WriteLine($"Second themed master: {secondThemedMaster.Name}");

        presentation.Save("multi-master-with-external-themes.pptx", SaveFormat.Pptx);
    }
}
```

النداء الأول يؤثر فقط على الشرائح التي كانت تعتمد على `firstGroupMaster`، والنداء الثاني يؤثر فقط على الشرائح التي كانت تعتمد على `secondGroupMaster`. الشرائح المرتبطة بأي ماستر آخر لا تُعاد تنسيقها.

### **الحفاظ على سمة المصدر عند نقل الشرائح**

إذا رغبت في نقل شريحة إلى عرض آخر مع الحفاظ على تصميمها الأصلي، استنسخ الماستر المصدر إلى العرض الهدف باستخدام [IMasterSlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/addclone/)، ثم استنسخ الشريحة باستخدام [ISlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/islidecollection/addclone/) والماستر المستنسخ. يحمل ذلك الماستر، تخطيطاته، والسمة المرتبطة معًا.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var source = new Presentation("source-theme.pptx");
using var target = new Presentation("target.pptx");

var sourceSlide = source.Slides[0];

var sourceMaster = sourceSlide.LayoutSlide.MasterSlide;
var clonedMaster = target.Masters.AddClone(sourceMaster);
target.Slides.AddClone(sourceSlide, clonedMaster, true);

target.Save("theme-preserved.pptx", SaveFormat.Pptx);
```

هذا هو سير العمل المفضَّل عندما يجب أن تبدو الشريحة المصدرية نفسها في الوجهة. مجرد استنساخ المحتوى على ماستر هدف غير مرتبط قد يغيّر الألوان، الخطوط، الخلفيات، والتأثيرات المدفوعة بالسمة.

### **تطبيق قيم السمة على شريحة موجودة**

إذا كان يجب أن تظل الشريحة الهدف على ماسترها وتخطيطها الحالي، ابدء تجاوز مستوى الشريحة من السمة المصدر. تنسخ طرق [OverrideTheme.InitColorSchemeFrom](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/initcolorschemefrom/)، [OverrideTheme.InitFontSchemeFrom](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/initfontschemefrom/)، و[OverrideTheme.InitFormatSchemeFrom](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/initformatschemefrom/) المكوّنات الثلاث الرئيسية للسمة إلى التجاوز.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var source = new Presentation("source-theme.pptx");
using var target = new Presentation("target.pptx");

var targetSlide = target.Slides[0];
var overrideTheme = targetSlide.ThemeManager.OverrideTheme;
overrideTheme.InitColorSchemeFrom(source.MasterTheme.ColorScheme);
overrideTheme.InitFontSchemeFrom(source.MasterTheme.FontScheme);
overrideTheme.InitFormatSchemeFrom(source.MasterTheme.FormatScheme);

target.Save("theme-applied-to-slide.pptx", SaveFormat.Pptx);
```

يغيّر ذلك السمة المستخدمة لتلك الشريحة دون تغيير السمة الموروثة للشرائح الأخرى. لإزالة التجاوز المحلي والعودة إلى القيم الموروثة، استدعِ [OverrideTheme.Clear](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/clear/).

### **تطبيق تجاوز سمة على تخطيط**

تجاوز مستوى التخطيط يُطبق على الشرائح التي تستخدم ذلك التخطيط، ما لم يكن لشريحة معينة تجاوزها الخاص. يمكن استخدام نفس طرق التهيئة عبر مدير سمة التخطيط [LayoutSlideThemeManager](https://reference.aspose.com/slides/net/aspose.slides.theme/layoutslidethememanager/):

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var source = new Presentation("source-theme.pptx");
using var target = new Presentation("target.pptx");

var targetLayout = target.Slides[0].LayoutSlide;
var overrideTheme = targetLayout.ThemeManager.OverrideTheme;
overrideTheme.InitColorSchemeFrom(source.MasterTheme.ColorScheme);
overrideTheme.InitFontSchemeFrom(source.MasterTheme.FontScheme);
overrideTheme.InitFormatSchemeFrom(source.MasterTheme.FormatScheme);

target.Save("theme-applied-to-layout.pptx", SaveFormat.Pptx);
```

استخدم سمة ماستر أو سمة مستوى العرض عندما يجب أن تشترك العديد من التخطيطات والشرائح في نفس التصميم الأساسي، واستخدم تجاوز التخطيط عندما تحتاج عائلة تخطيطات واحدة إلى تنسيق مختلف، واستخدم تجاوز الشريحة فقط للاستثناءات الحقيقية. تجعل التجاوزات الكثيفة على مستوى الشريحة تغييرات السمة العامة المستقبلية أصعب في التنبؤ.

## **تحديث أنماط خلفية السمة**

تُخزن خلفيات السمة في [FormatScheme.BackgroundFillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/backgroundfillstyles/). يمكن لبرنامج PowerPoint عرض خيارات خلفية أكثر في واجهته مقارنة بعدد تعريفات الملء المخزنة فعليًا في هذا التجمع لأن الواجهة يمكنها دمج ملء السمة مع ألوان السمة ومراجع نمط أخرى.

![معرض أنماط الخلفية في PowerPoint لسمة عرض](presentation-design_8.png)

قبل استخدام نمط خلفية، افحص التجمع المخزن و[Background.StyleIndex](https://reference.aspose.com/slides/net/aspose.slides/background/styleindex/) الحالي. يستخدم `StyleIndex` القيمة `0` لعدم وجود ملء سمة؛ القيم الموجبة هي مراجع أنماط خلفية سمة. هذا يختلف عن فهرسة التجمع .NET مباشرةً، حيث يعني `[0]` أول عنصر مخزن. لا تُفترض أن كل عرض يحتوي على نفس عدد أنماط الملء الخلفية.

المثال التالي يُبلغ عن عدد خلفيات الملء المتاحة، يعيّن مرجع خلفية سمة إلى الماستر الأول، ويحفظ العرض:

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("input.pptx");

var backgroundStyles = presentation.MasterTheme.FormatScheme.BackgroundFillStyles;
Console.WriteLine($"Background fill styles: {backgroundStyles.Count}");

if (backgroundStyles.Count == 0)
{
    throw new InvalidOperationException("The presentation theme does not contain background fill styles.");
}

presentation.Masters[0].Background.Type = BackgroundType.Themed;
presentation.Masters[0].Background.StyleIndex = 1;

presentation.Save("theme-background.pptx", SaveFormat.Pptx);
```

النتيجة المرئية تعتمد على مدخل السمة الذي يُشير إليه الماستر وعلى أي تجاوزات خلفية في التخطيط أو مستوى الشريحة. إذا كانت شريحة تستخدم خلفيتها الخاصة، قد لا يغيّر تغيير خلفية الماستر تلك الشريحة. استخدم [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/) عندما تحتاج إلى معرفة الخلفية النهائية بعد تطبيق الوراثة.

{{% alert color="warning" title="Warning" %}}
لا تُعامل `StyleIndex` كفهرس مجموعة يبدأ من الصفر. كذلك تجنّب ترميز رقم نمط من ملف واحد والافتراض بأنه سيظهر بنفس الشكل في ملف آخر؛ تعريفات أنماط السمة تكون خاصة بالعرض.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
للتنسيق المباشر للخلفية ووراثة الخلفية، راجع [Presentation Background](/slides/ar/net/presentation-background/).
{{% /alert %}}

## **تحديث تأثيرات السمة**

يحتوي مخطط تنسيق السمة على تجميعات منفصلة لـ [FillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/fillstyles/)، [LineStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/linestyles/)، و[EffectStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/effectstyles/). غالبًا ما تحتوي السمات المكتبية على ثلاث مداخل نمط رئيسية تمثل بصريًا تنسيقات دقيقة، معتدلة، ومكثفة، لكن يجب على الشيفرة فحص كل تجميع بدلاً من افتراض عدد ثابت.

![تأثيرات سمة دقيقة، معتدلة، ومكثفة مطبقة على نفس الشكل](presentation-design_10.png)

عند الوصول إلى هذه التجميعات في C#، يكون فهرس التجميع صفرًا أساسًا: `[0]` هو أول نمط مخزن و`[2]` هو الثالث. فهارس مراجع نمط الشكل مفهوم منفصل، يُعرض عبر [IShapeStyle](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/). تعديل نمط سمة يؤثر على الأشكال التي تشير إلى ذلك النمط؛ قد تظل الأشكال ذات تنسيق مباشر دون تغيير.

المثال التالي يتحقق من وجود مداخل النمط المطلوبة، يغيّر أول نمط خط، يغيّر ثالث نمط ملء، يُفعّل ظلًا خارجيًا في ثالث نمط تأثير، ويحفظ النتيجة:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("Subtle_Moderate_Intense.pptx");
var formatScheme = presentation.MasterTheme.FormatScheme;

if (formatScheme.LineStyles.Count < 1 || formatScheme.FillStyles.Count < 3 || formatScheme.EffectStyles.Count < 3)
{
    throw new InvalidOperationException("The theme does not contain the style entries required by this example.");
}

formatScheme.LineStyles[0].FillFormat.FillType = FillType.Solid;
formatScheme.LineStyles[0].FillFormat.SolidFillColor.Color = Color.Red;
formatScheme.FillStyles[2].FillType = FillType.Solid;
formatScheme.FillStyles[2].SolidFillColor.Color = Color.ForestGreen;
formatScheme.EffectStyles[2].EffectFormat.EnableOuterShadowEffect();
formatScheme.EffectStyles[2].EffectFormat.OuterShadowEffect.Distance = 10f;

presentation.Save("theme-effects.pptx", SaveFormat.Pptx);
```

للأشكال التي تشير إلى هذه الفواصل، يصبح أول نمط خط سمة أحمر، ويصبح ثالث نمط ملء سمة أخضر غامق صلب، وتضيف الظل الخارجي للثالث تأثيرًا بمسافة 10 نقاط. لا يزال الناتج البصري يعتمد على الفواصل التي تُشير إليها كل شكل وما إذا كان التنسيق المباشر يتجاوز السمة.

![أنماط تأثير السمة بعد تغيير الخط، الملء، وإعدادات الظل](presentation-design_11.png)

## **اختيار أنماط ملء وخط السمة لشكل**

يمكن للشكل اختيار ملءه وحدوده بشكل مستقل عبر [FillStyleIndex](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/fillstyleindex/) و[LineStyleIndex](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/linestyleindex/). لكل من الخاصيتين، يُحدد الفهرس `1` أول إدخال في التجميع السمة المقابل (`FillStyles[0]` أو `LineStyles[0]`)، ويُحدد الفهرس `2` الإدخال الثاني.

المثال التالي يُعدّ نمطي ملء (ذهبي وأزرق سماوي) ونمطين خط (أزرق داكن 6 pt وأحمر داكن 12 pt) في السمة الافتراضية لعروض تقديمية جديدة. يحفظ الشريحة في ثلاث مراحل حتى تتمكن من مقارنة النتائج في PowerPoint.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var styles = presentation.MasterTheme.FormatScheme;

var goldFill = styles.FillStyles[0];
goldFill.FillType = FillType.Solid;
goldFill.SolidFillColor.Color = Color.Gold;
var blueFill = styles.FillStyles[1];
blueFill.FillType = FillType.Solid;
blueFill.SolidFillColor.Color = Color.SkyBlue;

var thinLine = styles.LineStyles[0];
thinLine.FillFormat.FillType = FillType.Solid;
thinLine.FillFormat.SolidFillColor.Color = Color.DarkBlue;
thinLine.Width = 6;
var thickLine = styles.LineStyles[1];
thickLine.FillFormat.FillType = FillType.Solid;
thickLine.FillFormat.SolidFillColor.Color = Color.DarkRed;
thickLine.Width = 12;

var shapes = presentation.Slides[0].Shapes;
var left = shapes.AddAutoShape(ShapeType.Rectangle, 100, 205, 200, 130);
var right = shapes.AddAutoShape(ShapeType.Rectangle, 420, 205, 200, 130);
left.ShapeStyle.FillStyleIndex = 1;
right.ShapeStyle.FillStyleIndex = 2;
left.ShapeStyle.LineStyleIndex = 1;
right.ShapeStyle.LineStyleIndex = 1;
presentation.Save("01-initial.pptx", SaveFormat.Pptx);

right.ShapeStyle.LineStyleIndex = 2;
presentation.Save("02-line-changed.pptx", SaveFormat.Pptx);

goldFill.SolidFillColor.Color = Color.SeaGreen;
presentation.Save("03-theme-changed.pptx", SaveFormat.Pptx);
```

| الأنماط الأولية | تغيير المخطط الأيمن | تحرير أول ملء سمة |
|:---:|:---:|:---:|
| ![مستطيلات ذهبية وزرقاء سماوية مع حدود رقيقة زرقاء داكنة متطابقة](theme-style-initial.png) | ![المستطيل الأزرق السماوي الآن يملك حدًا أحمرًا سميكًا](theme-style-line-changed.png) | ![المستطيل الأيسر الآن أخضر وكلا الحدين دون تغيير](theme-style-fill-changed.png) |

اختيار نمط خط مختلف يغيّر فقط حد المستطيل الأيمن. تحرير أول ملء سمة يُحدّث كل شكل يستخدمه. هنا، يتحول المستطيل الأيسر إلى اللون الأخضر فقط.

على شكل موجود، يمكن للون ملء محلي أو لون خط أو سمك خط أن يتجاوز ذلك الجزء من نمط السمة. إذا لم يُظهر تغيير فهرس النمط أي تأثير مرئي، فافحص [التنسيق المباشر](/slides/ar/net/shape-formatting/) للشكل.

## **تحديد ما إذا كان الملء الصلب الفعّالي يستخدم لون سمة**

يمكن تخزين ملء مباشرة على كائن أو وراثته من فقرة أو تخطيط أو ماستر أو نمط سمة أو مستوى تنسيق آخر. استدعِ [IFillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/ifillformat/geteffective/) لحل تلك السلسلة إلى [IFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/) غير قابل للتغيير. أولًا تحقق من [IFillFormatEffectiveData.FillType](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/filltype/). فقط عندما تكون `FillType.Solid` يجب قراءة خصائص الملء الصلب.

للملء الصلب، تُعيد [IFillFormatEffectiveData.SolidFillColor](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/solidfillcolor/) القيمة النهائية RGB بعد الوراثة، بحث السمة، وتطبيق تحولات اللون. تُعيد [IFillFormatEffectiveData.SolidFillSchemeColor](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/solidfillschemecolor/) الفتحة المنطقية لـ [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/) المقابلة، مثل `Text1` أو `Accent6`. قيمة `SchemeColor.NotDefined` تعني أن الملء الصلب الفعّالي ليس مبنيًا على لون مخطط. في سير عمل يكون فيه الملء إما ألوان سمة أو ألوان RGB مباشرة، تُحدِّد هذه القيمة ملء RGB مباشر.

لا تُستخدم قيمة [IColorFormat.SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/icolorformat/schemecolor/) المحلية وحدها لتصنيف ملء. على سبيل المثال، قد لا يحتوي جزء نص على لون مخطط محلي، لذا تكون قيمته المحلية `NotDefined`، بينما يرث ملءه الفعّالي لون سمة ويُحل إلى `Text1` أو `Accent6`. بالمقابل، تُظهر `SolidFillSchemeColor` أي فتحة منطقية أنتجت اللون الفعّالي، لكنها لا تُخبرك ما إذا كانت تلك الفتحة جاءت من الكائن أو الفقرة أو التخطيط أو الماستر أو مستوى آخر من هرمية التنسيق.

المثال التالي يحمل عرضًا، يدقّق كل من ملء الأشكال وملء أجزاء النص، يطبع كل قيمة RGB نهائية واللون المخطط المرتبط، ويحدد الملء الصلب الذي لن يتتبع تغيّر ألوان السمة:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

var slideCount = presentation.Slides.Count;
for (var slideIndex = 0; slideIndex < slideCount; slideIndex++)
{
    var slide = presentation.Slides[slideIndex];

    var shapeCount = slide.Shapes.Count;
    for (var shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++)
    {
        var shape = slide.Shapes[shapeIndex];
        var shapeName = $"Slide {slideIndex + 1}, shape {shapeIndex + 1}";
        AuditFill(shapeName, shape.FillFormat);

        if (shape is IAutoShape autoShape)
        {
            var paragraphCount = autoShape.TextFrame.Paragraphs.Count;
            for (var paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++)
            {
                var paragraph = autoShape.TextFrame.Paragraphs[paragraphIndex];

                var portionCount = paragraph.Portions.Count;
                for (var portionIndex = 0; portionIndex < portionCount; portionIndex++)
                {
                    var portion = paragraph.Portions[portionIndex];
                    var portionName = $"{shapeName}, paragraph {paragraphIndex + 1}, portion {portionIndex + 1}";
                    AuditFill(portionName, portion.PortionFormat.FillFormat);
                }
            }
        }
    }
}

static void AuditFill(string objectName, IFillFormat localFill)
{
    var effectiveFill = localFill.GetEffective();

    if (effectiveFill.FillType != FillType.Solid)
    {
        Console.WriteLine($"{objectName}: fill type = {effectiveFill.FillType}; not a solid fill.");
        return;
    }

    var rgb = effectiveFill.SolidFillColor;
    var effectiveSchemeColor = effectiveFill.SolidFillSchemeColor;
    var localSchemeColor = localFill.SolidFillColor.SchemeColor;

    Console.WriteLine($"{objectName}: RGB = #{rgb.R:X2}{rgb.G:X2}{rgb.B:X2}");
    Console.WriteLine($"{objectName}: local scheme = {localSchemeColor}, effective scheme = {effectiveSchemeColor}");

    if (effectiveSchemeColor == SchemeColor.NotDefined)
    {
        Console.WriteLine($"{objectName}: direct RGB or another non-scheme fill; audit as theme-independent.");
    }
    else
    {
        Console.WriteLine($"{objectName}: theme-dependent through {effectiveSchemeColor}.");
    }
}
```

يُوفر الفرع `NotDefined` قائمة تدقيق للملء الصلب الذي لن يستجيب لتغيّر فواصل ألوان السمة. راجع تلك الكائنات عندما يجب أن يتبع العرض لوحة ألوان علامة تجارية جديدة. لا يزال قيمة RGB المعروضة تُظهر المظهر الحالي، بينما يوضح قيمة المخطط ما إذا كان هذا المظهر مرتبطًا بالسمة.

كائنات التنسيق الفعّال هي لقطات. بعد تغيير سمة العرض أو تجاوز سمة أو أي تنسيق مُورّث، استدعِ `GetEffective` مرة أخرى واطلّع على كائن `IFillFormatEffectiveData` جديد قبل المقارنة أو الإبلاغ عن الألوان.

## **قراءة قيم السمة الفعّالة**

الكائنات السمة الأولية تُخبرك بما هو مُعرَّف على مستوى معين. القيم الفعّالة تُخبرك بما تستخدمه شريحة أو شكل فعليًا بعد حل الوراثة والتجاوزات المحلية. لشريحة، استدعِ [BaseOverrideThemeManager.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/). للخلفية، استخدم [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/)، وللملء، استخدم [FillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/fillformat/geteffective/).

المثال التالي يقرأ السمة الفعّالة، الخلفية، وأول ملء شكل من شريحة:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var slide = presentation.Slides[0];

var effectiveTheme = slide.ThemeManager.CreateThemeEffective();
var effectiveBackground = slide.Background.GetEffective();

Console.WriteLine($"Effective major Latin font: {effectiveTheme.FontScheme.Major.LatinFont.FontName}");
Console.WriteLine($"Effective minor Latin font: {effectiveTheme.FontScheme.Minor.LatinFont.FontName}");
Console.WriteLine($"Effective background fill type: {effectiveBackground.FillFormat.FillType}");

if (slide.Shapes.Count > 0)
{
    var effectiveFill = slide.Shapes[0].FillFormat.GetEffective();
    Console.WriteLine($"First shape effective fill type: {effectiveFill.FillType}");
    if (effectiveFill.FillType == FillType.Solid)
    {
        Console.WriteLine($"First shape effective fill color: {effectiveFill.SolidFillColor}");
    }
}
```

استخدم البيانات الفعّالة لتشخيص العرض، التحقق، والمقارنات. إذا فحصت فقط [Presentation.MasterTheme](https://reference.aspose.com/slides/net/aspose.slides/presentation/mastertheme/)، قد تفوتك تجاوزات ماستر أو تخطيط أو شريحة أو شكل تُغيّر المظهر النهائي.

## **الأسئلة المتكررة**

**هل تطبيق سمة خارجية يؤثر على كل شريحة في العرض؟**

لا. [IMasterSlide.ApplyExternalThemeToDependingSlides](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/applyexternalthemetodependingslides/) يُعيد تعيين الشرائح التي تعتمد فقط على الماستر المحدد. الشرائح التي تستخدم ماسترات أخرى تحتفظ بسماتها الحالية.

**هل يمكنني تطبيق سمة على شريحة واحدة دون تغيير الماستر؟**

نعم. استخدم [SlideThemeManager](https://reference.aspose.com/slides/net/aspose.slides.theme/slidethememanager/) للشريحة وابدأ سمة التجاوز الخاصة بها. يبقى التغيير محليًا لتلك الشريحة؛ تستمر الشرائح الأخرى في وراثة سماتها الحالية.

**ما هي الطريقة الأكثر أمانًا لنقل سمة من عرض إلى آخر؟**

عند نقل شريحة مع الحفاظ على مظهرها الأصلي، استنسخ الماستر المصدر إلى الوجهة ثم استنسخ الشريحة مع ذلك الماستر باستخدام [IMasterSlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/addclone/) و[ISlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/islidecollection/addclone/). هذا يحافظ على الماستر، التخطيطات، والسمة معًا.

**كيف يمكنني رؤية القيم الفعّالة بعد الوراثة والتجاوزات؟**

استخدم [BaseOverrideThemeManager.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/) لسمة شريحة أو تخطيط، واستخدم طرق البيانات الفعّالة المقابلة لكائنات التنسيق مثل [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/) و[FillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/fillformat/geteffective/). تُعيد هذه الـ API القيم المحلولة بعد تطبيق الوراثة والتجاوزات.