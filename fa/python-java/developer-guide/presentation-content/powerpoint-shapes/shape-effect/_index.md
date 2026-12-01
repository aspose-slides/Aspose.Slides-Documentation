---
title: اعمال جلوه‌های شکل در ارائه‌ها با استفاده از Python از طریق Java
linktitle: جلوه شکل
type: docs
weight: 30
url: /fa/python-java/shape-effect/
keywords:
- جلوه شکل
- جلوه سایه
- جلوه بازتاب
- جلوه تابش
- جلوه لبه‌های نرم
- قالب جلوه
- PowerPoint
- ارائه
- Python
- Java
- Aspose.Slides
description: "فایل‌های PPT و PPTX خود را با استفاده از جلوه‌های پیشرفتهٔ شکل در Aspose.Slides برای Python از طریق Java تبدیل کنید—اسلایدهای چشم‌نواز و حرفه‌ای را در چند ثانیه بسازید."
---
## **مقدمه**

در حالی که جلوه‌ها در پاورپوینت می‌توانند برای برجسته کردن یک شکل استفاده شوند، آن‌ها با [پرکننده‌ها](/slides/fa/python-java/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از جلوه‌های پاورپوینت می‌توانید بازتاب‌های قانع‌کننده‌ای روی یک شکل ایجاد کنید، نوردهی (glow) شکل را گسترش دهید و غیره.

![Shape effect](shape-effect.png)

پاورپوینت شش جلوه را که می‌توان بر روی اشکال اعمال کرد، فراهم می‌کند. می‌توانید یک یا چند جلوه را بر روی یک شکل اعمال کنید.

برخی ترکیب‌های جلوه‌ بهتر از دیگران به نظر می‌رسند. به همین دلیل، پاورپوینت گزینه‌هایی تحت **Preset** ارائه می‌دهد. گزینه‌های Preset ترکیب دو یا چند جلوه هستند که به‌نظر می‌رسد خوبند. به این ترتیب، با انتخاب یک پیش‌تنظیم، دیگر نیازی به صرف زمان برای آزمایش یا ترکیب جلوه‌های مختلف برای یافتن ترکیب مناسب ندارید.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [کلاس EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) ارائه می‌دهد که به شما امکان می‌دهد همان جلوه‌ها را بر روی اشکال در ارائه‌های پاورپوینت اعمال کنید.

## **اعمال جلوه سایه**

Aspose.Slides برای Python از طریق Java، از سایه‌های خارجی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع تار شدن آن‌ها را طوری تنظیم کنید که با طراحی ارائهٔ شما منطبق باشد.

### **اعمال سایهٔ خارجی**

از سایهٔ خارجی برای برجسته کردن یک کارت یا پنل نسبت به پس‌زمینهٔ اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل امتداد می‌یابد و این حس را می‌دهد که شکل از اسلاید بالا آمده است. رنگ، جهت، فاصله و شعاع تار شدن آن را مطابق نورپردازی و استایل قالب‌تان تنظیم کنید.

این کد Python نشان می‌دهد چگونه [جلوه سایهٔ خارجی](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) را به یک مستطیل اعمال کنید:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Shadow effect](shadow_effect.png)

#### **کنترل جهت سایه هنگام چرخش شکل**

به‌صورت پیش‌فرض، سایهٔ خارجی با شکل می‌چرخد. برای اینکه شکل‌های دارای چرخش‌های متفاوت به‌نظر برسند که از همان جهت نور می‌گیرند، با `False` به [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) فراخوانی کنید و با [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) جهت یکسانی به سایه‌ها بدهید.

مثال دو فلش آبی با سایه‌های خاکستری که ۴۲ نقطه به‌راست سمت راست (۰°) جابجا شده‌اند، ایجاد می‌کند. سپس اسلاید را تکثیر می‌کند و هر دو فلش را ۹۰° ساعتگرد می‌چرخاند.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

در اسلاید دوم، فلش چپ سایه‌اش را به‌صورت عمودی به‌پایین می‌اندازد، در حالی که فلش راست همچنان سایه‌اش به‌راست سمت راست می‌افتد. جهت تنظیم‌شده برای هر دو سایه ۰° باقی می‌ماند.

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **اعمال سایهٔ داخلی**

زمانی که بخواهید استایل بصری یک قالب را بازآفرینی کنید، از سایهٔ داخلی برای ایجاد ظاهری فرو رفته استفاده کنید. سایهٔ خارجی خارج از شکل گسترش می‌یابد و باعث می‌شود شکل برجسته به‌نظر برسد، در حالی که سایهٔ داخلی داخل لبه‌های آن را تیرگی می‌دهد.

با فراخوانی [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect) سپس تنظیم سایه‌ای که توسط [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) برگردانده می‌شود، ادامه دهید. مقادیر بزرگ‌تر شعاع تار شدن لبه‌های نرم‌تری تولید می‌کند.

این مثال Python یک کارت آبی روشن با سایهٔ داخلی خاکستری تیره ایجاد می‌کند و آن را به‌صورت فایل PPTX ذخیره می‌دارد. جهت سایه ۲۲۵ درجه، فاصلهٔ آن ۷ نقطه و شعاع تار شدن ۶ نقطه است:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

برای حذف سایهٔ داخلی، با [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) بر روی فرمت اثر شکل فراخوانی کنید.

### **اعمال، تغییر و حذف یک پیش‌تنظیم سایه**

با فراخوانی [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect) سپس استفاده از [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) یک [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/) را انتخاب کنید. برای تغییر سبک، پیش‌تنظیم را بر همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خط مرزی حفظ می‌شوند، از [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) استفاده کنید.

مثال مستطیل را در هر مرحله کلون می‌کند تا بتوانید تمام چهار حالت را به‌صورت کنار هم در یک اسلاید مقایسه کنید. هر دو سایه ۱۰ نقطه جابجا شده‌اند. جهت ۲۲۵° سایهٔ اول را بالای چپ مستطیل قرار می‌دهد. جهت ۴۵° سایهٔ دوم را پایین راست قرار می‌دهد.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| اصلی | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **اعمال جلوه بازتاب**

برای اعمال جلوه بازتاب در Aspose.Slides برای Python از طریق Java، می‌توانید انعکاسی شبیه آینه به اشکال اضافه کنید و پارامترهایی نظیر فاصله، شفافیت و اندازه را تنظیم نمایید. این جلوه ظاهر ارائه‌های شما را با دادن ظاهری صیقلی و شیک‌تر ارتقا می‌دهد. پیاده‌سازی آن با کد ساده آسان است و امکان اعمال سریع در چندین عنصر برای یک طراحی یک‌دست را فراهم می‌کند.

این کد Python نشان می‌دهد چگونه [جلوه بازتاب](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) را به یک شکل اعمال کنید:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Reflection effect](reflection_effect.png)

### **کنترل محو شدن بازتاب**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) و [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) مشخص می‌کنند **کجا** محو شدن شروع و پایان می‌یابد، به‌عنوان درصدی از فاصله‌ی طول گرادیان. [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) و [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) مشخص می‌کنند **چقدر** بازتاب در آن موقعیت‌ها مات است. به‌عنوان مثال، با موقعیت‌های 0٪ و 50٪ و مات‌بودن 80٪ و 0٪، بازتاب با مات‌بودن 80٪ شروع می‌شود و در میانهٔ گرادیان کاملاً شفاف می‌گردد.

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) زاویه‌ای که بازتاب از شکل جابه‌جا می‌شود را تنظیم می‌کند. [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) زاویه‌ای که در طول آن شفافیت تغییر می‌کند را تنظیم می‌کند. مثال تمام پنج بازتاب را زیر مستطیل‌هایشان قرار می‌دهد و مقیاس، فاصله و تار شدن آن‌ها را یکسان نگه می‌دارد.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # موقعیت شروع (%)، موقعیت پایان (%)، شفافیت شروع (%), شفافیت پایان (%), زاویه محو شدن (درجه).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Five labeled rectangles in one row. The first four reflections fade downward and the last fades to the right.](reflection_fade.png)

این تصویر پنج تنظیم را از چپ به راست نشان می‌دهد.

- **پایه.** شفافیت از 80٪ به 0٪ در تمام طول ارتفاع بازتاب کاهش می‌یابد.
- **شروع دیرتر.** نیمهٔ بالایی در 80٪ شفافیت می‌ماند. محو شدن از میانهٔ ارتفاع شروع می‌شود.
- **پایان زودتر.** بازتاب در میانهٔ ارتفاع به 0٪ شفافیت می‌رسد و نیمهٔ پایین شفافیت کامل دارد.
- **شفافیت‌های مختلف.** محو شدن کل ارتفاع را پوشش می‌دهد، با شفافیت شروع 50٪ و پایان 25٪، به‌طوری که لبهٔ پایین دیده می‌شود.
- **محو شدن افقی.** آخرین مستطیل را با پایه در سمت چپ مقایسه کنید. هر دو بازتاب به‌صورت 90 درجه به‌پایین جابه‌جا شده‌اند. تغییر زاویه محو شدن از 90° به 0°، گرادیان را به سمت راست می‌چرخاند.

## **اعمال جلوه تابش (Glow)**

برای اعمال جلوه تابش به یک شکل در Aspose.Slides برای Python از طریق Java، می‌توانید هاله‌ای نرم و روشن اطراف شکل اضافه کنید و خصوصیت‌هایی نظیر رنگ و اندازه را تنظیم کنید. این جلوه به شکل کمک می‌کند که برجسته شود و به ارائهٔ شما یک عنصر بصری جذاب اضافه می‌کند. پیاده‌سازی آن با کد کم‌حجم آسان است و ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد Python نشان می‌دهد چگونه [جلوه تابش](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) را به یک شکل اعمال کنید:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Glow effect](glow_effect.png)

## **اعمال جلوه لبه‌های نرم (Soft Edges)**

برای اعمال جلوه لبه‌های نرم در Aspose.Slides برای Python از طریق Java، می‌توانید انتقالی صاف و مات اطراف لبه‌های یک شکل ایجاد کنید. این جلوه ظاهری آرام‌تر و براق‌تر می‌دهد که برای طرح‌هایی که به ظاهر ملایم نیاز دارند مناسب است. می‌توانید پارامترهایی نظیر شعاع را به‌راحتی تنظیم کنید تا جلوهٔ دل‌خواه را در اشکال مختلف ارائه‌تان به‌دست آورید.

این کد Python نشان می‌دهد چگونه [جلوه لبه‌های نرم](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) را به یک شکل اعمال کنید:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Soft edges effect](soft_edges_effect.png)

## **اعمال جلوه تاری (Blur)**

از تاری شکل برای نرم کردن پرکننده و خط مرزی شکل استفاده کنید در حالی که شکل قابل ویرایش می‌ماند. با فراخوانی [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) بر روی فرمت اثر شکل، این کار را انجام دهید. شعاع بر حسب نقطه (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگتر تاری قوی‌تری تولید می‌کند. شعاع صفر ظاهر را دست‌نخورده می‌گذارد.

تنظیم [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) مرزهای قابل مشاهدهٔ جلوه را کنترل می‌کند. با `False`، تاری به مرزهای نقاشی اولیه (شامل خط مرزی) محدود می‌شود. با `True`، تاری می‌تواند فراتر از آن مرزها گسترش یابد. هیچ‌کدام از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسهٔ زیر از همان پرکننده، خط مرزی و ابعاد شکل در تمام مثال‌ها استفاده می‌کند. ردیف بالا `grow = False` دارد؛ ردیف پایین `grow = True`.

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

این مثال Python یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تاری 5‑نقطه‌ای اعمال می‌کند و سپس با فراخوانی دوبارهٔ [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) آن را به تاری 15‑نقطه‌ای ارتقا می‌دهد. هر دو حالت تاری را ذخیره می‌کند، سپس با فراخوانی [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) شکل را بدون تاری ذخیره می‌کند.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

تاری شکل هم پرکننده و هم خط مرزی را تحت‌تاثیر قرار می‌دهد. جلوهٔ لبه‌های نرم لبه‌های شکل را نرم می‌کند، در حالی که تاری سایه فقط سایه را نرم می‌کند. جلوه‌های تبدیل تصویر بر روی محتوای تصویر عمل می‌کنند؛ این مثال تاری را مستقیماً بر روی فرمت اثر شکل اعمال می‌کند بدون تبدیل شکل به تصویر.

## **اعمال پوشش پرکننده (Fill Overlay)**

متد [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) یک شکل، تنظیمات پایهٔ پرکننده را برمی‌گرداند. با فراخوانی [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) می‌توانید یک پرکنندهٔ دوم اضافه کنید. برای تنظیم رنگ پوشش، بر روی پوششی که توسط [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) برگردانده می‌شود، متد [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) را فراخوانی کنید. متد [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) یک مقدار از نوع [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) می‌گیرد که نحوهٔ ترکیب دو پرکننده را تعیین می‌کند.

مثال شکل آبی اصلی را برای مقایسه حفظ می‌کند. یک نسخهٔ کپی را با پوشش جامد رنگ مرجانی اضافه می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، با [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) پوشش حذف می‌شود تا پرکنندهٔ پایه نمایان شود.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

در پاورپوینت، `Multiply` شکل آبی را تیره می‌کند و `Screen` آن را روشن می‌سازد. پس از حذف پوشش، شکل آخر با شکل اصلی مطابقت دارد.

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **سوالات متداول**

**آیا می‌توانم چندین جلوه را روی یک شکل اعمال کنم؟**

بله، می‌توانید جلوه‌های مختلفی مانند سایه، بازتاب و تابش را روی یک شکل ترکیب کنید تا ظاهر پویاتری ایجاد کنید.

**کدام اشکال می‌توانم به آن‌ها جلوه اعمال کنم؟**

می‌توانید جلوه‌ها را به انواع مختلفی از اشکال شامل اشکال خودکار، نمودارها، جدول‌ها، تصاویر، اشیای SmartArt، اشیای OLE و غیره اعمال کنید.

**آیا می‌توانم جلوه‌ها را به اشکال گروهی اعمال کنم؟**

بله، می‌توانید جلوه‌ها را به اشکال گروهی اعمال کنید. جلوه بر کل گروه اعمال خواهد شد.