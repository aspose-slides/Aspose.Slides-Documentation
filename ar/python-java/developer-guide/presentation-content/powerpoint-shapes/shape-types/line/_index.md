---
title: إضافة أشكال الخط إلى العروض التقديمية في Python عبر Java
linktitle: خط
type: docs
weight: 50
url: /ar/python-java/line/
keywords:
- خط
- إنشاء خط
- إضافة خط
- خط عادي
- تكوين خط
- تخصيص خط
- نمط شطري
- رأس سهم
- PowerPoint
- عرض تقديمي
- Python
- Aspose.Slides
description: "إضافة خطوط أفقية وأسهم إلى شرائح PowerPoint باستخدام Python مع Aspose.Slides for Python عبر Java. تخصيص عرض الخط، أنماط الشطري، الألوان، ورؤوس الأسهم."
---
## **نظرة عامة**

تتيح لك Aspose.Slides for Python عبر Java رسم خطوط على شرائح PowerPoint وتنسيقها بلغة Python. تستخدم الأمثلة أدناه نفس الخط الأفقي لتوضيح كيفية تحديد موقعه وطوله، وكيفية تغيير شكله عبر الحد ورؤوس السهام.

## **إنشاء خط عادي**

استخدم [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) مع [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. عرض قدره 300 نقطة وارتفاع صفر يجعل الخط يمتد أفقيًا إلى اليمين.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **إنشاء خط على شكل سهم**

استخدم [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) لتنسيق الخط وتعيين نقاط نهايته بشكل مستقل. في هذا المثال، يحدد شكل بيضاوي قصير الطرف الأيسر وسهم مثلثي طويل يشير إلى اليمين. الحد لون أحمر غامق بعرض 10 نقاط، مع شريط سميك بين شريطين رفيعين ونمط نقط‑شرطة متكرر.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **مقارنة عرض رؤوس السهام**

تقوم الدالة [setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) بتعيين سمك الخط بالنقاط. في كل طرف، يحدد نمط رأس السهم الشكل، وتحدد الطول حجمه على طول الخط، بينما يحدد العرض حجمه عبر الخط. تستقبل الدالتان [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) و[setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) حجمًا نسبيًا محددًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium` أو `Wide`. اختر نمط رأس سهم مرئي لكل طرف تريد تنسيقه. عند اختيار `None`، لا يكون لإعداد العرض أي تأثير مرئي على ذلك الطرف.

ترسم هذه العينة أربعة خطوط بسمك 6 نقاط مع رؤوس سهام مثلثية متوسطة الطول. تتغير فقط عرض رؤوس السهام. يجمع الخط الأخير رأس سهم بداية ضيق مع رأس سهم نهاية عريض.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

من أعلى إلى أسفل، يعرض PowerPoint رأسين سهميين ضيقين، رأسين متوسطين، رأسين عريضين، ورأس سهم أيسر ضيق مقترن برأس سهم أيمن عريض.

![أربعة خطوط أفقية بسماكة متساوية وعرض مختلف لرؤوس السهام في البداية والنهاية](arrowhead-widths.png)

## **الأسئلة المتكررة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) و[إرفاق نقاط نهايته بالأشكال](/slides/ar/python-java/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات النسق؟**

اقرأ [الخصائص الفعّالة](/slides/ar/python-java/shape-effective-properties/). تُعيد الدالة [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) إعدادات الحد المحسوبة، بما في ذلك إعدادات التعبئة الفعّالة.

**هل يمكنني منع المستخدمين من تحريك أو تغيير حجم الخط؟**

نعم. استخدم [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) لـ[قفل التحريك أو تغيير الحجم أو كلاهما](/slides/ar/python-java/applying-protection-to-presentation/).