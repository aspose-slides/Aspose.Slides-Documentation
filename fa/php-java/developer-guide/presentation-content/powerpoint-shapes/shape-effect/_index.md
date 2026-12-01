---
title: اعمال افکت‌های شکل در ارائه‌ها با استفاده از PHP
linktitle: افکت شکل
type: docs
weight: 30
url: /fa/php-java/shape-effect/
keywords:
- افکت شکل
- افکت سایه
- افکت انعکاس
- افکت نوردهی
- افکت لبه‌های نرم
- قالب افکت
- PowerPoint
- ارائه
- PHP
- Aspose.Slides
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفته شکل با Aspose.Slides برای PHP از طریق Java تبدیل کنید—در چند ثانیه اسلایدهای چشمگیر و حرفه‌ای بسازید."
---
## **مقدمه**

در حالی که افکت‌ها در پاورپوینت می‌توانند برای برجسته کردن یک شکل استفاده شوند، آنها با [پرکردن](/slides/fa/php-java/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از افکت‌های پاورپوینت می‌توانید انعکاس‌های قانع‌کننده روی یک شکل ایجاد کنید، درخشندگی شکل را گسترش دهید و غیره.

![اثر شکل](shape-effect.png)

PowerPoint شش افکت ارائه می‌دهد که می‌توانند بر روی اشکال اعمال شوند. می‌توانید یک یا چند افکت را بر روی یک شکل اعمال کنید.

برخی ترکیب‌های افکت بهتر از دیگران به نظر می‌رسند. به همین دلیل، PowerPoint گزینه‌هایی تحت **Preset** ارائه می‌دهد. گزینه‌های Preset ترکیبی از دو یا چند افکت هستند که به‌خوبی شناخته شده‌اند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب ندارید.

Aspose.Slides ویژگی‌ها و متدهایی زیر کلاس [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) فراهم می‌کند که به شما اجازه می‌دهد همان افکت‌ها را بر روی اشکال در ارائه‌های PowerPoint اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides for PHP via Java از سایه‌های خارجی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع تاری آنها را برای هماهنگی با طراحی ارائه خود سفارشی کنید.

### **اعمال سایه خارجی**

از سایه خارجی استفاده کنید تا یک کارت یا پنل در برابر پس‌زمینه اسلاید برجسته شود. سایه از لبه‌های شکل فراتر می‌رود و این حس را ایجاد می‌کند که شکل بالاتر از اسلاید قرار دارد. رنگ، جهت، فاصله و شعاع تاری آن را برای هماهنگی با نور و استایل الگوی خود تنظیم کنید.

این کد PHP نشان می‌دهد چگونه [outer shadow effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) را بر روی یک مستطیل اعمال کنید:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableOuterShadowEffect();
    $shadowColor = new Java("java.awt.Color", 169, 169, 169);
    $shape->getEffectFormat()->getOuterShadowEffect()->getShadowColor()->setColor($shadowColor);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDistance(10);
    $shape->getEffectFormat()->getOuterShadowEffect()->setDirection(45);

    $presentation->save("shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![اثر سایه](shadow_effect.png)

#### **کنترل جهت سایه هنگام چرخش شکل**

به‌صورت پیش‌فرض، سایه خارجی همراه با شکل می‌چرخد. برای اینکه شکل‌هایی با چرخش‌های مختلف از همان جهت نوردهی شوند، فراخوانی کنید [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) با `false` و از [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) برای دادن همان جهت به سایه‌ها استفاده کنید.

مثال دو پیکان آبی با سایه‌های خاکستری که 42 پوینت به سمت راست (0°) جابجا شده‌اند ایجاد می‌کند. سپس اسلاید را کپی می‌کند و هر دو پیکان را 90° ساعتگرد می‌چرخاند.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $before = $presentation->getSlides()->get_Item(0);
    
    $left = $before->getShapes()->addAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
    $left->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $left->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $left->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $left->getEffectFormat()->enableOuterShadowEffect();
    $shadow = $left->getEffectFormat()->getOuterShadowEffect();
    $shadow->getShadowColor()->setColor(java("java.awt.Color")->GRAY);
    $shadow->setDirection(0);
    $shadow->setDistance(42);
    $shadow->setBlurRadius(0);
    $shadow->setRotateShadowWithShape(true);

    $right = $before->getShapes()->addClone($left);
    $right->setX(395);
    $right->getEffectFormat()->getOuterShadowEffect()->setRotateShadowWithShape(false);

    $after = $presentation->getSlides()->addClone($before);
    foreach ($after->getShapes()->toArray() as $arrow) {
        $arrow->setRotation(90);
    }

    $presentation->save("arrow_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

در اسلاید دوم، پیکان سمت چپ سایه خود را به سمت پایین می‌اندازد، در حالی که پیکان سمت راست همچنان سایه خود را به سمت راست می‌اندازد. جهت تنظیم‌شده برای هر دو سایه 0° باقی می‌ماند.

![رندر PowerPoint قبل و بعد از چرخش 90° . هر دو سایه ابتدا در سمت راست بودند. پس از چرخش، سایه به زیر پیکان چپ منتقل شد و در سمت راست پیکان راست باقی ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازتولید استایل بصری یک الگو، از سایه داخلی استفاده کنید تا یک کارت یا پنل ظاهر فرو رفته داشته باشد. یک سایه خارجی بیرون شکل گسترش می‌یابد و آن را بالا می‌آورد، در حالی که یک سایه داخلی لبه‌های داخلی را سایه‌دار می‌کند.

فراخوانی کنید [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect)، سپس سایه‌ای که توسط [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect) بازگردانده می‌شود را پیکربندی کنید. مقادیر بزرگتر شعاع تاری لبه‌های نرم‌تری تولید می‌کند.

این مثال PHP یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و به‌عنوان فایل PPTX ذخیره می‌کند. جهت سایه 225 درجه، فاصله آن 7 پوینت و شعاع تاری 6 پوینت است:

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 20, 20, 200, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 173, 216, 230);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $shape->getEffectFormat()->enableInnerShadowEffect();
    $shadow = $shape->getEffectFormat()->getInnerShadowEffect();
    $shadowColor = new Java("java.awt.Color", 105, 105, 105);
    $shadow->getShadowColor()->setColor($shadowColor);
    $shadow->setDirection(225);
    $shadow->setDistance(7);
    $shadow->setBlurRadius(6);

    $presentation->save("inner_shadow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![مستطیل آبی روشن با سایه داخلی](inner_shadow_effect.png)

برای حذف سایه داخلی، فراخوانی کنید [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) روی فرمت افکت شکل.

### **اعمال، تغییر و حذف سایه پیش‌تنظیم**

فراخوانی کنید [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) برای فعال‌سازی سایه پیش‌تنظیم. از [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) برای انتخاب یک [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) یا تعویض به سبک دیگر روی همان شکل استفاده کنید. فراخوانی کنید [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) برای حذف سایه در حالی که پر و خط مرزی حفظ می‌شوند.

این مثال PHP مستطیل را پس از هر یک از سه مرحلهٔ اول کلون می‌کند تا بتوانید هر چهار مرحله را به‌صورت کنار هم بر روی یک اسلاید مقایسه کنید. هر دو سایه 10 پوینت جابجا شده‌اند. جهت 225° سایهٔ اول را بالای سمت چپ مستطیل قرار می‌دهد و 45° سایهٔ دوم را پایین سمت راست.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\PresetShadowType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(800, 120, SlideSizeScaleType::DoNotScale);
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $shape = $shapes->addAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 70, 130, 180);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $lineFill = $shape->getLineFormat()->getFillFormat();
    $lineFill->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $lineFill->getSolidFillColor()->setColor($lineColor);
    $shape->getTextFrame()->setText("No shadow");
    $paragraph = $shape->getTextFrame()->getParagraphs()->get_Item(0);
    $paragraph->getParagraphFormat()->getDefaultPortionFormat()->setFontHeight(14);
    $shapes->addClone($shape);

    $shape->setX(215);
    $effects = $shape->getEffectFormat();
    $effects->enablePresetShadowEffect();
    $shadow = $effects->getPresetShadowEffect();
    $shadow->setPreset(PresetShadowType::TopLeftDropShadow);
    $shadow->setDistance(10);
    $shadow->setDirection(225);
    $shape->getTextFrame()->setText("TopLeftDropShadow");
    $shapes->addClone($shape);

    $shape->setX(415);
    $shadow->setPreset(PresetShadowType::BottomRightDropShadow);
    $shadow->setDirection(45);
    $shape->getTextFrame()->setText("BottomRightDropShadow");
    $shapes->addClone($shape);

    $shape->setX(615);
    $effects->disablePresetShadowEffect();
    $shape->getTextFrame()->setText("No shadow");

    $presentation->save("preset_shadows.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

| اصلی | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![سایه DropShadow بالا سمت چپ](preset_shadow_top_left.png) | ![سایه DropShadow پایین سمت راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال افکت انعکاس**

برای اعمال افکت انعکاس در Aspose.Slides for PHP via Java، می‌توانید یک انعکاس شبیه آینه به اشکال اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت زیبایی ارائه‌های شما را با دادن ظاهری صیقلی و پیشرفته به اشکال ارتقا می‌دهد. پیاده‌سازی آن با کد ساده آسان است و امکان استفاده سریع در چندین عنصر برای طراحی یک‌دست را فراهم می‌کند.

این کد PHP نشان می‌دهد چگونه [reflection effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) را بر روی یک شکل اعمال کنید:

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableReflectionEffect();
    $shape->getEffectFormat()->getReflectionEffect()->setRectangleAlign(RectangleAlignment::Bottom);
    $shape->getEffectFormat()->getReflectionEffect()->setDirection(90);
    $shape->getEffectFormat()->getReflectionEffect()->setDistance(40);
    $shape->getEffectFormat()->getReflectionEffect()->setBlurRadius(2);

    $presentation->save("reflection_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![اثر انعکاس](reflection_effect.png)

### **کنترل محو شدن انعکاس**

[setStartPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartPosAlpha) و [setEndPosAlpha](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndPosAlpha) **کجا** محو شدن را شروع و پایان می‌دهند، به‌صورت درصدی از فاصله در طول گرادیان. [setStartReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setStartReflectionOpacity) و [setEndReflectionOpacity](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setEndReflectionOpacity) **چقدر مات** انعکاس را در آن موقعیت‌ها تعیین می‌کنند. برای مثال، با موقعیت‌های 0% و 50% و مات‌بودن‌های 80% و 0%، انعکاس با 80% مات‌بودن شروع می‌شود و در نیمهٔ مسیر به‌تمامی شفاف می‌شود.

[setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setDirection) زاویه‌ای را که انعکاس از شکل جابجا می‌شود تنظیم می‌کند. [setFadeDirection](https://reference.aspose.com/slides/php-java/aspose.slides/reflection/#setFadeDirection) زاویه‌ای را که شفافیت تغییر می‌کند تعیین می‌کند. مثال تمام پنج انعکاس را زیر مستطیل‌های خود قرار می‌دهد و مقیاس، فاصله و تاری آنها را یکسان نگه می‌دارد.

```php
use aspose\slides\Presentation;
use aspose\slides\RectangleAlignment;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\SlideSizeScaleType;

$presentation = new Presentation();
try {
    $presentation->getSlideSize()->setSize(720, 200, SlideSizeScaleType::DoNotScale);
    $slide = $presentation->getSlides()->get_Item(0);

    // موقعیت شروع (%)، موقعیت پایان (%), شفافیت شروع (%), شفافیت پایان (%), زاویه محو شدن (درجه).
    $settings = [
        [0, 100, 80, 0, 90],
        [50, 100, 80, 0, 90],
        [0, 50, 80, 0, 90],
        [0, 100, 50, 25, 90],
        [0, 100, 80, 0, 0]
    ];

    foreach ($settings as $i => $fade) {
        $x = 16 + 144 * $i;

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 48, 112, 62);
        $shape->getEffectFormat()->enableReflectionEffect();
        $reflection = $shape->getEffectFormat()->getReflectionEffect();
        $reflection->setRectangleAlign(RectangleAlignment::Bottom);
        $reflection->setDirection(90);
        $reflection->setDistance(6);
        $reflection->setScaleHorizontal(100);
        $reflection->setScaleVertical(-100);
        $reflection->setBlurRadius(0);
        $reflection->setStartPosAlpha($fade[0]);
        $reflection->setEndPosAlpha($fade[1]);
        $reflection->setStartReflectionOpacity($fade[2]);
        $reflection->setEndReflectionOpacity($fade[3]);
        $reflection->setFadeDirection($fade[4]);
    }

    $presentation->save("reflection_fade.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![پنج مستطیل برچسب‌دار در یک ردیف. چهار انعکاس اول به سمت پایین محو می‌شوند و آخری به سمت راست.](reflection_fade.png)

تصویر نشان‌دهندهٔ پنج تنظیم از چپ به راست است.

- **خط پایه.** شفافیت از 80% به 0% در تمام ارتفاع انعکاس کاهش می‌یابد.
- **شروع دیرتر.** نیمهٔ بالایی در 80% شفافیت باقی می‌ماند. محو شدن از نیمهٔ مسیر شروع می‌شود.
- **پایان زودتر.** انعکاس در نیمهٔ مسیر به 0% شفافیت می‌رسد و نیمهٔ پایین شفاف می‌شود.
- **شفافیت‌های متفاوت.** محو شدن تمام ارتفاع را پوشش می‌دهد، از 50% شفافیت شروع می‌شود و در 25% به پایان می‌رسد، بنابراین لبهٔ پایین همچنان قابل مشاهده است.
- **محو شدن افقی.** آخرین مستطیل را با خط پایه در سمت چپ مقایسه کنید. هر دو انعکاس به‌صورت 90° به سمت پایین جابجا شده‌اند. تغییر زاویهٔ محو شدن از 90° به 0° گرادیان را به سمت راست می‌چرخاند.

## **اعمال افکت نوردهی**

برای اعمال افکت نوردهی به یک شکل در Aspose.Slides for PHP via Java، می‌توانید یک هالهٔ نرم و درخشان اطراف اشکال اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم کنید. این افکت به برجسته شدن اشکال کمک می‌کند و عنصر بصری جذاب و چشم‌نواز به ارائهٔ شما می‌افزاید. پیاده‌سازی آن با کمترین کد آسان است و ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد PHP نشان می‌دهد چگونه [glow effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) را بر روی یک شکل اعمال کنید:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 100);
    $shape->getEffectFormat()->enableGlowEffect();
    $shape->getEffectFormat()->getGlowEffect()->getColor()->setColor(java("java.awt.Color")->MAGENTA);
    $shape->getEffectFormat()->getGlowEffect()->setRadius(15);

    $presentation->save("glow_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![اثر نوردهی](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال افکت لبه‌های نرم در Aspose.Slides for PHP via Java، می‌توانید یک انتقال صاف و تاری در اطراف لبه‌های یک شکل ایجاد کنید. این افکت ظاهر ملایم‌تر و پالوده‌تری می‌بخشد، که برای طرح‌هایی که نیاز به ظاهر ملایم دارند مناسب است. می‌توانید به‌سادگی پارامترهایی مانند شعاع را تنظیم کنید تا اثر موردنظر را بر روی اشکال مختلف در ارائهٔ خود به‌دست آورید.

این کد PHP نشان می‌دهد چگونه [soft edges effect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) را بر روی یک شکل اعمال کنید:

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::RoundCornerRectangle, 20, 20, 200, 150);
    $shape->getEffectFormat()->enableSoftEdgeEffect();
    $shape->getEffectFormat()->getSoftEdgeEffect()->setRadius(8);

    $presentation->save("soft_edges_effect.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

![اثر لبه‌های نرم](soft_edges_effect.png)

## **اعمال افکت تاری**

از تاری شکل برای نرم کردن پر و خط مرزی شکل استفاده کنید در حالی که شکل قابل ویرایش می‌ماند. فراخوانی کنید [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) روی فرمت افکت شکل. شعاع بر حسب پوینت (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیر منفی استفاده کنید؛ مقادیر بزرگتر تاری قوی‌تری می‌سازند. شعاع صفر ظاهر را تغییر نمی‌دهد.

تنظیم [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) مرزهای قابل رؤیت اثر را کنترل می‌کند. با `false`، تاری به مرزهای اصلی نقاشی (از جمله خط مرزی) محدود می‌شود. با `true`، تاری می‌تواند فراتر از این مرزها گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسهٔ زیر از همان پر، خط مرزی و ابعاد شکل استفاده می‌کند. ردیف بالا `grow = false` دارد؛ ردیف پایین `grow = true` دارد.

![مستطیل اصلی مقایسه شده با شعاع‌های تاری 5 و 15 نقطه، با grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال PHP یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تاری 5 پوینتی اعمال می‌کند و سپس با فراخوانی دوباره [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) آن را به 15 پوینت افزایش می‌دهد. هر دو وضعیت تاری را ذخیره می‌کند، سپس [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) را فراخوانی می‌کند و شکل را بدون تاری ذخیره می‌نماید.

```php
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 80, 160, 100);
    $shape->getFillFormat()->setFillType(FillType::Solid);
    $fillColor = new Java("java.awt.Color", 255, 165, 0);
    $shape->getFillFormat()->getSolidFillColor()->setColor($fillColor);
    $shape->getLineFormat()->getFillFormat()->setFillType(FillType::Solid);
    $lineColor = new Java("java.awt.Color", 0, 0, 139);
    $shape->getLineFormat()->getFillFormat()->getSolidFillColor()->setColor($lineColor);
    $shape->getLineFormat()->setWidth(8);

    $shape->getEffectFormat()->setBlurEffect(5, false);
    $presentation->save("shape_blur_5.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->setBlurEffect(15, true);
    $presentation->save("shape_blur_15.pptx", SaveFormat::Pptx);

    $shape->getEffectFormat()->disableBlurEffect();
    $presentation->save("shape_blur_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

تاری شکل هم پر و هم خط مرزی را یک‌زمان تحت تأثیر قرار می‌دهد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه تنها سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال تاری را مستقیماً بر فرمت افکت شکل بدون تبدیل به تصویر اعمال می‌کند.

## **اعمال پوشش پر**

متد [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) یک شکل تنظیمات پایهٔ پر را برمی‌گرداند. فراخوانی کنید [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) برای افزودن یک پر دوم. از [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) بر روی پوشش بازگردانده‌شده توسط [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) برای تنظیم رنگ پوشش استفاده کنید. متد [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) یک مقدار [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) می‌گیرد که کنترل می‌کند دو پر چه‌گونه ترکیب می‌شوند.

مثال مستطیل آبی اصلی را برای مقایسه حفظ می‌کند. یک پوشش جامد کرال روی یک کپی اعمال می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) پوشش را حذف می‌کند تا پر پایه نمایان شود.

```php
use aspose\slides\FillBlendMode;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $original = $shapes->addAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
    $original->getFillFormat()->setFillType(FillType::Solid);
    $original->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 80, 140, 200));
    $original->getLineFormat()->getFillFormat()->setFillType(FillType::NoFill);

    $multiply = $shapes->addClone($original);
    $multiply->setX(170);
    $multiply->getEffectFormat()->enableFillOverlayEffect();
    $overlay = $multiply->getEffectFormat()->getFillOverlayEffect();
    $overlay->getFillFormat()->setFillType(FillType::Solid);
    $overlay->getFillFormat()->getSolidFillColor()->setColor(new Java("java.awt.Color", 200, 100, 80));
    $overlay->setBlend(FillBlendMode::Multiply);

    $screen = $shapes->addClone($multiply);
    $screen->setX(330);
    $screen->getEffectFormat()->getFillOverlayEffect()->setBlend(FillBlendMode::Screen);

    $removed = $shapes->addClone($multiply);
    $removed->setX(490);
    $removed->getEffectFormat()->disableFillOverlayEffect();

    $presentation->save("fill_overlay.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

در PowerPoint، `Multiply` مستطیل آبی را تاریک می‌کند و `Screen` آن را روشن. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: مستطیل آبی اصلی، تیره‌شده با Multiply، روشن‌شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **سوالات متداول**

**آیا می‌توانم چندین افکت را به یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، انعکاس و نوردهی را بر روی یک شکل ترکیب کنید تا ظاهر دینامیک‌تری به دست آورید.

**چه اشکالی را می‌توانم تحت تأثیر افکت‌ها قرار دهم؟**

می‌توانید افکت‌ها را بر روی انواع اشکال از جمله اشکال خودکار، نمودارها، جدول‌ها، تصاویر، اشیای SmartArt، اشیای OLE و موارد دیگر اعمال کنید.

**آیا می‌توانم افکت‌ها را بر روی اشکال گروه‌بندی‌شده اعمال کنم؟**

بله، می‌توانید افکت‌ها را بر روی اشکال گروه‌بندی‌شده اعمال کنید. افکت بر کل گروه اعمال می‌شود.