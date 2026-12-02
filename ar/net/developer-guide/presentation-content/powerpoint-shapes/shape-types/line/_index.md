---
title: إضافة أشكال الخط إلى العروض التقديمية في .NET
linktitle: خط
type: docs
weight: 50
url: /ar/net/line/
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
- .NET
- C#
- Aspose.Slides
description: "إضافة خطوط أفقية وأسهم إلى شرائح PowerPoint في C# باستخدام Aspose.Slides لـ .NET. تخصيص عرض الخط، أنماط الشرط، الألوان، ورؤوس الأسهم."
---
## **نظرة عامة**

تتيح لك Aspose.Slides for .NET رسم خطوط على شرائح PowerPoint وتنسيقها باستخدام C#. تستخدم الأمثلة أدناه نفس الخط الأفقي لإظهار كيفية تحديد موضعه وطوله وكيفية تغيير حدوده ورؤوس السهام لمظهره.

## **إنشاء خط عادي**

استخدم [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) مع [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. يجعل العرض البالغ 300 نقطة والارتفاع صفرًا الخط يمتد أفقيًا إلى اليمين.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **إنشاء خط على شكل سهم**

استخدم [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) لتنسيق الخط وتحديد نقاط نهايته بشكل مستقل. في هذا المثال، يحدد بيضاوي قصير الطرف الأيسر وسهم مثلثي طويل يشير إلى اليمين. الحد البني الداكن بعرض 10 نقاط، مع شريط سميك بين شريطيّن رفيعين ونمط نقطي‑شرطية متكرر.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **مقارنة عرض رؤوس السهام**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) يحدد سماكة الخط بالنقاط. في كل طرف، يحدد نمط رأس السهم الشكل، وتحدد الطول حجمه على طول الخط، وتحدد العرض حجمه عموديًا على الخط. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) و[EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) لكل منهما يأخذ حجمًا نسبيًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` أو `Wide`. اختر نمط رأس سهم مرئي في كل طرف تريد تنسيقه. مع `None`، لا يؤثر ضبط العرض على الوجه المرئي في ذلك الطرف.

يرسم هذا المثال أربعة خطوط بسمك 6 نقاط مع رؤوس سهام مثلثية بطول متوسط. يتغير عرض رؤوس السهام فقط. يجمع الخط الأخير رأس سهم بداية ضيّق مع رأس سهم نهاية واسع.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

من الأعلى إلى الأسفل، يعرض PowerPoint رأسين سهميين ضيّقين، رأسين متوسطين، رأسين واسعين، ورأس سهم أيسر ضيّق مقترن برأس سهم أيمن واسع.

[أربعة خطوط أفقية بسُمك متساوٍ وعرض مختلف لرؤوس السهم في البداية والنهاية](arrowhead-widths.png)

## **الأسئلة المتكررة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) و[ربط نقاط نهايته بالأشكال](/slides/ar/net/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يورث الخط إعدادات السمة؟**

اقرأ [الخصائص الفعالة](/slides/ar/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) يزودك بإعدادات الحد المحلّلة، و[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) يزودك بإعدادات التعبئة المحلّلة.

**هل يمكنني منع المستخدمين من تحريك الخط أو تغيير حجمه؟**

نعم. استخدم [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) لـ [قفل الحركة أو تعديل الحجم أو كليهما](/slides/ar/net/applying-protection-to-presentation/).