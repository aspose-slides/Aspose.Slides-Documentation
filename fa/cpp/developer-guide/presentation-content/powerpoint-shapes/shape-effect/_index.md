---
title: "اعمال اثرهای شکل در ارائه‌ها با استفاده از C++"
linktitle: "اثر شکل"
type: docs
weight: 30
url: /fa/cpp/shape-effect/
keywords:
- "اثر شکل"
- "اثر سایه"
- "اثر انعکاس"
- "اثر تابش"
- "اثر لبه‌های نرم"
- "فرمت اثر"
- "PowerPoint"
- "ارائه"
- "C++"
- "Aspose.Slides"
description: "فایل‌های PPT و PPTX خود را با استفاده از اثرهای پیشرفته شکل با Aspose.Slides برای C++ تبدیل کنید — اسلایدهای چشم‌نواز و حرفه‌ای را در ثانیه‌ها ایجاد کنید."
---
## **مقدمه**

در حالی که اثرها در PowerPoint می‌توانند به برجسته شدن یک شکل کمک کنند، آن‌ها متفاوت از [پرکننده‌ها](/slides/fa/cpp/shape-formatting/#gradient-fill) یا خطوط حاشیه‌ای هستند. با استفاده از اثرهای PowerPoint می‌توانید انعکاس‌های قانع‌کننده‌ای بر روی یک شکل ایجاد کنید، نوردهی شکل را گسترش دهید و غیره.

![اثر شکل](shape-effect.png)

PowerPoint شش اثر را ارائه می‌دهد که می‌توانند بر روی اشکال اعمال شوند. می‌توانید یک یا چند اثر را بر روی یک شکل اعمال کنید.

برخی ترکیب‌های اثر بهتر از دیگران به نظر می‌رسند. به همین دلیل، PowerPoint گزینه‌هایی تحت **Preset** دارد. گزینه‌های Preset در واقع ترکیبی از دو یا چند اثر هستند که شناخته شده‌اند که با هم زیبا به نظر می‌رسند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی نیست زمان زیادی را برای آزمایش یا ترکیب اثرهای مختلف صرف کنید تا ترکیب مناسبی بیابید.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/) فراهم می‌کند که به شما امکان می‌دهد همان اثرها را روی اشکال در ارائه‌های PowerPoint اعمال کنید.

## **اعمال اثر سایه**

Aspose.Slides برای C++ از سایه‌های خارجی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع تاری آن‌ها را برای مطابقت با طراحی ارائه‌تان سفارشی کنید.

### **اعمال سایه بیرونی**

از یک سایه بیرونی برای برجسته کردن یک کارت یا پانل نسبت به پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل گسترش می‌یابد و این تصور را ایجاد می‌کند که شکل بالای اسلاید به‌ارتفاع آمده است. رنگ، جهت، فاصله و شعاع تاری آن را برای مطابقت با نور و سبک قالب خود تنظیم کنید.

این کد C++ نشان می‌دهد چگونه می‌توان [outer shadow effect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_outershadoweffect/) را بر روی یک مستطیل اعمال کرد:

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableOuterShadowEffect();
auto outerShadowEffect = effectFormat->get_OuterShadowEffect();
outerShadowEffect->get_ShadowColor()->set_Color(Color::get_DarkGray());
outerShadowEffect->set_Distance(10);
outerShadowEffect->set_Direction(45.0f);

presentation->Save(u"shadow_effect.pptx", SaveFormat::Pptx);
```

![اثر سایه](shadow_effect.png)

#### **کنترل جهت سایه هنگام چرخش شکل**

به‌صورت پیش‌فرض، یک سایه بیرونی با شکل خود می‌چرخد. برای اینکه اشکالی با چرخش‌های متفاوت از همان جهت روشن به‌نظر برسند، با `false` متد [set_RotateShadowWithShape](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_rotateshadowwithshape/) را فراخوانی کنید و با [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_direction/) زاویه یکسانی به سایه‌هایشان بدهید.

مثال دو پیکان با سایه‌های خاکستری که به سمت راست (0°) جابجا شده‌اند ایجاد می‌کند. سپس اسلاید را کپی می‌کند و هر دو پیکان را 90° ساعتگرد می‌چرخاند.

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto before = presentation->get_Slide(0);

auto left = before->get_Shapes()->AddAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
left->get_FillFormat()->set_FillType(FillType::Solid);
left->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_SteelBlue());
left->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

left->get_EffectFormat()->EnableOuterShadowEffect();
auto shadow = left->get_EffectFormat()->get_OuterShadowEffect();
shadow->get_ShadowColor()->set_Color(Color::get_Gray());
shadow->set_Direction(0);
shadow->set_Distance(42);
shadow->set_BlurRadius(0);
shadow->set_RotateShadowWithShape(true);

auto right = before->get_Shapes()->AddClone(left);
right->set_X(395);
right->get_EffectFormat()->get_OuterShadowEffect()->set_RotateShadowWithShape(false);

auto after = presentation->get_Slides()->AddClone(before);
for (auto i = 0; i < after->get_Shapes()->get_Count(); ++i)
{
    after->get_Shape(i)->set_Rotation(90);
}

presentation->Save(u"arrow_shadows.pptx", SaveFormat::Pptx);
```

در اسلاید دوم، پیکان چپ سایه‌اش را به سمت پایین می‌اندازی، در حالی که پیکان راست همچنان سایه‌اش به سمت راست است. جهت تنظیم‌شده برای هر دو سایه 0° باقی می‌ماند.

![نمایش PowerPoint قبل و بعد از چرخش 90°. هر دو سایه ابتدا به سمت راست هستند. پس از چرخش، سایه زیر پیکان چپ می‌آید و برای پیکان راست سمت راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

وقتی سبک بصری یک قالب را بازتولید می‌کنید، از یک سایه داخلی استفاده کنید تا به کارت یا پانل ظاهری توکار بدهید. یک سایه بیرونی خارج از شکل گسترش می‌یابد و آن را برآمده نشان می‌دهد، در حالی که یک سایه داخلی لبه‌های داخلی را سایه می‌اندازد.

متد [EnableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/enableinnershadoweffect/) را فراخوانی کنید، سپس [InnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_innershadoweffect/) را پیکربندی کنید. مقادیر بزرگتر شعاع تاری لبه‌های نرم‌تری تولید می‌کند.

این مثال C++ یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و به‌صورت فایل PPTX ذخیره می‌شود:

```cpp
#include <DOM/Effects/IInnerShadow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/FillType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 20.0f, 20.0f, 200.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_LightBlue());
shape->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

shape->get_EffectFormat()->EnableInnerShadowEffect();
auto shadow = shape->get_EffectFormat()->get_InnerShadowEffect();
shadow->get_ShadowColor()->set_Color(Color::get_DimGray());
shadow->set_Direction(225);
shadow->set_Distance(7);
shadow->set_BlurRadius(6);

presentation->Save(u"inner_shadow_effect.pptx", SaveFormat::Pptx);
```

![مستطیل آبی روشن با سایه داخلی](inner_shadow_effect.png)

برای حذف سایه داخلی، متد [DisableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/disableinnershadoweffect/) را روی فرمت اثر شکل صدا بزنید.

### **اعمال، تغییر و حذف سایه پیش‌تنظیم**

متد [EnablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablepresetshadoweffect/) را فراخوانی کنید و با [set_Preset](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ipresetshadow/set_preset/) یک [PresetShadowType](https://reference.aspose.com/slides/cpp/aspose.slides/presetshadowtype/) را انتخاب کنید. برای تغییر سبک، پیش‌تنظیم را بر همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خط حاشیه حفظ می‌شود، متد [DisablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablepresetshadoweffect/) را فراخوانی کنید.

این مثال یک نسخه از مستطیل را در هر مرحله نگه می‌دارد. هر دو سایه 10 پوینت جابجا شده‌اند. جهت 225° سایه اول را در بالا‑چپ مستطیل قرار می‌دهد و جهت 45° سایه دوم را در پایین‑راست.

```cpp
#include <DOM/Effects/IPresetShadow.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IParagraph.h>
#include <DOM/IParagraphFormat.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/PresetShadowType.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideSizeScaleType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/enum.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
presentation->get_SlideSize()->SetSize(800, 120, SlideSizeScaleType::DoNotScale);
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto shape = shapes->AddAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_SteelBlue());
auto outline = shape->get_LineFormat()->get_FillFormat();
outline->set_FillType(FillType::Solid);
outline->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
auto textFrame = shape->get_TextFrame();
textFrame->set_Text(u"No shadow");
textFrame->get_Paragraph(0)->get_ParagraphFormat()->get_DefaultPortionFormat()->set_FontHeight(14);
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnablePresetShadowEffect();
auto shadow = effectFormat->get_PresetShadowEffect();
shadow->set_Preset(PresetShadowType::TopLeftDropShadow);
shadow->set_Distance(10);
shadow->set_Direction(225);
textFrame->set_Text(System::Enum<PresetShadowType>::GetName(shadow->get_Preset()));
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
shadow->set_Preset(PresetShadowType::BottomRightDropShadow);
shadow->set_Direction(45);
textFrame->set_Text(System::Enum<PresetShadowType>::GetName(shadow->get_Preset()));
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
effectFormat->DisablePresetShadowEffect();
textFrame->set_Text(u"No shadow");

presentation->Save(u"preset_shadows.pptx", SaveFormat::Pptx);
```

| اصل | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![بدون سایه](preset_shadow_original.png) | ![سایه‌افت بالا‑چپ](preset_shadow_top_left.png) | ![سایه‌افت پایین‑راست](preset_shadow_bottom_right.png) | ![بدون سایه پس از حذف](preset_shadow_removed.png) |

## **اعمال اثر انعکاس**

برای اعمال اثر انعکاس در Aspose.Slides برای C++ می‌توانید انعکاسی شبیه آینه به اشکال اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این اثر ظاهر ارائه‌های شما را با دادن لمسی صیقلی و براق به اشکال ارتقا می‌دهد. پیاده‌سازی آن با کد ساده‌ای انجام می‌شود و امکان اعمال سریع بر روی عناصر متعدد برای یک طراحی سازگار را فراهم می‌کند.

این کد C++ نشان می‌دهد چگونه می‌توان [reflection effect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_reflectioneffect/) را بر روی یک شکل اعمال کرد:

```cpp
#include <DOM/Effects/IReflection.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/RectangleAlignment.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableReflectionEffect();
auto reflectionEffect = effectFormat->get_ReflectionEffect();
reflectionEffect->set_RectangleAlign(RectangleAlignment::Bottom);
reflectionEffect->set_Direction(90.0f);
reflectionEffect->set_Distance(40);
reflectionEffect->set_BlurRadius(2);

presentation->Save(u"reflection_effect.pptx", SaveFormat::Pptx);
```

![اثر انعکاس](reflection_effect.png)

### **کنترل محو شدن انعکاس**

متدهای [set_StartPosAlpha](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_startposalpha/) و [set_EndPosAlpha](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_endposalpha/) مشخص می‌کنند **کجا** محو شدن شروع و پایان می‌یابد، به‌صورت درصدی از فاصله در امتداد گرادیان. متدهای [set_StartReflectionOpacity](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_startreflectionopacity/) و [set_EndReflectionOpacity](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_endreflectionopacity/) مشخص می‌کنند **چقدر مات** انعکاس در آن موقعیت‌ها باشد. برای مثال، با موقعیت‌های 0% و 50% و میزان مات‌گیری 80% و 0%، انعکاس با مات‌گیری 80% شروع می‌شود و در نیمه مسیر کاملاً شفاف می‌شود.

متد [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_direction/) زاویه‌ای را تعیین می‌کند که انعکاس نسبت به شکل جابجا می‌شود. متد [set_FadeDirection](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_fadedirection/) زاویه‌ای را تعیین می‌کند که در آن مات‌گیری تغییر می‌کند. مثال همه پنج انعکاس را زیر مستطیل‌هایشان قرار می‌دهد و مقیاس، فاصله و تاری آن‌ها را یکسان نگه می‌دارد.

```cpp
#include <DOM/Effects/IReflection.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/Presentation.h>
#include <DOM/RectangleAlignment.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideSizeScaleType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
presentation->get_SlideSize()->SetSize(720, 200, SlideSizeScaleType::DoNotScale);
auto slide = presentation->get_Slide(0);

struct FadeSettings
{
    int startPos;
    int endPos;
    int startOpacity;
    int endOpacity;
    int fadeAngle;
};

const FadeSettings settings[] = {
    {0, 100, 80, 0, 90},
    {50, 100, 80, 0, 90},
    {0, 50, 80, 0, 90},
    {0, 100, 50, 25, 90},
    {0, 100, 80, 0, 0}
};

auto x = 16.0f;
for (const auto& fade : settings)
{
    auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, x, 48, 112, 62);
    auto effectFormat = shape->get_EffectFormat();
    effectFormat->EnableReflectionEffect();
    auto reflection = effectFormat->get_ReflectionEffect();
    reflection->set_RectangleAlign(RectangleAlignment::Bottom);
    reflection->set_Direction(90);
    reflection->set_Distance(6);
    reflection->set_ScaleHorizontal(100);
    reflection->set_ScaleVertical(-100);
    reflection->set_BlurRadius(0);
    reflection->set_StartPosAlpha(fade.startPos);
    reflection->set_EndPosAlpha(fade.endPos);
    reflection->set_StartReflectionOpacity(fade.startOpacity);
    reflection->set_EndReflectionOpacity(fade.endOpacity);
    reflection->set_FadeDirection(fade.fadeAngle);
    x += 144;
}

presentation->Save(u"reflection_fade.pptx", SaveFormat::Pptx);
```

![پنج مستطیل برچسب‌دار در یک ردیف. چهار انعکاس اول به سمت پایین محو می‌شوند و آخرین انعکاس به سمت راست محو می‌شود.](reflection_fade.png)

این تصویر پنج تنظیم را از چپ به راست نشان می‌دهد.

- **خط پایه.** مات‌گیری از 80% به 0% در تمام ارتفاع انعکاس کاهش می‌یابد.  
- **شروع دیرتر.** نیمه بالایی در 80% مات‌گیری می‌ماند. محو شدن از نیمه مسیر شروع می‌شود.  
- **پایان زودتر.** انعکاس در نیمه مسیر به 0% مات‌گیری می‌رسد و نیمه پایین شفاف می‌شود.  
- **مات‌گیری‌های متفاوت.** محو شدن تمام ارتفاع را پوشش می‌دهد، با 50% مات‌گیری شروع می‌شود و در 25% پایان می‌یابد، به‌طوری که لبه پایین قابل مشاهده است.  
- **محو افقی.** آخرین مستطیل را با خط پایه در سمت چپ مقایسه کنید. هر دو انعکاس 90° به سمت پایین جابجا شده‌اند. تغییر زاویه محو از 90° به 0° گرادیان را به سمت راست می‌چرخاند.

## **اعمال اثر تابش**

برای اعمال اثر تابش به یک شکل در Aspose.Slides برای C++ می‌توانید هاله‌ای نرم و درخشان دور شکل اضافه کنید و ویژگی‌هایی مانند رنگ و اندازه را تنظیم کنید. این اثر به برجسته شدن اشکال کمک می‌کند و عنصر بصری جذابی به ارائه شما می‌افزاید. پیاده‌سازی آن با کد کمینه‌ای انجام می‌شود و ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد C++ نشان می‌دهد چگونه می‌توان [glow effect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_gloweffect/) را بر روی یک شکل اعمال کرد:

```cpp
#include <DOM/Effects/IGlow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableGlowEffect();
auto glowEffect = effectFormat->get_GlowEffect();
glowEffect->get_Color()->set_Color(Color::get_Magenta());
glowEffect->set_Radius(15);

presentation->Save(u"glow_effect.pptx", SaveFormat::Pptx);
```

![اثر تابش](glow_effect.png)

## **اعمال اثر لبه‌های نرم**

برای اعمال اثر لبه‌های نرم در Aspose.Slides برای C++ می‌توانید گذر نرم و محو اطراف لبه‌های یک شکل ایجاد کنید. این اثر ظاهر ملایم‌تر و صیقلی‌تری می‌آورد که برای طرح‌های نیازمند به ظاهر نرم و سبک مناسب است. می‌توانید به‌راحتی پارامترهایی مانند شعاع را تنظیم کنید تا به‌راحتی به نتایج دلخواه در اشکال مختلف دست یابید.

این کد C++ نشان می‌دهد چگونه می‌توان [soft edges](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_softedgeeffect/) را بر روی یک شکل اعمال کرد:

```cpp
#include <DOM/Effects/ISoftEdge.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 150.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableSoftEdgeEffect();
auto softEdgeEffect = effectFormat->get_SoftEdgeEffect();
softEdgeEffect->set_Radius(8);

presentation->Save(u"soft_edges_effect.pptx", SaveFormat::Pptx);
```

![اثر لبه‌های نرم](soft_edges_effect.png)

## **اعمال اثر محو**

از محو کردن شکل برای نرم کردن پرکننده و خط حاشیه آن استفاده کنید در حالی که شکل قابل ویرایش باقی می‌ماند. بر روی فرمت اثر شکل، متد [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) را فراخوانی کنید. شعاع بر حسب پوینت (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید؛ مقادیر بزرگ‌تر تاری قوی‌تری ایجاد می‌کند. شعاع صفر ظاهر را بدون تغییر رها می‌کند.

تنظیم [Grow](https://reference.aspose.com/slides/cpp/aspose.slides.effects/iblur/get_grow/) محدوده قابل مشاهده اثر را کنترل می‌کند. با `false`، تاری به مرزهای رنگ‌آمیزی اصلی، شامل خط حاشیه، محدود می‌شود. با `true`، تاری می‌تواند فراتر از آن مرزها گسترش یابد. هیچ‌یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسه زیر از همان پرکننده، خط حاشیه و ابعاد شکل در تمام حالات استفاده می‌کند. ردیف بالایی `grow = false` دارد؛ ردیف پایینی `grow = true` دارد.

![مستطیل اصلی نسبت به شعاع‌های تاری 5 و 15 پوینت، با Grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال C++ یک مستطیل نارنجی با خط حاشیه آبی تیره ایجاد می‌کند، تاری 5 پوینت اعمال می‌کند و سپس با فراخوانی دوباره [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) به 15 پوینت ارتقا می‌دهد. هر دو حالت محو شده ذخیره می‌شوند، سپس با فراخوانی [DisableBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disableblureffect/) شکل بدون تاری ذخیره می‌شود.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/FillType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100.0f, 80.0f, 160.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Orange());
shape->get_LineFormat()->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_LineFormat()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
shape->get_LineFormat()->set_Width(8);

shape->get_EffectFormat()->SetBlurEffect(5, false);
presentation->Save(u"shape_blur_5.pptx", SaveFormat::Pptx);

shape->get_EffectFormat()->SetBlurEffect(15, true);
presentation->Save(u"shape_blur_15.pptx", SaveFormat::Pptx);

shape->get_EffectFormat()->DisableBlurEffect();
presentation->Save(u"shape_blur_removed.pptx", SaveFormat::Pptx);
```

محو کردن شکل هم پرکننده و هم خط حاشیه را به‌طور همزمان تحت تأثیر قرار می‌دهد. اثر لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه تنها سایه را نرم می‌کند. اثرهای تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال تاری را مستقیماً بر فرمت اثر شکل اعمال می‌کند بدون تبدیل شکل به تصویر.

## **اعمال پوشش پرکننده**

متد [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_fillformat/) یک شکل، فرمت پایه پرکننده آن را برمی‌گرداند. برای افزودن یک پرکننده دوم، متد [EnableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablefilloverlayeffect/) را صدا بزنید. روی پوشش بازگردانده‌شده توسط [get_FillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/get_filloverlayeffect/) متد [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/get_fillformat/) را فراخوانی کنید تا رنگ پوشش را تنظیم کنید. مقدار [FillBlendMode](https://reference.aspose.com/slides/cpp/aspose.slides/fillblendmode/) را به متد [set_Blend](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/set_blend/) پاس دهید تا ترکیب دو پرکننده را کنترل کنید.

مثال مستطیل آبی اصلی را برای مقایسه نگه می‌دارد. پوشش ثابت مرجانی روی یک کپی اعمال می‌شود، سپس فقط حالت ترکیب در کپی بعدی تغییر می‌یابد. در آخرین کپی، متد [DisableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablefilloverlayeffect/) پوشش را حذف می‌کند تا پرکننده پایه نمایان شود.

```cpp
#include <DOM/Effects/IFillOverlay.h>
#include <DOM/FillBlendMode.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto original = shapes->AddAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
original->get_FillFormat()->set_FillType(FillType::Solid);
original->get_FillFormat()->get_SolidFillColor()->set_Color(Color::FromArgb(80, 140, 200));
original->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

auto multiply = shapes->AddClone(original);
multiply->set_X(170);
multiply->get_EffectFormat()->EnableFillOverlayEffect();
auto overlay = multiply->get_EffectFormat()->get_FillOverlayEffect();
overlay->get_FillFormat()->set_FillType(FillType::Solid);
overlay->get_FillFormat()->get_SolidFillColor()->set_Color(Color::FromArgb(200, 100, 80));
overlay->set_Blend(FillBlendMode::Multiply);

auto screen = shapes->AddClone(multiply);
screen->set_X(330);
screen->get_EffectFormat()->get_FillOverlayEffect()->set_Blend(FillBlendMode::Screen);

auto removed = shapes->AddClone(multiply);
removed->set_X(490);
removed->get_EffectFormat()->DisableFillOverlayEffect();

presentation->Save(u"fill_overlay.pptx", SaveFormat::Pptx);
```

در PowerPoint، حالت **Multiply** آبی اصلی را تیره می‌کند و **Screen** آن را روشن می‌سازد. پس از حذف پوشش، مستطیل آخر با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: اصلی آبی، تیره‌شده با Multiply، روشن‌شده با Screen، و دوباره آبی پس از حذف پوشش](fill_overlay_comparison.png)

## **پرسش‌های متداول**

**آیا می‌توانم چندین اثر را به یک شکل اعمال کنم؟**

بله، می‌توانید اثرهای مختلفی مانند سایه، انعکاس و تابش را به یک شکل ترکیب کنید تا ظاهر پویاتری به‌دست آورید.

**به چه شکل‌هایی می‌توانم اثر اعمال کنم؟**

می‌توانید به انواع اشکال شامل اشکال خودکار، نمودارها، جدول‌ها، تصاویر، شیئ‌های SmartArt، اشیاء OLE و غیره اثر بدهید.

**آیا می‌توانم اثرها را به شکل‌های گروه‌گذاری شده اعمال کنم؟**

بله، می‌توانید اثرها را به شکل‌های گروهی اعمال کنید. اثر بر کل گروه اعمال می‌شود.