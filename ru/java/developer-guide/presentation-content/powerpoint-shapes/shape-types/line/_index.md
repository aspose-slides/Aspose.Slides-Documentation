---
title: Добавление фигур линий в презентации на Java
linktitle: Линия
type: docs
weight: 50
url: /ru/java/line/
keywords:
- линия
- создать линию
- добавить линию
- прямая линия
- настроить линию
- кастомизировать линию
- стиль пунктирной линии
- стрелка
- PowerPoint
- презентация
- Java
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint на Java с помощью Aspose.Slides for Java. Настройте ширину линии, стили пунктиров, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for Java позволяет рисовать линии на слайдах PowerPoint и форматировать их на Java. Ниже приведённые примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её положение и длина, а также как её обводка и концы‑стрелки изменяют внешний вид.

## **Создать простую линию**

Используйте [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) с [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line), чтобы нарисовать линию на первом слайде. Линия начинается на 50 пунктов от левого края и на 150 пунктов от верхнего. Ширина 300 пунктов и высота, равная нулю, заставляют её растягиваться горизонтально вправо.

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

Используйте [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) для стилизации линии и установки её конечных точек независимо. В этом примере короткое овальное обозначает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Обводка бордового цвета имеет ширину 10 пунктов, с толстой полосой между двумя тонкими и с повторяющимся шаблоном тире-точка.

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

## **Сравнить ширины наконечников стрелки**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) задаёт толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт его размер вдоль линии, а ширина — размер поперёк линии. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) и [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) принимают предопределённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника для каждого конца, который хотите отформатировать. При `None` настройка ширины не оказывает видимого эффекта на этом конце.

В этом примере рисуются четыре линии толщиной 6 пунктов со средними треугольными наконечниками. Изменяются только ширины наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным наконечником.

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

Сверху вниз PowerPoint показывает два узких наконечника, два средних, два широких и один узкий левый наконечник, сочетающийся с широким правым.

![Четыре горизонтальные линии одинаковой толщины с разными начальными и конечными ширинами наконечников](arrowhead-widths.png)

## **Часто задаваемые вопросы**

**Как сделать так, чтобы линия оставалась привязанной к объектам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) и [присоединить её конечные точки к объектам](/slides/ru/java/connector/). Простая линия остаётся на месте, когда объекты перемещаются.

**Как прочитать форматирование линии, которое PowerPoint отображает, когда линия наследует настройки темы?**

Считайте [эффективные свойства](/slides/ru/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) предоставляет разрешённые настройки обводки, а [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) предоставляет разрешённые настройки заливки.

**Могу ли я запретить пользователям перемещать или изменять размер линии?**

Да. Используйте [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) чтобы [заблокировать перемещение, изменение размера или оба действия](/slides/ru/java/applying-protection-to-presentation/).