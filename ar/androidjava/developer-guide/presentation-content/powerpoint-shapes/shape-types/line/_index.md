---
title: إضافة أشكال الخط إلى العروض التقديمية على Android
linktitle: خط
type: docs
weight: 50
url: /ar/androidjava/line/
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
- Android
- Java
- Aspose.Slides
description: "إضافة خطوط أفقية وأسهم إلى شرائح PowerPoint على Android باستخدام Aspose.Slides for Android via Java. تخصيص عرض الخط، أنماط الشرط، الألوان، ورؤوس الأسهم."
---
## **نظرة عامة**

Aspose.Slides for Android via Java يتيح لك رسم خطوط على شرائح PowerPoint وتنسيقها باستخدام Java. الأمثلة أدناه تستخدم نفس الخط الأفقي لإظهار كيفية ضبط موقعه وطوله وكيف يغيّر الحد والرؤوس السهمية مظهره.

## **إنشاء خط عادي**

استخدم [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) مع [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. عرض قدره 300 نقطة وارتفاع صفر يجعل الخط يمتد أفقياً إلى اليمين.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **إنشاء خط على شكل سهم**

استخدم [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) لتنسيق الخط وتعيين نقاط النهاية بشكل مستقل. في هذا المثال، يُظهر شكل بيضاوي قصير الطرف الأيسر ورأس سهم مثلثي طويل يشير إلى اليمين. الحد البنفسجي الداكن عرضه 10 نقاط، مع شريط سميك بين شريطيّن رقيقين ونمط نقطة‑شرط متكرر.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **مقارنة عرض رؤوس السهم**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) يحدد سمك الخط بالنقاط. عند كل طرف، يحدد نمط رأس السهم الشكل، وتحدد الطول حجمه على طول الخط، ويحدد العرض حجمه عبر الخط. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) و[setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) كل منهما يأخذ حجمًا نسبيًا محددًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`، `Medium`، أو `Wide`. اختر نمط رأس سهم مرئي عند كل طرف تريد تنسيقه. مع `None`، لا يؤثر ضبط العرض على ذلك الطرف.

هذا المثال يرسم أربع خطوط بسمك 6 نقاط مع رؤوس أسهم مثلثية ذات طول متوسط. فقط عرض رؤوس الأسهم يتغير. الخط الأخير يجمع رأس سهم بداية ضيق مع رأس سهم نهاية واسع.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

من الأعلى إلى الأسفل، يعرض PowerPoint رأسين سهم ضيقين، رأسين سهم متوسطين، رأسين سهم واسعين، ورأس سهم أيسر ضيق مقترن برأس سهم أيمن واسع.

![أربع خطوط أفقية بسماكة متساوية مع اختلاف عرض رؤوس السهم في البداية والنهاية](arrowhead-widths.png)

## **الأسئلة الشائعة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) و[ربط نقاط النهاية بالأشكال](/slides/ar/androidjava/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات السمة؟**

اقرأ [الخصائص الفعّالة](/slides/ar/androidjava/shape-effective-properties/). توفر لك [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) إعدادات الحد المحسوبة، وتوفر لك [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) إعدادات التعبئة المحسوبة.

**هل يمكنني منع المستخدمين من تحريك أو تغيير حجم الخط؟**

نعم. استخدم [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) لـ[قفل الحركة أو تغيير الحجم أو كليهما](/slides/ar/androidjava/applying-protection-to-presentation/).