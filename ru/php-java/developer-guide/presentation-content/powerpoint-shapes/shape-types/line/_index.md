---
title: Добавить линейные фигуры в презентации на PHP
linktitle: Линия
type: docs
weight: 50
url: /ru/php-java/line/
keywords:
- линия
- создать линию
- добавить линию
- простая линия
- настроить линию
- кастомизировать линию
- стиль пунктирной линии
- стрелка
- PowerPoint
- презентация
- PHP
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint в PHP с помощью Aspose.Slides for PHP via Java. Настройте ширину линии, шаблоны пунктиров, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for PHP via Java позволяет рисовать линии на слайдах PowerPoint и форматировать их в PHP. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её положение и длина, а также как её обводка и наконечники изменяют внешний вид.

## **Создать простую линию**

Используйте [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) с [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line), чтобы нарисовать линию на первом слайде. Линия начинается на 50 пунктов от левой границы и на 150 пунктов от верхней. Ширина 300 пунктов и высота ноль заставляют её растянуться горизонтально вправо.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Создать линию со стрелкой**

Используйте [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat), чтобы оформить линию и задать её конечные точки независимо. В этом примере короткая овальная метка обозначает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Обводка цвета марауна имеет ширину 10 пунктов, с толстой полосой между двумя тонкими и повторяющимся пунктирно-точечным узором.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Сравнить ширины наконечников стрелки**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) задаёт толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт его размер вдоль линии, а ширина — размер поперёк линии. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) и [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) принимают предустановленный относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника для каждого конца, который хотите отформатировать. При `None` настройка ширины не имеет видимого эффекта на этом конце.

В этом примере рисуются четыре линии толщиной 6 пунктов со средними треугольными наконечниками. Меняются только ширины наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным наконечником.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Сверху вниз PowerPoint показывает две узких стрелки, две средних стрелки, две широких стрелки и узкий левый наконечник, сочетающийся с широким правым наконечником.

![Четыре горизонтальные линии одинаковой толщины с разными начальными и конечными ширинами наконечников](arrowhead-widths.png)

## **Часто задаваемые вопросы**

**Как заставить линию оставаться прикреплённой к объектам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) и [привязать её конечные точки к объектам](/slides/ru/php-java/connector/). Прямая линия остаётся на месте, когда объекты перемещаются.

**Как прочитать форматирование линии, которое PowerPoint отображает, когда линия наследует настройки темы?**

Прочитайте [эффективные свойства](/slides/ru/php-java/shape-effective-properties/). Вызовите [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) у формата линии, чтобы получить разрешённые настройки обводки, затем прочитайте её формат заливки для разрешённых настроек заливки.

**Можно ли запретить пользователям перемещать или изменять размер линии?**

Да. Используйте [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock), чтобы [заблокировать перемещение, изменение размеров или обоих](/slides/ru/php-java/applying-protection-to-presentation/).