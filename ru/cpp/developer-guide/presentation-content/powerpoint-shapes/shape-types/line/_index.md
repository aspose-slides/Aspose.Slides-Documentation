---
title: Добавление линейных фигур в презентации на C++
linktitle: Линия
type: docs
weight: 50
url: /ru/cpp/line/
keywords:
- линия
- создать линию
- добавить линию
- обычная линия
- настроить линию
- кастомизировать линию
- стиль штриховки
- стрелка
- PowerPoint
- презентация
- C++
- Aspose.Slides
description: "Добавьте горизонтальные линии и стрелки на слайды PowerPoint в C++ с помощью Aspose.Slides для C++. Настройте толщину линии, шаблоны штриховки, цвета и наконечники стрелок."
---
## **Обзор**

Aspose.Slides for C++ позволяет рисовать линии на слайдах PowerPoint и форматировать их на C++. Приведённые ниже примеры используют одну и ту же горизонтальную линию, чтобы показать, как задаются её позиция и длина, а также как её обводка и концы-стрелки изменяют её внешний вид.

## **Создать простую линию**

Используйте [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) с [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) чтобы нарисовать линию на первом слайде. Линия начинается на 50 пунктов от левого края и на 150 пунктов от верхнего. Ширина 300 пунктов и высота ноль заставляют её распространяться горизонтально вправо.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **Создать линию со стрелкой**

Используйте [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) для стилизации линии и независимой установки её конечных точек. В этом примере короткая овальная метка обозначает левый конец, а длинный треугольный наконечник стрелки указывает вправо. Бордовая обводка толщиной 10 пунктов, с толстой полосой между двумя тонкими полосами и повторяющимся пунктирно-штриховым шаблоном.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **Сравнить ширины наконечников стрелки**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) задаёт толщину линии в пунктах. На каждом конце стиль наконечника определяет форму, длина задаёт его размер вдоль линии, а ширина — его размер поперёк линии. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) и [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) принимают предварительно определённый относительный размер из [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` или `Wide`. Выберите видимый стиль наконечника на каждом конце, который хотите отформатировать. При `None` настройка ширины не оказывает видимого эффекта на этом конце.

В этом примере рисуются четыре линии толщиной 6 пунктов со среднедлинными треугольными наконечниками. Меняются только ширины наконечников. Последняя линия сочетает узкий начальный наконечник с широким конечным наконечником.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

Сверху вниз PowerPoint отображает два узких наконечника, два средних наконечника, два широких наконечника и узкий левый наконечник в сочетании с широким правым наконечником.

![Четыре горизонтальные линии одинаковой толщины с разными ширинами начальных и конечных наконечников](arrowhead-widths.png)

## **FAQ**

**Как сделать так, чтобы линия оставалась привязанной к объектам при их перемещении?**

Используйте [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) и [присоединить её конечные точки к объектам](/slides/ru/cpp/connector/). Простая линия остаётся на месте, когда объекты перемещаются.

**Как прочитать форматирование линии, которое PowerPoint отображает, когда линия наследует параметры темы?**

Читайте [эффективные свойства](/slides/ru/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) предоставляет разрешённые настройки обводки, а [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) предоставляет разрешённые настройки заливки.

**Могу ли я предотвратить перемещение или изменение размера линии пользователями?**

Да. Используйте [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) чтобы [заблокировать перемещение, изменение размера или и то, и другое](/slides/ru/cpp/applying-protection-to-presentation/).