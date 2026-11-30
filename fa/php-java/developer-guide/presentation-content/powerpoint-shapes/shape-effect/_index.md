---
title: اعمال افکت‌های شکل در ارائه‌ها با استفاده از PHP
linktitle: افکت شکل
type: docs
weight: 30
url: /fa/php-java/shape-effect/
keywords:
- افکت شکل
- افکت سایه
- افکت بازتاب
- افکت نور
- افکت لبه‌های نرم
- قالب افکت
- PowerPoint
- ارائه
- PHP
- Aspose.Slides
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفته شکل در Aspose.Slides برای PHP از طریق Java تبدیل کنید—در چند ثانیه اسلایدهای حرفه‌ای و چشم‌نوازی ایجاد کنید."
---
## **مقدمه**

در حالی که افکت‌ها در PowerPoint را می‌توان برای برجسته کردن یک شکل استفاده کرد، آن‌ها با [پر کردن‌ها](/slides/fa/php-java/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از افکت‌های PowerPoint می‌توانید انعکاس‌های قانع‌کننده‌ای بر روی یک شکل ایجاد کنید، درخشندگی شکل را گسترش دهید و غیره.

![افکت شکل](shape-effect.png)

PowerPoint شش افکت فراهم می‌کند که می‌توان بر روی شکل‌ها اعمال کرد. می‌توانید یک یا چند افکت بر یک شکل اعمال کنید.

برخی ترکیب‌های افکت ظاهری بهتر از دیگران دارند. به همین دلیل، PowerPoint گزینه‌هایی تحت **Preset** ارائه می‌دهد. گزینه‌های Preset ترکیب‌های دو یا چند افکت هستند که شناخته شده‌اند که ظاهر خوبی دارند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب نخواهید داشت.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/) فراهم می‌کند که به شما امکان می‌دهد همان افکت‌ها را بر روی شکل‌ها در ارائه‌های PowerPoint اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides for PHP via Java از سایه‌های بیرونی و داخلی برای شکل‌ها پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع محو آنها را مطابق با طراحی ارائه‌تان تنظیم کنید.

### **اعمال سایه بیرونی**

از یک سایه بیرونی برای برجسته کردن یک کارت یا پنل در مقابل پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل گسترش می‌یابد و این تصور را ایجاد می‌کند که شکل بالای اسلاید بالا آمده است. رنگ، جهت، فاصله و شعاع محو آن را مطابق با نورپردازی و استایل قالب‌تان تنظیم کنید.

این کد PHP نشان می‌دهد چگونه [افکت سایه بیرونی](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getOuterShadowEffect) را بر روی یک مستطیل اعمال کنید:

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

![افکت سایه](shadow_effect.png)

#### **کنترل جهت سایه وقتی شکل چرخانده می‌شود**

به طور پیش‌فرض، سایه بیرونی همراه با شکل می‌چرخد. برای اینکه شکل‌هایی با چرخش‌های مختلف به نظر برسند که از همان جهت نور گرفته‌اند، متد [setRotateShadowWithShape](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setRotateShadowWithShape) را با مقدار `false` صدا بزنید و از [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/outershadow/#setDirection) برای دادن یک جهت یکسان به سایه‌هایشان استفاده کنید.

مثال دو فلش آبی با سایه‌های خاکستری که ۴۲ پونت به سمت راست (۰°) جابه‌جا شده‌اند ایجاد می‌کند. سپس اسلاید را تکثیر کرده و هر دو فلش را ۹۰° ساعتگرد می‌چرخاند.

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

در اسلاید دوم، فلش سمت چپ سایه‌اش را به سمت پایین می‌اندازد، در حالی که فلش سمت راست هنوز سایه‌اش را به سمت راست می‌اندازد. جهت پیکربندی شده برای هر دو سایه ۰° باقی می‌ماند.

![رندر PowerPoint قبل و بعد از چرخش 90°. هر دو سایه ابتدا در سمت راست هستند. پس از چرخش، سایه به زیر پیکان چپ حرکت می‌کند و در سمت راست پیکان راست باقی می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

زمانی که استایل بصری یک قالب را بازتولید می‌کنید، از یک سایه داخلی برای ایجاد ظاهر فرورفتگی یک کارت یا پنل استفاده کنید. یک سایه بیرونی در خارج از شکل گسترش می‌یابد و آن را بالا آمده نشان می‌دهد، در حالی که یک سایه داخلی لبه‌های داخلی آن را سایه‌دار می‌کند.

متد [enableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableInnerShadowEffect) را فراخوانی کنید، سپس سایه‌ای که توسط [getInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getInnerShadowEffect) برگردانده می‌شود را پیکربندی کنید. مقادیر بزرگتر شعاع محو، لبه‌های نرم‌تری تولید می‌کنند.

این مثال PHP یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و آن را به صورت فایل PPTX ذخیره می‌نماید. جهت سایه ۲۲۵ درجه، فاصله آن ۷ پونت و شعاع محو ۶ پونت است:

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

برای حذف سایه داخلی، متد [disableInnerShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableInnerShadowEffect) را بر فرمت افکت شکل صدا بزنید.

### **اعمال، تغییر و حذف سایه پیش‌فرض**

متد [enablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enablePresetShadowEffect) را برای فعال‌سازی یک سایه پیش‌فرض فراخوانی کنید. از [setPreset](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadow/#setPreset) برای انتخاب یک [PresetShadowType](https://reference.aspose.com/slides/php-java/aspose.slides/presetshadowtype/) یا جابجایی به سبک دیگر بر همان شکل استفاده کنید. برای حذف سایه در حالی که پر و خط مرزی حفظ می‌شوند، متد [disablePresetShadowEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disablePresetShadowEffect) را صدا بزنید.

این مثال PHP مستطیل را پس از هر یک از سه مرحله اولیه کلون می‌کند تا بتوانید تمام چهار مرحله را به صورت کنار هم بر روی یک اسلاید مقایسه کنید. هر دو سایه ۱۰ پونت جابه‌جا هستند. جهت ۲۲۵° اولین سایه را بالای سمت چپ مستطیل قرار می‌دهد و ۴۵° دومین سایه را پایین سمت راست.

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
| ![بدون سایه](preset_shadow_original.png) | ![سایه‌افتادن بالا چپ](preset_shadow_top_left.png) | ![سایه‌افتادن پایین راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال افکت بازتاب**

برای اعمال افکت بازتاب در Aspose.Slides for PHP via Java می‌توانید بازتابی مشابه آینه‌ای به شکل‌ها اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت ظاهر ارائه‌های شما را با ایجاد شکل‌های براق و شیک تر می‌کند. پیاده‌سازی آن با کد ساده آسان است و امکان اعمال سریع بر روی عناصر متعدد برای یک طراحی یکدست را فراهم می‌آورد.

این کد PHP نشان می‌دهد چگونه [افکت بازتاب](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getReflectionEffect) را بر روی یک شکل اعمال کنید:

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

![افکت بازتاب](reflection_effect.png)

## **اعمال افکت نور**

برای اعمال افکت نور به یک شکل در Aspose.Slides for PHP via Java می‌توانید هاله‌ای نرم و درخشانی اطراف شکل‌ها اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم کنید. این افکت به برجسته شدن شکل‌ها کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه شما می‌بخشد. پیاده‌سازی آن با حداقل کد آسان است و ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد PHP نشان می‌دهد چگونه [افکت نور](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getGlowEffect) را بر روی یک شکل اعمال کنید:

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

![افکت نور](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال افکت لبه‌های نرم در Aspose.Slides for PHP via Java می‌توانید انتقالی صاف و محو در اطراف لبه‌های یک شکل ایجاد کنید. این افکت ظاهر ملایم‌تر و ظریف‌تری می‌آورد که برای طرح‌هایی که به ظاهر نرم و ملایم نیاز دارند مناسب است. می‌توانید به راحتی پارامترهایی مانند شعاع را تنظیم کنید تا افکت دلخواه را بر روی شکل‌های مختلف در ارائه‌تان به دست آورید.

این کد PHP نشان می‌دهد چگونه [افکت لبه‌های نرم](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getSoftEdgeEffect) را بر روی یک شکل اعمال کنید:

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

![افکت لبه‌های نرم](soft_edges_effect.png)

## **اعمال افکت محو**

از محوی شکل برای نرم کردن پر و خط مرزی شکل استفاده کنید در حالی که شکل ویرایش‌پذیر می‌ماند. متد [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) را بر فرمت افکت شکل صدا بزنید. شعاع بر حسب پونت (۱/۷۲ اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید، مقادیر بزرگتر محوی قوی‌تری تولید می‌کنند. شعاع صفر ظاهر را تغییر نمی‌دهد.

تنظیم [getGrow](https://reference.aspose.com/slides/php-java/aspose.slides/blur/#getGrow) محدوده قابل مشاهده افکت را کنترل می‌کند. با `false`، محو به محدوده‌های رنگ‌برداری اصلی، از جمله خط مرزی، محدود می‌شود. با `true`، محو می‌تواند از این محدوده‌ها فراتر رود. هیچکدام از تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسه زیر از همان پر، خط مرزی و ابعاد شکل در تمام مراحل استفاده می‌کند. ردیف بالا `grow = false` است؛ ردیف پایین `grow = true`.

![مستطیل اصلی مقایسه شده با شعاع محو 5 و 15 پونت، با grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال PHP یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، محو ۵ پونتی اعمال می‌کند و سپس با فراخوانی دوباره [setBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#setBlurEffect) به محو ۱۵ پونت به‌روزرسانی می‌کند. هر دو حالت محو را ذخیره می‌کند، سپس متد [disableBlurEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableBlurEffect) را صدا می‌زند و شکل را بدون محو ذخیره می‌کند.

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

محو شکل بر پر و خط مرزی به‌صورت همزمان تأثیر می‌گذارد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که محوی سایه تنها سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوی تصویر عمل می‌کنند؛ این مثال محوی را مستقیماً بر فرمت افکت شکل بدون تبدیل به تصویر اعمال می‌کند.

## **اعمال پوشش پر**

متد [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getFillFormat) یک شکل تنظیمات پایه پر آن را بر می‌گرداند. برای افزودن پر دوم متد [enableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#enableFillOverlayEffect) را صدا بزنید. برای تنظیم رنگ پوشش از [getFillFormat](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#getFillFormat) بر روی پوششی که توسط [getFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#getFillOverlayEffect) برگردانده می‌شود استفاده کنید. متد [setBlend](https://reference.aspose.com/slides/php-java/aspose.slides/filloverlay/#setBlend) یک مقدار [FillBlendMode](https://reference.aspose.com/slides/php-java/aspose.slides/fillblendmode/) می‌گیرد که کنترل می‌کند دو پر چگونه ترکیب می‌شوند.

مثال شکل آبی اصلی را برای مقایسه نگه می‌دارد. یک پوشش رنگی کرال ثابت به یک کپی اعمال می‌کند، سپس تنها حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، متد [disableFillOverlayEffect](https://reference.aspose.com/slides/php-java/aspose.slides/effectformat/#disableFillOverlayEffect) پوشش را حذف می‌کند تا پر پایه نمایان شود.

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

در PowerPoint، `Multiply` آبی اصلی را تیره می‌کند و `Screen` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: آبی اصلی، تیره شده با Multiply، روشن شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **پرسش‌های متداول**

**آیا می‌توانم چندین افکت را بر روی یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، بازتاب و نور را بر روی یک شکل ترکیب کنید تا ظاهر دینامیک‌تری ایجاد شود.

**به چه شکل‌هایی می‌توانم افکت‌ها را اعمال کنم؟**

می‌توانید افکت‌ها را به انواع شکل‌ها از جمله شکل‌های خودکار، نمودارها، جدول‌ها، تصاویر، اشیای SmartArt، اشیای OLE و موارد دیگر اعمال کنید.

**آیا می‌توانم افکت‌ها را بر روی شکل‌های گروهی اعمال کنم؟**

بله، می‌توانید افکت‌ها را به شکل‌های گروهی اعمال کنید. افکت بر کل گروه اعمال خواهد شد.