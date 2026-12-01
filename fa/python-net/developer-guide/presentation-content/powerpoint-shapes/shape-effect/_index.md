---
title: اعمال افکت‌های شکل در ارائه‌ها با پایتون
linktitle: افکت شکل
type: docs
weight: 30
url: /fa/python-net/shape-effect
keywords:
- افکت شکل
- افکت سایه
- افکت انعکاس
- افکت درخشندگی
- افکت لبه‌های نرم
- فرمت افکت
- PowerPoint
- OpenDocument
- ارائه
- پایتون
- Aspose.Slides
description: "فایل‌های PPT، PPTX و ODP خود را با افکت‌های پیشرفتهٔ شکل با استفاده از Aspose.Slides برای پایتون تبدیل کنید—در چند ثانیه اسلایدهای حرفه‌ای و چشم‌نواز بسازید."
---
## **مقدمه**

در حالی که افکت‌ها در پاورپوینت می‌توانند برای برجسته کردن یک شکل استفاده شوند، آنها با [پرکننده‌ها](/slides/fa/python-net/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از افکت‌های پاورپوینت، می‌توانید بازتاب‌های قانع‌کننده‌ای روی یک شکل ایجاد کنید، تابش شکل را گسترش دهید و غیره.

![اثر شکل](shape-effect.png)

پاورپوینت شش افکت ارائه می‌دهد که می‌توانند بر روی شکل‌ها اعمال شوند. می‌توانید یک یا چند افکت را بر روی یک شکل اعمال کنید.

برخی ترکیب‌های افکت بهتر از سایرین به نظر می‌رسند. به همین دلیل، پاورپوینت گزینه‌هایی تحت **Preset** دارد. گزینه‌های Preset در واقع ترکیبی شناخته‌شده و جذاب از دو یا بیشتر افکت هستند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب نخواهید داشت.

Aspose.Slides ویژگی‌ها و روش‌هایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) ارائه می‌دهد که به شما امکان می‌دهد همان افکت‌ها را بر روی شکل‌ها در ارائه‌های پاورپوینت اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides برای پایتون از طریق .NET از سایه‌های خارجی و داخلی برای شکل‌ها پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع تاری آن‌ها را مطابق با طراحی ارائه خود سفارشی کنید.

### **اعمال سایه خارجی**

از سایه خارجی برای برجسته کردن یک کارت یا پنل نسبت به پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل ادامه می‌یابد و تصور می‌دهد که شکل بالای اسلاید بلند شده است. رنگ، جهت، فاصله و شعاع تاری آن را مطابق با نورپردازی و استایل الگوی خود تنظیم کنید.

این کد پایتون نشان می‌دهد چگونه [افکت سایه خارجی](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) را به یک مستطیل اعمال کنید:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![اثر سایه](shadow_effect.png)

#### **کنترل جهت سایه هنگام چرخش یک شکل**

به‌طور پیش‌فرض، [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) برابر `True` است، بنابراین سایه همراه با شکل می‌چرخد. برای اینکه شکل‌های با چرخش‌های مختلف از همان جهت نورگیر به نظر برسند، این ویژگی را به `False` تنظیم کنید و به سایه‌های آن‌ها همان [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) را بدهید.

مثال دو پیکان با سایه‌های خاکستری که ۴۲ پوینت به سمت راست جابجا شده‌اند (`direction = 0`) ایجاد می‌کند. سپس اسلاید را تکثیر کرده و هر دو پیکان را ۹۰° ساعتگرد می‌چرخاند.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

در اسلاید دوم، پیکان چپ سایه خود را به سمت پایین می‌اندازد، در حالی که پیکان راست همچنان سایه خود را به سمت راست می‌اندازد. جهت تنظیم‌شده برای هر دو سایه ۰° باقی می‌ماند.

![رندر پاورپوینت قبل و بعد از چرخش 90°. هر دو سایه ابتدا سمت راست هستند. پس از چرخش، سایه زیر پیکان چپ حرکت می‌کند و در سمت راست پیکان راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

زمانی که استایل بصری یک الگو را بازتولید می‌کنید، از سایه داخلی برای دادن ظاهر فرو رفته به کارت یا پنل استفاده کنید. سایه خارجی خارج از شکل گسترش می‌یابد و آن را برجسته می‌کند، در حالی که سایه داخلی داخل لبه‌های آن را سایه‌دار می‌کند.

برای فعال‌سازی، [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) را فراخوانی کنید، سپس [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) را پیکربندی کنید. مقادیر بزرگ‌تر شعاع‑تاری لبه‌های نرم‌تری ایجاد می‌کنند.

این مثال پایتون یک کارت آبی‑روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و به عنوان فایل PPTX ذخیره می‌شود:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![مستطیل آبی روشن با سایه داخلی](inner_shadow_effect.png)

برای حذف سایه داخلی، [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) را بر روی فرمت افکت شکل فراخوانی کنید.

### **اعمال، تغییر و حذف سایه پیش‌تنظیم شده**

[enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) را فراخوانی کنید و ویژگی [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) سایه را به یک مقدار [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) تنظیم کنید. برای جابجایی سبک‌ها، پیش‌تنظیم را بر همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خط مرزی حفظ می‌شوند، [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) را فراخوانی کنید.

این مثال چهار مرحله را به‌صورت کنار هم بر روی یک اسلاید نشان می‌دهد. قبل از هر تغییر، مستطیل را تکثیر می‌کند تا بتوانید نتایج را مقایسه کنید. هر دو سایه ۱۰ پوینت جابجا شده‌اند. جهت ۲۲۵° اولین سایه را بالای چپ مستطیل قرار می‌دهد و جهت ۴۵° دومین سایه را پایین و راست قرار می‌دهد.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| اصل | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![سایه افت سمت بالا‑چپ](preset_shadow_top_left.png) | ![سایه افت سمت پایین‑راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال افکت انعکاس**

برای اعمال افکت انعکاس در Aspose.Slides برای پایتون از طریق .NET می‌توانید یک انعکاس شبیه آینه به شکل‌ها اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت ظاهر زیباترین ارائه‌های شما را با دادن شکل‌ها ظاهری صیقلی و پیشرفته ارتقا می‌دهد. پیاده‌سازی آن با کد ساده آسان است و امکان اعمال سریع روی عناصر متعدد برای یک طراحی یکپارچه را فراهم می‌کند.

این کد پایتون نشان می‌دهد چگونه [reflection effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) را به یک شکل اعمال کنید:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![اثر انعکاس](reflection_effect.png)

### **کنترل محو شدن انعکاس**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) و [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) مکان شروع و پایان محو شدن را به‌عنوان درصدی از فاصله در طول گرادینت مشخص می‌کنند. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) و [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) میزان شفافیت انعکاس در آن موقعیت‌ها را تعیین می‌کنند. برای مثال، با موقعیت‌های ۰٪ و ۵۰٪ و شفافیت‌های ۸۰٪ و ۰٪، انعکاس با شفافیت ۸۰٪ شروع می‌شود و در نیمهٔ مسیر به‌ طور کامل شفاف می‌شود.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) زاویه‌ای را تنظیم می‌کند که انعکاس نسبت به شکل جابجا می‌شود. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) زاویه‌ای را تعیین می‌کند که شفافیت در آن تغییر می‌کند. مثال همهٔ پنج انعکاس را زیر مستطیل‌هایشان قرار می‌دهد و مقیاس، فاصله و تاری را یکسان نگه می‌دارد.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![پنج مستطیل برچسب‌دار در یک ردیف. چهار انعکاس اول به سمت پایین محو می‌شوند و آخرین به سمت راست محو می‌شود.](reflection_fade.png)

این تصویر پنج تنظیم از چپ به راست را نشان می‌دهد.

- **پایه.** شفافیت از ۸۰٪ به ۰٪ در تمام ارتفاع انعکاس کاهش می‌یابد.  
- **شروع دیرتر.** نیمه بالا در ۸۰٪ شفافیت باقی می‌ماند. محو شدن از نیمهٔ پایین شروع می‌شود.  
- **پایان زودتر.** انعکاس در نیمهٔ پایین به ۰٪ شفافیت می‌رسد و نیمهٔ زیرین شفاف می‌شود.  
- **شفافیت‌های متفاوت.** محو شدن کل ارتفاع را شامل می‌شود؛ از ۵۰٪ شفافیت شروع می‌شود و با ۲۵٪ پایان می‌یابد، بنابراین لبهٔ پایین همچنان قابل مشاهده است.  
- **محو شدن افقی.** آخرین مستطیل را با پایه در سمت چپ مقایسه کنید. هر دو انعکاس در ۹۰° به سمت پایین جابجا شده‌اند. تغییر زاویهٔ محو از ۹۰° به ۰° گرادینت را به سمت راست می‌چرخاند.

## **اعمال افکت درخشندگی**

برای اعمال افکت درخشندگی به یک شکل در Aspose.Slides برای پایتون از طریق .NET می‌توانید هالهٔ نرم و نورانی‌ای دور شکل‌ها اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم کنید. این افکت به برجسته شدن شکل‌ها کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه شما می‌افزاید. پیاده‌سازی آن با کد کم‌حجم آسان است و ظاهر کلی اسلایدها را بهبود می‌بخشد.

این کد پایتون نشان می‌دهد چگونه [glow effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) را به یک شکل اعمال کنید:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![اثر درخشندگی](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای ایجاد افکت لبه‌های نرم در Aspose.Slides برای پایتون از طریق .NET می‌توانید انتقالی صاف و مات در اطراف لبه‌های شکل ایجاد کنید. این افکت ظاهر نرم‌تر و مدرن‌تری می‌دهد که برای طراحی‌های نیازمند ظاهر ملایم ایده‌آل است. می‌توانید به‌راحتی پارامترهایی مانند شعاع را تنظیم کنید تا اثر دلخواه را روی شکل‌های مختلف در ارائه‌تان به‌دست آورید.

این کد پایتون نشان می‌دهد چگونه [soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) را به یک شکل اعمال کنید:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![اثر لبه‌های نرم](soft_edges_effect.png)

## **اعمال افکت محو شدن**

از محو شدن شکل برای نرم‌کردن پر و خط مرزی شکل استفاده کنید در حالی که شکل ویرایش‌پذیر باقی می‌ماند. برای این کار [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) را بر روی فرمت افکت شکل فراخوانی کنید. شعاع بر حسب پوینت (۱/۷۲ اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگ‌تر تاری قوی‌تری ایجاد می‌کنند. شعاع صفر ظاهر را تغییر نمی‌دهد.

تنظیم [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) محدوده قابل مشاهدهٔ افکت را کنترل می‌کند. وقتی `False` باشد، تاری به محدودهٔ اولیه رنگ‌گذاری شده (از جمله خط مرزی) محدود می‌شود. وقتی `True` باشد، تاری می‌تواند فراتر از آن محدوده گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهد.

در مقایسهٔ زیر از یک پر، خط مرزی و ابعاد یکسان برای تمام نمونه‌ها استفاده شده است. ردیف بالا `grow = False` است؛ ردیف پایین `grow = True`.

![مستطیل اصلی مقایسه‌شده با شعاع‌های محو 5 و 15 پوینت، در حالت غیرفعال و فعال شدن grow](shape_blur_comparison.png)

این مثال پایتون یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تاری 5 پوینت اعمال می‌کند و سپس با فراخوانی دوباره [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/)‌به‌ 15 پوینت به‌روزرسانی می‌کند. هر دو حالت محو را ذخیره می‌کند، سپس [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) را فراخوانی کرده و شکل را بدون تاری ذخیره می‌کند.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

محو شدن شکل هم پر را تحت‌تاثیر قرار می‌دهد و هم خط مرزی را. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه فقط سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال تاری را مستقیماً بر فرمت افکت شکل اعمال می‌کند بدون اینکه شکل به تصویر تبدیل شود.

## **اعمال پوشش پرکننده**

[fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) یک شکل، پرکنندهٔ پایهٔ آن را تعریف می‌کند. برای افزودن یک پرکنندهٔ دوم، [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) را فراخوانی کنید. از [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) در [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) برای تنظیم رنگ پوشش استفاده کنید. ویژگی [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) مقدار یک [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) می‌گیرد که نحوه ترکیب دو پرکننده را کنترل می‌کند.

مثال مستطیل آبی اصلی را برای مقایسه حفظ می‌کند. یک پوشش جامد مرجی به یک کپی اعمال می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) پوشش را حذف می‌کند تا پرکنندهٔ پایه نمایان شود.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

در پاورپوینت، `MULTIPLY` مستطیل آبی را تیره می‌کند و `SCREEN` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر همان رنگ اصلی را دارا می‌شود.

![چهار مستطیل در پاورپوینت، از چپ به راست: آبی اصلی، تاریک شده با Multiply، روشن شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **پرسش‌های متداول**

**آیا می‌توانم چندین افکت را بر روی یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، انعکاس و درخشندگی را بر روی یک شکل ترکیب کنید تا ظاهر پویا‌تری ایجاد کنید.

**به چه اشکالی می‌توانم افکت‌ها را اعمال کنم؟**

می‌توانید افکت‌ها را به انواع شکل‌ها از جمله اشکال اتوماتیک، نمودارها، جدول‌ها، تصاویر، اشیای SmartArt، اشیای OLE و غیره اعمال کنید.

**آیا می‌توانم افکت‌ها را به شکل‌های گروهی اعمال کنم؟**

بله، می‌توانید افکت‌ها را به شکل‌های گروهی اعمال کنید. افکت بر روی کل گروه اعمال می‌شود.