---
title: Añadir formas de línea a presentaciones en C++
linktitle: Línea
type: docs
weight: 50
url: /es/cpp/line/
keywords:
- línea
- crear línea
- añadir línea
- línea simple
- configurar línea
- personalizar línea
- estilo de guión
- punta de flecha
- PowerPoint
- presentación
- C++
- Aspose.Slides
description: "Añada líneas horizontales y flechas a diapositivas de PowerPoint en C++ con Aspose.Slides para C++. Personalice el ancho de la línea, los patrones de guiones, los colores y las puntas de flecha."
---
## **Visión general**

Aspose.Slides for C++ le permite dibujar líneas en diapositivas de PowerPoint y darles formato en C++. Los ejemplos a continuación utilizan la misma línea horizontal para mostrar cómo se establecen su posición y longitud y cómo su trazo y sus flechas cambian su apariencia.

## **Crear una línea simple**

Utilice [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) con [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) para dibujar una línea en la primera diapositiva. La línea comienza a 50 puntos del borde izquierdo y a 150 puntos de la parte superior. Un ancho de 300 puntos y una altura de cero hacen que se extienda horizontalmente hacia la derecha.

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

## **Crear una línea con forma de flecha**

Utilice [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) para dar estilo a la línea y establecer sus extremos de forma independiente. En este ejemplo, un óvalo corto marca el extremo izquierdo y una punta de flecha triangular larga apunta a la derecha. El trazo color granate tiene un grosor de 10 puntos, con una franja gruesa entre dos franjas finas y un patrón de guión‑punto repetido.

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

## **Comparar anchos de puntas de flecha**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) establece el grosor de la línea en puntos. En cada extremo, el estilo de la punta de flecha determina la forma, la longitud define su tamaño a lo largo de la línea y el ancho define su tamaño transversal. [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) y [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) toman cada uno un tamaño relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleccione un estilo de punta de flecha visible en cada extremo que desee formatear. Con `None`, la configuración del ancho no tiene efecto visible en ese extremo.

Este ejemplo dibuja cuatro líneas de 6 puntos con puntas de flecha triangulares de longitud media. Sólo cambian los anchos de las puntas de flecha. La última línea combina una punta de flecha inicial estrecha con una punta de flecha final ancha.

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

De arriba a abajo, PowerPoint muestra dos puntas de flecha estrechas, dos puntas de flecha medianas, dos puntas de flecha anchas y una punta de flecha izquierda estrecha emparejada con una punta de flecha derecha ancha.

![Cuatro líneas horizontales de espesor igual con diferentes anchos de puntas de flecha iniciales y finales](arrowhead-widths.png)

## **Preguntas frecuentes**

**¿Cómo puedo hacer que una línea permanezca adjunta a las formas cuando se mueven?**

Utilice un [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) y [adjunte sus extremos a las formas](/slides/es/cpp/connector/). Una línea simple permanece en su lugar cuando las formas se mueven.

**¿Cómo puedo leer el formato de línea que PowerPoint muestra cuando una línea hereda la configuración del tema?**

Lea las [propiedades efectivas](/slides/es/cpp/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) le proporciona la configuración de trazo resuelta, y [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) le proporciona la configuración de relleno resuelta.

**¿Puedo evitar que los usuarios muevan o redimensionen una línea?**

Sí. Utilice [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) para [bloquear el movimiento, el redimensionado o ambos](/slides/es/cpp/applying-protection-to-presentation/).