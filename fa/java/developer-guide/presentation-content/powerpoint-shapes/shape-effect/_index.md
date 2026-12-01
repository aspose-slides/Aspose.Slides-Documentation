---
title: اعمال افکت‌های شکل در ارائه‌ها با استفاده از Java
linktitle: افکت شکل
type: docs
weight: 30
url: /fa/java/shape-effect/
keywords:
- افکت شکل
- افکت سایه
- افکت بازتاب
- افکت درخشندگی
- افکت لبه‌های نرم
- قالب افکت
- PowerPoint
- ارائه
- Java
- Aspose.Slides
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفتهٔ شکل در Aspose.Slides برای Java تبدیل کنید—در عرض ثانیه‌ها اسلایدهای جذاب و حرفه‌ای ایجاد کنید."
---
## **معرفی**

در حالی که افکت‌ها در PowerPoint می‌توانند برای برجسته شدن یک شکل استفاده شوند، آن‌ها متفاوت از [پرکردن‌ها](/slides/fa/java/shape-formatting/#gradient-fill) یا حاشیه‌ها هستند. با استفاده از افکت‌های PowerPoint می‌توانید بازتاب‌های قانع‌کننده‌ای روی یک شکل ایجاد کنید، نوردهی شکل را پخش کنید و غیره.

![اثر شکل](shape-effect.png)

PowerPoint شش افکت فراهم می‌کند که می‌توان بر روی اشکال اعمال کرد. شما می‌توانید یک یا چند افکت را بر روی یک شکل اعمال کنید.

برخی ترکیب‌های افکت بهتر از دیگران به نظر می‌رسند. به همین دلیل، PowerPoint گزینه‌هایی تحت **Preset** ارائه می‌دهد. گزینه‌های Preset ترکیب‌های دو یا چند افکت هستند که به‌صورت شناخته‌شده زیبا به‌نظر می‌رسند. به این ترتیب، با انتخاب یک preset، نیازی به صرف زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب ندارید.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) فراهم می‌کند که به شما اجازه می‌دهد همان افکت‌ها را بر روی اشکال در ارائه‌های PowerPoint اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides برای Java از سایه‌های داخلی و خارجی برای اشکال پشتیبانی می‌کند. شما می‌توانید رنگ، جهت، فاصله و شعاع تاری آن‌ها را برای مطابقت با طراحی ارائه‌تان سفارشی کنید.

### **اعمال سایه خارجی**

از سایه خارجی برای برجسته کردن یک کارت یا پنل در مقابل پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل گسترش می‌یابد و تصور می‌کند که شکل بر روی اسلاید بالا آمده است. رنگ، جهت، فاصله و شعاع تاری آن را برای مطابقت با روشنایی و سبک الگو تنظیم کنید.

این کد Java نشان می‌دهد چگونه [اثر سایه خارجی](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) را به یک مستطیل اعمال کنید:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![اثر سایه](shadow_effect.png)

#### **کنترل جهت سایه هنگام چرخش شکل**

به‌صورت پیش‌فرض، سایه خارجی همراه با شکل می‌چرخد. برای اینکه اشکالی با چرخش‌های مختلف به‌نظر برسند که از همان جهت روشن شده‌اند، با `false` به [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) فراخوانی کنید و با [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) جهت سایه‌ها را یکسان کنید.

مثال دو پیکان آبی با سایه‌های خاکستری که به اندازه 42 نقطه به راست (0°) جابجا شده‌اند، ایجاد می‌کند. سپس اسلاید را تکثیر می‌کند و هر دو پیکان را 90° ساعتگرد می‌چرخاند.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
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

در اسلاید دوم، پیکان چپ سایه‌اش را به سمت پایین می‌اندازد، در حالی که پیکان راست هنوز سایه‌اش را به سمت راست می‌اندازد. جهت پیکربندی‌شده برای هر دو سایه 0° می‌ماند.

![رندر PowerPoint قبل و بعد از چرخش 90°. هر دو سایه از سمت راست شروع می‌شوند. پس از چرخش، سایه زیر پیکان چپ حرکت می‌کند و در سمت راست پیکان راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازتولید سبک بصری یک قالب، از سایه داخلی برای دادن ظاهر فرو رفته به کارت یا پنل استفاده کنید. یک سایه خارجی خارج از شکل گسترش می‌یابد و باعث می‌شود شکل بالا آمده به‌نظر برسد، در حالی که سایه داخلی داخل لبه‌های آن را سایه‌دار می‌کند.

با فراخوانی [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--)، سپس سایه برگشتی از [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) را پیکربندی کنید. مقادیر بزرگ‌تر شعاع تاری، لبه‌های نرم‌تری ایجاد می‌کند.

این مثال Java یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و آن را به‌صورت فایل PPTX ذخیره می‌کند. جهت سایه 225 درجه، فاصله‌اش 7 نقطه و شعاع تاری 6 نقطه است:

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![مستطیل آبی روشن با سایه داخلی](inner_shadow_effect.png)

برای حذف سایه داخلی، [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--) را بر قالب افکت شکل فراخوانی کنید.

### **اعمال، تغییر و حذف یک Preset Shadow**

[enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) را فراخوانی کنید و با [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) یک [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/) را انتخاب کنید. برای تغییر سبک‌ها، preset را بر همان شکل تغییر دهید. برای حذف سایه در حالی که پرکردن و حاشیه حفظ می‌شوند، [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) را فراخوانی کنید.

این مثال چهار مرحله را به‌صورت سمت به‌سمت در یک اسلاید نشان می‌دهد. هر دو سایه 10 نقطه جابجا شده‌اند. جهت 225° اولین سایه را بالای چپ مستطیل قرار می‌دهد و 45° دومین سایه را پایین راست.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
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

| اصلی | اولین preset | دومین preset | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال افکت بازتاب**

برای اعمال افکت بازتاب در Aspose.Slides برای Java، می‌توانید بازتابی مانند آینه به شکل‌ها اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت ظاهر ارائه‌های شما را با دادن شکل‌ها ظاهر صیقلی‌تر و پیشرفته‌تری بهبود می‌بخشد. پیاده‌سازی آن با کد ساده آسان است و امکان اعمال سریع بر روی عناصر متعدد برای طراحی یکنواخت را فراهم می‌کند.

این کد Java نشان می‌دهد چگونه [اثر بازتاب](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) را به یک شکل اعمال کنید:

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

![اثر بازتاب](reflection_effect.png)

### **کنترل محو شدن بازتاب**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) و [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) مشخص می‌کنند **کجا** محو شدن شروع و پایان می‌یابد، به‌عنوان درصدی از فاصله در طول گرادیان. [setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) و [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) مشخص می‌کنند **چقدر** بازتاب در آن موقعیت‌ها مات است. به‌عنوان مثال، با موقعیت‌های 0% و 50% و شفافیت‌های 80% و 0%، بازتاب با شفافیت 80% شروع می‌شود و در وسط گرادیان کاملاً شفاف می‌شود.

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) زاویه‌ای را تعیین می‌کند که بازتاب نسبت به شکل جابجا می‌شود. [setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) زاویه‌ای را تنظیم می‌کند که شفافیت در طول آن تغییر می‌کند. مثال تمام پنج بازتاب را زیر مستطیل‌هایشان قرار می‌دهد و مقیاس، فاصله و تاری آن‌ها را یکسان نگه می‌دارد.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // موقعیت شروع (%), موقعیت پایان (%), شفافیت شروع (%), شفافیت پایان (%), زاویه محو (درجه).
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

![پنج مستطیل برچسب‌دار در یک ردیف. چهار بازتاب اول به سمت پایین محو می‌شوند و آخرین بازتاب به سمت راست.](reflection_fade.png)

تصویر نشان‌دهنده پنج تنظیم از چپ به راست است.

- **خط پایه.** شفافیت از 80% به 0% در تمام ارتفاع بازتاب کاهش می‌یابد.
- **شروع دیرتر.** نیمهٔ بالایی با شفافیت 80% باقی می‌ماند. محو شدن از نیمهٔ پایین شروع می‌شود.
- **پایان زودتر.** بازتاب در نیمهٔ پایین به 0% شفافیت می‌رسد و نیمهٔ زیرین شفاف می‌شود.
- **شفافیت‌های مختلف.** محو شدن تمام ارتفاع را پوشش می‌دهد، با شروع 50% شفافیت و پایان 25%، به‌طوری که لبهٔ پایین قابل مشاهده می‌ماند.
- **محو شدن افقی.** مقایسهٔ مستطیل آخر با خط پایه در سمت چپ بسیار دور. هر دو بازتاب با زاویه 90° به سمت پایین جابجا شده‌اند. تغییر زاویهٔ محو از 90° به 0° گرادیان را به سمت راست می‌چرخاند.

## **اعمال افکت درخشندگی**

برای اعمال افکت درخشندگی به یک شکل در Aspose.Slides برای Java، می‌توانید هالهٔ نرم و درخشانی اطراف شکل‌ها اضافه کنید و خصوصیات مانند رنگ و اندازه را تنظیم کنید. این افکت به شکل‌ها کمک می‌کند تا برجسته شوند و عنصر بصری جذاب و چشم‌نوازی به ارائه‌تان اضافه می‌کند. پیاده‌سازی آن با کمترین کد آسان است و ظاهر کلی اسلایدها را ارتقا می‌بخشد.

این کد Java نشان می‌دهد چگونه [اثر درخشندگی](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) را به یک شکل اعمال کنید:

```java
import com.aspose.slides.*;
import java.awt.Color;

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

![اثر درخشندگی](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال افکت لبه‌های نرم در Aspose.Slides برای Java، می‌توانید انتقالی صاف و مبهم در اطراف لبه‌های یک شکل ایجاد کنید. این افکت ظاهر ملایم‌تری می‌بخشد که برای طراحی‌های نیاز به ظاهری لطیف مناسب است. می‌توانید پارامترهایی مانند شعاع را به‌راحتی تنظیم کنید تا اثر دلخواه را در اشکال مختلف ارائه‌تان به‌دست آورید.

این کد Java نشان می‌دهد چگونه [اثر لبه‌های نرم](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) را به یک شکل اعمال کنید:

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

![اثر لبه‌های نرم](soft_edges_effect.png)

## **اعمال افکت تاری**

از تاری شکل برای نرم کردن پرکردن و حاشیهٔ شکل استفاده کنید در حالی که شکل قابل ویرایش می‌ماند. بر قالب افکت شکل [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) را فراخوانی کنید. شعاع بر حسب نقاط (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگ‌تر تاری قوی‌تری تولید می‌کنند. شعاع صفر ظاهر را تغییر نمی‌دهد.

تنظیم [getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) مرزهای قابل مشاهدهٔ اثر را کنترل می‌کند. با `false`، تاری به مرزهای رنگ‌آمیزی اولیه محدود می‌شود، شامل حاشیه. با `true`، تاری می‌تواند خارج از این مرزها گسترش یابد. هیچ‌کدام از تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسهٔ زیر از همان پرکردن، حاشیه و ابعاد شکل در تمام مثال‌ها استفاده می‌کند. ردیف بالا `grow = false` را به‌کار می‌برد؛ ردیف پایین `grow = true` را استفاده می‌کند.

![مستطیل اصلی در مقایسه با شعاع‌های تاری 5 و 15 نقطه، با grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال Java یک مستطیل نارنجی با حاشیه آبی تیره ایجاد می‌کند، تاری 5 نقطه اعمال می‌کند و سپس با فراخوانی دوباره [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) به 15 نقطه تغییر می‌دهد. هر دو حالت تاری را ذخیره می‌کند، سپس [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) را فراخوانی کرده و شکل را بدون تاری ذخیره می‌کند.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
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

تاری شکل هم پرکردن و هم حاشیه را به‌صورت یک‌جا تحت تأثیر قرار می‌دهد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه تنها سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال به‌صورت مستقیم بر قالب افکت شکل بدون تبدیل به تصویر، تاری اعمال می‌کند.

## **اعمال پوشش پرکردن**

متد [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) یک شکل تنظیمات پایهٔ پرکردن را برمی‌گرداند. برای افزودن یک پرکردن دوم، [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) را فراخوانی کنید. سپس بر روی پوشش برگردانده‌شده توسط [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--)، متد [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) را برای تنظیم رنگ پوشش استفاده کنید. متد [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) مقدار یک [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) می‌گیرد که نحوه ترکیب دو پرکردن را کنترل می‌کند.

مثال مستطیل آبی اصلی را برای مقایسه نگه می دارد. یک پوشش مشکی جامد بر روی یک کپی اعمال می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) پوشش را حذف می‌کند تا پرکردن پایه نمایان شود.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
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

در PowerPoint، `Multiply` مستطیل آبی را تاریک می‌کند و `Screen` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: اصلی آبی، تاریک‌شده با Multiply، روشن‌شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **پرسش‌های متداول**

**آیا می‌توانم چند افکت را بر یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، بازتاب و درخشندگی را بر یک شکل ترکیب کنید تا ظاهر دینامیک‌تری ایجاد کنید.

**به چه اشکالی می‌توانم افکت اعمال کنم؟**

می‌توانید افکت‌ها را بر اشکال مختلفی از جمله autoshapes، نمودارها، جداول، تصاویر، اشیای SmartArt، اشیای OLE و موارد دیگر اعمال کنید.

**آیا می‌توانم افکت‌ها را بر اشکال گروهی اعمال کنم؟**

بله، می‌توانید افکت‌ها را بر اشکال گروهی اعمال کنید. افکت بر تمام گروه اعمال خواهد شد.