---
title: Añadir formas de línea a presentaciones en Python
linktitle: Línea
type: docs
weight: 50
url: /es/python-net/line/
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
description: "Añade líneas horizontales y flechas a diapositivas de PowerPoint en Python con Aspose.Slides para Python a través de .NET. Personaliza el ancho de la línea, los patrones de guiones, los colores y las puntas de flecha."
---
## **Visión general**

Aspose.Slides for Python a través de .NET le permite dibujar líneas en diapositivas de PowerPoint y darles formato en Python. Los ejemplos a continuación utilizan la misma línea horizontal para mostrar cómo se establecen su posición y longitud y cómo su trazo y sus puntas de flecha cambian su apariencia.

## **Crear una línea simple**

Utilice [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) con [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) para dibujar una línea en la primera diapositiva. La línea comienza a 50 puntos del borde izquierdo y a 150 puntos de la parte superior. Un ancho de 300 puntos y una altura de cero hacen que se extienda horizontalmente hacia la derecha.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Crear una línea con forma de flecha**

Utilice [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) para dar estilo a la línea y establecer sus extremos de forma independiente. En este ejemplo, un óvalo corto marca el extremo izquierdo y una punta de flecha triangular larga apunta a la derecha. El trazo color granate tiene 10 puntos de ancho, con una franja gruesa entre dos franjas finas y un patrón de guiones y puntos repetido.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Comparar anchos de puntas de flecha**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) define el grosor de la línea en puntos. En cada extremo, el estilo de la punta de flecha determina la forma, la longitud define su tamaño a lo largo de la línea y el ancho define su tamaño transversal. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) y [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) aceptan un tamaño relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` o `WIDE`. Seleccione un estilo de punta de flecha visible en cada extremo que desee formatear. Con `NONE`, la configuración de ancho no tiene efecto visible en ese extremo.

Este ejemplo dibuja cuatro líneas de 6 puntos con puntas de flecha triangulares de longitud media. Sólo cambian los anchos de las puntas de flecha. La última línea combina una punta de flecha inicial estrecha con una punta final ancha.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

De arriba a abajo, PowerPoint muestra dos puntas de flecha estrechas, dos puntas medianas, dos puntas anchas y una punta izquierda estrecha emparejada con una punta derecha ancha.

![Cuatro líneas horizontales de espesor igual con diferentes anchos de puntas de inicio y fin](arrowhead-widths.png)

## **Preguntas frecuentes**

**¿Cómo puedo hacer que una línea permanezca unida a las formas cuando se mueven?**

Utilice un [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) y [attach its endpoints to the shapes](/slides/es/python-net/connector/). Una línea simple permanece en su lugar cuando las formas se mueven.

**¿Cómo puedo leer el formato de la línea que muestra PowerPoint cuando una línea hereda la configuración del tema?**

Lea las [effective properties](/slides/es/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) le proporciona los ajustes de trazo resueltos, y [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) le proporciona los ajustes de relleno resueltos.

**¿Puedo impedir que los usuarios muevan o cambien el tamaño de una línea?**

Sí. Utilice [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) para [lock movement, resizing, or both](/slides/es/python-net/applying-protection-to-presentation/).