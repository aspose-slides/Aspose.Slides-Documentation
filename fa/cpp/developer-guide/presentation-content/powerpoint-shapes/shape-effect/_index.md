---
title: "اعمال افکت‌های شکل در ارائه‌ها با استفاده از C++"
linktitle: "افکت شکل"
type: docs
weight: 30
url: /fa/cpp/shape-effect/
keywords:
- "افکت شکل"
- "افکت سایه"
- "افکت بازتاب"
- "افکت درخشندگی"
- "افکت لبه‌های نرم"
- "قالب افکت"
- "PowerPoint"
- "ارائه"
- "C++"
- "Aspose.Slides"
description: "فایل‌های PPT و PPTX خود را با استفاده از افکت‌های پیشرفته شکل در Aspose.Slides برای C++ تبدیل کنید — اسلایدهای چشم‌نواز و حرفه‌ای را در ثانیه‌ها ایجاد کنید."
---
## **مقدمه**

در حالی که افکت‌ها در PowerPoint می‌توانند برای برجسته کردن یک شکل استفاده شوند، آن‌ها با [پرکننده‌ها](/slides/fa/cpp/shape-formatting/#gradient-fill) یا خطوط مرزی متفاوت هستند. با استفاده از افکت‌های PowerPoint می‌توانید انعکاس‌های قانع‌کننده روی یک شکل ایجاد کنید، تابش شکل را گسترش دهید و غیره.

![اثر شکل](shape-effect.png)

PowerPoint شش افکت ارائه می‌دهد که می‌توان به اشکال اعمال کرد. می‌توانید یک یا چند افکت به یک شکل اعمال کنید.

برخی ترکیب‌های افکت بهتر از سایرین به نظر می‌رسند. به همین دلیل PowerPoint گزینه‌هایی تحت **Preset** دارد. گزینه‌های Preset در واقع ترکیبی از دو یا چند افکتی هستند که دانسته می‌شود با هم خوب به نظر می‌رسند. به این ترتیب، با انتخاب یک پیش‌تنظیم، نیازی به صرف زمان برای آزمایش یا ترکیب افکت‌های مختلف برای یافتن ترکیب مناسب ندارید.

Aspose.Slides ویژگی‌ها و متدهایی تحت کلاس [EffectFormat](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/) ارائه می‌دهد که به شما امکان می‌دهد همان افکت‌ها را به اشکال در ارائه‌های PowerPoint اعمال کنید.

## **اعمال افکت سایه**

Aspose.Slides برای C++ از سایه‌های بیرونی و داخلی برای اشکال پشتیبانی می‌کند. می‌توانید رنگ، جهت، فاصله و شعاع محو آن‌ها را برای مطابقت با طراحی ارائه‌تان سفارشی کنید.

### **اعمال سایه بیرونی**

از سایه بیرونی برای برجسته کردن یک کارت یا پنل نسبت به پس‌زمینه اسلاید استفاده کنید. سایه فراتر از لبه‌های شکل گسترش می‌یابد و حس می‌کند که شکل بالای اسلاید بلند شده است. رنگ، جهت، فاصله و شعاع محو آن را برای مطابقت با نورپردازی و سبک الگوی خود تنظیم کنید.

این کد C++ نشان می‌دهد چگونه [اثر سایه بیرونی](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_outershadoweffect/) را به یک مستطیل اعمال کنید:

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

#### **کنترل جهت سایه هنگام چرخش یک شکل**

به‌طور پیش‌فرض، سایه بیرونی همراه با شکل خود می‌چرخد. برای اینکه اشکالی با چرخش‌های مختلف همان جهت نوردهی به نظر برسند، متد [set_RotateShadowWithShape](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_rotateshadowwithshape/) را با مقدار `false` فراخوانی کنید و از [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_direction/) برای دادن همان زاویه به سایه‌هایشان استفاده کنید.

این مثال دو فلش با سایه‌های خاکستری که به سمت راست جابجا شده‌اند (0°) ایجاد می‌کند. سپس اسلاید را کپی کرده و هر دو فلش را 90° clockwise می‌چرخاند.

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

در اسلاید دوم، فلش چپ سایه‌اش را به سمت پایین می‌اندازد، در حالی که فلش راست هنوز سایه‌اش را به سمت راست می‌اندازد. جهت تنظیم‌شده برای هر دو سایه 0° باقی می‌ماند.

![رندر PowerPoint قبل و بعد از چرخش 90°. هر دو سایه ابتدا در سمت راست هستند. پس از چرخش، سایه زیر فلش چپ حرکت می‌کند و در سمت راست فلش راست می‌ماند.](arrow-shadow-rotation.png)

### **اعمال سایه داخلی**

هنگام بازتولید سبک بصری یک الگو، از سایه داخلی استفاده کنید تا به یک کارت یا پنل ظاهر تو رفتگی بدهید. سایه بیرونی در خارج از شکل گسترش می‌یابد و باعث ظاهر بلند شدن می‌شود، در حالی که سایه داخلی داخل لبه‌های آن را سایه‌دار می‌کند.

متد [EnableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/enableinnershadoweffect/) را فراخوانی کنید، سپس [InnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_innershadoweffect/) را پیکربندی کنید. مقادیر بزرگ‌تر شعاع محو لبه‌های نرم‌تری تولید می‌کنند.

این مثال C++ یک کارت آبی روشن با سایه داخلی خاکستری تیره ایجاد می‌کند و آن را به‌عنوان فایل PPTX ذخیره می نماید:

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

برای حذف سایه داخلی، متد [DisableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/disableinnershadoweffect/) را بر روی فرمت اثر شکل فراخوانی کنید.

### **اعمال، تغییر و حذف سایه پیش‌تنظیم شده**

متد [EnablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablepresetshadoweffect/) را فراخوانی کنید و از [set_Preset](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ipresetshadow/set_preset/) برای انتخاب یک [PresetShadowType](https://reference.aspose.com/slides/cpp/aspose.slides/presetshadowtype/) استفاده کنید. برای تغییر سبک‌ها، پیش‌تنظیم را بر روی همان شکل تغییر دهید. برای حذف سایه در حالی که پرکننده و خط مرزی حفظ می‌شود، [DisablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablepresetshadoweffect/) را فراخوانی کنید.

این مثال یک کپی از مستطیل را در هر مرحله نگه می‌دارد. هر دو سایه با 10 نقطه جابجا شده‌اند. جهت 225° اولین سایه را بالای مستطیل و سمت چپ قرار می‌دهد و 45° دومین سایه را زیر مستطیل و سمت راست قرار می‌دهد.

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

| اصلی | پیش‌تنظیم اول | پیش‌تنظیم دوم | پس از حذف |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **اعمال افکت بازتاب**

برای اعمال یک افکت بازتاب در Aspose.Slides برای C++، می‌توانید بازتابی مشابه آینه به اشکال اضافه کنید و پارامترهایی مانند فاصله، شفافیت و اندازه را تنظیم کنید. این افکت ظاهر ارائه‌های شما را با دادن دیدی صیقلی و پیشرفته بهبود می‌بخشد. اجرا کردن آن ساده است و با کد کم می‌توانید به‌سرعت این افکت را بر روی چندین عنصر برای یک طراحی یکدست اعمال کنید.

این کد C++ نشان می‌دهد چگونه [اثر بازتاب](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_reflectioneffect/) را به یک شکل اعمال کنید:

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

![اثر بازتاب](reflection_effect.png)

## **اعمال افکت درخشندگی**

برای اعمال یک افکت درخشندگی به یک شکل در Aspose.Slides برای C++، می‌توانید یک هاله نرم و روشن دور شکل اضافه کنید و خصوصیتی مانند رنگ و اندازه را تنظیم کنید. این افکت به برجسته شدن شکل‌ها کمک می‌کند و عنصر بصری جذاب و چشم‌نوازی به ارائه‌تان می‌افزاید. پیاده‌سازی آن آسان است و با کد کم ظاهر کلی اسلایدهای شما را بهبود می‌بخشد.

این کد C++ نشان می‌دهد چگونه [اثر درخشندگی](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_gloweffect/) را به یک شکل اعمال کنید:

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

![اثر درخشندگی](glow_effect.png)

## **اعمال افکت لبه‌های نرم**

برای اعمال یک افکت لبه‌های نرم در Aspose.Slides برای C++، می‌توانید یک انتقال صاف و محو در اطراف لبه‌های یک شکل ایجاد کنید. این افکت ظاهری ظریف‌تر و refined‌تر می‌دهد که برای طرح‌هایی که به ظاهر ملایم و نرم نیاز دارند مناسب است. می‌توانید به راحتی پارامترهایی مانند شعاع را تنظیم کنید تا افکت مطلوب را در اشکال مختلف ارائه‌تان به‌دست آورید.

این کد C++ نشان می‌دهد چگونه [لبه‌های نرم](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_softedgeeffect/) را به یک شکل اعمال کنید:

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

## **اعمال افکت تاری**

از تاری شکل استفاده کنید تا پرکننده و خط مرزی شکل را نرم کنید در حالی که شکل قابل ویرایش می‌ماند. متد [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) را بر روی فرمت اثر شکل فراخوانی کنید. شعاع بر حسب نقاط (1/72 اینچ) اندازه‌گیری می‌شود: از مقدار غیرمنفی استفاده کنید و مقادیر بزرگ‌تر تاری قوی‌تری ایجاد می‌کنند. شعاع صفر ظاهر را دست نخورده می‌گذارد.

تنظیم [Grow](https://reference.aspose.com/slides/cpp/aspose.slides.effects/iblur/get_grow/) مرزهای قابل مشاهده اثر را کنترل می‌کند. با `false`، تاری به مرزهای اولیه نقاشی شده محدود می‌شود، از جمله خط مرزی. با `true`، تاری می‌تواند فراتر از آن مرزها گسترش یابد. هیچ یک از این تنظیمات موقعیت یا ابعاد شکل را تغییر نمی‌دهند.

مقایسه زیر در تمام مراحل از همان پرکننده، خط مرزی و ابعاد شکل استفاده می‌کند. ردیف بالایی `grow = false` استفاده می‌کند؛ ردیف پایین `grow = true` استفاده می‌کند.

![مستطیل اصلی مقایسه شده با شعاع‌های تاری 5 و 15 نقطه، با Grow غیرفعال و فعال](shape_blur_comparison.png)

این مثال C++ یک مستطیل نارنجی با خط مرزی آبی تیره ایجاد می‌کند، تاری 5‑نقطه‌ای اعمال می‌کند و سپس با فراخوانی دوباره [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) به تاری 15‑نقطه‌ای بروز می‌دهد. هر دو وضعیت تار را ذخیره می‌کند، سپس با فراخوانی [DisableBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disableblureffect/) شکل بدون تاری را ذخیره می‌کند.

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

تاری شکل همزمان بر پرکننده و خط مرزی تأثیر می‌گذارد. افکت لبه‌های نرم لبه‌های شکل را محو می‌کند، در حالی که تاری سایه فقط سایه را نرم می‌کند. افکت‌های تبدیل تصویر بر محتوای تصویر عمل می‌کنند؛ این مثال به‌صورت مستقیم بر فرمت اثر شکل تاری اعمال می‌کند بدون اینکه شکل به تصویر تبدیل شود.

## **اعمال پوشش پرکننده**

متد [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_fillformat/) یک شکل فرمت پایه پرکننده آن را برمی‌گرداند. برای افزودن پرکننده دوم، متد [EnableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablefilloverlayeffect/) را فراخوانی کنید. از [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/get_fillformat/) روی پوشش بازگردانده‌شده توسط [get_FillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/get_filloverlayeffect/) برای تنظیم رنگ پوشش استفاده کنید. مقدار یک [FillBlendMode](https://reference.aspose.com/slides/cpp/aspose.slides/fillblendmode/) را به [set_Blend](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/set_blend/) پاس کنید تا کنترل کنید دو پرکننده چگونه ترکیب می‌شوند.

مثال مستطیل آبی اصلی را برای مقایسه نگه می‌دارد. یک پوشش جامد کرال بر روی یک نسخه اعمال می‌کند، سپس تنها حالت ترکیب را روی نسخه بعدی تغییر می‌دهد. در آخرین نسخه، [DisableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablefilloverlayeffect/) پوشش را حذف می‌کند تا پرکننده پایه نمایان شود.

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

در PowerPoint، `Multiply` مستطیل آبی را تیره می‌کند و `Screen` آن را روشن می‌سازد. پس از حذف پوشش، مستطیل نهایی با اصلی مطابقت دارد.

![چهار مستطیل در PowerPoint، از چپ به راست: اصلی آبی، تیره شده با Multiply، روشن شده با Screen، و پس از حذف پوشش دوباره آبی](fill_overlay_comparison.png)

## **سؤال‌های متداول**

**آیا می‌توانم چند افکت را به یک شکل اعمال کنم؟**

بله، می‌توانید افکت‌های مختلفی مانند سایه، بازتاب و درخشندگی را روی یک شکل ترکیب کنید تا ظاهر پویاتری به دست آورید.

**به چه اشکالی می‌توانم افکت‌ها را اعمال کنم؟**

می‌توانید افکت‌ها را به انواع مختلف اشکال از جمله اشکال خودکار، نمودارها، جدول‌ها، تصاویر، اشیاء SmartArt، اشیاء OLE و موارد دیگر اعمال کنید.

**آیا می‌توانم افکت‌ها را به اشکال گروه‌بندی‌شده اعمال کنم؟**

بله، می‌توانید افکت‌ها را به اشکال گروه‌بندی‌شده اعمال کنید. افکت بر کل گروه اعمال می‌شود.