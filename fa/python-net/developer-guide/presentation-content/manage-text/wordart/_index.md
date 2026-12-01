---
title: ایجاد و اعمال افکت‌های WordArt در پایتون
linktitle: WordArt
type: docs
weight: 110
url: /fa/python-net/wordart/
keywords:
- WordArt
- ایجاد WordArt
- قالب WordArt
- افکت WordArt
- افکت سایه
- افکت انعکاس
- افکت تابش
- تبدیل WordArt
- افکت 3D
- افکت سایه خارجی
- افکت سایه داخلی
- پایتون
- Aspose.Slides
description: "ایجاد و سفارشی‌سازی افکت‌های WordArt در Aspose.Slides برای پایتون از طریق .NET. این راهنمای گام‌به‌گام به توسعه‌دهندگان کمک می‌کند تا ارائه‌ها را با متن حرفه‌ای در پایتون ارتقا دهند."
---
## **نمای کلی**

افکت‌های WordArt به شما امکان می‌دهند متن را با پرکننده‌ها، خطوط دور، سایه‌ها، انعکاس‌ها، تابش، تبدیل‌ها و قالب‌بندی 3D سبک‌بندی کنید. این مقاله توضیح می‌دهد چگونه این افکت‌ها را در ارائه‌های PowerPoint با استفاده از Aspose.Slides برای Python via .NET ایجاد و سفارشی‌سازی کنید، بدون نیاز به نصب Microsoft Office.

## **ایجاد یک قالب WordArt ساده و اعمال آن بر متن**

مثال‌های زیر یک سبک WordArt ساده را با تنظیم متن، قلم، پرکننده الگو و خطوط دور می‌سازند.

هر مثال یک ارائهٔ جدید ایجاد می‌کند و یک مستطیل به اسلاید اول آن اضافه می‌کند؛ نیازی به فایل ورودی نیست. مثال اول متن را به «Aspose.Slides» تنظیم می‌کند. موقعیت و ابعاد شکل به پوینت اندازه‌گیری می‌شود:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame

    portion = text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
```

قلم را به Arial Black با اندازهٔ 36 پوینت تنظیم کنید تا قالب‌بندی واضح‌تر شود:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36
```

یک الگوی [SMALL_GRID](https://reference.aspose.com/slides/python-net/aspose.slides/patternstyle/) با پیش‌زمینه نارنجی تیره و پس‌زمینه سفید اعمال کنید، سپس یک خطوط دور متن سیاه با عرض 1 پوینت اضافه کنید:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.fill_format.fill_type = slides.FillType.PATTERN
    portion.portion_format.fill_format.pattern_format.fore_color.color = draw.Color.dark_orange
    portion.portion_format.fill_format.pattern_format.back_color.color = draw.Color.white
    portion.portion_format.fill_format.pattern_format.pattern_style = slides.PatternStyle.SMALL_GRID

    portion.portion_format.line_format.width = 1
    portion.portion_format.line_format.fill_format.fill_type = slides.FillType.SOLID
    portion.portion_format.line_format.fill_format.solid_fill_color.color = draw.Color.black
```

متن حاصل:

![قالب ساده WordArt](WordArt_template.png)

## **اعمال سایر افکت‌های WordArt**

مثال‌های زیر نشان می‌دهند چگونه سایه‌ها، انعکاس‌ها، تابش، تبدیل‌ها و افکت‌های 3D را بر متن اعمال کنیم.

### **اعلام افکت‌های سایه خارجی**

سایهٔ خارجی عمق می‌افزاید با قرار دادن سایه‌ای پشت متن. می‌توانید رنگ، جهت، فاصله، شعاع محو، مقیاس و کج‌نمایی آن را سفارشی کنید.

این مثال [enable_outer_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_outer_shadow_effect/) را فراخوانی می‌کند و یک سایهٔ سیاه با شعاع محو 4 پوینت، جهت 230 درجه و فاصلهٔ 30 پوینت تنظیم می‌کند. مقادیر مقیاس 100 اندازهٔ سایه را حفظ می‌کند، در حالی که کج‌نمایی افقی آن را 20 درجه می‌چرخاند. تحول آلفا شفافیت آن را به 32% تنظیم می‌کند:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_outer_shadow_effect()
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color = draw.Color.black
    portion.portion_format.effect_format.outer_shadow_effect.scale_horizontal = 100
    portion.portion_format.effect_format.outer_shadow_effect.scale_vertical = 100
    portion.portion_format.effect_format.outer_shadow_effect.blur_radius = 4
    portion.portion_format.effect_format.outer_shadow_effect.direction = 230
    portion.portion_format.effect_format.outer_shadow_effect.distance = 30
    portion.portion_format.effect_format.outer_shadow_effect.skew_horizontal = 20
    portion.portion_format.effect_format.outer_shadow_effect.skew_vertical = 0
    portion.portion_format.effect_format.outer_shadow_effect.shadow_color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.32)
```

متن حاصل:

![اثر سایه خارجی](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- وقتی سایهٔ خارجی و پیش‌تنظیم‌شده همزمان استفاده شوند، فقط سایهٔ خارجی اعمال می‌شود.
- اگر سایهٔ خارجی و داخلی به‌طور همزمان استفاده شوند، اثر نهایی به نسخهٔ PowerPoint وابسته است. برای مثال، در PowerPoint 2013 اثر دو برابر می‌شود، در حالی که در PowerPoint 2007 فقط سایهٔ خارجی اعمال می‌شود.
{{% /alert %}}

### **اعمال افکت‌های انعکاس**

انعکاس یک نسخهٔ آینه‌ای از متن ایجاد می‌کند. موقعیت، مقیاس، محو و شفافیت آن را تنظیم کنید تا ظاهر مورد نظر حاصل شود.

این مثال [enable_reflection_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_reflection_effect/) را فراخوانی می‌کند و انعکاس را به صورت عمودی با مقیاس -100% برعکس می‌کند. از شعاع محو 0.5 پوینت و فاصلهٔ 4.72 پوینت استفاده می‌کند. شفافیت از 60% به 0.9% بین موقعیت‌های 0% و 60% در طول انعکاس کاهش می‌یابد:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_reflection_effect()
    portion.portion_format.effect_format.reflection_effect.blur_radius = 0.5
    portion.portion_format.effect_format.reflection_effect.distance = 4.72
    portion.portion_format.effect_format.reflection_effect.start_pos_alpha = 0
    portion.portion_format.effect_format.reflection_effect.end_pos_alpha = 60
    portion.portion_format.effect_format.reflection_effect.direction = 90
    portion.portion_format.effect_format.reflection_effect.scale_horizontal = 100
    portion.portion_format.effect_format.reflection_effect.scale_vertical = -100
    portion.portion_format.effect_format.reflection_effect.start_reflection_opacity = 60
    portion.portion_format.effect_format.reflection_effect.end_reflection_opacity = 0.9
    portion.portion_format.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM_LEFT
```

متن حاصل:

![اثر انعکاس](reflection_effect.png)

برای مقایسهٔ بصری موقعیت‌های گرادیانت، مقدارهای شفافیت و زوایای محو، به [کنترل محو انعکاس](/slides/fa/python-net/shape-effect/#control-the-reflection-fade) مراجعه کنید.

### **اعمال افکت‌های تابش**

تابش یک خط دور نرم و رنگی اطراف متن اضافه می‌کند. رنگ، شفافیت و شعاع آن را تنظیم کنید تا اثر دلخواه را داشته باشید.

این مثال [enable_glow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_glow_effect/) را فراخوانی می‌کند و یک تابش قرمز با شفافیت 54% و شعاع 7 پوینت اعمال می‌کند:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    portion = auto_shape.text_frame.paragraphs[0].portions[0]
    portion.text = "Aspose.Slides"
    portion.portion_format.latin_font = slides.FontData("Arial Black")
    portion.portion_format.font_height = 36

    portion.portion_format.effect_format.enable_glow_effect()
    portion.portion_format.effect_format.glow_effect.color.color = draw.Color.red
    portion.portion_format.effect_format.glow_effect.color.color_transform.add(slides.ColorTransformOperation.SET_ALPHA, 0.54)
    portion.portion_format.effect_format.glow_effect.radius = 7
```

متن حاصل:

![اثر تابش](glow_effect.png)

### **اعمال تبدیل‌های WordArt**

تبدیل‌های WordArt متن را خم، کشیده یا تاب می‌دهند.

مقدار [transform](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/transform/) را به [ARCH_UP_POUR](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) تنظیم کنید تا کل قاب متن به سمت بالا منحنی شود:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)

    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"
    text_frame.text_frame_format.transform = slides.TextShapeType.ARCH_UP_POUR
```

متن حاصل:

![تبدیل WordArt](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for Python via .NET مجموعه‌ای از [نوع‌های تبدیل](https://reference.aspose.com/slides/python-net/aspose.slides/textshapetype/) پیش‌تعریف‌شده ارائه می‌دهد.
{{% /alert %}}

### **اعمال افکت‌های 3D بر اشکال و متن**

می‌توانید افکت‌های 3D را بر یک شکل یا متن آن اعمال کنید. برجستگی‌ها، استخراج، نورپردازی و تنظیمات دوربین ظاهر نهایی را کنترل می‌کنند.

مثال زیر از [ThreeDFormat](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/) برای افزودن برجستگی‌های دایره‌ای، استخراج نارنجی و خطوط دور قرمز تیره به مستطیل استفاده می‌کند. ابعاد برجستگی، ارتفاع استخراج، عرض خطوط دور و عمق به پوینت اندازه‌گیری می‌شود. یک مادهٔ پلاستیکی، نورپردازی متعادل که 40 درجه حول محور Z چرخیده و دوربین پرسپکتیو ظاهر آن را تعریف می‌کنند:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    auto_shape.text_frame.text = "Aspose.Slides"

    auto_shape.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_bottom.height = 10.5
    auto_shape.three_d_format.bevel_bottom.width = 10.5

    auto_shape.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    auto_shape.three_d_format.bevel_top.height = 12.5
    auto_shape.three_d_format.bevel_top.width = 11

    auto_shape.three_d_format.extrusion_color.color = draw.Color.orange
    auto_shape.three_d_format.extrusion_height = 6

    auto_shape.three_d_format.contour_color.color = draw.Color.dark_red
    auto_shape.three_d_format.contour_width = 1.5

    auto_shape.three_d_format.depth = 3

    auto_shape.three_d_format.material = slides.MaterialPresetType.PLASTIC

    auto_shape.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    auto_shape.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    auto_shape.three_d_format.light_rig.set_rotation(0, 0, 40)

    auto_shape.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

شکل حاصل:

![افکت 3D شکل](shape_3D_effect.png)

این مثال قالب‌بندی 3D مشابهی را بر متن از طریق [TextFrameFormat.three_d_format](https://reference.aspose.com/slides/python-net/aspose.slides/textframeformat/three_d_format/) اعمال می‌کند. برجستگی‌های کوچکتر لبه‌های حروف را شکل می‌دهند، در حالی که استخراج و نورپردازی به متن عمق می‌بخشند:

```python
import aspose.slides as slides
import aspose.pydrawing as draw

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    auto_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 200)
    text_frame = auto_shape.text_frame
    text_frame.text = "Aspose.Slides"

    text_frame.text_frame_format.three_d_format.bevel_bottom.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_bottom.height = 3.5
    text_frame.text_frame_format.three_d_format.bevel_bottom.width = 3.5

    text_frame.text_frame_format.three_d_format.bevel_top.bevel_type = slides.BevelPresetType.CIRCLE
    text_frame.text_frame_format.three_d_format.bevel_top.height = 4
    text_frame.text_frame_format.three_d_format.bevel_top.width = 4

    text_frame.text_frame_format.three_d_format.extrusion_color.color = draw.Color.orange
    text_frame.text_frame_format.three_d_format.extrusion_height = 6

    text_frame.text_frame_format.three_d_format.contour_color.color = draw.Color.dark_red
    text_frame.text_frame_format.three_d_format.contour_width = 1.5

    text_frame.text_frame_format.three_d_format.depth = 3

    text_frame.text_frame_format.three_d_format.material = slides.MaterialPresetType.PLASTIC

    text_frame.text_frame_format.three_d_format.light_rig.direction = slides.LightingDirection.TOP
    text_frame.text_frame_format.three_d_format.light_rig.light_type = slides.LightRigPresetType.BALANCED
    text_frame.text_frame_format.three_d_format.light_rig.set_rotation(0, 0, 40)

    text_frame.text_frame_format.three_d_format.camera.camera_type = slides.CameraPresetType.PERSPECTIVE_CONTRASTING_RIGHT_FACING
```

متن حاصل:

![اثر 3D متن](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
اعمال افکت‌های 3D بر متن یا شکل‌های آن—و تعامل بین این افکت‌ها—بر اساس قوانین خاصی انجام می‌شود. صحنه‌ای که شامل هر دو متن و شکل حاوی آن باشد را در نظر بگیرید. یک افکت 3D شامل نمایش 3D شیء و صحنه‌ای است که در آن قرار گرفته است.

- اگر صحنه‌ای برای هر دو شکل و متن تنظیم شده باشد، صحنهٔ شکل اولویت دارد و صحنهٔ متن نادیده گرفته می‌شود.
- اگر شکل صحنهٔ خود را نداشته باشد اما نمایش 3D داشته باشد، صحنهٔ متن استفاده می‌شود.
- اگر شکل هیچ افکت 3D نداشته باشد، به‌عنوان صاف در نظر گرفته می‌شود و افکت 3D فقط بر متن اعمال می‌شود.

این رفتارها به ویژگی‌های [ThreeDFormat.light_rig](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/light_rig/) و [ThreeDFormat.camera](https://reference.aspose.com/slides/python-net/aspose.slides/threedformat/camera/) مرتبط هستند.
{{% /alert %}}

برای نگه داشتن متن صاف و قابل خواندن در حالی که قالب‌بندی 3D شکل حفظ می‌شود، به [متن را روی شکل 3D صاف نگه دارید](/slides/fa/python-net/3d-presentation/) برای مقایسهٔ هر دو تنظیم و مثال کامل Python مراجعه کنید.

## **پرسش‌های متداول**

**آیا می‌توانم از افکت‌های WordArt با فونت‌ها یا اسکریپت‌های مختلف (مثلاً عربی، چینی) استفاده کنم؟**

بله، Aspose.Slides for Python via .NET از یونیکد پشتیبانی می‌کند و با تمام فونت‌ها و اسکریپت‌های اصلی کار می‌کند. افکت‌های WordArt مانند سایه، پرکننده و خطوط دور صرف‌نظر از زبان قابل اعمال هستند، هرچند در دسترس بودن فونت و رندرینگ ممکن است به فونت‌های سیستم وابسته باشد.

**آیا می‌توانم افکت‌های WordArt را بر عناصر مستر اسلاید اعمال کنم؟**

بله، می‌توانید افکت‌های WordArt را بر اشکال موجود در اسلایدهای مستر، از جمله نگهدارنده‌های عنوان، فوترها یا متن پس‌زمینه اعمال کنید. تغییرات اعمال‌شده بر طرح مستر در تمام اسلایدهای مرتبط منعکس می‌شود.

**آیا افکت‌های WordArt بر اندازهٔ فایل ارائه تأثیر می‌گذارند؟**

به‌طور خفیف. افکت‌های WordArt مانند سایه‌ها، تابش‌ها و پرکننده‌های گرادیان ممکن است اندازهٔ فایل را اندکی افزایش دهند به دلیل افزودن متادیتای قالب‌بندی، اما معمولاً این تغییر ناچیز است.

**آیا می‌توانم نتیجهٔ افکت‌های WordArt را بدون ذخیرهٔ ارائه پیش‌نمایش کنم؟**

بله، می‌توانید اسلایدهای حاوی WordArt را به تصاویر (مثلاً PNG، JPEG) با استفاده از [Slide.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/slide/get_image/) رندر کنید، یا اشکال منفرد را با [Shape.get_image](https://reference.aspose.com/slides/python-net/aspose.slides/shape/get_image/) رندر کنید. این امکان به شما اجازه می‌دهد نتیجه را در حافظه یا روی صفحه نمایش پیش‌نمایش کنید قبل از ذخیره یا خروجی گرفتن از ارائه کامل.