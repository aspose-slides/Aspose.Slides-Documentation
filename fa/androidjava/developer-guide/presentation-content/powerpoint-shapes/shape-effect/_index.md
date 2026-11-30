---
title: اعمال افکت‌های شکل در ارائه‌ها بر روی اندروید
linktitle: افکت شکل
type: docs
weight: 30
url: /fa/androidjava/shape-effect/
keywords:
- افکت شکل
- افکت سایه
- افکت بازتاب
- افکت درخشندگی
- افکت لبه‌های نرم
- قالب افکت
- PowerPoint
- ارائه
- Android
- Java
- Aspose.Slides
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفته شکل با Aspose.Slides برای اندروید از طریق جاوا تبدیل کنید—اسلایدهای چشم‌نواز و حرفه‌ای را در عرض چند ثانیه ایجاد کنید."
---
## **مقدمه**

در حالی که افکت‌ها در پاورپوینت می‌توانند برای برجسته‌کردن یک شکل استفاده شوند، آن‌ها با [پرکننده‌ها](/slides/fa/androidjava/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از افکت‌های پاورپوینت می‌توانید بازتاب‌های قابل‌قانع در یک شکل ایجاد کنید، نور درخشان یک شکل را پخش کنید و غیره.

![اثر شکل](shape-effect.png)

پاورپوینت شش افکت ارائه می‌دهد که می‌توانند بر روی شکل‌ها اعمال شوند. می‌توانید یک یا چند افکت را بر یک شکل اعمال کنید.

برخی ترکیب‌های افکت بهتر از سایرین به نظر می‌رسند. به همین دلیل، پاورپوینت گزینه‌هایی تحت **Preset** ارائه می‌دهد. گزینه‌های Preset ترکیبی از دو یا چند افکت هستند که شناخته شده‌اند که ظاهر خوبی داشته باشند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب ندارید.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) ارائه می‌دهد که به شما امکان می‌دهد همان افکت‌ها را بر روی شکل‌ها در ارائه‌های پاورپوینت اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides for Android via Java از سایه‌های بیرونی و داخلی برای شکل‌ها پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع محو شدن آن‌ها را برای مطابقت با طراحی ارائه خود سفارشی کنید.

### **اعمال سایه بیرونی**

از سایه بیرونی برای برجسته‌کردن یک کارت یا پنل در مقابل پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل گسترش می‌یابد و این حس را ایجاد می‌کند که شکل بالای اسلاید بالا آمده است. رنگ، جهت، فاصله و شعاع محو شدن آن را برای هماهنگی با نورپردازی و استایل الگوی خود تنظیم کنید.

این کد جاوا نشان می‌دهد چگونه به یک مستطیل [outer shadow effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) اعمال شود:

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

![اثر سایه](shadow_effect.png)

#### **کنترل جهت سایه هنگامی که یک شکل می‌چرخد**

به طور پیش‌فرض، سایه بیرونی همراه با شکل می‌چرخد. برای اینکه شکل‌های دارای چرخش‌های مختلف از همان جهت نور دریافت کنند، با `false` به متد [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) فراخوانی کنید و با [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) جهت یکسانی به سایه‌هایشان بدهید.

مثال دو پیکان آبی با سایه‌های خاکستری که ۴۲ نقطه به سمت راست (۰°) جابجا شده‌اند، ایجاد می‌کند. سپس اسلاید را کپی می‌کند و هر دو پیکان را ۹۰° ساعت‌گرد می‌چرخاند.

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

در اسلاید دوم، پیکان چپ سایه خود را به سمت پایین می‌اندازد، در حالی که پیکان راست هنوز سایه را به سمت راست می‌اندازد. جهت تنظیم‌شده برای هر دو سایه ۰° باقی می‌ماند.

![رندرینگ پاورپوینت قبل و بعد از چرخش ۹۰°. هر دو سایه در سمت راست شروع می‌شوند. پس از چرخش، سایه زیر پیکان چپ حرکت می‌کند و در سمت راست پیکان راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازآفرینی استایل بصری یک الگو، از سایه داخلی برای ایجاد ظاهر فرورفتگی کارت یا پنل استفاده کنید. سایه بیرونی خارج از شکل گسترش می‌یابد و باعث می‌شود شکل بالا آمده به نظر برسد، در حالی که سایه داخلی لبه‌های داخلی شکل را سایه‌دار می‌کند.

با فراخوانی [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--)، سپس سایه‌ای که توسط [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--) برگردانده می‌شود، پیکربندی کنید. مقادیر بزرگتر شعاع محو، لبه‌های نرم‌تری تولید می‌کند.

این مثال جاوا یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و آن را به‌عنوان فایل PPTX ذخیره می‌نماید. جهت سایه ۲۲۵ درجه، فاصله آن ۷ نقطه و شعاع محو ۶ نقطه است:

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

![مستطیل آبی روشن با سایه داخلی](inner_shadow_effect.png)

برای حذف سایه داخلی، بر روی فرمت افکت شکل متد [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) را فراخوانی کنید.

### **اعمال، تغییر و حذف یک سایه پیش‌تنظیم‌شده**

متد [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) را صدا بزنید و با [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) یک [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/) را انتخاب کنید. برای تغییر سبک، پیش‌تنظیم را روی همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خطوط مرزی حفظ می‌شوند، متد [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) را فراخوانی کنید.

این مثال چهار مرحله را به‌صورت کنار هم بر روی یک اسلاید نشان می‌دهد. هر دو سایه ۱۰ نقطه جابجا شده‌اند. جهت ۲۲۵° اولین سایه را بالای سمت چپ مستطیل قرار می‌دهد و ۴۵° دومین سایه را زیر و سمت راست.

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

| اصلی | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![سایه‌افت پایین/چپ](preset_shadow_top_left.png) | ![سایه‌افت پایین/راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال افکت بازتاب**

برای اعمال افکت بازتاب در Aspose.Slides for Android via Java می‌توانید بازتابی شبیه آینه به شکل‌ها اضافه کنید و پارامترهایی مثل فاصله، شفافیت و اندازه را تنظیم کنید. این افکت ظاهر ارائه‌های شما را با دادن ظاهری صیقلی و شیک به شکل‌ها ارتقا می‌دهد. پیاده‌سازی آن با کد ساده است و امکان اعمال سریع در چندین عنصر برای داشتن طراحی یکنواخت را فراهم می‌کند.

این کد جاوا نشان می‌دهد چگونه به یک شکل [reflection effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) اعمال شود:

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

## **اعمال افکت درخشندگی**

برای اعمال افکت درخشندگی به یک شکل در Aspose.Slides for Android via Java می‌توانید هاله‌ای نرم و روشن اطراف شکل‌ها اضافه کنید و ویژگی‌هایی مثل رنگ و اندازه را تنظیم کنید. این افکت به برجسته‌کردن شکل‌ها کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه شما می‌افزاید. پیاده‌سازی آن با کد کم امکان‌پذیر است و ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد جاوا نشان می‌دهد چگونه به یک شکل [glow effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) اعمال شود:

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

![اثر درخشندگی](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال افکت لبه‌های نرم در Aspose.Slides for Android via Java می‌توانید انتقالی صاف و محو در اطراف لبه‌های یک شکل ایجاد کنید. این افکت ظاهر ظریف‌تر و نرم‌تری می‌دهد که برای طرح‌هایی که به ظاهر ملایم نیاز دارند مناسب است. می‌توانید به راحتی پارامترهایی مثل شعاع را تنظیم کنید تا افکت دلخواه را بر روی شکل‌های مختلف ارائه خود اعمال کنید.

این کد جاوا نشان می‌دهد چگونه به یک شکل [soft edges effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) اعمال شود:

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

## **اعمال افکت محو شدن**

از محو شدن شکل برای نرم کردن پرکننده و خطوط مرزی شکل استفاده کنید در حالی که شکل قابل ویرایش باقی می‌ماند. بر روی فرمت افکت شکل متد [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) را صدا بزنید. شعاع بر حسب نقطه (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگتر محو شدن قوی‌تری تولید می‌کنند. شعاع صفر ظاهر را بدون تغییر می‌گذارد.

تنظیم [getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) مرزهای قابل مشاهده افکت را کنترل می‌کند. با `false`، محو شدن به مرزهای رنگ‌آمیزی اصلی، شامل خط مرزی، محدود می‌شود. با `true`، محو شدن می‌تواند فراتر از آن مرزها گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهد.

مقایسه زیر از همان پرکننده، خط مرزی و ابعاد شکل در همه حالات استفاده می‌کند. ردیف بالایی `grow = false` دارد؛ ردیف پایین `grow = true`.

![مستطیل اصلی مقایسه‌شده با شعاع محو ۵ و ۱۵ نقطه، با grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال جاوا یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، محو ۵ نقطه‌ای اعمال می‌کند و سپس با فراخوانی دوباره [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) به ۱۵ نقطه تغییر می‌دهد. هر دو حالت محو را ذخیره می‌کند، سپس متد [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) را فراخوانی کرده و شکل را بدون محو ذخیره می‌کند.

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

محو شدن شکل هم پرکننده و هم خطوط مرزی را تحت تاثیر قرار می‌دهد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که محو سایه تنها سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر کار می‌کنند؛ این مثال محو را مستقیماً بر فرمت افکت شکل بدون تبدیل شکل به تصویر اعمال می‌کند.

## **اعمال افکت پوشش پرکننده**

متد [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) یک شکل تنظیمات پایه پرکننده آن را بر می‌گرداند. برای افزودن پرکننده دوم متد [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) را صدا بزنید. بر روی پوشش برگردانده شده توسط [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) متد [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) را فراخوانی کنید تا رنگ پوشش را تنظیم کنید. متد [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) یک مقدار [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) می‌گیرد که چگونگی ترکیب دو پرکننده را کنترل می‌کند.

مثال شکل آبی اصلی را برای مقایسه نگه می‌دارد. یک پوشش ثابت مرجانی به یک کپی اعمال می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، متد [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) پوشش را حذف می‌کند تا پرکننده پایه نمایان شود.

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

در پاورپوینت، `Multiply` مستطیل آبی را تیره می‌کند و `Screen` روشن می‌کند. پس از حذف پوشش، مستطیل نهایی با اصلی مطابقت دارد.

![چهار مستطیل در پاورپوینت، از چپ به راست: اصلی آبی، تیره‌شده با Multiply، روشن‌شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **پرسش‌های متداول**

**آیا می‌توانم چندین افکت را روی یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، بازتاب و درخشندگی را بر روی یک شکل ترکیب کنید تا ظاهر پویاتر و جذاب‌تری ایجاد شود.

**کدام شکل‌ها می‌توانم افکت اعمال کنم؟**

می‌توانید افکت‌ها را بر روی انواع شکل‌ها، از جمله اشکال خودکار، نمودارها، جداول، تصاویر، اشیای SmartArt، اشیای OLE و موارد دیگر اعمال کنید.

**آیا می‌توانم افکت‌ها را به شکل‌های گروهی اعمال کنم؟**

بله، می‌توانید افکت‌ها را به شکل‌های گروهی اعمال کنید. افکت بر کل گروه اعمال خواهد شد.