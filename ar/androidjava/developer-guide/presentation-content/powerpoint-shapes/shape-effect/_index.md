---
title: تطبيق تأثيرات الشكل في العروض التقديمية على Android
linktitle: تأثير الشكل
type: docs
weight: 30
url: /ar/androidjava/shape-effect/
keywords:
- تأثير الشكل
- تأثير الظل
- تأثير الانعكاس
- تأثير التوهج
- تأثير الحواف الناعمة
- تنسيق التأثير
- PowerPoint
- عرض تقديمي
- Android
- Java
- Aspose.Slides
description: "حوّل ملفات PPT و PPTX الخاصة بك باستخدام تأثيرات الشكل المتقدمة عبر Aspose.Slides for Android via Java — أنشئ شرائح جذابة واحترافية في ثوانٍ."
---
## **المقدمة**

بينما يمكن استخدام التأثيرات في PowerPoint لجعل الشكل بارزًا، فإنها تختلف عن [التعبئات](/slides/ar/androidjava/shape-formatting/#gradient-fill) أو الحدود. باستخدام تأثيرات PowerPoint، يمكنك إنشاء انعكاسات مقنعة على الشكل، أو نشر توهج الشكل، وما إلى ذلك.

![تأثير الشكل](shape-effect.png)

يقدم PowerPoint ستة تأثيرات يمكن تطبيقها على الأشكال. يمكنك تطبيق تأثير واحد أو أكثر على الشكل.

بعض تركيبات التأثيرات تبدو أفضل من غيرها. لهذا السبب، يوفر PowerPoint خيارات تحت **Preset**. خيارات Preset هي تركيبات من تأثيرين أو أكثر تُعرف بأنها تبدو جيدة. بهذه الطريقة، عند اختيار إعداد مسبق، لن تحتاج إلى إضاعة الوقت في اختبار أو دمج تأثيرات مختلفة للعثور على تركيبة مناسبة.

توفر Aspose.Slides خصائص وأساليب تحت فئة [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) التي تسمح لك بتطبيق نفس التأثيرات على الأشكال في عروض PowerPoint.

## **تطبيق تأثير الظل**

تدعم Aspose.Slides for Android via Java الظلال الخارجية والداخلية للأشكال. يمكنك تخصيص اللون والاتجاه والمسافة ونصف قطر الضباب لتتناسب مع تصميم العرض التقديمي الخاص بك.

### **تطبيق ظل خارجي**

استخدم الظل الخارجي لجعل بطاقة أو لوحة بارزة ضد خلفية الشريحة. يمتد الظل خارج حدود الشكل، مما يعطي انطباعًا بأن الشكل مرفوع فوق الشريحة. عدّل لونه واتجاهه ومسافته ونصف قطر الضباب ليتوافق مع الإضاءة وتنسيق القالب الخاص بك.

يظهر هذا الكود Java كيفية تطبيق [تأثير الظل الخارجي](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) على مستطيل:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![تأثير الظل](shadow_effect.png)

#### **التحكم في اتجاه الظل عند تدوير الشكل**

بشكل افتراضي، يدور الظل الخارجي مع الشكل. لجعل الأشكال ذات الدورات المختلفة تبدو مضاءة من نفس الاتجاه، استدعِ [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) مع `false` واستخدم [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) لإعطاء ظلالها نفس الاتجاه.

يُنشئ المثال سهمين أزرقين بظلال رمادية مُزاحة 42 نقطة إلى اليمين (0°). ثم يكرر الشريحة ويدور السهمين 90° باتجاه عقارب الساعة.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

في الشريحة الثانية، يُسقط السهم الأيسر ظله إلى الأسفل، بينما يظل السهم الأيمن يُسقط ظله إلى اليمين. يبقى الاتجاه المُضبط 0° لكلا الظلين.

![عرض PowerPoint قبل وبعد دوران 90°. كلا الظلين يبدأان على اليمين. بعد الدوران، يتحرك الظل أسفل السهم الأيسر ويبقى على يمين السهم الأيمن.](arrow-shadow-rotation.png)

### **تطبيق ظل داخلي**

عند إعادة إنتاج النمط البصري للقالب، استخدم الظل الداخلي لإعطاء بطاقة أو لوحة مظهرًا غائرًا. الظل الخارجي يمتد خارج الشكل ويجعله يبدو مرفوعًا، بينما الظل الداخلي يظلل داخل حدود الشكل.

استدعِ [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--)، ثم اضبط الظل الذي تُعيده [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--). القيم الأكبر لنصف قطر الضباب تُنتج حوافًا أكثر نعومة.

القيم الأكبر لنصف قطر الضباب تُنتج حوافًا أكثر نعومة.

يُظهر مثال Java هذا بطاقة زرقاء فاتحة بظل داخلي رمادي داكن ويحفظها كملف PPTX. اتجاه الظل هو 225 درجة، مسافته 7 نقاط، ونصف قطر الضباب 6 نقاط:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![مستطيل أزرق فاتح بظل داخلي](inner_shadow_effect.png)

لإزالة الظل الداخلي، استدعِ [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) على تنسيق تأثير الشكل.

### **تطبيق، تغيير، وإزالة ظل مسبق**

استدعِ [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) واستخدم [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) لتحديد [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/). لتبديل الأنماط، غيّر الإعداد المسبق على نفس الشكل. استدعِ [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) لإزالة الظل مع الحفاظ على التعبئة والحد.

يظهر هذا المثال أربعة مراحل جنبًا إلى جنب على شريحة واحدة. كلا الظلين مُزاحان بـ 10 نقاط. اتجاه 225° يضع الظل الأول فوق ويسار المستطيل، و45° يضع الظل الثاني أسفل ويسار.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| الأصل | الإعداد المسبق الأول | الإعداد المسبق الثاني | بعد الإزالة |
| :---: | :---: | :---: | :---: |
| ![بدون ظل](preset_shadow_original.png) | ![ظل أسفل اليسار](preset_shadow_top_left.png) | ![ظل أسفل اليمين](preset_shadow_bottom_right.png) | ![بدون ظل بعد الإزالة](preset_shadow_removed.png) |

## **تطبيق تأثير الانعكاس**

لتطبيق تأثير الانعكاس في Aspose.Slides for Android via Java، يمكنك إضافة انعكاس مشابه للمرآة إلى الأشكال، مع ضبط معلمات مثل المسافة والشفافية والحجم. يُحسّن هذا التأثير مظهر العروض التقديمية من خلال إعطاء الأشكال مظهرًا أكثر صقلًا وتطورًا. من السهل تنفيذه باستخدام كود بسيط، مما يتيح تطبيقًا سريعًا عبر عناصر متعددة لتصميم متسق.

يُظهر هذا الكود Java كيفية تطبيق [تأثير الانعكاس](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) على شكل:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![تأثير الانعكاس](reflection_effect.png)

### **التحكم في تلاشي الانعكاس**

يحدد كل من [setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-) و[setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-) **مكان** بدء وانتهاء التلاشي، كنسب مئوية من المسافة على طول التدرج. يحدد كل من [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) و[setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) **مدى شفافية** الانعكاس في تلك المواضع. على سبيل المثال، مع مواضع 0% و50% وشفافية 80% و0%، يبدأ الانعكاس بشفافية 80% ويصبح شفافًا بالكامل في منتصف التدرج.

يضبط [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-) الزاوية التي يُزاح فيها الانعكاس عن الشكل. يحدد [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-) الزاوية التي يتغير فيها مستوى الشفافية. يضع المثال جميع الانعكاسات الخمسة أسفل مستطيلاتها ويحافظ على مقياسها ومسافتها والضباب متطابقين.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // موضع البداية (%)، موضع النهاية (%)، شفافية البداية (%)، شفافية النهاية (%)، زاوية التلاشي (درجة).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![خمسة مستطيلات معنونة في صف واحد. الأربعة انعكاسات أولى تتلاشى إلى الأسفل والآخِر يتلاشى إلى اليمين.](reflection_fade.png)

تظهر الرسوم التوضيحية الإعدادات الخمس من اليسار إلى اليمين.

- **الخط الأساسي.** الشفافية تنخفض من 80% إلى 0% عبر كامل ارتفاع الانعكاس.  
- **بدء لاحق.** النصف العلوي يبقى بشفافية 80%. يبدأ التلاشي في منتصف الارتفاع.  
- **نهاية مبكرة.** يصل الانعكاس إلى شفافية 0% في منتصف الارتفاع، مما يجعل النصف السفلي شفافًا.  
- **شفافية مختلفة.** يمتد التلاشي على كامل الارتفاع، يبدأ بشفافية 50% وينتهي بـ 25%، لذا يبقى الحافة السفلية مرئية.  
- **تلاشي أفقي.** قارن المستطيل الأخير مع الخط الأساسي في أقصى اليسار. كلا الانعكاسين مُزاحان إلى الأسفل بزاوية 90°. تغيير زاوية التلاشي من 90° إلى 0° يحوِّل التدرج إلى اليمين.

## **تطبيق تأثير التوهج**

لتطبيق تأثير التوهج على شكل في Aspose.Slides for Android via Java، يمكنك إضافة هالة ناعمة ومضيئة حول الأشكال، مع ضبط خصائص مثل اللون والحجم. يساعد هذا التأثير على إبراز الأشكال وإضافة عنصر بصري جذاب إلى عرضك التقديمي. من السهل تنفيذه بكمية قليلة من الكود، مما يعزز المظهر العام للشرائح.

يُظهر هذا الكود Java كيفية تطبيق [تأثير التوهج](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) على شكل:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![تأثير التوهج](glow_effect.png)

## **تطبيق تأثير الحواف الناعمة**

لتطبيق تأثير الحواف الناعمة في Aspose.Slides for Android via Java، يمكنك إنشاء انتقال سلس ومُطمَّس حول حواف الشكل. يضيف هذا التأثير مظهرًا أكثر نعومة ورقيًا، وهو مثالي للتصاميم التي تتطلب مظهرًا لطيفًا وأقل حدة. يمكنك بسهولة ضبط معلمات مثل نصف القطر لتحقيق التأثير المطلوب عبر مختلف الأشكال في عرضك التقديمي.

يُظهر هذا الكود Java كيفية تطبيق [تأثير الحواف الناعمة](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) على شكل:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![تأثير الحواف الناعمة](soft_edges_effect.png)

## **تطبيق تأثير الضباب**

استخدم ضباب الشكل لتنعيم تعبئة الشكل وحدوده مع الحفاظ على إمكانية تعديل الشكل. استدعِ [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) على تنسيق تأثير الشكل. يُقاس نصف القطر بالنقاط (1/72 بوصة): استخدم قيمة غير سالبة، حيث تُنتج القيم الأكبر ضبابًا أقوى. نصف القطر صفر يترك المظهر دون تغيير.

تتحكم إعدادات [getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) في حدود التأثير المرئية. عندما تكون `false`، يُقص الضباب على الحدود المرسومة الأصلية، بما في ذلك الحد. عندما تكون `true`، يمكن للضباب أن يمتد خارج تلك الحدود. لا تُغيِّر أي من الإعدادين موضع الشكل أو أبعاده.

المقارنة أدناه تستخدم نفس التعبئة والحدود وأبعاد الشكل طوال الوقت. الصف العلوي يستخدم `grow = false`؛ الصف السفلي يستخدم `grow = true`.

![مستطيل أصلي مقارنةً بأقطار ضباب 5 و15 نقطة، مع تمكين وتعطيل النمو](shape_blur_comparison.png)

يُنشئ مثال Java هذا مستطيلًا برتقاليًا بحد أزرق داكن، يطبق ضبابًا بقدر 5 نقاط، ثم يحدّثه إلى ضباب بقدر 15 نقطة عن طريق استدعاء [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) مرة أخرى. يحفظ كلا الحالتين المُضببة، ثم يستدعي [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) ويحفظ الشكل دون ضباب.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

يؤثر ضباب الشكل على التعبئة والحد معًا. يُفقد تأثير الحواف الناعمة حواف الشكل، بينما يُنعّم ضباب الظل الظل فقط. تعمل تأثيرات تحويل الصورة على محتوى الصورة؛ يُطبق هذا المثال الضباب مباشرةً على تنسيق تأثير الشكل دون تحويله إلى صورة.

## **تطبيق تغطية تعبئة**

تُعيد الطريقة [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) الخاصة بالشكل إعدادات التعبئة الأساسية. استدعِ [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) لإضافة تعبئة ثانية. استخدم [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) على التغطية التي تُعيدها [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) لتعيين لون التغطية. طريقة [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) تأخذ قيمة من [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) التي تتحكم في كيفية دمج التعبئتين.

يحافظ المثال على المستطيل الأزرق الأصلي للمقارنة. يطبق تغطية صلبة باللون المرجاني على نسخة، ثم يغيّر وضع الدمج فقط على النسخة التالية. في النسخة الأخيرة، تُزيل [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) التغطية لتظهر التعبئة الأساسية.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

في PowerPoint، يُظلم `Multiply` المستطيل الأزرق و`Screen` يُفتحه. بعد إزالة التغطية، يتطابق المستطيل الأخير مع الأصلي.

![أربعة مستطيلات في PowerPoint، من اليسار إلى اليمين: أزرق أصلي، مظلم بـ Multiply، مفتوح بـ Screen، وأزرق مرة أخرى بعد إزالة التغطية](fill_overlay_comparison.png)

## **الأسئلة الشائعة**

**هل يمكنني تطبيق تأثيرات متعددة على نفس الشكل؟**

نعم، يمكنك دمج تأثيرات مختلفة مثل الظل والانعكاس والتوهج على شكل واحد لإنشاء مظهر أكثر ديناميكية.

**ما هي الأشكال التي يمكنني تطبيق التأثيرات عليها؟**

يمكنك تطبيق التأثيرات على مجموعة متنوعة من الأشكال، بما في ذلك الأشكال التلقائية، المخططات، الجداول، الصور، كائنات SmartArt، كائنات OLE، وغير ذلك.

**هل يمكنني تطبيق التأثيرات على أشكال مجموعة؟**

نعم، يمكنك تطبيق التأثيرات على الأشكال المجموعة. سيُطبق التأثير على المجموعة بأكملها.