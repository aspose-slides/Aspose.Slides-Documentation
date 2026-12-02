---
title: مدیریت انتقال اسلایدها در ارائه‌ها با استفاده از PHP
linktitle: انتقال اسلاید
type: docs
weight: 80
url: /fa/php-java/slide-transition/
keywords:
- انتقال اسلاید
- افزودن انتقال اسلاید
- اعمال انتقال اسلاید
- انتقال پیشرفته اسلاید
- انتقال مورف
- نوع انتقال
- اثر انتقال
- پاورپوینت
- سند باز
- ارائه
- PHP
- Aspose.Slides
description: "انتقال اسلایدها را اعمال کنید، پیشرفت خودکار اسلایدها را پیکربندی کنید و اثرات Morph و سایر اثرات انتقال را با Aspose.Slides برای PHP از طریق Java سفارشی کنید."
---
## **نمای کلی**

تبدیل‌های اسلاید تعیین می‌کند که اسلایدها چگونه در طول ارائه نمایش داده شوند. با Aspose.Slides برای PHP از طریق Java، می‌توانید برای هر اسلاید یک اثر تبدیل انتخاب کنید، پیشروی را با کلیک ماوس یا زمان‌سنج تنظیم کنید و گزینه‌های خاص یک اثر را تنظیم نمایید. این مقاله از مثال‌های PHP برای اعمال تبدیل‌ها، تنظیم مدت زمان دقیق تبدیل، مدیریت زمان اسلاید و ایجاد تبدیل Morph بین دو اسلاید استفاده می‌کند. مثال‌ها همچنین نشان می‌دهند چطور تنظیمات را در یک فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک تبدیل، یک ارائه را با کلاس [Presentation](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/) بارگذاری کنید و تنظیمات تبدیل اسلاید را از طریق [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) دریافت کنید. از [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) با یک مقدار از شمارش‌گر [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) استفاده کنید، سپس ارائه را ذخیره کنید.

مثال زیر یک تبدیل Circle را برای اولین اسلاید و یک تبدیل Comb را برای دومین اسلاید اعمال می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $presentation->getSlides()->get_Item(0)->getSlideShowTransition()->setType(TransitionType::Circle);
        $presentation->getSlides()->get_Item(1)->getSlideShowTransition()->setType(TransitionType::Comb);

        $presentation->save("slide-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **انتقال چرخ**

متد [setSpokes](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/#setSpokes) تعداد بخش‌های شعاعی که اسلاید مقصد را نشان می‌دهند، کنترل می‌کند. با استفاده از [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) مقدار Wheel را از [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) انتخاب کنید، سپس با فراخوانی [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) تنظیمات [WheelTransition](https://reference.aspose.com/slides/php-java/aspose.slides/wheeltransition/) را دریافت کنید.

این مثال دو جفت اسلاید مشابه ایجاد می‌کند. هر جفت با یک اسلاید سیاه شروع می‌شود و با اسلایدی که مستطیل طلایی دارد تمام می‌شود. اسلاید ۲ از یک بخش استفاده می‌کند و اسלاید ۴ از هشت بخش. هر دو تبدیل با سرعت آهسته‌ای که با [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) تنظیم می‌شود، و مدت زمان صریح ۸٫۰۰۰ میلی‌ثانیه که با [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) تنظیم می‌شود، اعمال می‌شوند.

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $slides = $presentation->getSlides();
    $width = java_values($presentation->getSlideSize()->getSize()->getWidth());
    $height = java_values($presentation->getSlideSize()->getSize()->getHeight());

    $blackSlide = $slides->get_Item(0);
    $blackSlide->getShapes()->clear();
    $background = $blackSlide->getBackground();
    $background->setType(BackgroundType::OwnBackground);
    $background->getFillFormat()->setFillType(FillType::Solid);
    $black = new Color(0, 0, 0);
    $background->getFillFormat()->getSolidFillColor()->setColor($black);

    $destinationSlide = $slides->addClone($blackSlide);
    $rectangle = $destinationSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 0, 0, $width, $height);
    $rectangle->getFillFormat()->setFillType(FillType::Solid);
    $gold = new Color(255, 215, 0);
    $rectangle->getFillFormat()->getSolidFillColor()->setColor($gold);
    $rectangle->getTextFrame()->setText("Wheel transition");

    $slides->addClone($blackSlide);
    $slides->addClone($destinationSlide);

    foreach ([1 => 1, 3 => 8] as $slideIndex => $spokes) {
        $transition = $slides->get_Item($slideIndex)->getSlideShowTransition();
        $transition->setType(TransitionType::Wheel);
        $transition->getValue()->setSpokes($spokes);
        $transition->setSpeed(TransitionSpeed::Slow);
        $transition->setDuration(8000);
    }

    $presentation->save("wheel-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

فایل ارائه ذخیره‌شده را در PowerPoint باز کنید و نمایش اسلایدها را شروع کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید تا یک چرخش ساعت‌گرد تک را ببینید. سپس از اسلاید ۳ به اسلاید ۴ پیش بروید تا هشت بخش شعاعی همزمان مستطیل را نشان دهند.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از فراخوانی [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue)، با [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) مقدار `TransitionType::Flythrough` را تنظیم کنید تا به تنظیمات [FlyThroughTransition](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/) دسترسی پیدا کنید. نوع انتخاب‌شده تعیین می‌کند چه تنظیماتی در دسترس هستند. مقدار `In` یا `Out` از [TransitionInOutDirectionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitioninoutdirectiontype/) را به [setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setDirection) بدهید تا جهت حرکت انتخاب شود. برای افزودن پرش به حرکت، `true` را به [setBounce](https://reference.aspose.com/slides/php-java/aspose.slides/flythroughtransition/#setBounce) پاس دهید.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس جفت را کپی می‌کند. هر دو تبدیل از جهت inward استفاده می‌کنند و دو ثانیه طول می‌کشند. فقط اسلاید دوم پرش دارد.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionInOutDirectionType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addEmptySlide($source->getLayoutSlide());
    $source->getShapes()->addAutoShape(ShapeType::Rectangle, 50, 100, 240, 150);
    $destination->getShapes()->addAutoShape(ShapeType::Ellipse, 380, 200, 200, 200);

    $presentation->getSlides()->addClone($source);
    $destinationWithBounce = $presentation->getSlides()->addClone($destination);

    foreach ([$destination, $destinationWithBounce] as $slide) {
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Flythrough);
        $transition->setDuration(2000);

        $flythrough = $transition->getValue();
        $flythrough->setDirection(TransitionInOutDirectionType::In);
        $flythrough->setBounce($slide === $destinationWithBounce);
    }

    $presentation->save("flythrough.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

فایل `flythrough.pptx` را در PowerPoint باز کنید و با فشار **F5** نمایش اسلایدها را آغاز کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید تا حرکت بدون پرش را ببینید، سپس از اسلاید ۳ به اسلاید ۴ پیش بروید تا با پرش مشاهده شود. تصاویر ثابت فقط شکل‌ها را در حالت استاتیک نشان می‌دهند.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **محو شدن در سیاه با تبدیل Reveal**

نوع تبدیل اسلاید مقصد را به Reveal تنظیم کنید، سپس متد [setThroughBlack](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/#setThroughBlack) را روی تنظیمات [RevealTransition](https://reference.aspose.com/slides/php-java/aspose.slides/revealtransition/) صدا بزنید. مثال یک اسلاید منبع به رنگ سبز آبیش و یک اسلاید مقصد به رنگ مرجانی ایجاد می‌کند، سپس هر دو را کپی می‌کند. هر جفت از همان تبدیل Reveal دو ثانیه‌ای استفاده می‌کند. فقط جفت دوم از طریق سیاه محو می‌شود.

```php
use aspose\slides\BackgroundType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionLeftRightDirectionType;
use aspose\slides\TransitionSpeed;
use aspose\slides\TransitionType;
use java\awt\Color;

$presentation = new Presentation();
try {
    $source = $presentation->getSlides()->get_Item(0);
    $destination = $presentation->getSlides()->addClone($source);

    foreach ([
        [$source, new Color(0, 128, 128), "Source"],
        [$destination, new Color(255, 127, 80), "Destination"],
    ] as [$slide, $color, $label]) {
        $slide->getBackground()->setType(BackgroundType::OwnBackground);
        $slide->getBackground()->getFillFormat()->setFillType(FillType::Solid);
        $slide->getBackground()->getFillFormat()->getSolidFillColor()->setColor($color);

        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 160, 180, 400, 130);
        $shape->getTextFrame()->setText($label);
        $shape->getTextFrame()->getParagraphs()->get_Item(0)->getPortions()->get_Item(0)->getPortionFormat()->setFontHeight(44);
    }

    $presentation->getSlides()->addClone($source);
    $clonedDestination = $presentation->getSlides()->addClone($destination);
    foreach ([[$destination, false], [$clonedDestination, true]] as [$slide, $throughBlack]) {
        $slide->getSlideShowTransition()->setType(TransitionType::Reveal);
        $slide->getSlideShowTransition()->setSpeed(TransitionSpeed::Slow);
        $slide->getSlideShowTransition()->setDuration(2000);
        $slide->getSlideShowTransition()->getValue()->setDirection(TransitionLeftRightDirectionType::Left);
        $slide->getSlideShowTransition()->getValue()->setThroughBlack($throughBlack);
    }

    $presentation->save("reveal-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

ارائه ذخیره‌شده را در PowerPoint باز کنید و نمایش اسلایدها را آغاز کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید تا سبز مستقیماً به مرجان تبدیل شود. سپس از اسلاید ۳ به اسلاید ۴ پیش بروید؛ صفحه به‌مدت کوتاهی به‌سوی سیاه تیره می‌شود و سپس اسلاید مرجان ظاهر می‌شود. هر دو اسلاید رنگ پس‌زمینه اصلی خود را حفظ می‌کنند.

در ردیف‌های زیر فریم‌ها با فاصله نیم‌ثانیه از PowerPoint نشان داده شده‌اند. برای مشاهده اثر، فریم میانی هر ردیف را با یکدیگر مقایسه کنید.

![PowerPoint playback with fade through black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **افزودن انتقال پیشرفته اسلاید**

می‌توانید مدت زمانی که یک اسلاید روی صفحه می‌ماند و اینکه آیا کلیک ماوس پیشروی نمایش را فعال می‌کند، پیکربندی کنید. روش‌های زیر این رفتار را کنترل می‌کنند:

- [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) اجازه می‌دهد کاربر با کلیک ماوس پیش برود.
- [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) پیشروی خودکار را فعال می‌کند.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) تاخیر پیشرفت خودکار را بر حسب میلی‌ثانیه تعیین می‌کند.

هر دو پیشروی کلیک و زمان‌دار را فعال کنید تا کاربر بتواند با کلیک یا انتظار برای زمان‌سنج ادامه دهد. برای استفاده فقط از زمان‌سنج، `false` را به [setAdvanceOnClick](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) پاس دهید. تاخیر زمان پیشروی را تعیین می‌کند؛ مدت زمان اثر بصری را تنظیم نمی‌کند.

این مثال اثرهای متفاوتی را به سه اسلاید اول اختصاص می‌دهد و پیشروی خودکار را پس از ۳، ۵ و ۷ ثانیه به ترتیب فعال می‌کند. کلیک ماوس نیز می‌تواند این اسلایدها را پیش ببرد. از فایلی به نام `input.pptx` که حداقل سه اسلاید دارد استفاده کنید.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 3) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Circle);
        $firstTransition->setAdvanceOnClick(true);
        $firstTransition->setAdvanceAfter(true);
        $firstTransition->setAdvanceAfterTime(3000);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Comb);
        $secondTransition->setAdvanceOnClick(true);
        $secondTransition->setAdvanceAfter(true);
        $secondTransition->setAdvanceAfterTime(5000);

        $thirdTransition = $presentation->getSlides()->get_Item(2)->getSlideShowTransition();
        $thirdTransition->setType(TransitionType::Zoom);
        $thirdTransition->setAdvanceOnClick(true);
        $thirdTransition->setAdvanceAfter(true);
        $thirdTransition->setAdvanceAfterTime(7000);

        $presentation->save("advanced-transitions.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least three slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

برای بررسی اینکه آیا پیشروی زمان‌دار فعال است، متد [getAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getAdvanceAfter) را فراخوانی کنید. تنها داشتن یک تاخیر ذخیره‌شده نشانگر فعال بودن زمان‌سنج نیست.

مثال بعدی فایل ذخیره‌شده در بالا را باز می‌کند، هر زمان‌سنج فعال را گزارش می‌دهد و پیشروی خودکار را برای اسلایدهایی که تاخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک ماوس فعال می‌شود و تنظیمات به‌روزشده ذخیره می‌شوند.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("advanced-transitions.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();

        if (java_values($transition->getAdvanceAfter())) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": advance after " . java_values($transition->getAdvanceAfterTime()) . " ms." . PHP_EOL;

            if (java_values($transition->getAdvanceAfterTime()) > 2000) {
                $transition->setAdvanceAfter(false);
                $transition->setAdvanceOnClick(true);
            }
        }
    }

    $presentation->save("adjusted-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **کنترل دقیق زمان‌بندی تبدیل**

از [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) برای مشخص کردن دقیق طول یک اثر تبدیل بر حسب میلی‌ثانیه استفاده کنید. متد [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) اسلاید این تنظیمات را از طریق [SlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/) در اختیار می‌گذارد:

| متد | هدف |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) | مدت زمان خود اثر تبدیل را بر حسب میلی‌ثانیه تنظیم می‌کند. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | تاخیر پیشرفت خودکار اسلاید را بر حسب میلی‌ثانیه تنظیم می‌کند. برای فعال‌سازی این زمان‌سنج `true` را به [setAdvanceAfter](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setAdvanceAfter) پاس دهید. |
| [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) | یک دسته سرعت پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) (Slow, Medium یا Fast) را انتخاب می‌کند. زمانی که مدت زمان صریحی مشخص نشده باشد، استفاده می‌شود. |

[setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) تنها بر اثر تبدیل تأثیر می‌گذارد؛ مدت زمانی که اسلاید قابل مشاهده است را تعیین نمی‌کند. تاخیر پیشروی خودکار را جداگانه تنظیم کنید. وقتی مدت زمان صریحی تنظیم نشده باشد، Aspose.Slides مدت زمان اثر را از نوع تبدیل و مقدار [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) تعیین می‌کند.

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750-ms transition duration and 5,000-ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*The shared example gives each slide a 750-ms Fade transition and separately enables automatic advancement at 5,000 ms. Transition duration controls the effect; advancement controls when to leave the slide. These bars are schematic settings, not a measured combined timeline.*
<!-- visual-explanation:slide-transition:end -->

### **اعمال همان مدت زمان بر همه اسلایدها**

برای حفظ سرعت ثابت، همان اثر و مدت زمان دقیق را بر تمام اسلایدها اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، `Fade` را از [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) انتخاب می‌کند و به هر تبدیل مدت زمان ۷۵۰ میلی‌ثانیه می‌دهد. پیشروی خودکار را پس از ۵۰۰۰ میلی‌ثانیه فعال می‌کند و پیشروی با کلیک ماوس را غیرفعال می‌سازد، سپس نتیجه را به صورت PPTX ذخیره می‌کند.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $transition->setType(TransitionType::Fade);
        $transition->setDuration(750);

        // پیکربندی پیشرفت خودکار به طور مستقل از مدت زمان اثر.
        $transition->setAdvanceAfter(true);
        $transition->setAdvanceAfterTime(5000);
        $transition->setAdvanceOnClick(false);
    }

    $presentation->save("precise-transitions.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **تنظیم مدت زمان‌های مختلف برای اسلایدهای جداگانه**

اسلایدهای مختلف می‌توانند از مدت زمان‌های متفاوت استفاده کنند. برای مثال، برای اسلاید عنوان یک تبدیل کوتاه و برای معرفی بخش یک تبدیل طولانی‌تر به کار ببرید. این مثال برای اسلاید اول ۵۰۰ میلی‌ثانیه و برای اسلاید دوم ۱۲۰۰ میلی‌ثانیه تنظیم می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $firstTransition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
        $firstTransition->setType(TransitionType::Fade);
        $firstTransition->setDuration(500);

        $secondTransition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $secondTransition->setType(TransitionType::Push);
        $secondTransition->setDuration(1200);

        $presentation->save("individual-transition-durations.pptx", SaveFormat::Pptx);
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

### **هماهنگ‌سازی انتقال‌ها با خروجی انیمیشن‌شده**

هنگام آماده‌سازی یک [animated GIF](/slides/fa/php-java/convert-powerpoint-to-animated-gif/)، [HTML5 presentation](/slides/fa/php-java/export-to-html5/) یا [video](/slides/fa/php-java/convert-powerpoint-to-video/)، قبل از خروجی‌گیری مدت زمان دقیق تبدیل‌ها را تنظیم کنید تا با سرعت موردنظر همگام باشد. به‌عنوان مثال، یک محو شدن ۶۰۰ میلی‌ثانیه‌ای بین صحنه‌ها استفاده کنید و تاخیر پیشروی هر اسلاید را جداگانه تنظیم کنید تا زمان کافی برای روایت یا محتوای آن فراهم شود.

برای GIF و ویدیو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: ۶۰۰ میلی‌ثانیه معادل ۱۸ فریم با ۳۰ فریم بر ثانیه است. در HTML5، انتقال‌های انیمیشنی را در تنظیمات خروجی فعال کنید. فرمت خروجی انتخاب‌شده را از نظر اثرات پشتیبانی‌شده و گزینه‌های زمان‌بندی بررسی کنید و پیش‌نمایش خروجی را برای تأیید همگامی انجام دهید.

### **خواندن مدت زمان انتقال موجود**

قبل از تغییر تبدیل، متد [getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getDuration) را فراخوانی کنید تا مشخص شود آیا مقدار صریحی ذخیره شده است یا خیر. مقدار `-1` به این معناست که هیچ مدت زمان صریحی تنظیم نشده؛ مقدار غیرمنفی مدت زمان ذخیره‌شده را بر حسب میلی‌ثانیه نشان می‌دهد. این مقدار تنظیم‌نشده برابر با مدت زمان محاسبه‌شده پخش نیست؛ Aspose.Slides مدت زمان را از نوع تبدیل و مقدار [getSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getSpeed) تعیین می‌کند. تنظیم نوع تبدیل می‌تواند یک مدت زمان اولیه ایجاد کند، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("input.pptx");
try {
    for ($slideIndex = 0; $slideIndex < java_values($presentation->getSlides()->size()); $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        $transition = $slide->getSlideShowTransition();
        $duration = java_values($transition->getDuration());

        if ($duration >= 0) {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": stored transition duration is " . $duration . " ms." . PHP_EOL;
        } else {
            echo "Slide " . java_values($slide->getSlideNumber()) . ": no explicit duration; timing depends on transition type " . java_values($transition->getType()) . " and speed " . java_values($transition->getSpeed()) . "." . PHP_EOL;
        }
    }
} finally {
    $presentation->dispose();
}
```

## **انتقال Morph**

تبدیل Morph تغییرات بین اشیاء در اسلایدهای متوالی را انیمیشن می‌دهد. برای ایجاد یک اثر Morph ساده، یک اسلاید را کپی کنید، شیئی را در کپی جابه‌جا یا تغییر اندازه دهید و تبدیل Morph را به اسلاید دوم اعمال کنید. این کار اشیاء متناظر را برای انیمیشن بین حالت اصلی و تغییر یافته آماده می‌سازد.

مثال زیر یک اسلاید با مستطیل متنی ایجاد می‌کند، اسلاید را کپی می‌کند و موقعیت و اندازه مستطیل را در کپی تغییر می‌دهد. سپس برای اسلاید دوم Morph را از شمارش‌گر [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک برنامه نمایش‌دهنده که از Morph پشتیبانی می‌کند باز کنید تا اثر را در حین نمایش اسلایدها ببینید.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;
use aspose\slides\TransitionType;

$presentation = new Presentation();
try {
    $firstSlide = $presentation->getSlides()->get_Item(0);
    $rectangle = $firstSlide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 400, 100);
    $rectangle->getTextFrame()->setText("Morph transition");

    $secondSlide = $presentation->getSlides()->addClone($firstSlide);
    $movedRectangle = $secondSlide->getShapes()->get_Item(0);
    $movedRectangle->setX(java_values($movedRectangle->getX()) + 100);
    $movedRectangle->setY(java_values($movedRectangle->getY()) + 50);
    $movedRectangle->setWidth(java_values($movedRectangle->getWidth()) - 200);
    $movedRectangle->setHeight(java_values($movedRectangle->getHeight()) - 10);

    $secondSlide->getSlideShowTransition()->setType(TransitionType::Morph);

    $presentation->save("morph-transition.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **انواع انتقال Morph**

شمارش‌گر [TransitionMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/) تعیین می‌کند Morph چگونه محتوا را مطابقت و انیمیشن می‌کند:

- [ByObject](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByObject) هر شکل را به‌عنوان یک شیء کامل درنظر می‌گیرد.
- [ByWord](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByWord) متن را با تطبیق کلمات (در صورت امکان) انیمیشن می‌دهد.
- [ByChar](https://reference.aspose.com/slides/php-java/aspose.slides/transitionmorphtype/#ByChar) متن را با تطبیق حروف (در صورت امکان) انیمیشن می‌دهد.

از [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) برای انتخاب Morph قبل از دسترسی به [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) استفاده کنید. سپس مقدار برگشتی یک شیء [MorphTransition](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/) است که متد [setMorphType](https://reference.aspose.com/slides/php-java/aspose.slides/morphtransition/#setMorphType) حالت تطبیق را انتخاب می‌کند.

این مثال ارائه ایجاد شده در بخش قبلی را باز می‌کند و اسلاید دوم را برای استفاده از انیمیشن Morph مبتنی بر کلمه تنظیم می‌کند.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionMorphType;
use aspose\slides\TransitionType;

$presentation = new Presentation("morph-transition.pptx");
try {
    if (java_values($presentation->getSlides()->size()) >= 2) {
        $transition = $presentation->getSlides()->get_Item(1)->getSlideShowTransition();
        $transition->setType(TransitionType::Morph);
        $morphTransition = $transition->getValue();

        if (!java_is_null($morphTransition)) {
            $morphTransition->setMorphType(TransitionMorphType::ByWord);
            $presentation->save("morph-by-word.pptx", SaveFormat::Pptx);
        } else {
            echo "Morph transition options are unavailable." . PHP_EOL;
        }
    } else {
        echo "The input presentation must contain at least two slides." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **تنظیم اثرات تبدیل**

برخی از تبدیل‌ها گزینه‌های اضافی مانند جهت یا اینکه آیا اثر از صفحه سیاه شروع می‌شود را در اختیار می‌گذارند. گزینه‌های موجود به تبدیل انتخاب‌شده با [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) وابسته است. ابتدا نوع را تنظیم کنید، سپس از شیء تبدیل مناسب که از طریق [getValue](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getValue) به‌دست می‌آید، استفاده کنید.

مثال زیر یک تبدیل Cut را بر اسلاید اول `input.pptx` اعمال می‌کند. از متد [setFromBlack](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/#setFromBlack) از طریق [OptionalBlackTransition](https://reference.aspose.com/slides/php-java/aspose.slides/optionalblacktransition/) استفاده می‌کند تا تبدیل از صفحه سیاه شروع شود.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\TransitionType;

$presentation = new Presentation("input.pptx");
try {
    $transition = $presentation->getSlides()->get_Item(0)->getSlideShowTransition();
    $transition->setType(TransitionType::Cut);
    $cutTransition = $transition->getValue();

    if (!java_is_null($cutTransition)) {
        $cutTransition->setFromBlack(true);
        $presentation->save("cut-from-black.pptx", SaveFormat::Pptx);
    } else {
        echo "Cut transition options are unavailable." . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **سؤالات متداول**

**آیا می‌توانم سرعت پخش انتقال اسلاید را کنترل کنم؟**

بله. وقتی به مدت زمان دقیق اثر بر حسب میلی‌ثانیه نیاز دارید، از [setDuration](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setDuration) استفاده کنید. وقتی دسته سرعت پیش‌تعریف‌شده‌ای مثل [TransitionSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/transitionspeed/) (Slow, Medium یا Fast) کافی است و مدت زمان صریحی تنظیم نشده، از [setSpeed](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSpeed) استفاده کنید. این تنظیمات فقط اثر تبدیل را کنترل می‌کنند و مستقل از تاخیر پیشروی خودکار هستند.

**آیا می‌توانم صدا به یک انتقال وصل کنم و آن را حلقه‌ای کنم؟**

بله. می‌توانید صدا داخلی را با [setSound](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSound) اختصاص دهید، مقدار StartSound از شمارش‌گر [TransitionSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/transitionsoundmode/) را به [setSoundMode](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundMode) پاس دهید و با `true` به [setSoundLoop](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setSoundLoop) فعال کنید. صدا تا رویداد صوتی بعدی در نمایش اسلایدها حلقه می‌زند.

**سریع‌ترین راه برای اعمال یک انتقال همانند بر تمام اسلایدها چیست؟**

در مجموعه [getSlides](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getSlides) ارائه حلقه بزنید و برای هر اسلاید متد [setType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#setType) را با همان مقدار فراخوانی کنید. هر تنظیم زمان‌بندی و گزینه اثر را در همان حلقه تنظیم کنید تا رفتار در تمام اسلایدها یکسان بماند.

**چگونه می‌توانم بررسی کنم که کدام انتقال در حال حاضر بر یک اسلاید تنظیم شده است؟**

متد [getType](https://reference.aspose.com/slides/php-java/aspose.slides/slideshowtransition/#getType) را بر نتیجه [getSlideShowTransition](https://reference.aspose.com/slides/php-java/aspose.slides/baseslide/#getSlideShowTransition) اسلاید فراخوانی کنید. این مقدار از شمارش‌گر [TransitionType](https://reference.aspose.com/slides/php-java/aspose.slides/transitiontype/) برمی‌گردد؛ None به این معنی است که هیچ اثر تبدیلی اعمال نشده است.