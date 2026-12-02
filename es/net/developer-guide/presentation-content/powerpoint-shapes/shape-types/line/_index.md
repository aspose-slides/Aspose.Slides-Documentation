---
title: Añadir formas de línea a presentaciones en .NET
linktitle: Línea
type: docs
weight: 50
url: /es/net/line/
keywords:
- línea
- crear línea
- añadir línea
- línea sencilla
- configurar línea
- personalizar línea
- estilo de guión
- punta de flecha
- PowerPoint
- presentación
- .NET
- C#
- Aspose.Slides
description: "Añade líneas horizontales y flechas a diapositivas de PowerPoint en C# con Aspose.Slides para .NET. Personaliza el ancho de la línea, los patrones de guiones, los colores y las puntas de flecha."
---
## **Visión general**

Aspose.Slides for .NET le permite dibujar líneas en diapositivas de PowerPoint y formatearlas en C#. Los ejemplos a continuación utilizan la misma línea horizontal para mostrar cómo se establecen su posición y longitud y cómo su trazo y puntas de flecha cambian su apariencia.

## **Crear una línea sencilla**

Use [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) con [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) para dibujar una línea en la primera diapositiva. La línea comienza a 50 puntos del borde izquierdo y a 150 puntos de la parte superior. Un ancho de 300 puntos y una altura de cero hacen que se extienda horizontalmente hacia la derecha.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Crear una línea con forma de flecha**

Use [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) para dar estilo a la línea y establecer sus extremos de forma independiente. En este ejemplo, un óvalo corto marca el extremo izquierdo y una punta de flecha triangular larga apunta a la derecha. El trazo color granate tiene un grosor de 10 puntos, con una banda gruesa entre dos bandas finas y un patrón de guión‑punto repetido.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Comparar anchos de puntas de flecha**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) establece el grosor de la línea en puntos. En cada extremo, el estilo de la punta de flecha determina la forma, la longitud define su tamaño a lo largo de la línea y el ancho define su tamaño a través de la línea. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) y [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) toman cada uno un tamaño relativo predefinido de [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` o `Wide`. Seleccione un estilo de punta de flecha visible en cada extremo que desee dar formato. Con `None`, la configuración de ancho no tiene efecto visible en ese extremo.

Este ejemplo dibuja cuatro líneas de 6 puntos con puntas de flecha triangulares de longitud media. Solo cambian los anchos de las puntas de flecha. La última línea combina una punta de flecha inicial estrecha con una punta de flecha final ancha.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

De arriba a abajo, PowerPoint muestra dos puntas de flecha estrechas, dos puntas de flecha medianas, dos puntas de flecha anchas y una punta de flecha izquierda estrecha emparejada con una punta de flecha derecha ancha.

![Cuatro líneas horizontales de grosor igual con diferentes anchos de puntas iniciales y finales](arrowhead-widths.png)

## **FAQ**

**¿Cómo puedo hacer que una línea permanezca unida a las formas cuando se mueven?**

Use un [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) y [adjuntar sus extremos a las formas](/slides/es/net/connector/). Una línea sencilla se mantiene en su lugar cuando las formas se mueven.

**¿Cómo puedo leer el formato de línea que PowerPoint muestra cuando una línea hereda la configuración del tema?**

Lea las [effective properties](/slides/es/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) le brinda la configuración de trazo resuelta, y [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) le brinda la configuración de relleno resuelta.

**¿Puedo impedir que los usuarios muevan o redimensionen una línea?**

Sí. Use [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) para [lock movement, resizing, or both](/slides/es/net/applying-protection-to-presentation/).