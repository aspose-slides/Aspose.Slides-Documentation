---
title: ایجاد و اعمال افکت‌های وردآرت در اندروید
linktitle: وردآرت
type: docs
weight: 110
url: /fa/androidjava/wordart/
keywords:
- وردآرت
- ایجاد وردآرت
- قالب وردآرت
- افکت وردآرت
- افکت سایه
- افکت انعکاس
- افکت درخشندگی
- تبدیل وردآرت
- افکت 3بعدی
- افکت سایه خارجی
- افکت سایه داخلی
- اندروید
- جاوا
- Aspose.Slides
description: "ایجاد و سفارشی‌سازی افکت‌های وردآرت در Aspose.Slides برای اندروید از طریق جاوا. این راهنمای گام‌به‌گام به توسعه‌دهندگان کمک می‌کند تا ارائه‌ها را با متن حرفه‌ای در اندروید بهبود دهند."
---
## **بررسی کلی**

WordArt اثرها به شما امکان می‌دهند متن را با پرکننده‌ها، خطوط دور، سایه‌ها، انعکاس‌ها، درخشندگی، تبدیل‌ها و قالب‌بندی 3بعدی سبک‌بندی کنید. این مقاله توضیح می‌دهد چگونه این اثرها را در ارائه‌های PowerPoint با استفاده از Aspose.Slides برای Android از طریق Java ایجاد و سفارشی کنید، بدون نیاز به نصب Microsoft Office.

## **ایجاد الگوی ساده WordArt و اعمال آن بر متن**

مثال‌های زیر یک سبک ساده WordArt را با تنظیم متن، قلم، پرکننده الگو و خط دور می‌سازند.

هر مثال یک ارائه جدید ایجاد می‌کند و یک مستطیل به اسلاید اول آن اضافه می‌کند؛ نیازی به فایل ورودی نیست. مثال اول متن را به «Aspose.Slides» تنظیم می‌کند. موقعیت و ابعاد شکل بر حسب نقاط اندازه‌گیری می‌شود:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();

    IPortion portion = textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
} finally {
    presentation.dispose();
}
```

قلم را به Arial Black با اندازه 36 پوینت تنظیم کنید تا قالب‌بندی برجسته‌تر شود:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);
} finally {
    presentation.dispose();
}
```

یک الگوی [SmallGrid](https://reference.aspose.com/slides/androidjava/com.aspose.slides/patternstyle/#SmallGrid) با پیش‌زمینه نارنجی تیره و پس‌زمینه سفید اعمال کنید، سپس یک خط دور متن سیاه با عرض 1 پوینت اضافه کنید:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getFillFormat().setFillType(FillType.Pattern);
    int darkOrange = Color.rgb(255, 140, 0);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(darkOrange);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(Color.WHITE);
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(PatternStyle.SmallGrid);

    portion.getPortionFormat().getLineFormat().setWidth(1);
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(FillType.Solid);
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK);
} finally {
    presentation.dispose();
}
```

متن حاصل:

![الگوی ساده WordArt](WordArt_template.png)

## **اعمال سایر افکت‌های WordArt**

مثال‌های زیر نشان می‌دهند چگونه سایه‌ها، انعکاس‌ها، درخشندگی، تبدیل‌ها و افکت‌های 3بعدی را به متن اعمال کنید.

### **اعمال افکت‌های سایه خارجی**

یک سایه خارجی عمق می‌بخشد با قرار دادن سایه‌ای پشت متن. می‌توانید رنگ، جهت، فاصله، شعاع تاری، مقیاس و انحنا را سفارشی کنید.

این مثال تابع [enableOuterShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableOuterShadowEffect--) را فراخوانی می‌کند و یک سایه سیاه با شعاع تاری 4 پوینت، جهت 230 درجه و فاصله 30 پوینت تنظیم می‌کند. مقادیر مقیاس 100 اندازه سایه را حفظ می‌کند، در حالی که انحراف افقی آن را 20 درجه می‌تابد. تبدیل آلفا شفافیت را به 32٪ تنظیم می‌کند:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect();
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.BLACK);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.32f);
} finally {
    presentation.dispose();
}
```

متن حاصل:

![افکت سایه خارجی](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- وقتی سایه‌های خارجی و پیش‌فرض همزمان استفاده شوند، فقط سایه خارجی اعمال می‌شود.
- اگر سایه‌های خارجی و داخلی به‌صورت همزمان استفاده شوند، اثر نهایی به نسخه PowerPoint بستگی دارد. برای مثال، در PowerPoint 2013 اثر دو برابر می‌شود، در حالی که در PowerPoint 2007 فقط سایه خارجی اعمال می‌شود.
{{% /alert %}}

### **اعمال افکت‌های انعکاس**

یک انعکاس یک نسخه آینه‌ای از متن ایجاد می‌کند. می‌توانید موقعیت، مقیاس، تاری و شفافیت آن را برای کنترل ظاهر تنظیم کنید.

این مثال تابع [enableReflectionEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableReflectionEffect--) را فراخوانی می‌کند و انعکاس را به صورت عمودی با مقیاس -100٪ برگشت می‌دهد. از شعاع تاری 0.5 پوینت و فاصله 4.72 پوینت استفاده می‌کند. شفافیت از 60٪ به 0.9٪ بین موقعیت‌های 0٪ و 60٪ در طول انعکاس کاهش می‌یابد:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect();
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(0f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(0.9f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.BottomLeft);
} finally {
    presentation.dispose();
}
```

متن حاصل:

![افکت انعکاس](reflection_effect.png)

برای مقایسه بصری موقعیت‌های گرادیان، مقادیر شفافیت و زاویه محو شدن، به [Control the Reflection Fade](/slides/fa/androidjava/shape-effect/#control-the-reflection-fade) مراجعه کنید.

### **اعمال افکت‌های درخشندگی**

یک درخشندگی یک خط دور رنگی نرم اطراف متن اضافه می‌کند. می‌توانید رنگ، شفافیت و شعاع آن را برای کنترل افکت تنظیم کنید.

این مثال تابع [enableGlowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableGlowEffect--) را فراخوانی می‌کند و یک درخشندگی قرمز با شفافیت 54٪ و شعاع 7 پوینت اعمال می‌کند:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableGlowEffect();
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(Color.RED);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.54f);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7);
} finally {
    presentation.dispose();
}
```

متن حاصل:

![افکت درخشندگی](glow_effect.png)

### **اعمال تبدیل‌های WordArt**

تبدیل‌های WordArt متن را خم، کشیده یا منحنی می‌کنند.

تابع [setTransform](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textframeformat/#setTransform-byte-) را به [ArchUpPour](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textshapetype/#ArchUpPour) تنظیم کنید تا تمام فریم متن به سمت بالا منحنی شود:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");
    textFrame.getTextFrameFormat().setTransform(TextShapeType.ArchUpPour);
} finally {
    presentation.dispose();
}
```

متن حاصل:

![تبدیل WordArt](transform_effect.png)

{{% alert color="info" title="Note" %}}

Aspose.Slides برای Android از طریق Java مجموعه‌ای از [انواع تبدیل](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textshapetype/) از پیش تعریف‌شده را فراهم می‌کند.
{{% /alert %}}

### **اعمال افکت‌های 3بعدی بر اشکال و متن**

می‌توانید افکت‌های 3بعدی را بر شکل یا متن آن اعمال کنید. برجستگی‌ها، اکستروژن، نورپردازی و تنظیمات دوربین ظاهر نهایی را کنترل می‌کنند.

مثال زیر از [ThreeDFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/threedformat/) برای افزودن برجستگی‌های دایره‌ای، اکستروژن نارنجی و کنتور سرخ تیره به مستطیل استفاده می‌کند. ابعاد برجستگی، ارتفاع اکستروژن، عرض کنتور و عمق بر حسب پوینت‌اند. یک ماده پلاستیکی، نورپردازی متعادل که 40 درجه حول محور Z چرخیده و دوربین پرسپکتیو ظاهر آن را تعیین می‌کنند:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    autoShape.getTextFrame().setText("Aspose.Slides");

    autoShape.getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelBottom().setHeight(10.5);
    autoShape.getThreeDFormat().getBevelBottom().setWidth(10.5);

    autoShape.getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelTop().setHeight(12.5);
    autoShape.getThreeDFormat().getBevelTop().setWidth(11);

    int orange = Color.rgb(255, 165, 0);
    autoShape.getThreeDFormat().getExtrusionColor().setColor(orange);
    autoShape.getThreeDFormat().setExtrusionHeight(6);

    int darkRed = Color.rgb(139, 0, 0);
    autoShape.getThreeDFormat().getContourColor().setColor(darkRed);
    autoShape.getThreeDFormat().setContourWidth(1.5);

    autoShape.getThreeDFormat().setDepth(3);

    autoShape.getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    autoShape.getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    autoShape.getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    autoShape.getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    autoShape.getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

![افکت 3بعدی شکل](shape_3D_effect.png)

این مثال قالب‌بندی 3بعدی مشابهی را بر متن از طریق [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/textframeformat/#getThreeDFormat--) اعمال می‌کند. برجستگی‌های کوچکتر لبه‌های حروف را شکل می‌دهند، در حالی که اکستروژن و نورپردازی به متن عمق می‌بخشند:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5);

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4);

    int orange = Color.rgb(255, 165, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange);
    textFrame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6);

    int darkRed = Color.rgb(139, 0, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(darkRed);
    textFrame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5);

    textFrame.getTextFrameFormat().getThreeDFormat().setDepth(3);

    textFrame.getTextFrameFormat().getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    textFrame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

![افکت 3بعدی متن](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
کاربرد افکت‌های 3بعدی بر متن یا شکل‌های آن—و تعامل بین این افکت‌ها—طبق قوانین خاصی تنظیم می‌شود. صحنه‌ای را در نظر بگیرید که شامل هم متن و هم شکلی است که آن را دربر می‌گیرد. یک افکت 3بعدی شامل نمایش 3بعدی شیء و صحنه‌ای است که در آن قرار دارد.

- اگر یک صحنه برای هر دو، شکل و متن، تعیین شده باشد، صحنه شکل اولویت دارد و صحنه متن نادیده گرفته می‌شود.
- اگر شکل صحنه خاص خود را نداشته باشد اما نمای 3بعدی داشته باشد، صحنه متن استفاده می‌شود.
- اگر شکل اصلاً افکت 3بعدی نداشته باشد، به‌عنوان صاف در نظر گرفته می‌شود و افکت 3بعدی فقط بر متن اعمال می‌شود.

این رفتارها به متدهای [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/androidjava/com.aspose.slides/threedformat/#getLightRig--) و [ThreeDFormat.getCamera](https://reference.aspose.com/slides/androidjava/com.aspose.slides/threedformat/#getCamera--) مرتبط است.
{{% /alert %}}

برای حفظ متن به‌صورت صاف و قابل خواندن در حالی که قالب‌بندی 3بعدی شکل حفظ می‌شود، به [Keep Text Flat on a 3D Shape](/slides/fa/androidjava/3d-presentation/) مراجعه کنید تا مقایسه‌ای از هر دو تنظیم و یک مثال کامل Java دریافت کنید.

## **سوالات متداول**

**آیا می‌توانم از افکت‌های WordArt با قلم‌ها یا اسکریپت‌های مختلف (مثلاً عربی، چینی) استفاده کنم؟**

بله، Aspose.Slides برای Android از طریق Java پشتیبانی Unicode را داراست و با تمام قلم‌ها و اسکریپت‌های اصلی کار می‌کند. افکت‌های WordArt مانند سایه، پرکننده و خط دور می‌توانند بدون درنظر گرفتن زبان اعمال شوند، هرچند در دسترس بودن قلم و رندر ممکن است به قلم‌های سیستم وابسته باشد.

**آیا می‌توانم افکت‌های WordArt را بر عناصر مستر اسلاید اعمال کنم؟**

بله، می‌توانید افکت‌های WordArt را بر اشکال موجود در اسلایدهای مستر، از جمله جای‌نگهدارهای عنوان، فوترها یا متن پس‌زمینه اعمال کنید. تغییرات انجام‌شده در طرح مستر در تمام اسلایدهای مرتبط بازتاب خواهد یافت.

**آیا افکت‌های WordArt بر حجم فایل ارائه تأثیر می‌گذارند؟**

به‌طور جزئی. افکت‌های WordArt مانند سایه‌ها، درخشندگی و پرکننده‌های گرادیان ممکن است کمی حجم فایل را به دلیل افزودن داده‌های فرمت‌بندی افزایش دهند، اما معمولاً این تفاوت ناچیز است.

**آیا می‌توانم نتیجه افکت‌های WordArt را بدون ذخیرهٔ ارائه پیش‌نمایش کنم؟**

بله، می‌توانید اسلایدهای حاوی WordArt را به تصویر (مثلاً PNG، JPEG) با استفاده از [ISlide.getImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/#getImage--) رندر کنید، یا اشکال جداگانه را با [IShape.getImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getImage--) رندر کنید. این امکان را می‌دهد که نتیجه را در حافظه یا روی صفحه نمایش قبل از ذخیره یا خروجی گرفتن از ارائه کامل پیش‌نمایش کنید.