---
title: إضافة أشكال الخط إلى العروض التقديمية في C++
linktitle: خط
type: docs
weight: 50
url: /ar/cpp/line/
keywords:
- خط
- إنشاء خط
- إضافة خط
- خط عادي
- تكوين الخط
- تخصيص الخط
- نمط الشرط
- رأس السهم
- PowerPoint
- عرض تقديمي
- C++
- Aspose.Slides
description: "أضف خطوطًا أفقية وأسهمًا إلى شرائح PowerPoint في C++ باستخدام Aspose.Slides for C++. خصّص عرض الخط وأنماط الشرط والألوان ورؤوس الأسـهم."
---
## **نظرة عامة**

يمكّنك Aspose.Slides for C++ من رسم خطوط على شرائح PowerPoint وتنسيقها في C++. تستخدم الأمثلة أدناه نفس الخط الأفقي لتوضيح كيفية تعيين موضعه وطوله وكيفية تغيير مظهره من خلال الحد ورؤوس السهام.

## **إنشاء خط عادي**

استخدم [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) مع [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. يجعل العرض البالغ 300 نقطة والارتفاع صفرًا الخط يمتد أفقياً إلى اليمين.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **إنشاء خط على شكل سهم**

استخدم [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) لتنسيق الخط وتعيين نقاط نهايته بشكل مستقل. في هذا المثال، يتم وضع بيضاوي قصير عند الطرف الأيسر ورأس سهم مثلثي طويل يشير إلى اليمين. الحد (البني القاتم) عرضه 10 نقاط، مع شريط سميك بين شريطين رفيعين ونمط متكرر من النقاط والشرطة.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **قارن عرض رؤوس السهام**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) يحدد سمك الخط بالنقاط. عند كل طرف، يحدد نمط رأس السهم الشكل، وتحدد الطول حجمه على طول الخط، ويحدد العرض حجمه عبر الخط. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) و [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) يأخذان كل منهما حجمًا نسبيًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` أو `Wide`. اختر نمط رأس سهم مرئي عند كل طرف تريد تنسيقه. باستخدام `None`، لا يؤثر ضبط العرض بشكل مرئي على ذلك الطرف.

يرسم هذا المثال أربعة خطوط بطول 6 نقاط مع رؤوس أسهم مثلثية متوسطة الطول. يتم تعديل عرض رؤوس السهام فقط. يجمع الخط الأخير بين رأس سهم يبدأ ضيقًا ونهاية رأس سهم عريض.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

من أعلى إلى أسفل، يعرض PowerPoint سهمين ذوي رؤوس ضيقة، وسهمين ذوي رؤوس متوسطة، وسهمين ذوي رؤوس عريضة، وسهمًا أيسرًا ضيقًا مرفقًا برأس سهم أيمن عريض.

![أربعة خطوط أفقية بسماكة متساوية مع اختلاف عرض رؤوس السهم في البداية والنهاية](arrowhead-widths.png)

## **الأسئلة المتكررة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) و[attach its endpoints to the shapes](/slides/ar/cpp/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات السمة؟**

اقرأ [الخصائص الفعالة](/slides/ar/cpp/shape-effective-properties/). توفر لك [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) إعدادات الحد المحلولة، وتوفر لك [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) إعدادات التعبئة المحلولة.

**هل يمكنني منع المستخدمين من تحريك الخط أو تغيير حجمه؟**

نعم. استخدم [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) لـ[قفل الحركة أو تغيير الحجم أو كليهما](/slides/ar/cpp/applying-protection-to-presentation/).