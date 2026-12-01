---
title: ایجاد و اعمال اثرات WordArt در جاوا
linktitle: WordArt
type: docs
weight: 110
url: /fa/java/wordart/
keywords:
- WordArt
- ایجاد WordArt
- قالب WordArt
- اثر WordArt
- اثر سایه
- اثر انعکاس
- اثر درخشندگی
- تبدیل WordArt
- اثر ۳بعدی
- اثر سایه بیرونی
- اثر سایه داخلی
- جاوا
- Aspose.Slides
description: "ایجاد و سفارشی‌سازی اثرات WordArt در Aspose.Slides برای جاوا. این راهنمای گام به گام به توسعه‌دهندگان کمک می‌کند تا ارائه‌ها را با متن‌های حرفه‌ای در جاوا بهبود بخشند."
---
## **مرور کلی**

## **ایجاد یک قالب WordArt ساده و اعمال آن بر روی متن**

مثال‌های زیر یک سبک WordArt ساده را با تنظیم متن، قلم، پر کردن الگو و حاشیه ایجاد می‌کنند.

هر مثال یک ارائه جدید می‌سازد و یک مستطیل به اولین اسلاید آن اضافه می‌کند؛ نیازی به فایل ورودی نیست. مثال اول متن را به «Aspose.Slides» تنظیم می‌کند. موقعیت و ابعاد شکل بر حسب پوینت اندازه‌گیری می‌شود:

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

قلم را به Arial Black با اندازه ۳۶ پوینت تنظیم کنید تا فرمت‌بندی واضح‌تر باشد:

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

یک الگوی [SmallGrid](https://reference.aspose.com/slides/java/com.aspose.slides/patternstyle/#SmallGrid) با پیش‌زمینه نارنجی تیره و پس‌زمینه سفید اعمال کنید، سپس حاشیه متن سیاه با عرض ۱ پوینت اضافه کنید:

```java
import com.aspose.slides.*;
import java.awt.Color;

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
    Color darkOrange = new Color(255, 140, 0);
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

![قالب ساده WordArt](WordArt_template.png)

## **اعمال اثرات دیگر WordArt**

مثال‌های زیر نشان می‌دهند چگونه می‌توان سایه‌ها، انعکاس‌ها، درخشندگی، تبدیل‌ها و اثرات ۳بعدی را بر متن اعمال کرد.

### **اعمال اثرات سایه بیرونی**

یک سایه بیرونی عمق می‌افزاید با قرار دادن سایه پشت متن. می‌توانید رنگ، جهت، فاصله، شعاع تاری، مقیاس و کشش آن را تنظیم کنید.

این مثال [enableOuterShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableOuterShadowEffect--) را فراخوانی می‌کند و سایه سیاه با شعاع تاری ۴ پوینت، جهت ۲۳۰ درجه و فاصله ۳۰ پوینت تنظیم می‌کند. مقادیر مقیاس ۱۰۰ سایه را حفظ می‌کنند، در حالی که کشش افقی آن را ۲۰ درجه می‌چرخاند. تبدیل آلفا شفافیت آن را به ۳۲٪ تنظیم می‌کند:

```java
import com.aspose.slides.*;
import java.awt.Color;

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

![اثر سایه بیرونی](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- وقتی سایه‌های بیرونی و پیش‌فرض همزمان استفاده شوند، تنها سایه بیرونی اعمال می‌شود.
- اگر سایه‌های بیرونی و داخلی همزمان فعال باشند، اثر نهایی به نسخه PowerPoint بستگی دارد. به عنوان مثال، در PowerPoint 2013، اثر دو برابر می‌شود، در حالی که در PowerPoint 2007 فقط سایه بیرونی اعمال می‌شود.
{{% /alert %}}

### **اعمال اثرات انعکاس**

یک انعکاس یک کپی آینه‌ای از متن ایجاد می‌کند. موقعیت، مقیاس، تاری و شفافیت آن را تنظیم کنید تا ظاهر دلخواه به دست آید.

این مثال [enableReflectionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableReflectionEffect--) را فراخوانی می‌کند و انعکاس را به صورت عمودی با مقیاس -۱۰۰٪ می‌چرخاند. از شعاع تاری ۰.۵ پوینت و فاصله ۴.۷۲ پوینت استفاده می‌کند. شفافیت از ۶۰٪ به ۰.۹٪ بین موقعیت‌های ۰٪ و ۶۰٪ طول انعکاس کاهش می‌یابد:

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

![اثر انعکاس](reflection_effect.png)

برای مقایسه بصری موقعیت‌های گرادیان، مقادیر شفافیت و زوایای محو شدن، به [Control the Reflection Fade](/slides/fa/java/shape-effect/#control-the-reflection-fade) مراجعه کنید.

### **اعمال اثرات درخشندگی**

یک درخشندگی یک حاشیه رنگی نرم اطراف متن اضافه می‌کند. رنگ، شفافیت و شعاع آن را تنظیم کنید تا اثر دلخواه را به دست آورید.

این مثال [enableGlowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableGlowEffect--) را فراخوانی می‌کند و درخشندگی قرمز با شفافیت ۵۴٪ و شعاع ۷ پوینت اعمال می‌کند:

```java
import com.aspose.slides.*;
import java.awt.Color;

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

![اثر درخشندگی](glow_effect.png)

### **اعمال تبدیلات WordArt**

تبدیلات WordArt متن را خم، کشیده یا شکل می‌دهند.

[setTransform](https://reference.aspose.com/slides/java/com.aspose.slides/textframeformat/#setTransform-byte-) را به [ArchUpPour](https://reference.aspose.com/slides/java/com.aspose.slides/textshapetype/#ArchUpPour) تنظیم کنید تا فریم متن به سمت بالا خم شود:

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
Aspose.Slides for Java مجموعه‌ای از [transformation types](https://reference.aspose.com/slides/java/com.aspose.slides/textshapetype/) از پیش تعریف شده را فراهم می‌کند.
{{% /alert %}}

### **اعمال اثرات ۳بعدی به اشکال و متن**

می‌توانید اثرات ۳بعدی را به یک شکل یا به متن آن اعمال کنید. برجسته‌سازی‌ها، برآمدگی، نورپردازی و تنظیمات دوربین ظاهر نهایی را کنترل می‌کنند.

مثال زیر از [ThreeDFormat](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/) برای افزودن برجسته‌سازی‌های دایره‌ای، برآمدگی نارنجی و کانتور قرمز تیره به مستطیل استفاده می‌کند. ابعاد برجسته، ارتفاع برآمدگی، عرض کانتور و عمق بر حسب پوینت هستند. یک متریال پلاستیکی، نورپردازی متعادل چرخیده ۴۰ درجه حول محور Z و دوربین پرسپکتیو ظاهر آن را تعریف می‌کند:

```java
import com.aspose.slides.*;
import java.awt.Color;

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

    Color orange = new Color(255, 165, 0);
    autoShape.getThreeDFormat().getExtrusionColor().setColor(orange);
    autoShape.getThreeDFormat().setExtrusionHeight(6);

    Color darkRed = new Color(139, 0, 0);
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

شکل حاصل:

![اثر ۳بعدی شکل](shape_3D_effect.png)

این مثال فرمت‌گذاری ۳بعدی مشابهی را به متن از طریق [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/java/com.aspose.slides/textframeformat/#getThreeDFormat--) اعمال می‌کند. برجسته‌سازی‌های کوچکتر لبه‌های حروف را شکل می‌دهند، در حالی که برآمدگی و نوردهی عمق متن را می‌دهند:

```java
import com.aspose.slides.*;
import java.awt.Color;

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

    Color orange = new Color(255, 165, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange);
    textFrame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6);

    Color darkRed = new Color(139, 0, 0);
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

متن حاصل:

![اثر ۳بعدی متن](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
اعمال اثرات ۳بعدی به متن یا شکل‌های آن—و تعامل بین این اثرات—بر اساس قواعد خاصی کنترل می‌شود. صحنه‌ای را در نظر بگیرید که هم متن و هم شکل حاوی آن را شامل می‌شود. یک اثر ۳بعدی شامل نمایش ۳بعدی شیء و صحنه‌ای است که در آن قرار دارد.

- اگر صحنه‌ای برای هر دو شکل و متن تنظیم شده باشد، صحنه شکل اولویت دارد و صحنه متن نادیده گرفته می‌شود.
- اگر شکل صحنه خود را نداشته باشد اما نمایش ۳بعدی داشته باشد، صحنه متن استفاده می‌شود.
- اگر شکل هیچ اثر ۳بعدی نداشته باشد، به‌صورت مسطح در نظر گرفته می‌شود و اثر ۳بعدی تنها به متن اعمال می‌شود.

این رفتارها به متدهای [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/#getLightRig--) و [ThreeDFormat.getCamera](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/#getCamera--) مرتبط هستند.
{{% /alert %}}

برای حفظ مسطح بودن متن و خوانا ماندن آن در حالی که قالب ۳بعدی شکل حفظ می‌شود، به [Keep Text Flat on a 3D Shape](/slides/fa/java/3d-presentation/) مراجعه کنید تا مقایسه‌ای از هر دو تنظیم و یک مثال کامل Java دریافت کنید.

## **سوالات متداول**

**آیا می‌توانم اثرات WordArt را با فونت‌ها یا اسکریپت‌های مختلف (مثلاً عربی، چینی) استفاده کنم؟**

بله، Aspose.Slides for Java از یونیکد پشتیبانی می‌کند و با تمام فونت‌ها و اسکریپت‌های اصلی سازگار است. اثرات WordArt مانند سایه، پر کردن و حاشیه بدون توجه به زبان قابل اعمال هستند، هرچند در دسترس بودن فونت و رندر ممکن است به فونت‌های سیستم وابسته باشد.

**آیا می‌توانم اثرات WordArt را به عناصر مستر اسلاید اعمال کنم؟**

بله، می‌توانید اثرات WordArt را به اشکال در اسلایدهای مستر، از جمله نگهدارنده‌های عنوان، فوترها یا متن پس‌زمینه اعمال کنید. تغییرات اعمال‌شده در طرح مستر در همه اسلایدهای مرتبط منعکس می‌شود.

**آیا اثرات WordArt بر حجم فایل ارائه تأثیر می‌گذارد؟**

به‌طور جزئی. اثرات WordArt مانند سایه‌ها، درخشندگی‌ها و پر کردن‌های گرادیان ممکن است به‌دلیل افزودن متادیتای فرم‌گذاری، حجم فایل را کمی افزایش دهند، اما تفاوت معمولاً ناچیز است.

**آیا می‌توانم پیش‌نمایش نتیجه اثرات WordArt را بدون ذخیره‌سازی ارائه ببینم؟**

بله، می‌توانید اسلایدهای حاوی WordArt را به تصاویر (مثلاً PNG، JPEG) با استفاده از [ISlide.getImage](https://reference.aspose.com/slides/java/com.aspose.slides/islide/#getImage--) یا اشکال جداگانه را با استفاده از [IShape.getImage](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getImage--) تبدیل کنید. این امکان پیش‌نمایش نتیجه در حافظه یا روی صفحه نمایش قبل از ذخیره یا خروجی گرفتن از ارائه کامل را می‌دهد.