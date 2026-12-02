---
title: Добавление фигур линий в презентации на JavaScript
linktitle: Линия
type: docs
weight: 50
url: /ru/nodejs-java/line/
keywords:
- линия
- создание линии
- добавление линии
- простая линия
- настройка линии
- кастомизация линии
- стиль штриховки
- стрелка
- PowerPoint
- презентация
- Node.js
- JavaScript
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint с помощью JavaScript, используя Aspose.Slides for Node.js via Java. Настройте толщину линии, шаблоны штриховки, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for Node.js via Java позволяет рисовать линии на слайдах PowerPoint и форматировать их в JavaScript. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её позиция и длина, а также как её обводка и стрелки меняют внешний вид.

## **Создание простой линии**

Используйте [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) с [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line), чтобы нарисовать линию на первом слайде. Линия начинается на 50 пунктов от левого края и на 150 пунктов от верхнего. Ширина 300 пунктов и высота 0 делают её горизонтальной вправо.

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

## **Создание линии со стрелкой**

Используйте [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) для оформления линии и независимой установки её конечных точек. В этом примере короткое овальное обозначение отмечает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Бордовая обводка шириной 10 пунктов, с толстой полосой между двумя тонкими и повторяющимся пунктирно-точечным узором.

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

## **Сравнение ширины наконечников стрелок**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) задаёт толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт размер вдоль линии, а ширина — размер поперёк линии. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) и [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) принимают предопределённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника на каждом конце, который хотите отформатировать. При `None` настройка ширины не имеет видимого эффекта на этом конце.

В этом примере рисуются четыре линии толщиной 6 пунктов со средними треугольными наконечниками. Меняется только ширина наконечников. Последняя линия сочетает узкий стартовый наконечник с широким конечным.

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

Сверху вниз PowerPoint отображает два узких наконечника, два средних, два широких и узкий левый наконечник, сочетающийся с широким правым наконечником.

![Четыре горизонтальные линии одинаковой толщины с разной шириной начальных и конечных наконечников](arrowhead-widths.png)

## **Часто задаваемые вопросы**

**Как сделать так, чтобы линия оставалась прикреплённой к объектам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) и [привяжите её концевые точки к объектам](/slides/ru/nodejs-java/connector/). Простая линия остаётся на месте, когда объекты перемещаются.

**Как прочитать форматирование линии, которое PowerPoint отображает, когда линия наследует настройки темы?**

Прочитайте [эффективные свойства](/slides/ru/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) предоставляет разрешённые настройки обводки, а `LineFillFormatEffectiveData` — разрешённые настройки заливки.

**Могу ли я запретить пользователям перемещать или изменять размер линии?**

Да. Используйте [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) для [заблокировать перемещение, изменение размера или и то, и другое](/slides/ru/nodejs-java/applying-protection-to-presentation/).