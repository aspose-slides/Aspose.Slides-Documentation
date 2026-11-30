---
title: اعمال اثرهای شکل در ارائه‌ها با پایتون
linktitle: اثر شکل
type: docs
weight: 30
url: /fa/python-net/shape-effect
keywords:
- اثر شکل
- اثر سایه
- اثر بازتاب
- اثر درخشندگی
- اثر لبه‌های نرم
- قالب اثر
- PowerPoint
- OpenDocument
- ارائه
- Python
- Aspose.Slides
description: "فایل‌های PPT، PPTX و ODP خود را با استفاده از اثرهای پیشرفته شکل در Aspose.Slides برای پایتون تبدیل کنید—در عرض چند ثانیه اسلایدهای چشم‌نواز و حرفه‌ای ایجاد کنید."
---
## **مقدمه**

در حالی که اثرات در پاورپوینت می‌توانند برای برجسته کردن یک شکل استفاده شوند، آن‌ها با [پرکننده‌ها](/slides/fa/python-net/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از اثرات پاورپوینت می‌توانید بازتاب‌های قانع‌کننده روی یک شکل ایجاد کنید، درخشندگی شکل را پخش کنید و غیره.

![اثر شکل](shape-effect.png)

پاورپوینت شش اثر را ارائه می‌دهد که می‌توان به اشکال اعمال کرد. می‌توانید یک یا چند اثر را به یک شکل اعمال کنید.

برخی ترکیب‌های اثر بهتر از دیگران به نظر می‌رسند. به همین دلیل، پاورپوینت گزینه‌هایی تحت **Preset** دارد. گزینه‌های Preset در واقع ترکیبی شناخته‌شده و زیبا از دو یا چند اثر هستند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف زمان برای آزمایش یا ترکیب اثرهای مختلف برای یافتن ترکیب مناسب نیست.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) ارائه می‌دهد که به شما امکان می‌دهد همان اثرها را به اشکال در ارائه‌های پاورپوینت اعمال کنید.

## **اعمال اثر سایه**

Aspose.Slides برای Python از طریق .NET از سایه‌های خارجی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع تار شدن آنها را برای مطابقت با طراحی ارائه خود سفارشی کنید.

### **اعمال سایه خارجی**

از سایه خارجی برای برجسته کردن یک کارت یا پنل در مقابل پس‌زمینه اسلاید استفاده کنید. سایه خارج از لبه‌های شکل امتداد می‌یابد و این احساس را ایجاد می‌کند که شکل از اسلاید بالا آمده است. رنگ، جهت، فاصله و شعاع تار شدن آن را برای تطبیق با نورپردازی و استایل الگوی خود تنظیم کنید.

این کد پایتون نشان می‌دهد چگونه [اثر سایه خارجی](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/) را به یک مستطیل اعمال کنید:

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

#### **کنترل جهت سایه هنگام چرخش شکل**

به طور پیش‌فرض، [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) برابر `True` است، بنابراین سایه همراه با شکل می‌چرخد. برای اینکه اشکالی با چرخش‌های مختلف به نظر برسند که از جهت یکسان نور دریافت می‌کنند، این ویژگی را به `False` تنظیم کنید و به سایه‌های آنها همان [جهت](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) را بدهید.

این مثال دو پیکان با سایه‌های خاکستری که 42 پوینت به سمت راست جابجا شده‌اند (`direction = 0`) ایجاد می‌کند. سپس اسلاید را تکثیر می‌کند و هر دو پیکان را 90 درجه به جهت ساعت‌گرد می‌چرخاند.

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

در اسلاید دوم، پیکان سمت چپ سایه‌اش را به سمت پایین می‌اندازد، در حالی که پیکان سمت راست هنوز سایه‌اش را به سمت راست می‌اندازد. جهت تنظیم‌شده برای هر دو سایه 0° باقی می‌ماند.

![رندر PowerPoint قبل و بعد از چرخش 90°. هر دو سایه ابتدا در سمت راست قرار دارند. پس از چرخش، سایه زیر پیکان چپ می‌آید و در سمت راست پیکان راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازتولید سبک بصری یک قالب، از سایه داخلی برای ایجاد ظاهر فرو رفته یک کارت یا پنل استفاده کنید. سایه خارجی خارج از شکل گسترش می‌یابد و آن را مرتفع نشان می‌دهد، در حالی که سایه داخلی داخل لبه‌های شکل را سایه‌دار می‌کند.

متد [enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) را فراخوانی کنید، سپس [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) را پیکربندی کنید. مقادیر بزرگتر شعاع تاری لبه‌های نرم‌تری تولید می‌کند.

این مثال پایتون یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و آن را به عنوان فایل PPTX ذخیره می‌نماید:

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

برای حذف سایه داخلی، متد [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) را بر روی فرمت اثر شکل فراخوانی کنید.

### **اعمال، تغییر و حذف سایه پیش‌تنظیم**

متد [enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) را فراخوانی کنید و ویژگی [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) سایه را به یک مقدار از نوع [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) تنظیم کنید. برای تغییر سبک، پیش‌تنظیم را روی همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خطوط مرزی حفظ می‌شوند، متد [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) را فراخوانی کنید.

این مثال چهار مرحله را به صورت کنار هم در یک اسلاید نشان می‌دهد. قبل از هر تغییر، مستطیل را کلون می‌کند تا بتوانید نتایج را مقایسه کنید. هر دو سایه 10 پوینت جابجا شده‌اند. جهت 225° اولین سایه را بالای مستطیل و به سمت چپ قرار می‌دهد، و 45° دومین سایه را زیر و به سمت راست مستطیل می‌گذارد.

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

| اصلی | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![سایه افت بالا-چپ](preset_shadow_top_left.png) | ![سایه افت پایین-راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال اثر بازتاب**

برای اعمال اثر بازتاب در Aspose.Slides برای Python از طریق .NET، می‌توانید بازتابی مشابه آینه به اشکال اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این اثر زیبایی ارائه‌های شما را با ارائه ظاهری صیقلی و پیشرفته به اشکال ارتقا می‌بخشد. با کد ساده قابل پیاده‌سازی است و امکان اعمال سریع بر روی چندین عنصر برای یک طراحی یکدست را فراهم می‌کند.

این کد پایتون نشان می‌دهد چگونه [اثر بازتاب](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/) را به یک شکل اعمال کنید:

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

![اثر بازتاب](reflection_effect.png)

## **اعمال اثر درخشندگی**

برای اعمال اثر درخشندگی به یک شکل در Aspose.Slides برای Python از طریق .NET، می‌توانید هاله‌ای نرم و روشن دور اشکال اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم کنید. این اثر به برجسته شدن اشکال کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه شما می‌افزاید. با کد کم و ساده قابل پیاده‌سازی است و ظاهر کلی اسلایدهای شما را ارتقا می‌دهد.

این کد پایتون نشان می‌دهد چگونه [اثر درخشندگی](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/) را به یک شکل اعمال کنید:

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

## **اعمال اثر لبه‌های نرم**

برای اعمال اثر لبه‌های نرم در Aspose.Slides برای Python از طریق .NET، می‌توانید انتقالی صاف و محو در اطراف لبه‌های یک شکل ایجاد کنید. این اثر ظاهری ظریف‌تر و براق‌تر اضافه می‌کند که برای طرح‌هایی که به ظاهر ملایم و نرم نیاز دارند، مناسب است. می‌توانید به راحتی پارامترهایی مانند شعاع را تنظیم کنید تا اثر مطلوب را بر روی اشکال مختلف در ارائه خود به دست آورید.

این کد پایتون نشان می‌دهد چگونه [لبه‌های نرم](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/) را به یک شکل اعمال کنید:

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

## **اعمال اثر تار شدگی**

از تاری شکل برای نرم‌کردن پرکننده و خط مرزی یک شکل استفاده کنید در حالی که شکل قابل ویرایش باقی بماند. متد [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) را بر روی فرمت اثر شکل فراخوانی کنید. شعاع بر حسب پوینت (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید، مقادیر بزرگتر تار شدن قوی‌تری ایجاد می‌کند. شعاع صفر ظاهر را بدون تغییر می‌گذارد.

تنظیم [grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) محدوده قابل مشاهده اثر را کنترل می‌کند. با `False`، تاری به حدود اولیه رسم شده، شامل خط مرزی، محدود می‌شود. با `True`، تاری می‌تواند فراتر از آن حدود گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهد.

مقایسه زیر از همان پرکننده، خط مرزی و ابعاد شکل در تمام نمونه‌ها استفاده می‌کند. ردیف بالایی `grow = False` را استفاده می‌کند؛ ردیف پایین `grow = True` را به کار می‌برد.

![مستطیل اصلی مقایسه‌شده با شعاع‌های تاری 5 و 15 پوینت، با grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال پایتون یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تاری 5 پوینت اعمال می‌کند، سپس با فراخوانی مجدد [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) به تاری 15 پوینت به‌روزرسانی می‌کند. هر دو حالت تاری را ذخیره می‌کند، سپس [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) را فراخوانی کرده و شکل را بدون تاری ذخیره می‌نماید.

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

تاری شکل بر روی پرکننده و خط مرزی به‌طور همزمان تأثیر می‌گذارد. اثر لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه فقط سایه را نرم می‌کند. اثرهای تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال تاری را مستقیماً روی فرمت اثر شکل بدون تبدیل شکل به یک تصویر اعمال می‌کند.

## **اعمال پوشش پرکننده**

متد [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) یک شکل پرکننده پایه آن را تعریف می‌کند. برای افزودن یک پرکننده دوم متد [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) را فراخوانی کنید. از [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) مربوط به [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) برای تنظیم رنگ پوشش استفاده کنید. ویژگی [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) آن یک مقدار از نوع [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) می‌گیرد که نحوه ترکیب دو پرکننده را کنترل می‌کند.

مثال برای مقایسه مستطیل آبی اصلی را حفظ می‌کند. یک پوشش جامد کورال را به یک کپی اعمال می‌کند، سپس فقط حالت ترکیب را در کپی بعدی تغییر می‌دهد. در آخرین کپی، [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) پوشش را حذف کرده و پرکننده پایه را نشان می‌دهد.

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

در پاورپوینت، `MULTIPLY` مستطیل آبی را تیره می‌کند و `SCREEN` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: آبی اصلی، تیره شده با Multiply، روشن شده با Screen، و مجدداً آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **FAQ**

**آیا می‌توانم چندین اثر را به یک شکل اعمال کنم؟**

بله، می‌توانید اثرهای مختلفی مانند سایه، بازتاب و درخشندگی را روی یک شکل ترکیب کنید تا ظاهر دینامیک‌تری ایجاد کنید.

**به چه اشکالی می‌توانم اثرها را اعمال کنم؟**

می‌توانید اثرها را به انواع اشکال اعمال کنید، از جمله اتوشکِل‌ها، نمودارها، جداول، تصاویر، اشیای SmartArt، اشیای OLE و موارد دیگر.

**آیا می‌توانم اثرها را به شکل‌های گروهی اعمال کنم؟**

بله، می‌توانید اثرها را به شکل‌های گروهی اعمال کنید. اثر بر روی کل گروه اعمال خواهد شد.