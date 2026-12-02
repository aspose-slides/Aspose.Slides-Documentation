---
title: Añadir formas de línea a presentaciones en Android
linktitle: Línea
type: docs
weight: 50
url: /es/androidjava/line/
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
- Android
- Java
- Aspose.Slides
description: "Añade líneas horizontales y flechas a diapositivas de PowerPoint en Android con Aspose.Slides for Android a través de Java. Personaliza el ancho de la línea, los patrones de guiones, los colores y las puntas de flecha."
---
## **Resumen**

Aspose.Slides for Android a través de Java le permite dibujar líneas en diapositivas de PowerPoint y darles formato en Java. Los ejemplos siguientes utilizan la misma línea horizontal para mostrar cómo se establecen su posición y longitud y cómo su trazo y sus puntas de flecha cambian su apariencia.

## **Crear una línea simple**

Utilice [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) con [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) para dibujar una línea en la primera diapositiva. La línea comienza a 50 puntos del borde izquierdo y a 150 puntos de la parte superior. Un ancho de 300 puntos y una altura de cero hacen que se extienda horizontalmente hacia la derecha.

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

## **Crear una línea con forma de flecha**

Utilice [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) para dar estilo a la línea y establecer sus extremos de forma independiente. En este ejemplo, un óvalo corto marca el extremo izquierdo y una larga punta de flecha triangular apunta a la derecha. El trazo bordo tiene 10 puntos de ancho, con una franja gruesa entre dos franjas finas y un patrón de guión‑punto repetido.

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

## **Comparar anchos de las cabezas de flecha**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) establece el grosor de la línea en puntos. En cada extremo, el estilo de la punta de flecha determina la forma, la longitud define su tamaño a lo largo de la línea y el ancho define su tamaño transversal. [setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) y [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) toman un tamaño relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleccione un estilo de punta de flecha visible en cada extremo que desee formatear. Con `None`, la configuración de ancho no tiene efecto visible en ese extremo.

Este ejemplo dibuja cuatro líneas de 6 puntos con puntas de flecha triangulares de longitud media. Sólo cambian los anchos de las puntas de flecha. La última línea combina una punta de flecha inicial estrecha con una punta de flecha final ancha.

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

De arriba a abajo, PowerPoint muestra dos puntas de flecha estrechas, dos puntas de flecha medianas, dos puntas de flecha anchas y una punta de flecha izquierda estrecha emparejada con una punta de flecha derecha ancha.

![Cuatro líneas horizontales de igual grosor con diferentes anchos de punta de flecha al inicio y al final](arrowhead-widths.png)

## **Preguntas frecuentes**

**¿Cómo puedo hacer que una línea permanezca unida a las formas cuando se mueven?**

Utilice un [Conector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) y [adjuntar sus extremos a las formas](/slides/es/androidjava/connector/). Una línea simple se mantiene en su posición cuando las formas se mueven.

**¿Cómo puedo leer el formato de línea que PowerPoint muestra cuando una línea hereda la configuración del tema?**

Lea las [propiedades efectivas](/slides/es/androidjava/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) le proporciona la configuración de trazo resuelta, y [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) le proporciona la configuración de relleno resuelta.

**¿Puedo evitar que los usuarios muevan o redimensionen una línea?**

Sí. Utilice [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) para [bloquear movimiento, redimensionado o ambos](/slides/es/androidjava/applying-protection-to-presentation/).