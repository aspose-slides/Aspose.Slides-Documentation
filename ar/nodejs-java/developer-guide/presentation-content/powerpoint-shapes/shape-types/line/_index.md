---
title: إضافة أشكال الخط إلى العروض التقديمية في JavaScript
linktitle: خط
type: docs
weight: 50
url: /ar/nodejs-java/line/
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
- Node.js
- JavaScript
- Aspose.Slides
description: "إضافة خطوط أفقية وأسهم إلى شرائح PowerPoint باستخدام JavaScript مع Aspose.Slides لـ Node.js عبر Java. تخصيص عرض الخط، أنماط الشرط، الألوان، ورؤوس السهام."
---
## **نظرة عامة**

تمكنك Aspose.Slides لـ Node.js عبر Java من رسم خطوط على شرائح PowerPoint وتنسيقها في JavaScript. تستخدم الأمثلة أدناه نفس الخط الأفقي لتوضيح كيفية ضبط موضعه وطوله وكيفية تغيير مظهره بواسطة حد الخط ورؤوس السهام.

## **إنشاء خط عادي**

استخدم [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) مع [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) لرسم خط على الشريحة الأولى. يبدأ الخط على بعد 50 نقطة من الحافة اليسرى و150 نقطة من الأعلى. يجعل العرض البالغ 300 نقطة والارتفاع صفرًا الخط يمتد أفقياً إلى اليمين.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **إنشاء خط على شكل سهم**

استخدم [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) لتنسيق الخط وضبط نقطتي النهاية بشكل مستقل. في هذا المثال، علامة بيضاوية قصيرة تحدد النهاية اليسرى وسهم مثلثي طويل يشير إلى اليمين. الحد اللون القرمزي عرضه 10 نقاط، مع شريط سميك بين شريطيّن رفيعين ونمط متكرر من النقاط المتقطعة.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **مقارنة عرض رؤوس السهام**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) يحدد سمك الخط بالنقاط. في كل طرف، تحدد نمط رأس السهم الشكل، ويحدد الطول حجمه على طول الخط، ويحدد العرض حجمه عبر الخط. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) و[setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) يأخذان حجمًا نسبيًا مسبقًا من [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`، `Medium`، أو `Wide`. اختر نمط رأس سهم مرئي في كل طرف تريد تنسيقه. باستخدام `None`، لا يؤثر ضبط العرض على ذلك الطرف بشكل مرئي.

هذا المثال يرسم أربعة خطوط بطول 6 نقاط مع رؤوس سهام مثلثية ذات طول متوسط. يتغير عرض رؤوس السهام فقط. يجمع الخط الأخير رأس سهم بدءً ضيقًا مع رأس سهم نهاية عريض.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

من الأعلى إلى الأسفل، يعرض PowerPoint سهمين ضيقين، وسهمين متوسطين، وسهمين عريضين، وسهمًا يسارًا ضيقًا مقترنًا بسهم يمين عريض.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **الأسئلة الشائعة**

**كيف يمكنني جعل الخط يظل مرتبطًا بالأشكال عندما تتحرك؟**

استخدم [موصل](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) و[ربط نقاطه النهائية بالأشكال](/slides/ar/nodejs-java/connector/). يبقى الخط العادي في مكانه عندما تتحرك الأشكال.

**كيف يمكنني قراءة تنسيق الخط الذي يعرضه PowerPoint عندما يرث الخط إعدادات السمة؟**

اقرأ [الخصائص الفعالة](/slides/ar/nodejs-java/shape-effective-properties/). توفر لك [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) إعدادات الحد المُحَلَّة، وتوفر لك `LineFillFormatEffectiveData` إعدادات التعبئة المُحَلَّة.

**هل يمكنني منع المستخدمين من تحريك الخط أو تغيير حجمه؟**

نعم. استخدم [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) ل[قفل التحريك أو تغيير الحجم أو كليهما](/slides/ar/nodejs-java/applying-protection-to-presentation/).