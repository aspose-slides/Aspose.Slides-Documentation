---
title: Añadir formas de línea a presentaciones en JavaScript
linktitle: Línea
type: docs
weight: 50
url: /es/nodejs-java/line/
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Añadir líneas horizontales y flechas a diapositivas de PowerPoint en JavaScript con Aspose.Slides para Node.js vía Java. Personalizar el ancho de la línea, los patrones de guiones, los colores y las puntas de flecha."
---
## **Visión general**

Aspose.Slides for Node.js via Java le permite dibujar líneas en diapositivas de PowerPoint y formatearlas en JavaScript. Los ejemplos a continuación utilizan la misma línea horizontal para mostrar cómo se establecen su posición y longitud y cómo su trazo y puntas de flecha cambian su apariencia.

## **Crear una línea simple**

Utilice [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) con [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) para dibujar una línea en la primera diapositiva. La línea comienza a 50 puntos del borde izquierdo y a 150 puntos de la parte superior. Un ancho de 300 puntos y una altura de cero hacen que se extienda horizontalmente hacia la derecha.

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

## **Crear una línea con forma de flecha**

Utilice [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) para dar estilo a la línea y establecer sus puntos finales de forma independiente. En este ejemplo, un óvalo corto marca el extremo izquierdo y una punta de flecha triangular larga apunta a la derecha. El trazo color granate tiene un ancho de 10 puntos, con una franja gruesa entre dos franjas finas y un patrón de guión‑punto repetido.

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

## **Comparar anchos de puntas de flecha**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) establece el grosor de la línea en puntos. En cada extremo, el estilo de la punta de flecha determina la forma, la longitud define su tamaño a lo largo de la línea y el ancho define su tamaño transversal a la línea. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) y [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) toman cada uno un tamaño relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleccione un estilo de punta de flecha visible en cada extremo que desee formatear. Con `None`, la configuración de ancho no tiene efecto visible en ese extremo.

Este ejemplo dibuja cuatro líneas de 6 puntos con puntas de flecha triangulares de longitud media. Sólo cambian los anchos de las puntas de flecha. La última línea combina una punta de flecha inicial estrecha con una punta de flecha final ancha.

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

De arriba a abajo, PowerPoint muestra dos puntas de flecha estrechas, dos puntas de flecha medianas, dos puntas de flecha anchas y una punta de flecha izquierda estrecha emparejada con una punta de flecha derecha ancha.

![Cuatro líneas horizontales de igual grosor con diferentes anchos de puntas de flecha inicial y final](arrowhead-widths.png)

## **Preguntas frecuentes**

**¿Cómo puedo hacer que una línea permanezca unida a las formas cuando se mueven?**

Utilice un [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) y [adjunte sus puntos finales a las formas](/slides/es/nodejs-java/connector/). Una línea simple permanece en su lugar cuando las formas se mueven.

**¿Cómo puedo leer el formato de línea que PowerPoint muestra cuando una línea hereda la configuración del tema?**

Lea las [propiedades efectivas](/slides/es/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) le proporciona la configuración de trazo resuelta, y `LineFillFormatEffectiveData` le proporciona la configuración de relleno resuelta.

**¿Puedo evitar que los usuarios muevan o cambien el tamaño de una línea?**

Sí. Utilice [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) para [bloquear el movimiento, el cambio de tamaño o ambos](/slides/es/nodejs-java/applying-protection-to-presentation/).