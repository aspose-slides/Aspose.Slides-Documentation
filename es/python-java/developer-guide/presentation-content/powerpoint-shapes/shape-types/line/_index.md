---
title: Añadir formas de línea a presentaciones en Python mediante Java
linktitle: Línea
type: docs
weight: 50
url: /es/python-java/line/
keywords:
- línea
- crear línea
- añadir línea
- línea simple
- configurar línea
- personalizar línea
- estilo de guiones
- punta de flecha
- PowerPoint
- presentación
- Python
- Aspose.Slides
description: "Añade líneas horizontales y flechas a diapositivas de PowerPoint en Python con Aspose.Slides for Python mediante Java. Personaliza el ancho de la línea, los patrones de guiones, los colores y las puntas de flecha."
---
## **Resumen**

Aspose.Slides for Python via Java le permite dibujar líneas en diapositivas de PowerPoint y darles formato en Python. Los ejemplos siguientes utilizan la misma línea horizontal para mostrar cómo se establecen su posición y longitud y cómo su trazo y sus puntas de flecha cambian su apariencia.

## **Crear una línea simple**

Use [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) con [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) para dibujar una línea en la primera diapositiva. La línea comienza a 50 puntos del borde izquierdo y a 150 puntos de la parte superior. Un ancho de 300 puntos y una altura de cero hacen que se extienda horizontalmente hacia la derecha.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Crear una línea con forma de flecha**

Use [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) para dar estilo a la línea y establecer sus extremos de forma independiente. En este ejemplo, un óvalo corto marca el extremo izquierdo y una larga punta de flecha triangular apunta a la derecha. El trazo color granate tiene un grosor de 10 puntos, con una franja gruesa entre dos franjas finas y un patrón de guión‑punto repetido.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Comparar anchos de puntas de flecha**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) establece el grosor de la línea en puntos. En cada extremo, el estilo de la punta de flecha determina la forma, la longitud establece su tamaño a lo largo de la línea y el ancho establece su tamaño a través de la línea. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) y [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) toman cada uno un tamaño relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleccione un estilo de punta de flecha visible en cada extremo que desee formatear. Con `None`, la configuración de ancho no tiene efecto visible en ese extremo.

Este ejemplo dibuja cuatro líneas de 6 puntos con puntas de flecha triangulares de longitud media. Sólo cambian los anchos de las puntas de flecha. La última línea combina una punta de flecha inicial estrecha con una punta de flecha final ancha.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

De arriba a abajo, PowerPoint muestra dos puntas de flecha estrechas, dos puntas de flecha medianas, dos puntas de flecha anchas y una punta de flecha izquierda estrecha emparejada con una punta de flecha derecha ancha.

![Cuatro líneas horizontales de igual grosor con diferentes anchos de puntas de flecha inicial y final](arrowhead-widths.png)

## **FAQ**

**¿Cómo puedo hacer que una línea permanezca unida a las formas cuando se mueven?**

Use un [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) y [adjunte sus extremos a las formas](/slides/es/python-java/connector/). Una línea simple permanece en su lugar cuando las formas se mueven.

**¿Cómo puedo leer el formato de línea que muestra PowerPoint cuando una línea hereda la configuración del tema?**

Lea las [propiedades efectivas](/slides/es/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) devuelve la configuración de trazo resuelta, incluidos los ajustes de relleno efectivos.

**¿Puedo impedir que los usuarios muevan o cambien el tamaño de una línea?**

Sí. Use [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) para [bloquear movimiento, cambio de tamaño o ambos](/slides/es/python-java/applying-protection-to-presentation/).