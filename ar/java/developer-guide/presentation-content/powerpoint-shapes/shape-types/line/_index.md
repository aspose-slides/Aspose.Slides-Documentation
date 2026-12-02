---
title: إضافة أشكال الخط إلى العروض التقديمية في Java
linktitle: خط
type: docs
weight: 50
url: /ar/java/line/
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
- Java
- Aspose.Slides
description: "إضافة خطوط أفقية وأسهم إلى شرائح PowerPoint في Java باستخدام Aspose.Slides for Java. تخصيص عرض الخط، أنماط الشرط، الألوان، ورؤوس السهام."
---
## **نظرة عامة**

Aspose.Slides for Java يتيح لك رسم خطوط على شرائح PowerPoint وتنسيقها في Java. تُظهر الأمثلة أدناه نفس الخط الأفقي لتوضيح كيفية ضبط موقعه وطوله وكيفية تغيير الخرطوشة ورؤوس السهام مظهره.

## **إنشاء خط عادي**

استخدم [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) مع [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. عرض 300 نقطة وارتفاع صفر يجعله يمتد أفقيًا إلى اليمين.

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

استخدم [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) لتنسيق الخط وتعيين نقاط نهايته بشكلٍ مستقل. في هذا المثال، يُظهر شكل بيضاوي قصير الطرف الأيسر وسهم مثلثي طويل يشير إلى اليمين. الضربة البُنية بعرض 10 نقاط، مع شريط سميك بين شريطين رفيعين ونمط نقطة‑شرطة متكرر.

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

## **مقارنة عرض رؤوس السهام**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) يحدد سمك الخط بالنقاط. في كل طرف، يحدد نمط رأس السهم الشكل، الطول يحدد حجمه على طول الخط، والعرض يحدد حجمه عرضًا عبر الخط. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) و[setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) كل منهما يأخذ حجمًا نسبيًا محددًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, أو `Wide`. اختر نمط رأس سهم مرئي في كل طرف تريد تنسيقه. عند اختيار `None`، لا يكون لإعداد العرض تأثير مرئي في ذلك الطرف.

هذا المثال يرسم أربعة خطوط بعرض 6 نقاط مع رؤوس سهام مثلثية بطول متوسط. يتم تغيير عرض رؤوس السهام فقط. الخط الأخير يجمع بين رأس سهم بداية ضيق ورأس سهم نهاية عريض.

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

من الأعلى إلى الأسفل، يُظهر PowerPoint رأسين سهميين ضيقين، رأسين متوسطين، رأسين عريضين، ورأس سهم أيسر ضيق مقترن برأس سهم أيمن عريض.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **الأسئلة الشائعة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عند تحريكها؟**

استخدم [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) و[attach its endpoints to the shapes](/slides/ar/java/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات السمة؟**

اقرأ [effective properties](/slides/ar/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) يوفر لك إعدادات الخرطوشة المحلولة، و[ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) يوفر لك إعدادات التعبئة المحلولة.

**هل يمكنني منع المستخدمين من تحريك الخط أو تغيير حجمه؟**

نعم. استخدم [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) لت[lock movement, resizing, or both](/slides/ar/java/applying-protection-to-presentation/).