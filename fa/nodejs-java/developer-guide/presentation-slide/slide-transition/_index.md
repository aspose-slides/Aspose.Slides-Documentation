---
title: مدیریت انتقال‌های اسلاید در ارائه‌ها با استفاده از JavaScript
linktitle: انتقال اسلاید
type: docs
weight: 80
url: /fa/nodejs-java/slide-transition/
keywords:
- انتقال اسلاید
- اضافه کردن انتقال اسلاید
- اعمال انتقال اسلاید
- انتقال اسلاید پیشرفته
- انتقال مورف
- نوع انتقال
- اثر انتقال
- PowerPoint
- OpenDocument
- ارائه
- Node.js
- JavaScript
- Aspose.Slides
description: "انتقال‌های اسلاید را اعمال کنید، پیشرفت خودکار اسلایدها را پیکربندی کنید و اثرات Morph و سایر اثرات انتقال را با Aspose.Slides برای Node.js از طریق Java سفارشی کنید."
---
## **نمای کلی**

انتقالات اسلاید تعیین می‌کنند که اسلایدها چگونه در طول ارائه ظاهر می‌شوند. با Aspose.Slides برای Node.js از طریق Java می‌توانید برای هر اسلاید یک اثر انتقال انتخاب کنید، پیشرفت را با کلیک ماوس یا زمان‌سنج پیکربندی کنید و گزینه‌های خاص اثر را تنظیم کنید. این مقاله از مثال‌های JavaScript برای اعمال انتقال‌ها، تنظیم مدت زمان دقیق انتقال، مدیریت زمان‌بندی اسلاید و ایجاد یک انتقال Morph بین دو اسلاید استفاده می‌کند. مثال‌ها همچنین نشان می‌دهند چگونه تنظیمات را در فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک انتقال، یک ارائه را با کلاس [ارائه](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/) بارگذاری کنید و تنظیمات انتقال اسلاید را از طریق [getSlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getSlideShowTransition) دریافت کنید. از [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) با مقداری از شمارش [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) استفاده کنید، سپس ارائه را ذخیره کنید.

مثال زیر یک انتقال Circle را به اسلاید اول و یک انتقال Comb را به اسلاید دوم اعمال می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(slides.TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(slides.TransitionType.Comb);

        presentation.save("slide-transitions.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **انتقال چرخ**

متد [setSpokes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/wheeltransition/#setSpokes) از کلاس [WheelTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/wheeltransition/) تعداد بخش‌های شعاعی که اسلاید مقصد را نشان می‌دهند کنترل می‌کند. قبل از دسترسی به [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) به عنوان [WheelTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/wheeltransition/)، نوع انتقال اسلاید را به Wheel از [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) با استفاده از [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) تنظیم کنید.

این مثال دو جفت اسلاید یکسان ایجاد می‌کند: یک اسلاید سیاه و پس از آن یک اسلاید با مستطیل طلایی. اسلایدهای مقصد از تعداد spokeهای ۱ و ۸ استفاده می‌کنند، با همان سرعت تنظیم‌شده از طریق [setSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSpeed) و مدت زمان صریح ۸۰۰۰ میلی‌ثانیه که با [setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) تنظیم شده است تا تفاوت به‌راحتی قابل مشاهده باشد.

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slideWidth = presentation.getSlideSize().getSize().getWidth();
    const slideHeight = presentation.getSlideSize().getSize().getHeight();

    const blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(java.newByte(slides.BackgroundType.OwnBackground));
    blackSlide.getBackground().getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    const black = java.newInstanceSync("java.awt.Color", 0, 0, 0);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(black);

    const destinationSlide = presentation.getSlides().addClone(blackSlide);
    const rectangle = destinationSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    const gold = java.newInstanceSync("java.awt.Color", 255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    const spokeCounts = [1, 8];
    for (let i = 0; i < spokeCounts.length; i++) {
        const transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(slides.TransitionType.Wheel);
        const wheelTransition = transition.getValue();
        wheelTransition.setSpokes(java.newLong(spokeCounts[i]));
        transition.setSpeed(slides.TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

پیشنهاد می‌شود ارائه خروجی را در PowerPoint باز کنید و نمایش اسلاید را اجرا کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید، سپس از اسلاید ۳ به اسلاید ۴. در پخش PowerPoint، تعداد spoke ۱ اسلاید را با یک حرکت ساعتگرد نشان می‌دهد؛ تعداد ۸ اسلاید را با هشت بخش شعاعی همزمان نشان می‌دهد. محتوا و زمان‌بندی انتقال مقصد یکسان است، بنابراین تفاوت فقط در تعداد بخش‌های نمایان است.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از استفاده از [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) برای دسترسی به تنظیمات [FlyThroughTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/flythroughtransition/)، متد [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) را با مقدار `slides.TransitionType.Flythrough` فراخوانی کنید. نوع انتخاب‌شده تعیین می‌کند کدام تنظیمات در دسترس هستند. برای انتخاب جهت حرکت، مقدار `In` یا `Out` از [TransitionInOutDirectionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitioninoutdirectiontype/) را به [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/flythroughtransition/#setDirection) پاس بدهید. برای افزودن Bounce، `true` را به [setBounce](https://reference.aspose.com/slides/nodejs-java/aspose.slides/flythroughtransition/#setBounce) منتقل کنید.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس جفت را کلون می‌کند. هر دو انتقال از جهت inward استفاده می‌کنند و دو ثانیه طول می‌کشند. تنها دومی Bounce دارد.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const source = presentation.getSlides().get_Item(0);
    const destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(slides.ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    const destinationWithBounce = presentation.getSlides().addClone(destination);

    for (const slide of [destination, destinationWithBounce]) {
        const transition = slide.getSlideShowTransition();
        transition.setType(slides.TransitionType.Flythrough);
        transition.setDuration(2000);

        const flythrough = transition.getValue();
        flythrough.setDirection(slides.TransitionInOutDirectionType.In);
        flythrough.setBounce(slide === destinationWithBounce);
    }

    presentation.save("flythrough.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

فایل `flythrough.pptx` را در PowerPoint باز کنید و با فشار دادن **F5** نمایش اسلاید را شروع کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید تا حرکت بدون Bounce را ببینید، سپس از اسلاید ۳ به اسلاید ۴ برای مشاهده Bounce. تصاویر ثابت تنها شکل‌های ساکن را نشان می‌دهند.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **محو شدن در سیاه با انتقال Reveal**

نوع انتقال اسلاید مقصد را به Reveal تنظیم کنید، سپس متد [setThroughBlack](https://reference.aspose.com/slides/nodejs-java/aspose.slides/revealtransition/#setThroughBlack) را بر روی تنظیمات [RevealTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/revealtransition/) فراخوانی کنید. این مثال اسلاید منبع‌ای به رنگ سبزآبی و اسلاید مقصدی به رنگ مرجانی ایجاد می‌کند، سپس هر دو را کلون می‌کند. هر جفت از همان انتقال Reveal دو ثانیه‌ای استفاده می‌کند. تنها جفت دوم از طریق سیاه محو می‌شود.

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const source = presentation.getSlides().get_Item(0);
    const destination = presentation.getSlides().addClone(source);
    const teal = java.newInstanceSync("java.awt.Color", 0, 128, 128);
    const coral = java.newInstanceSync("java.awt.Color", 255, 127, 80);

    for (const [slide, color, label] of [[source, teal, "Source"], [destination, coral, "Destination"]]) {
        slide.getBackground().setType(java.newByte(slides.BackgroundType.OwnBackground));
        const fill = slide.getBackground().getFillFormat();
        fill.setFillType(java.newByte(slides.FillType.Solid));
        fill.getSolidFillColor().setColor(color);

        const shape = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 160, 180, 400, 130);
        const textFrame = shape.getTextFrame();
        textFrame.setText(label);
        textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    const clonedDestination = presentation.getSlides().addClone(destination);
    for (const slide of [destination, clonedDestination]) {
        const transition = slide.getSlideShowTransition();
        transition.setType(slides.TransitionType.Reveal);
        transition.setSpeed(slides.TransitionSpeed.Slow);
        transition.setDuration(2000);

        const reveal = transition.getValue();
        reveal.setDirection(slides.TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide === clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

پیشنهاد می‌شود ارائه ذخیره‌شده را در PowerPoint باز کنید و نمایش اسلاید را شروع کنید. از اسلاید ۱ به اسلاید ۲ پیش بروید تا رنگ سبزآبی مستقیماً به مرجانی تبدیل شود. سپس از اسلاید ۳ به اسلاید ۴ پیش بروید؛ صفحه‌شان به‌طور موقت تا تقریباً سیاه تاریک می‌شود قبل از این که اسلاید مرجانی ظاهر شود. هر دو اسلاید رنگ پس‌زمینه اصلی خود را حفظ می‌کنند.

فریم‌های زیر از PowerPoint در فواصل نیم‌ثانیه‌ای نمایش داده شده‌اند. برای مشاهده اثر، فریم میانی هر ردیف را مقایسه کنید.

![PowerPoint playback with the fade through black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **افزودن انتقال پیشرفته اسلاید**

می‌توانید تعیین کنید یک اسلاید چه مدت روی صفحه باقی بماند و آیا کلیک ماوس برای پیشرفت نمایش اسلاید استفاده شود یا خیر. متدهای زیر این رفتار را کنترل می‌کنند:

- [setAdvanceOnClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) به بیننده اجازه می‌دهد با کلیک ماوس پیش برود.
- [setAdvanceAfter](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfter) پیشرفت خودکار را فعال می‌کند.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) تاخیر پیشرفت خودکار را بر حسب میلی‌ثانیه مشخص می‌کند.

هر دو پیشرفت کلیک و زمان‌دار را فعال کنید تا بیننده بتواند با کلیک یا انتظار برای زمان‌سنج ادامه دهد. برای استفاده فقط از زمان‌سنج، `false` را به [setAdvanceOnClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) پاس بدهید. تاخیر زمان پیشرفت نمایش اسلاید را کنترل می‌کند؛ آن مدت زمان اثر بصری را تعیین نمی‌کند.

این مثال اثرهای مختلفی را به اولین سه اسلاید اختصاص می‌دهد و پیشرفت خودکار پس از ۳، ۵ و ۷ ثانیه به ترتیب فعال می‌کند. کلیک‌های ماوس نیز می‌توانند این اسلایدها را پیش ببرند. از فایلی به نام `input.pptx` که حداقل سه اسلاید دارد، استفاده کنید.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        const firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(slides.TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        const secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(slides.TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        const thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(slides.TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

برای بررسی اینکه آیا پیشرفت زمان‌دار فعال است، متد [getAdvanceAfter](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getAdvanceAfter) را فراخوانی کنید. یک تاخیر ذخیره‌شده به‌تنهایی نشان‌دهنده فعال بودن زمان‌سنج نیست.

مثال بعدی فایل ذخیره‌شده در بالا را باز می‌کند، هر زمان‌سنج فعال را گزارش می‌دهد و پیشرفت خودکار را برای اسلایدهایی که تاخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک ماوس فعال می‌شود و تنظیمات به‌روزرسانی‌شده ذخیره می‌شوند.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("advanced-transitions.pptx");
try {
    for (let i = 0; i < presentation.getSlides().size(); i++) {
        const slide = presentation.getSlides().get_Item(i);
        const transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            console.log("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **کنترل دقیق زمان‌بندی انتقال**

از [setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) برای مشخص کردن طول دقیق یک اثر انتقال بر حسب میلی‌ثانیه استفاده کنید. متد [getSlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getSlideShowTransition) اسلاید این تنظیمات را از طریق کلاس [SlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/) در دسترس می‌گذارد:

| متد | هدف |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) | مدت زمان خود اثر انتقال را بر حسب میلی‌ثانیه تنظیم می‌کند. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | تاخیر پیشرفت خودکار اسلاید را بر حسب میلی‌ثانیه تنظیم می‌کند. برای فعال‌سازی این زمان‌سنج `true` را به [setAdvanceAfter](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfter) پاس بدهید. |
| [setSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSpeed) | یک دسته‌بندی سرعت پیش‌تعریف‌شده را از [TransitionSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionspeed/) انتخاب می‌کند: Slow، Medium یا Fast. زمانی که مدت زمان صریحی مشخص نشده باشد، مورد استفاده قرار می‌گیرد. |

[setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) فقط بر اثر انتقال تأثیر می‌گذارد؛ مدت زمان نمایش اسلاید را تعیین نمی‌کند. تاخیر پیشرفت خودکار را جداگانه پیکربندی کنید. وقتی مدت زمان صریحی تنظیم نشده باشد، Aspose.Slides مدت زمان اثر را بر اساس نوع انتقال و مقدار [getSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getSpeed) تعیین می‌کند.

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750-ms transition duration and 5,000-ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*The shared example gives each slide a 750-ms Fade transition and separately enables automatic advancement at 5,000 ms. Transition duration controls the effect; advancement controls when to leave the slide. These bars are schematic settings, not a measured combined timeline.*
<!-- visual-explanation:slide-transition:end -->

### **اعمال همان مدت زمان برای هر اسلاید**

برای حفظ سرعت یکنواخت، همان اثر و مدت زمان دقیق را برای هر اسلاید اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، Fade را از [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) انتخاب می‌کند و برای هر انتقال ۷۵۰ میلی‌ثانیه تنظیم می‌کند. پیشرفت خودکار پس از ۵۰۰۰ میلی‌ثانیه فعال می‌شود و پیشرفت با کلیک ماوس غیرفعال می‌شود، سپس نتیجه به صورت PPTX ذخیره می‌شود.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    for (let i = 0; i < presentation.getSlides().size(); i++) {
        const slide = presentation.getSlides().get_Item(i);
        const transition = slide.getSlideShowTransition();
        transition.setType(slides.TransitionType.Fade);
        transition.setDuration(750);

        // پیشرفت خودکار را به‌طور مستقل از مدت زمان اثر تنظیم کنید.
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **تنظیم مدت زمان‌های مختلف برای اسلایدهای جداگانه**

اسلایدهای مختلف می‌توانند مدت زمان اثرهای متفاوتی داشته باشند. برای مثال، برای اسلاید عنوان یک انتقال کوتاه و برای معرفی بخش یک انتقال طولانی‌تر استفاده کنید. این مثال برای اسلاید اول ۵۰۰ میلی‌ثانیه و برای اسلاید دوم ۱۲۰۰ میلی‌ثانیه تنظیم می‌کند. از فایلی به نام `input.pptx` که حداقل دو اسلاید دارد، استفاده کنید.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        const firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(slides.TransitionType.Fade);
        firstTransition.setDuration(500);

        const secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(slides.TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **هماهنگی انتقال‌ها با خروجی انیمیشنی**

هنگام آماده‌سازی یک [GIF متحرک](/slides/fa/nodejs-java/convert-powerpoint-to-animated-gif/)، [ارائه HTML5](/slides/fa/nodejs-java/export-to-html5/) یا [ویدیو](/slides/fa/nodejs-java/convert-powerpoint-to-video/)، مدت زمان دقیق انتقال‌ها را پیش از export تنظیم کنید تا با سرعت موردنظر هم‌خوانی داشته باشد. برای مثال، یک fade ۶۰۰ میلی‌ثانیه‌ای بین صحنه‌ها استفاده کنید و تاخیر پیشرفت هر اسلاید را جداگانه تنظیم کنید تا زمان کافی برای روایت یا محتوا باشد.

برای GIF و ویدیو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: ۶۰۰ میلی‌ثانیه برابر با ۱۸ فریم در ۳۰ فریم بر ثانیه است. در HTML5، انتقال‌های انیمیشنی را در تنظیمات خروجی فعال کنید. فرمت خروجی انتخابی را از نظر اثرات و گزینه‌های زمان‌بندی بررسی کنید و پیش‌نمایش خروجی را برای اطمینان از هم‌زمانی ببینید.

### **خواندن مدت زمان انتقال موجود**

قبل از تغییر انتقال، متد [getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getDuration) را فراخوانی کنید تا تعیین کنید آیا مقدار صریحی ذخیره شده است یا خیر. مقدار `-1` به این معناست که مدت زمان صریحی تنظیم نشده؛ مقدار غیرمنفی مدت زمان ذخیره‌شده را بر حسب میلی‌ثانیه نشان می‌دهد. این مقدار تنظیم‌نشده برابر با مدت زمان محاسبه‌شده پخش نیست: Aspose.Slides مدت زمان را بر اساس نوع انتقال و مقدار [getSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getSpeed) محاسبه می‌کند. تنظیم نوع انتقال می‌تواند یک مدت زمان پیش‌فرض بسازد، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    for (let i = 0; i < presentation.getSlides().size(); i++) {
        const slide = presentation.getSlides().get_Item(i);
        const transition = slide.getSlideShowTransition();
        const duration = transition.getDuration();

        if (duration >= 0) {
            console.log("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            console.log("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **انتقال Morph**

انتقال Morph تغییرات بین اشیاء در اسلایدهای متوالی را انیمیت می‌کند. برای ایجاد یک اثر Morph ساده، یک اسلاید را کلون کنید، شیء را روی کلون جابجا یا اندازه‌اش را تغییر دهید و انتقال Morph را به اسلاید دوم اعمال کنید. این کار باعث می‌شود اشیاء متناظر برای انیمیشن بین حالت اصلی و تغییر یافته آماده شوند.

مثال زیر یک اسلاید با مستطیل متنی ایجاد می‌کند، اسلاید را کلون می‌کند و موقعیت و اندازه مستطیل را در کلون تغییر می‌دهد. سپس برای اسلاید دوم، Morph را از شمارش [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک نمایشگر ارائه که Morph را پشتیبانی می‌کند باز کنید تا اثر را در طول نمایش اسلاید ببینید.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const firstSlide = presentation.getSlides().get_Item(0);
    const rectangle = firstSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    const secondSlide = presentation.getSlides().addClone(firstSlide);
    const movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(slides.TransitionType.Morph);

    presentation.save("morph-transition.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **انواع انتقال Morph**

شمارش [TransitionMorphType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/) نحوهٔ تطبیق و انیمیشن محتوا را کنترل می‌کند:

- [ByObject](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/#ByObject) هر شکل را به عنوان یک شیء کامل در نظر می‌گیرد.
- [ByWord](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/#ByWord) متن را با تطبیق کلمات (در صورت امکان) انیمیت می‌کند.
- [ByChar](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/#ByChar) متن را با تطبیق کاراکترها (در صورت امکان) انیمیت می‌کند.

از [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) برای انتخاب Morph قبل از دسترسی به [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) استفاده کنید. سپس مقدار بازگردانده‌شده یک شیء [MorphTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/morphtransition/) است که متد [setMorphType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/morphtransition/#setMorphType) حالت تطبیق را انتخاب می‌کند.

این مثال ارائه‌ای که در بخش قبل ایجاد شده را باز می‌کند و اسلاید دوم را برای انیمیشن Morph مبتنی بر کلمه پیکربندی می‌کند.

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        const transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(slides.TransitionType.Morph);
        const transitionValue = transition.getValue();

        if (java.instanceOf(transitionValue, "com.aspose.slides.IMorphTransition")) {
            transitionValue.setMorphType(slides.TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", slides.SaveFormat.Pptx);
        } else {
            console.log("Morph transition options are unavailable.");
        }
    } else {
        console.log("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **تنظیم اثرات انتقال**

برخی انتقال‌ها گزینه‌های اضافه‌ای مانند جهت یا اینکه اثر از صفحهٔ سیاه شروع شود را افشا می‌کنند. گزینه‌های موجود به انتقالی که با [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) انتخاب شده بستگی دارد. ابتدا نوع را تنظیم کنید، سپس از شیء انتقال مناسب که از [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) دریافت می‌شود استفاده کنید.

مثال زیر یک انتقال Cut را به اسلاید اول `input.pptx` اعمال می‌کند. از [setFromBlack](https://reference.aspose.com/slides/nodejs-java/aspose.slides/optionalblacktransition/#setFromBlack) از طریق [OptionalBlackTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/optionalblacktransition/) استفاده می‌کند تا انتقال از صفحهٔ سیاه آغاز شود.

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    const transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(slides.TransitionType.Cut);
    const transitionValue = transition.getValue();

    if (java.instanceOf(transitionValue, "com.aspose.slides.IOptionalBlackTransition")) {
        transitionValue.setFromBlack(true);
        presentation.save("cut-from-black.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **سوالات متداول**

**آیا می‌توانم سرعت پخش یک انتقال اسلاید را کنترل کنم؟**

بله. وقتی به مدت دقیق اثر بر حسب میلی‌ثانیه نیاز دارید، از [setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) استفاده کنید. زمانی که یک دسته‌بندی پیش‌تعریف‌شده از [TransitionSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionspeed/) — Slow، Medium یا Fast — کافی است و مدت زمان صریحی تنظیم نشده است، از [setSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSpeed) استفاده کنید. این تنظیمات به‌صورت مستقل بر اثر انتقال عمل می‌کنند.

**آیا می‌توانم صدا را به یک انتقال الصاق کنم و آن را به‌صورت حلقه‌ای پخش کنم؟**

بله. با متد [setSound](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSound) صدا را تعبیه کنید، مقدار StartSound از شمارش [TransitionSoundMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionsoundmode/) را به [setSoundMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSoundMode) منتقل کنید و با `true` به [setSoundLoop](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSoundLoop) فعال کنید. صدا تا رخداد صوتی بعدی در نمایش اسلاید حلقه می‌زند.

**سریع‌ترین روش برای اعمال یک انتقال یکسان به همه اسلایدها چیست؟**

در حلقه‌ای بر روی مجموعه [getSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getSlides) ارائه پیمایش کنید و برای هر اسلاید متد [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) را با همان مقدار فراخوانی کنید. هر تنظیم زمان‌بندی و اثر را در همان حلقه تنظیم کنید تا رفتار در تمام اسلایدها همسان بماند.

**چگونه می‌توانم بررسی کنم که در حال حاضر چه انتقالی روی یک اسلاید تنظیم شده است؟**

متد [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getType) را بر روی نتیجهٔ [getSlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getSlideShowTransition) اسلاید فراخوانی کنید. این متد مقداری از شمارش [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) برمی‌گرداند؛ None به این معنی است که هیچ اثر انتقالی اعمال نشده است.