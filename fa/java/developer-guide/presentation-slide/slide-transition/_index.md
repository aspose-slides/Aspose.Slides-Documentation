---
title: مدیریت انتقال اسلایدها در ارائه‌ها با استفاده از جاوا
linktitle: انتقال اسلاید
type: docs
weight: 80
url: /fa/java/slide-transition/
keywords:
- انتقال اسلاید
- افزودن انتقال اسلاید
- اعمال انتقال اسلاید
- انتقال اسلاید پیشرفته
- انتقال مورف
- نوع انتقال
- اثر انتقال
- PowerPoint
- OpenDocument
- ارائه
- Java
- Aspose.Slides
description: "انتقال اسلایدها را اعمال کنید، پیشرفت خودکار اسلایدها را پیکربندی کنید، و اثرات Morph و سایر اثرات انتقال را با Aspose.Slides برای جاوا سفارشی کنید."
---
## **مرور کلی**

انتقال‌های اسلاید نحوه نمایش اسلایدها در حین ارائه را کنترل می‌کنند. با Aspose.Slides for Java می‌توانید یک اثر انتقال را برای هر اسلاید انتخاب کنید، پیشرفت را با کلیک ماوس یا زمان‌سنج تنظیم کنید و گزینه‌های خاص یک اثر را تنظیم کنید. این مقاله از مثال‌های جاوا برای اعمال انتقال‌ها، تنظیم دقیق مدت زمان انتقال، مدیریت زمان اسلاید و ایجاد انتقال Morph بین دو اسلاید استفاده می‌کند. همچنین مثال‌ها نشان می‌دهند چگونه تنظیمات را در یک فایل PPTX ذخیره کنید.

## **افزودن انتقال اسلاید**

برای اعمال یک انتقال، یک ارائه را با کلاس [Presentation](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) بارگذاری کنید و به تنظیمات انتقال اسلاید از طریق [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) دسترسی پیدا کنید. از [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) با مقداری از enumeration [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) استفاده کنید و سپس ارائه را ذخیره کنید.

مثال زیر یک انتقال Circle را به اسلاید اول و یک انتقال Comb را به اسلاید دوم اعمال می‌کند. از یک فایل `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb);

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **انتقال چرخ‌دنده‌ای (Wheel Transition)**

متد [setSpokes](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/#setSpokes-long-) در [IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) تعداد سکتورهای شعاعی که اسلاید مقصد را آشکار می‌کنند، تنظیم می‌کند. نوع انتقال اسلاید را به Wheel از [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) با استفاده از [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) تنظیم کنید و سپس به [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) به عنوان [IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) دسترسی پیدا کنید.

این مثال دو جفت اسلاید یکسان ایجاد می‌کند: یک اسلاید سیاه و پس از آن یک اسلاید با مستطیل طلایی. اسلایدهای مقصد با تعداد spokeهای 1 و 8 ساخته می‌شوند، سرعت برابر با [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) تنظیم می‌شود و مدت زمان صریح 8 000 میلی‌ثانیه با [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) برای مشاهده واضح تفاوت تنظیم می‌شود.

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    float slideWidth = (float) presentation.getSlideSize().getSize().getWidth();
    float slideHeight = (float) presentation.getSlideSize().getSize().getHeight();

    ISlide blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(BackgroundType.OwnBackground);
    blackSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.BLACK);

    ISlide destinationSlide = presentation.getSlides().addClone(blackSlide);
    IAutoShape rectangle = destinationSlide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(FillType.Solid);
    Color gold = new Color(255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    long[] spokeCounts = { 1, 8 };
    for (int i = 0; i < spokeCounts.length; i++) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(TransitionType.Wheel);
        IWheelTransition wheelTransition = (IWheelTransition) transition.getValue();
        wheelTransition.setSpokes(spokeCounts[i]);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

پیشنهادنامه خروجی را در PowerPoint باز کنید و نمایش اسلاید را اجرا کنید. از اسلاید 1 به اسلاید 2 پیش بروید، سپس از اسلاید 3 به اسلاید 4. در پخش PowerPoint، شمارش spoke تأیید شدهٔ 1 اسلاید را با یک حرکت ساعت‌گرد نشان می‌دهد؛ شمارش تأیید شدهٔ 8 اسلاید را به‌صورت هشت سکتور شعاعی همزمان آشکار می‌کند. محتوای مقصد و زمان‌بندی انتقال یکسان است، بنابراین تفاوت فقط در تعداد سکتورهای آشکارسازی است.

## **تنظیم جهت Flythrough و Bounce**

در اسلاید مقصد، قبل از تبدیل نتیجهٔ [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) به [IFlyThroughTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/) متد [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) را با `TransitionType.Flythrough` فراخوانی کنید. نوع انتخاب‌شده تعیین می‌کند چه تنظیماتی در دسترس هستند. از `In` یا `Out` موجود در [TransitionInOutDirectionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitioninoutdirectiontype/) به [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setDirection-int-) پاس دهید تا جهت حرکت را انتخاب کنید. برای افزودن bounce به حرکت، `true` را به [setBounce](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setBounce-boolean-) بدهید.

مثال یک اسلاید با مستطیل و یک اسلاید با دایره ایجاد می‌کند، سپس جفت را کپی می‌کند. هر دو انتقال از جهت inward استفاده می‌کنند و دو ثانیه طول می‌کشند. فقط دومین انتقال bounce دارد.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    ISlide destinationWithBounce = presentation.getSlides().addClone(destination);

    for (ISlide slide : new ISlide[] { destination, destinationWithBounce }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Flythrough);
        transition.setDuration(2000);

        IFlyThroughTransition flythrough = (IFlyThroughTransition) transition.getValue();
        flythrough.setDirection(TransitionInOutDirectionType.In);
        flythrough.setBounce(slide == destinationWithBounce);
    }

    presentation.save("flythrough.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

فایل `flythrough.pptx` را در PowerPoint باز کنید و کلید **F5** را بزنید تا نمایش اسلاید آغاز شود. از اسلاید 1 به اسلاید 2 پیش بروید تا حرکت بدون bounce را ببینید، سپس از اسلاید 3 به اسلاید 4 تا حرکت با bounce را مشاهده کنید. تصاویر ثابت اسلاید فقط شکل‌ها را در حالت استراحت نشان می‌دهند.

![پخش هم‌زمان PowerPoint از انتقال Flythrough به سمت درون بدون bounce در سمت چپ و با bounce در سمت راست.](flythrough-bounce.gif)

## **محو شدن در سیاه با انتقال Reveal**

نوع انتقال اسلاید مقصد را به Reveal تنظیم کنید، سپس متد [setThroughBlack](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/#setThroughBlack-boolean-) را بر روی تنظیمات [IRevealTransition](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/) صدا بزنید. مثال یک اسلاید منبع به رنگ سبز سیر (teal) و یک اسلاید مقصد به رنگ مرجانی (coral) ایجاد می‌کند، سپس هر دو را کپی می‌کند. هر جفت از همان انتقال Reveal دو ثانیه‌ای استفاده می‌کند. فقط جفت دوم به‌صورت fade از طریق سیاه انجام می‌شود.

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addClone(source);
    ISlide[] slides = { source, destination };
    Color[] backgrounds = { new Color(0, 128, 128), new Color(255, 127, 80) };
    String[] labels = { "Source", "Destination" };

    for (int i = 0; i < slides.length; i++) {
        ISlide slide = slides[i];
        slide.getBackground().setType(BackgroundType.OwnBackground);
        slide.getBackground().getFillFormat().setFillType(FillType.Solid);
        slide.getBackground().getFillFormat().getSolidFillColor().setColor(backgrounds[i]);

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
        shape.getTextFrame().setText(labels[i]);
        shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    ISlide clonedDestination = presentation.getSlides().addClone(destination);
    for (ISlide slide : new ISlide[] { destination, clonedDestination }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Reveal);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(2000);

        IRevealTransition reveal = (IRevealTransition) transition.getValue();
        reveal.setDirection(TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide == clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

پیشنهادنامه ذخیره‌شده را در PowerPoint باز کنید و نمایش اسلاید را آغاز کنید. از اسلاید 1 به اسلاید 2 پیش بروید تا teal مستقیماً به coral تبدیل شود. سپس از اسلاید 3 به اسلاید 4 پیش بروید. صفحه به‌طور موقت تقریباً به رنگ سیاه تاریک می‌شود پیش از ظاهر شدن اسلاید coral. هر دو اسلاید رنگ پس‌زمینهٔ اصلی خود را حفظ می‌کنند.

سطرهای زیر فریم‌های PowerPoint را با فاصله نیم‌ثانیه نشان می‌دهند. برای مشاهدهٔ اثر، فریم میانی هر سطر را با یکدیگر مقایسه کنید.

![پخش PowerPoint با غیرفعال (بالا) و فعال (پایین) شدن fade از طریق سیاه. فقط ردیف پایینی از طریق نزدیک به سیاه عبور می‌کند.](reveal-through-black.png)

## **افزودن انتقال پیشرفته به اسلاید**

می‌توانید مدت زمان ماندن یک اسلاید روی صفحه و این که آیا کلیک ماوس اسلایدشو را پیش می‌برد یا نه را پیکربندی کنید. متدهای زیر این رفتار را کنترل می‌کنند:

- [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) امکان پیش‌برد توسط کلیک ماوس را به بیننده می‌دهد.
- [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) پیش‌برد خودکار را فعال می‌کند.
- [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) تاخیر پیش‌برد خودکار را بر حسب میلی‌ثانیه تعیین می‌کند.

هر دو پیش‌برد کلیکی و زمان‌بندی‌شده را فعال کنید تا بیننده بتواند با کلیک ادامه دهد یا صبر کند تا تایمر کار کند. برای استفاده تنها از تایمر، `false` را به [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) بفرستید. تاخیر زمان پیش‌برد را کنترل می‌کند؛ بلکه مدت زمان اثر بصری انتقال را تنظیم نمی‌کند.

این مثال اثرهای مختلفی را به اولین سه اسلاید اختصاص می‌دهد و پیش‌برد خودکار پس از 3، 5 و 7 ثانیه به ترتیب فعال می‌کند. کلیک‌های ماوس نیز می‌توانند این اسلایدها را پیش ببرند. از یک فایل `input.pptx` که حداقل سه اسلاید دارد استفاده کنید.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        ISlideShowTransition thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

برای بررسی اینکه آیا پیش‌برد زمان‌بندی‌شده فعال است یا نه، متد [getAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getAdvanceAfter--) را فراخوانی کنید. وجود تنها یک مقدار تاخیر نشانگر فعال بودن تایمر نیست.

مثال بعدی فایلی که بالا ذخیره شد را باز می‌کند، هر تایمر فعال را گزارش می‌دهد و پیش‌برد خودکار را برای اسلایدهایی که تاخیر بیش از دو ثانیه دارند غیرفعال می‌کند. برای آن اسلایدها کلیک ماوس فعال می‌شود و تنظیمات به‌روز ذخیره می‌شود.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("advanced-transitions.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            System.out.println("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **کنترل دقیق زمان‌بندی انتقال**

از [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) برای تعیین دقیق طول یک اثر انتقال بر حسب میلی‌ثانیه استفاده کنید. متد [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) اسلاید این تنظیمات را از طریق [ISlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/) در دسترس می‌گذارد:

| متد | هدف |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) | مدت زمان خود اثر انتقال را بر حسب میلی‌ثانیه تنظیم می‌کند. |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) | تاخیر پیش‌برد خودکار اسلاید را بر حسب میلی‌ثانیه تنظیم می‌کند. برای فعال‌سازی این تایمر، `true` را به [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) پاس دهید. |
| [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) | یک دسته سرعت پیش‌فرض از [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) (Slow, Medium یا Fast) انتخاب می‌کند. وقتی مدت زمان صریحی مشخص نشده باشد، از این مقدار استفاده می‌شود. |

[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) فقط بر اثر انتقال کنترل دارد؛ مدت زمان ماندن اسلاید روی صفحه را تعیین نمی‌کند. تاخیر پیش‌برد خودکار را به‌طور جداگانه تنظیم کنید. وقتی مدت زمان صریحی تنظیم نشده باشد، Aspose.Slides مدت زمان اثر را بر پایه نوع انتقال و مقدار [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) تعیین می‌کند.

<!-- visual-explanation:slide-transition:start -->
[![نوارهای جداکننده مدت زمان انتقال 750 ms و تنظیم پیش‌برد خودکار 5 000 ms را نشان می‌دهند.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*مثال مشترک به هر اسلاید یک انتقال Fade با مدت زمان 750 ms می‌دهد و به‌طور جداگانه پیش‌برد خودکار را در 5 000 ms فعال می‌کند. مدت زمان انتقال فقط بر اثر تأثیر می‌گذارد؛ پیش‌برد زمان خروج از اسلاید را تعیین می‌کند. این نوارها تنظیمات شماتیک هستند، نه یک خط زمان ترکیبی اندازه‌گیری‌شده.*  
<!-- visual-explanation:slide-transition:end -->

### **اعمال همان مدت زمان بر تمام اسلایدها**

برای حفظ ثبات سرعت، همان اثر و مدت زمان دقیق را بر تمام اسلایدها اعمال کنید. این مثال `input.pptx` را بارگذاری می‌کند، Fade را از [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) انتخاب می‌کند و به هر انتقال مدت زمان 750 میلی‌ثانیه می‌دهد. پیش‌برد خودکار را پس از 5 000 میلی‌ثانیه فعال و پیش‌برد کلیکی را غیرفعال می‌کند، سپس نتیجه را به‌صورت PPTX ذخیره می‌کند.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Fade);
        transition.setDuration(750);

        // پیکربندی پیش‌برد خودکار به‌صورت مستقل از مدت زمان اثر.
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **تنظیم مدت زمان‌های متفاوت برای اسلایدهای جداگانه**

هر اسلاید می‌تواند مدت زمان اثر متفاوتی داشته باشد. به‌عنوان مثال، برای اسلاید عنوان یک انتقال کوتاه و برای معرفی بخش یک انتقال طولانی‌تر استفاده کنید. این مثال 500 میلی‌ثانیه برای اسلاید اول و 1 200 میلی‌ثانیه برای اسلاید دوم تنظیم می‌کند. از یک فایل `input.pptx` که حداقل دو اسلاید دارد استفاده کنید.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Fade);
        firstTransition.setDuration(500);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **هماهنگ‌سازی انتقال‌ها با خروجی انیمیشنی**

هنگام آماده‌سازی یک [animated GIF](/slides/fa/java/convert-powerpoint-to-animated-gif/)، [HTML5 presentation](/slides/fa/java/export-to-html5/) یا [video](/slides/fa/java/convert-powerpoint-to-video/)، قبل از خروجی‌گیری مدت زمان دقیق انتقال‌ها را تنظیم کنید تا با سرعت موردنظر هماهنگ باشد. به‌عنوان مثال، یک fade 600 میلی‌ثانیه‌ای بین صحنه‌ها استفاده کنید و تاخیر پیش‌برد هر اسلاید را جداگانه تنظیم کنید تا زمان کافی برای روایت یا محتوای آن داشته باشد.

برای GIF و ویدئو، نرخ فریم خروجی را با مدت زمان اثر هماهنگ کنید: 600 میلی‌ثانیه برابر با 18 فریم در 30 فریم بر ثانیه است. در HTML5، انتقال‌های انیمیشنی را در تنظیمات خروجی فعال کنید. فرمت خروجی موردنظر را برای پشتیبانی از اثرات و گزینه‌های زمان‌بندی بررسی کنید و خروجی را پیش‌نمایش کنید تا همگام‌سازی تأیید شود.

### **خواندن مدت زمان انتقال موجود**

قبل از تغییر انتقال، متد [getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getDuration--) را صدا بزنید تا ببینید آیا مقدار صریحی ذخیره شده است یا نه. مقدار `-1` به این معنی است که هیچ مدت زمان صریحی تنظیم نشده؛ مقدار غیرمنفی مدت زمان ذخیره‌شده را بر حسب میلی‌ثانیه نشان می‌دهد. مقدار تنظیم‌نشده برابر با مدت زمان محاسبه‌شدهٔ پخش نیست: Aspose.Slides مدت زمان را بر پایه نوع انتقال و مقدار [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) تعیین می‌کند. تنظیم نوع انتقال می‌تواند یک مدت زمان را مقداردهی اولیه کند، بنابراین ابتدا تنظیمات اصلی را بررسی کنید.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        int duration = transition.getDuration();

        if (duration >= 0) {
            System.out.println("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            System.out.println("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **انتقال Morph**

انتقال Morph تغییرات بین اشیا را در اسلایدهای متوالی انیمیت می‌کند. برای ایجاد یک اثر Morph ساده، یک اسلاید را کپی کنید، شیء‌ای را در نسخهٔ کپی‌شده جابه‌جا یا اندازه‌اش را تغییر دهید و انتقال Morph را به اسلاید دوم اعمال کنید. این کار باعث می‌شود اشیای متناظر بین حالت اصلی و تغییر یافته انیمیت شوند.

مثال زیر یک اسلاید با مستطیل متنی ایجاد می‌کند، اسلاید را کپی می‌کند و موقعیت و اندازهٔ مستطیل را در نسخهٔ کپی تغییر می‌دهد. سپس برای اسلاید دوم Morph را از enumeration [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) انتخاب می‌کند. فایل ذخیره‌شده را در یک نمایش‌کنندهٔ ارائه که Morph را پشتیبانی می‌کند باز کنید تا اثر را در حین نمایش اسلاید مشاهده کنید.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide firstSlide = presentation.getSlides().get_Item(0);
    IAutoShape rectangle = firstSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    ISlide secondSlide = presentation.getSlides().addClone(firstSlide);
    IShape movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(TransitionType.Morph);

    presentation.save("morph-transition.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **انواع انتقال Morph**

enumeration [TransitionMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/) نحوهٔ تطبیق و انیمیشن محتوا را تعیین می‌کند:

- [ByObject](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByObject) هر شکل را به‌عنوان یک شیء کامل در نظر می‌گیرد.
- [ByWord](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByWord) متن را با تطبیق کلمات (در صورت امکان) انیمیت می‌کند.
- [ByChar](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByChar) متن را با تطبیق کاراکترها (در صورت امکان) انیمیت می‌کند.

از [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) برای انتخاب Morph قبل از دسترسی به [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) استفاده کنید. سپس مقدار به رابط [IMorphTransition](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/) تبدیل می‌شود؛ متد [setMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/#setMorphType-int-) حالت تطبیق را انتخاب می‌کند.

این مثال ارائهٔ ساخته‌شده در بخش قبلی را باز می‌کند و اسلاید دوم را برای استفاده از انیمیشن Morph مبتنی بر کلمه تنظیم می‌کند.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(TransitionType.Morph);
        ITransitionValueBase transitionValue = transition.getValue();

        if (transitionValue instanceof IMorphTransition) {
            IMorphTransition morphTransition = (IMorphTransition) transitionValue;
            morphTransition.setMorphType(TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx);
        } else {
            System.out.println("Morph transition options are unavailable.");
        }
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **تنظیم گزینه‌های اثر انتقال**

برخی از انتقال‌ها گزینه‌های اضافی مانند جهت یا این که اثر از یک صفحهٔ سیاه شروع شود را افشا می‌کنند. گزینه‌های موجود به انتقالی که با [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) انتخاب می‌شود، بستگی دارد. ابتدا نوع را تنظیم کنید، سپس از رابط مناسب که از [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) بر می‌گردد، استفاده کنید.

مثال زیر یک انتقال Cut را به اسلاید اول `input.pptx` اعمال می‌کند. از طریق [IOptionalBlackTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/) متد [setFromBlack](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/#setFromBlack-boolean-) را فراخوانی می‌کند تا انتقال از یک صفحهٔ سیاه آغاز شود.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlideShowTransition transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(TransitionType.Cut);
    ITransitionValueBase transitionValue = transition.getValue();

    if (transitionValue instanceof IOptionalBlackTransition) {
        IOptionalBlackTransition cutTransition = (IOptionalBlackTransition) transitionValue;
        cutTransition.setFromBlack(true);
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **سؤالات متداول**

**آیا می‌توانم سرعت پخش یک انتقال اسلاید را کنترل کنم؟**

بله. وقتی به مدت زمان دقیق اثر بر حسب میلی‌ثانیه نیاز دارید، از [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) استفاده کنید. وقتی یک دسته سرعت پیش‌فرض از [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) (Slow, Medium یا Fast) کافی است و مدت زمان صریحی تنظیم نمی‌شود، از [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) استفاده کنید. این تنظیمات اثر انتقال را به‌صورت مستقل از تاخیر پیش‌برد خودکار کنترل می‌کنند.

**آیا می‌توانم صدا به یک انتقال اضافه کنم و آن را به‑صورت حلقه‌ای پخش کنم؟**

بله. صدا درون‌ساخت را با [setSound](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSound-com.aspose.slides.IAudio-) اختصاص دهید، مقدار StartSound از enumeration [TransitionSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/transitionsoundmode/) را به [setSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundMode-int-) پاس دهید و با `true` متد [setSoundLoop](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundLoop-boolean-) را فعال کنید. صدا تا رخداد صوتی بعدی در نمایش‌اسلاید حلقه می‌زند.

**سریع‌ترین راه برای اعمال همان انتقال بر تمام اسلایدها چیست؟**

روی مجموعهٔ [getSlides](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/#getSlides--) ارائه حلقه بزنید و برای هر اسلاید متد [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) را با همان مقدار فراخوانی کنید. هر تنظیم زمان و اثر را در همان حلقه تنظیم کنید تا رفتار در تمام اسلایدها یکسان بماند.

**چگونه می‌توانم بررسی کنم که روی یک اسلاید چه انتقالی تنظیم شده است؟**

متد [getType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getType--) را بر روی نتیجهٔ [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) اسلاید فراخوانی کنید. این متد یک مقدار از enumeration [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) بر می‌گرداند؛ None به معنای عدم اعمال هرگونه اثر انتقال است.