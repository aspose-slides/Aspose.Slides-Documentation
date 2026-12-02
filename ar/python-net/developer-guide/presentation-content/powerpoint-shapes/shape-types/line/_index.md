---
title: إضافة أشكال الخط إلى العروض التقديمية في بايثون
linktitle: خط
type: docs
weight: 50
url: /ar/python-net/line/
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
- Python
- Aspose.Slides
description: "أضف خطوطًا أفقية وأسهمًا إلى شرائح PowerPoint باستخدام Python مع Aspose.Slides for Python عبر .NET. خصص عرض الخط، وأنماط الشرط، والألوان، ورؤوس الأسهم."
---
## **نظرة عامة**

Aspose.Slides for Python via .NET يتيح لك رسم خطوط على شرائح PowerPoint وتنسيقها باستخدام Python. توضح الأمثلة أدناه الخط الأفقي نفسه لتبيان كيفية ضبط موقعه وطوله وكيفية تغيير مظهره عبر ضبط الحد والرؤوس.

## **إنشاء خط عادي**

استخدم [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) مع [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. العرض 300 نقطة والارتفاع صفر يجعله يمتد أفقيًا إلى اليمين.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **إنشاء خط على شكل سهم**

استخدم [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) لتنسيق الخط وتحديد نقاط نهايته بشكل مستقل. في هذا المثال، يوضح شكل بيضاوي قصير الطرف الأيسر وسهم مثلثي طويل يشير إلى اليمين. الحد البني الداكن عرضه 10 نقاط، مع شريط سميك بين شريطين رفيعين ونمط dash‑dot متكرر.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **مقارنة عرض رؤوس السهام**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) يحدد سمك الخط بالنقاط. في كل طرف، يحدد نمط رأس السهم الشكل، والطول يحدد حجمه على طول الخط، والعرض يحدد حجمه عرضًا على الخط. كل من [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) و[end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) يأخذان حجمًا نسبيًا معرفًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`، `MEDIUM`، أو `WIDE`. اختر نمط رأس سهم ظاهر في كل طرف تريد تنسيقه. عند اختيار `NONE`، لا يكون لتعيين العرض أي تأثير ظاهر في ذلك الطرف.

هذا المثال يرسم أربعة خطوط بطول 6 نقاط مع رؤوس أسهم مثلثية بطول متوسط. تتغير فقط عرض رؤوس السهام. الخط الأخير يجمع بين رأس سهم بداية ضيق ورأس سهم نهاية واسع.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

من الأعلى إلى الأسفل، يعرض PowerPoint رأسين سهميين ضيقين، ورأسين متوسطين، ورأسين عريضين، ورأس سهم أيسر ضيق مع رأس سهم أيمن واسع.

![أربعة خطوط أفقية بسماكة متساوية وعرض مختلف لرؤوس السهام في البداية والنهاية](arrowhead-widths.png)

## **الأسئلة المتكررة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) و[attach its endpoints to the shapes](/slides/ar/python-net/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات النمط؟**

اقرأ [effective properties](/slides/ar/python-net/shape-effective-properties/). يعطيك [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) إعدادات الحد المحلولة، ويعطيك [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) إعدادات التعبئة المحلولة.

**هل يمكنني منع المستخدمين من تحريك الخط أو تغيير حجمه؟**

نعم. استخدم [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) لـ[lock movement, resizing, or both](/slides/ar/python-net/applying-protection-to-presentation/).