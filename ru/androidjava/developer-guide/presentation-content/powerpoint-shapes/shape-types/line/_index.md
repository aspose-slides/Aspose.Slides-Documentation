---
title: Добавление фигур линий в презентации на Android
linktitle: Линия
type: docs
weight: 50
url: /ru/androidjava/line/
keywords:
- линия
- создать линию
- добавить линию
- простая линия
- настроить линию
- кастомизировать линию
- стиль штриховки
- стрелка
- PowerPoint
- презентация
- Android
- Java
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint в Android с помощью Aspose.Slides for Android via Java. Настройте ширину линии, шаблоны штриховки, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for Android via Java позволяет рисовать линии на слайдах PowerPoint и форматировать их на Java. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её положение и длина, а также как её обводка и стрелки меняют внешний вид.

## **Создать простую линию**

Используйте [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) с [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line), чтобы нарисовать линию на первом слайде. Линия начинается на 50 пунктов от левого края и 150 пунктов от верха. Ширина 300 пунктов и высота ноль заставляют её расширяться горизонтально вправо.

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

## **Создать линию со стрелкой**

Используйте [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) , чтобы оформить линию и задать её концы независимо. В этом примере короткое овальное маркер указывает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Бордовая обводка шириной 10 пунктов, с толстой полосой между двумя тонкими и повторяющимся шаблоном штрих‑пунктир.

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

## **Сравнить ширины наконечников стрелок**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) задаёт толщину линии в пунктах. На каждом конце стиль стрелки определяет форму, длина задаёт её размер вдоль линии, а ширина — её размер поперёк линии. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) и [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) используют предопределённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника на каждом конце, который хотите отформатировать. При значении `None` настройка ширины не оказывает видимого эффекта на этом конце.

В этом примере рисуются четыре линии по 6 пунктов с треугольными стрелками средней длины. Меняются только ширины наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным.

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

Сверху вниз PowerPoint показывает два узких наконечника, два средних, два широких и левый узкий наконечник, сочетанный с правым широким.

![Четыре горизонтальные линии одинаковой толщины с разными ширинами начальных и конечных наконечников стрелок](arrowhead-widths.png)

## **Вопросы и ответы**

**Как сделать так, чтобы линия оставалась привязана к фигурам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) и [привязать её концы к фигурам](/slides/ru/androidjava/connector/). Простая линия остаётся на месте, когда фигуры перемещаются.

**Как прочитать форматирование линии, которое PowerPoint отображает, когда линия наследует настройки темы?**

Прочитайте [эффективные свойства](/slides/ru/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) предоставляет разрешённые настройки обводки, а [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) предоставляет разрешённые настройки заливки.

**Могу ли я запретить пользователям перемещать или изменять размер линии?**

Да. Используйте [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) , чтобы [заблокировать перемещение, изменение размера или и то, и другое](/slides/ru/androidjava/applying-protection-to-presentation/).